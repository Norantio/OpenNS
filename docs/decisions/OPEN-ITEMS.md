---
type: decisions
status: living
summary: Every open question, and the log of how each one was resolved
created: 2026-12-12
related:
  - 05-roadmap.md
  - ROADMAP.md
---
# Open items

Every unresolved question lives here, and nowhere else. When one is decided, `/decide` records the decision where it belongs, closes the item here, and adds a row to the Resolved log.

**Status key:** 🔴 blocks the current phase · 🟡 needed before release · ⚪ later

## Open

**OI-01 🔴 — Per-region validator cap.** *(opened 2026-12-11, step 0.2.2)* The largest share of validators any one region may hold. Placeholder: 10%. Blocks the Phase 0 gate.

**OI-02 🔴 — Number of validators at launch.** *(opened 2026-12-11, step 0.2.2)* How many founding nonprofits to start with. Set in Phase 0, confirmed in Phase 6. Not set yet.

**OI-03 🔴 — Bid escrow without a coin.** *(opened 2026-12-11, step 0.2.3)* Who holds bid money: registrars, a clearing house, or both.

**OI-04 🔴 — Fee curve.** *(opened 2026-12-11, step 0.2.4)* Holding-fee rate, cap curve, minimum fee, grace period and auction shape. Placeholders: 0.5% of the standing bid per year, 90-day grace. Tuned by the simulation in step 0.4.1.

**OI-05 🔴 — Global name syntax.** *(opened 2026-12-12, step 0.2.5)* Minimum length and allowed scripts for global names.

**OI-06 🔴 — Code licence.** *(opened 2026-12-12, step 0.4.3)* Docs are CC BY 4.0; code needs a software licence. Apache 2.0 suggested.

**OI-07 🔴 — Language for the shared client library.** *(opened 2026-12-12, step 0.4.3)* It has to run in browsers too. Rust or TypeScript compiled to WebAssembly suggested; the chain itself is Go (Cosmos SDK).

**OI-08 🔴 — Abuse handling.** *(opened 2026-12-11, step 0.2.6)* Who maintains the opt-in blocklists, and how wrong listings are appealed.

**OI-09 🔴 — Key recovery.** *(opened 2026-12-11, step 0.2.6)* Whether to offer optional custodial recovery alongside guardians, a time lock and an offline backup key.

**OI-10 🟡 — Launch rules for global names.** *(opened 2026-12-12, step 0.2.5)* How registration opens without a land grab. Placeholder: a 30-day sealed-bid window, then auctions. Decide in Phase 0 or Phase 6.

**OI-11 🟡 — Stewarding foundation.** *(opened 2026-12-12, step 6.1.2)* Country and legal form of the foundation that holds the specs, trademark and public fund.

**OI-12 🔴 — Team and funding.** *(opened 2026-12-12)* Team size and how Phases 0 to 5 are paid for. Placeholder: grants, two to four developers. Needed before Phase 1.

**OI-13 🔴 — Scoped sub-keys.** *(opened 2026-12-12, step 0.3.1)* How an owner gives a host or a CI job a key that can sign only some labels or record types, how it is revoked, and the longest record expiry allowed on delegated labels so revocation takes effect quickly. See [managing records](../06-managing-records.md#ways-to-hand-control-to-someone-else).

<!-- Format:
**OI-01 🔴 — Short title.** *(opened YYYY-MM-DD, step N.M.S)* What's undecided, the options, and what it blocks.
-->

## Resolved log

Decisions made before this tracker existed are logged here too, so the full record is in one place.

| Date | Item | Decision | Applied to |
|---|---|---|---|
| 2026-12-11 | Direction | A completely new decentralized naming system, not a patch on today's DNS | [Design brief](../02-design-brief.md) |
| 2026-12-11 | Ledger | Global names go on a purpose-built chain, behind a swappable ledger interface; ENSv2 is only a reference design | [Building blocks](../03-building-blocks-and-ledger.md) |
| 2026-12-11 | Coins | No coins or tokens of any kind anywhere in the system; fees are paid in ordinary money | [Chain design](../04-naming-chain-governance.md), [roadmap](../05-roadmap.md) |
| 2026-12-11 | Validators | Validators are run by regionally spread nonprofits, one validator and one equal vote each; a region wanting coverage funds a nonprofit, and funding never buys votes | [Chain design](../04-naming-chain-governance.md) |
| 2026-12-11 | Name resolution | Option C: duplicates allowed in personal and petname tiers, global tier unique; shared links carry owner key plus friendly label with a mismatch warning; typed names resolve own nickname, then followed keys, then global; confusables blocked at the global tier | [Design brief](../02-design-brief.md), README |
| 2026-12-12 | Docs licence | Design docs are published in the public repo under CC BY 4.0, with feedback through Issues and Discussions | [LICENSE](../../LICENSE), [CONTRIBUTING](../../CONTRIBUTING.md) |
| 2026-12-12 | Project system | The repo uses the step roadmap, progress log and decisions tracker from `Norantio/claude-defaults`, with every change by pull request | [CLAUDE.md](../../CLAUDE.md), [Roadmap](../ROADMAP.md) |
| 2026-12-12 | OI-14 Gateway certificate trust | Layered defences: CAA bound to the owner's ACME account (RFC 8657) served unchanged by gateways, no-issuance CAA by default, CT alerts in the owner's app and independent monitors that get cheating gateways delisted, TLSA checks in clients, several gateways | [Managing records](../06-managing-records.md#domain-verification-and-acme-dns-01) |
| 2026-12-12 | Email | Linked domain in today's DNS, confirmed by records on both sides, carries email for now; gateways serve mail records; native mail support later (step 8.1.6) | [Managing records](../06-managing-records.md#email-authentication-spf-dkim-dmarc) |
| 2026-12-12 | Traffic steering and failover | Clients pick among listed servers by region hint, priority and weight, race them and fail over at once; hosts with a scoped sub-key re-sign for long outages; GNS2DNS remains as a hatch for single labels | [Managing records](../06-managing-records.md#traffic-steering-geodns-load-balancing-and-failover) |
| 2026-12-12 | Reverse DNS | PTR stays with IP holders; a zone's signed address claim is shown only when the address's PTR record agrees | [Managing records](../06-managing-records.md#reverse-dns) |
