#!/usr/bin/env python3
"""The automatic half of docs/CHECKLIST.md. Run it before pushing (the pre-push hook does):

    python3 tools/check_docs.py

ERRORS block the push. WARNINGS are reminders you can ignore when they don't apply.

Checks:
  1. links        relative links point at files that exist (error); #section links match a heading (warning)
  2. index        every doc in docs/ is listed in docs/INDEX.md (warning)
  3. front matter every doc starts with type, status, summary and created (error)
  4. roadmap      docs/ROADMAP.md phases, milestones and step IDs are well formed and unique (error)
  5. step IDs     "step 1.2.3" mentions in the docs exist on the Roadmap (warning)
  6. endings      no file mixes Windows and Unix line endings (error)
  7. progress     docs changed after the newest progress entry -> reminder to add one (warning)
  8. in place     crossed-out text, "(was ...)" and dated "Updated/Revised/Superseded" notes outside the
                  history pages (warning): change the rule in place instead
Standard library only. Works on Windows, macOS and Linux.
"""
import re
import subprocess
import sys
import unicodedata
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
errors, warnings = [], []

LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE = re.compile(r"^\s*(```|~~~)")
COMMENT = re.compile(r"<!--.*?-->", re.S)
STATUSES = {"draft", "in-progress", "complete", "living", "archived"}
# History pages may keep old wording and dated notes.
HISTORY = ("progress/", "decisions/", "IDEAS.md", "archive/")
MONTHS = {m: i for i, m in enumerate(
    "January February March April May June July August September October November December".split(), 1)}


def rel(p):
    return p.relative_to(ROOT).as_posix()


def text(p):
    return p.read_text(encoding="utf-8", errors="replace")


def prose_lines(p):
    """Lines outside code fences and HTML comments, with their line numbers."""
    body = COMMENT.sub(lambda m: "\n" * m.group(0).count("\n"), text(p))
    fence = False
    for no, line in enumerate(body.splitlines(), 1):
        if FENCE.match(line):
            fence = not fence
            continue
        if not fence:
            yield no, line


def slug(heading):
    heading = re.sub(r"<[^>]+>", "", heading)
    heading = re.sub(r"[`*_]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", heading)
    heading = unicodedata.normalize("NFC", heading).strip().lower()
    heading = "".join(c for c in heading if c.isalnum() or c in " -_")
    return heading.replace(" ", "-")


_anchors = {}


def anchors(p):
    if p not in _anchors:
        found, seen = set(), {}
        for _, line in prose_lines(p):
            m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
            if m:
                s = slug(m.group(1))
                n = seen.get(s, 0)
                found.add(s if n == 0 else f"{s}-{n}")
                seen[s] = n + 1
            found.update(re.findall(r'<a\s+(?:name|id)="([^"]+)"', line))
        _anchors[p] = found
    return _anchors[p]


def check_links(files):
    for f in files:
        for no, line in prose_lines(f):
            for target in LINK.findall(re.sub(r"`[^`]*`", "", line)):
                if re.match(r"^[a-z]+:", target, re.I):  # http:, mailto:, ...
                    continue
                path, _, frag = target.partition("#")
                dest = (f.parent / path).resolve() if path else f
                if not dest.exists():
                    errors.append(f"{rel(f)}:{no}: broken link -> {target}")
                elif frag and dest.suffix == ".md" and frag not in anchors(dest):
                    warnings.append(f"{rel(f)}:{no}: no heading '#{frag}' in {rel(dest)}")


def check_index(docs):
    index = DOCS / "INDEX.md"
    if not index.exists():
        warnings.append("docs/INDEX.md is missing")
        return
    listed = {(index.parent / t.partition("#")[0]).resolve() for t in LINK.findall(text(index))}
    for f in docs:
        if f.name != "INDEX.md" and "archive" not in f.parts and f.resolve() not in listed \
                and not f.name.endswith("-gate.md"):
            warnings.append(f"{rel(f)}: not listed in docs/INDEX.md")


def check_front_matter(docs):
    for f in docs:
        lines = text(f).splitlines()
        if not lines or lines[0].strip() != "---":
            errors.append(f"{rel(f)}: no front-matter block at the top")
            continue
        try:
            end = lines.index("---", 1)
        except ValueError:
            errors.append(f"{rel(f)}: front-matter block is never closed with ---")
            continue
        keys = {}
        for line in lines[1:end]:
            m = re.match(r"^([a-z_]+):\s*(.*?)\s*(#.*)?$", line)
            if m:
                keys[m.group(1)] = m.group(2).strip().strip("\"'")
        for k in ("type", "status", "summary", "created"):
            if not keys.get(k):
                errors.append(f"{rel(f)}: front matter is missing '{k}'")
        if keys.get("status") and keys["status"] not in STATUSES:
            warnings.append(f"{rel(f)}: status '{keys['status']}' is not one of {', '.join(sorted(STATUSES))}")
        if keys.get("created") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", keys["created"]):
            errors.append(f"{rel(f)}: created must be YYYY-MM-DD, not '{keys['created']}'")


