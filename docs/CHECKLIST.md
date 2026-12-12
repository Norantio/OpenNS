---
type: guide
status: living
summary: What to go through before every push, whoever made the change
created: 2026-12-12
---
# Before you push

Go through this before every push, whether Norantio, Claude in the chat or Claude in VS Code made the change. Most changes only touch a few boxes, so skip what doesn't apply. The point is that **decisions are never half-recorded, and the progress record never falls behind.** `/checkpoint` walks through it.

**The automatic half:** `python3 tools/check_docs.py` checks links, the index, front matter, the Roadmap's format and step IDs, line endings, leftover "was…" notes, and whether a progress entry is due. Errors stop the push and warnings are reminders. It runs before every push once the hook is switched on (once per copy of the repo):

```
git config core.hooksPath .githooks
```

## 1. Start clean

- [ ] **Pull first.**
- [ ] **Only intended changes.** `git status` and `git diff --stat` show no surprise files and no whole-file changes from line endings.
- [ ] **No secrets staged.**

## 2. The change itself

- [ ] **"Done" was checked:** the tests, build or lint in `CLAUDE.md` were run, and anything not checked is said plainly.
- [ ] **Stayed in scope.** Side ideas went to [IDEAS.md](IDEAS.md).
- [ ] **New docs** have front matter and are listed in [INDEX.md](INDEX.md).
- [ ] **Plain English:** someone new could follow it.

## 3. Decisions (skip if none)

- [ ] **Recorded where it belongs,** with its ID and `(decided YYYY-MM-DD)`.
- [ ] **Changed in place.** Older text that contradicts it is rewritten (`git grep -n "old wording"`), with no "was…" notes.
- [ ] **[OPEN-ITEMS](decisions/OPEN-ITEMS.md):** the item is closed, and a Resolved log row is added.
- [ ] **[Roadmap](ROADMAP.md) and phase file:** steps the decision changes are reworded, or new ones added.

## 4. Progress (when something meaningful finished)

- [ ] **Step ticked on the [Roadmap](ROADMAP.md):** `- [x]` plus `(done YYYY-MM-DD)`, and an indented note saying what was done.
- [ ] **[progress/README.md](progress/README.md):** a dated entry under Latest updates, newest first.
- [ ] **Technical results** (numbers, settings, test output) go in the phase file, not the progress page.
- [ ] **Phase table** updated if a phase started or finished.

## 5. Commit

- [ ] **The message says what and why,** starting with the step ID: `1.2.3: add password reset`.
- [ ] **Push,** following the `Git workflow:` line in `CLAUDE.md`.
