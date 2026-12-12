# CLAUDE.md: DNS v2

A concept for a new, decentralized, coin-free naming system for the internet. Names can't be seized, stolen or hoarded, everyone gets unlimited free names, and names still open in today's browsers. The repo is public and is at the design stage: design documents and a roadmap, no code yet.

The global `~/.claude/CLAUDE.md` says how Norantio works. This file holds what's particular to this repo, and wins where the two disagree. If the global file isn't loaded (for example in a claude.ai chat or a cloud session), read it from the `Norantio/claude-defaults` repo at `global/CLAUDE.md` before starting work.

Git workflow: pull requests

## Where things are

- **Map of every doc:** [docs/INDEX.md](docs/INDEX.md)
- **Where things stand:** [docs/progress/README.md](docs/progress/README.md), plain English, newest first, with "Where we left off" at the top
- **Every step, and the only place progress is ticked:** [docs/ROADMAP.md](docs/ROADMAP.md)
- **The full plan behind the steps:** [docs/05-roadmap.md](docs/05-roadmap.md), with each phase's reasoning, deliverables and gate
- **Technical detail per phase:** [docs/phases/](docs/phases/phase0.md)
- **Decisions and open questions:** [docs/decisions/OPEN-ITEMS.md](docs/decisions/OPEN-ITEMS.md)
- **Ideas for later:** [docs/IDEAS.md](docs/IDEAS.md)
- **Before every push:** [docs/CHECKLIST.md](docs/CHECKLIST.md), then `python3 tools/check_docs.py`

## Commands

These are what "done means checked" and `/phasegate` run. `none yet` is fine until there's code.

- Build: none yet
- Test: none yet
- Lint: `python3 tools/check_docs.py` (docs only)
- Run: none yet

## Related repos

- `Norantio/claude-defaults`: the global rules and skills this repo's project system comes from.

## Optional modules

*None.*

## Project rules

- **No coins or tokens of any kind,** anywhere in the system: the chain, fees, bids and bug bounties use ordinary money or play money. Drop or replace any library that brings in a token.
- **Validators are run by nonprofits,** spread across regions, one validator and one equal vote each. A region that wants coverage funds one of those nonprofits; funding never buys voting weight.
- **A completely new decentralized system,** not a patch on today's DNS.
- **Licence:** docs are CC BY 4.0 (see [LICENSE](LICENSE)). Code will need its own licence, which is still open (OI-06).
- **The repo is public.** Don't commit anything private. Feedback comes through Issues and Discussions (see [CONTRIBUTING.md](CONTRIBUTING.md)).
- **Pull requests only.** Every change goes on a branch with a pull request that Norantio merges.
- **Numbered design docs** (`docs/01-…` to `docs/05-…`) are the published design. Keep their numbering, and add new design docs with the next number and a row in the README's Documents table and in [docs/INDEX.md](docs/INDEX.md).