def check_roadmap():
    """Returns the set of step IDs on the Roadmap."""
    road = DOCS / "ROADMAP.md"
    ids = set()
    if not road.exists():
        warnings.append("docs/ROADMAP.md is missing")
        return ids
    phase = milestone = None
    last_step = {}
    for no, line in prose_lines(road):
        where = f"docs/ROADMAP.md:{no}"
        if line.startswith("## "):
            m = re.match(r"^## Phase (\d+) — \S", line)
            if not m:
                errors.append(f"{where}: phase headings look like '## Phase 1 — Name'")
                continue
            phase, milestone = m.group(1), None
        elif line.startswith("### "):
            m = re.match(r"^### (\d+)\.(\d+) \S", line)
            if not m:
                errors.append(f"{where}: milestone headings look like '### 1.2 Name'")
            elif m.group(1) != phase:
                errors.append(f"{where}: milestone {m.group(1)}.{m.group(2)} is under Phase {phase}")
            else:
                milestone = f"{m.group(1)}.{m.group(2)}"
        elif re.match(r"^- \[[ xX]\]", line):
            m = re.match(r"^- \[([ xX])\] (\d+\.\d+)\.(\d+) \S", line)
            if not m:
                errors.append(f"{where}: steps look like '- [ ] 1.2.3 Text'")
                continue
            done, ms, n = m.group(1) != " ", m.group(2), int(m.group(3))
            sid = f"{ms}.{n}"
            if ms != milestone:
                errors.append(f"{where}: step {sid} is under milestone {milestone}")
            if sid in ids:
                errors.append(f"{where}: step {sid} is used twice")
            ids.add(sid)
            if n <= last_step.get(ms, 0):
                warnings.append(f"{where}: step {sid} comes after a higher number; new steps go at the end")
            last_step[ms] = max(n, last_step.get(ms, 0))
            stamped = re.search(r"\(done \d{4}-\d{2}-\d{2}\)", line)
            if done and not stamped:
                errors.append(f"{where}: step {sid} is ticked but has no '(done YYYY-MM-DD)'")
            if stamped and not done:
                errors.append(f"{where}: step {sid} has a done date but isn't ticked")
        elif line.startswith("Work order:"):
            for sid in re.findall(r"\b\d+\.\d+\.\d+\b", line):
                if milestone and not sid.startswith(milestone + "."):
                    warnings.append(f"{where}: work order names {sid}, which isn't in milestone {milestone}")
    return ids


STEP_MENTION = re.compile(r"\bsteps?\s+((?:\d+\.\d+\.\d+(?:\s*(?:,|and|or|to|&|–|-)\s*)?)+)", re.I)


def check_step_mentions(docs, ids):
    if not ids:
        return
    for f in docs:
        if f.name == "ROADMAP.md":
            continue
        for no, line in prose_lines(f):
            for group in STEP_MENTION.findall(line):
                for sid in re.findall(r"\d+\.\d+\.\d+", group):
                    if sid not in ids:
                        warnings.append(f"{rel(f)}:{no}: step {sid} isn't on the Roadmap")


def check_endings(files):
    for f in files:
        raw = f.read_bytes()
        crlf = raw.count(b"\r\n")
        if crlf and raw.count(b"\n") != crlf:
            errors.append(f"{rel(f)}: mixes Windows and Unix line endings")


def newest_progress_date():
    page = DOCS / "progress" / "README.md"
    if not page.exists():
        return None
    best = None
    for m in re.finditer(r"^- \*\*(\d{1,2}) ([A-Z][a-z]+) (\d{4})\*\*", text(page), re.M):
        d, mon, y = m.groups()
        if mon in MONTHS:
            day = date(int(y), MONTHS[mon], int(d))
            best = max(best, day) if best else day
    return best


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return ""


def check_progress():
    newest = newest_progress_date()
    if newest is None:
        warnings.append("docs/progress/README.md has no dated '- **9 December 2026**' entries")
        return
    if "## Where we left off" not in text(DOCS / "progress" / "README.md"):
        warnings.append("docs/progress/README.md has no '## Where we left off' section")
    changed = None
    log = git("log", "-1", "--format=%cs", "--", "docs", ":(exclude)docs/progress")
    if log.strip():
        changed = datetime.strptime(log.strip(), "%Y-%m-%d").date()
    if git("status", "--porcelain", "--", "docs", ":(exclude)docs/progress").strip():
        changed = date.today()
    if changed and changed > newest:
        warnings.append(f"docs changed on {changed} but the newest progress entry is {newest}: "
                        "add one if something meaningful finished")


IN_PLACE = re.compile(r"~~[^~]+~~|\(was\s|\b(Updated|Revised|Superseded)\s+\d{4}-\d{2}-\d{2}", re.I)


def check_in_place(docs):
    for f in docs:
        r = f.relative_to(DOCS).as_posix()
        if any(r.startswith(h) for h in HISTORY) or f.name.endswith("-gate.md"):
            continue
        for no, line in prose_lines(f):
            m = IN_PLACE.search(re.sub(r"`[^`]*`", "", line))
            if m:
                warnings.append(f"{rel(f)}:{no}: '{m.group(0)}': change the rule in place instead")


def main():
    if not DOCS.exists():
        print("No docs/ folder: nothing to check.")
        return 0
    docs = sorted(DOCS.rglob("*.md"))
    md = docs + sorted(p for p in ROOT.glob("*.md"))
    check_links(md)
    check_index(docs)
    check_front_matter(docs)
    ids = check_roadmap()
    check_step_mentions(docs, ids)
    check_endings(md + sorted((ROOT / "tools").glob("*.py")))
    check_progress()
    check_in_place(docs)

    for w in warnings:
        print(f"WARNING  {w}")
    for e in errors:
        print(f"ERROR    {e}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s).")
    if errors:
        print("Fix the errors before pushing.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
