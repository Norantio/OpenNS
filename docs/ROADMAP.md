---
type: roadmap
status: living
summary: Every phase, milestone and step, with what's done; the only place progress is ticked
created: 2026-12-12
related:
  - 05-roadmap.md
---
# Roadmap

This is the checklist version of the [development roadmap](05-roadmap.md). That document explains each phase: why it exists, what it delivers and what its gate checks. This page tracks the steps and is the only place progress is ticked.

<!-- How this file works (tools/check_docs.py checks the format):
- Phases (## Phase N — Name) hold milestones (### N.M Name), which hold steps (- [ ] N.M.S Text).
- Done: - [x] ... (done YYYY-MM-DD), with an indented note under it saying what was done and linking to it.
- Started: add **in progress**. Set aside on purpose: add **parked**.
- New steps go at the end of their milestone with the next number. A "Work order: a · b · c" line under
  a milestone heading says which open steps to do first.
- Every milestone ends with a close-out review step (a code review once there is code).
- Every phase ends with a "Phase gate" milestone (/phasegate). It is always the phase's last milestone: a new
  milestone goes above it, and the gate takes the next number (update any mentions of its old ID).
- Phases 1 to 8 are one milestone each for now. Split them into smaller milestones when their phase starts.
-->

## Phase 0 — Specification and decisions

Details: [Phase 0 plan](phases/phase0.md) · [roadmap, Phase 0](05-roadmap.md#phase-0-specification-and-decisions)

### 0.1 Published design and setup

- [x] 0.1.1 Research survey of name scarcity and existing approaches (done 2026-12-11)
  - Published as [01-research-survey.md](01-research-survey.md).
- [x] 0.1.2 Design brief: requirements, four layers, name tiers (done 2026-12-11)
  - Published as [02-design-brief.md](02-design-brief.md).
- [x] 0.1.3 Building blocks chosen, and a purpose-built chain for global names (done 2026-12-11)
  - Published as [03-building-blocks-and-ledger.md](03-building-blocks-and-ledger.md).
- [x] 0.1.4 Coin-free chain design and governance (done 2026-12-11)
  - Published as [04-naming-chain-governance.md](04-naming-chain-governance.md).
- [x] 0.1.5 Development roadmap: nine phases from specification to browser adoption (done 2026-12-12)
  - Published as [05-roadmap.md](05-roadmap.md) (pull request 1).
- [x] 0.1.6 Repo set up with the step roadmap, progress log, decisions tracker and docs checker (done 2026-12-12)
  - Set up with `/newproject` from `Norantio/claude-defaults`. → [progress](progress/README.md)
- [x] 0.1.7 Managing records, and how each of today's DNS setup methods would be replaced (done 2026-12-12)
  - Published as [06-managing-records.md](06-managing-records.md), with a "Managing records" section in the [design brief](02-design-brief.md#managing-records). Opened OI-13 and OI-14.
- [ ] 0.1.8 Close-out review of milestone 0.1

### 0.2 Decision log and open parameters

Each parameter gets a proposed value, a reason, and a range for the simulation in 0.4.1.

- [x] 0.2.1 Decision log started with the decisions already made (done 2026-12-12)
  - The Resolved log in [OPEN-ITEMS](decisions/OPEN-ITEMS.md#resolved-log) holds them; each decision stays in the design doc it belongs to.
- [ ] 0.2.2 Per-region validator cap and the number of validators at launch (OI-01, OI-02)
- [ ] 0.2.3 How bids are escrowed without a coin (OI-03)
- [ ] 0.2.4 Holding-fee rate, fee cap curve, minimum fee, grace period and auction shape (OI-04)
- [ ] 0.2.5 Minimum length and allowed scripts for global names, and launch rules for global names (OI-05, OI-10)
- [ ] 0.2.6 Abuse handling and key recovery options (OI-08, OI-09)
- [x] 0.2.7 Solutions for the record-management gaps: gateway certificates, email, traffic steering and failover, reverse DNS (done 2026-12-12)
  - Written into [06-managing-records.md](06-managing-records.md) and logged in [OPEN-ITEMS](decisions/OPEN-ITEMS.md#resolved-log); OI-14 closed.
- [ ] 0.2.8 Close-out review of milestone 0.2

### 0.3 Specifications

Each spec comes with examples and test vectors.

- [ ] 0.3.1 Keys and identity: Ed25519 zone keys, ledger accounts, rotation and recovery
- [ ] 0.3.2 Record format: GNS record sets plus the content-pointer record
- [ ] 0.3.3 Name syntax and normalization, with confusable blocking and reserved names
- [ ] 0.3.4 Link format: owner key under a friendly label, native and gateway forms
- [ ] 0.3.5 Resolution: option C order, caching, offline behaviour and the mismatch warning
- [ ] 0.3.6 Naming chain application: state and every transaction type
- [ ] 0.3.7 Fees, bids and auctions, with money moving off-chain through registrars
- [ ] 0.3.8 Gateway: name mapping, TLS, caching and operator rules
- [ ] 0.3.9 Ledger interface that keeps the chain swappable for a transparency log
- [ ] 0.3.10 Close-out review of milestone 0.3

### 0.4 Simulation, threat model and tooling choices

- [ ] 0.4.1 Agent-based economic simulation across the 0.2 parameter ranges
- [ ] 0.4.2 Threat model covering every attacker and component
- [ ] 0.4.3 Languages and code licence (OI-06, OI-07)
- [ ] 0.4.4 Close-out review of milestone 0.4

### 0.5 Public review

- [ ] 0.5.1 Publish the specs as version 0.1 with a 30-day comment period in Discussions
- [ ] 0.5.2 Revise the specs from review comments, and log what's left as issues
- [ ] 0.5.3 Close-out review of milestone 0.5

### 0.6 Phase gate

- [ ] 0.6.1 Phase 0 gate passed (`/phasegate`), with its report in `docs/phases/phase0-gate.md`: every parameter has a value, the simulation meets its target, and review comments are answered or logged

## Phase 1 — Local testnet for the naming chain

Details: [roadmap, Phase 1](05-roadmap.md#phase-1-local-testnet-for-the-naming-chain)

### 1.1 Chain prototype

- [ ] 1.1.1 Code repository: monorepo layout, continuous integration, review rules, tests on every change
- [ ] 1.1.2 Coin-free chain scaffold: Cosmos SDK on CometBFT with proof-of-authority and no token modules
- [ ] 1.1.3 One-command local setup for 4 to 7 validators, plus a small multi-region cloud variant
- [ ] 1.1.4 Name registry module: owner, zone key and expiry, rejecting duplicates and invalid names
- [ ] 1.1.5 Registrar accounts and a stub registrar with play-money balances
- [ ] 1.1.6 Bids, fees and expiry, with a test clock
- [ ] 1.1.7 Validator governance: two-thirds admission and removal, regional cap, double-sign penalties
- [ ] 1.1.8 Query interface with proofs
- [ ] 1.1.9 Invariant, property, fault and replay tests
- [ ] 1.1.10 Benchmarks: throughput, finality, storage at 1 and 10 million names, cost per validator
- [ ] 1.1.11 Close-out code review of milestone 1.1

### 1.2 Phase gate

- [ ] 1.2.1 Phase 1 gate passed (`/phasegate`): invariants hold in every fault test, the chain survives two of seven validators failing, and costs suit a nonprofit operator

## Phase 2 — Resolver, personal names and browser gateway

Details: [roadmap, Phase 2](05-roadmap.md#phase-2-resolver-personal-names-and-browser-gateway)

### 2.1 Clients and gateway

- [ ] 2.1.1 Core library for keys, records, signing, verification and normalization
- [ ] 2.1.2 Personal zones on libp2p, following the GNS spec
- [ ] 2.1.3 Nicknames and follows, with encrypted sync between devices
- [ ] 2.1.4 Resolver in the option C order, with chain proofs, caching and offline use
- [ ] 2.1.5 Content fetching from IPFS, IPNS, URLs and IP addresses
- [ ] 2.1.6 Shared links and mismatch warnings
- [ ] 2.1.7 Browser gateway, public and local
- [ ] 2.1.8 Browser extension for Chromium browsers and Firefox
- [ ] 2.1.9 Key manager app and command-line tool
- [ ] 2.1.10 Demo registrar site on the Phase 1 testnet
- [ ] 2.1.11 Speed and reliability tests
- [ ] 2.1.12 Close-out code review of milestone 2.1

### 2.2 Phase gate

- [ ] 2.2.1 Phase 2 gate passed (`/phasegate`): a stock browser opens every kind of name end to end, and lookups meet their speed targets

## Phase 3 — Integrated alpha and public testnet

Details: [roadmap, Phase 3](05-roadmap.md#phase-3-integrated-alpha-and-public-testnet)

### 3.1 Public testnet

- [ ] 3.1.1 Deploy 7 to 10 validators across providers and continents, two gateways and bootstrap nodes
- [ ] 3.1.2 Block explorer, status page, dashboards and alerts
- [ ] 3.1.3 SDKs, quick-start guide and API references
- [ ] 3.1.4 Open registration with play money and a published reset schedule
- [ ] 3.1.5 Usability studies with 10 to 20 non-technical people
- [ ] 3.1.6 Load and soak tests at ten times pilot load
- [ ] 3.1.7 Small bug bounty paid in ordinary money
- [ ] 3.1.8 Spec version 0.2
- [ ] 3.1.9 Close-out code review of milestone 3.1

### 3.2 Phase gate

- [ ] 3.2.1 Phase 3 gate passed (`/phasegate`): 90 days without a halt or broken invariant, 80% of usability tasks unaided, no open critical bugs

## Phase 4 — Friendly pilot with real organizations

Details: [roadmap, Phase 4](05-roadmap.md#phase-4-friendly-pilot-with-real-organizations)

### 4.1 Pilot

- [ ] 4.1.1 Recruit 3 to 5 pilot operators on at least three continents, with pilot agreements
- [ ] 4.1.2 Operator onboarding: runbooks, key ceremony, monitoring, incident channel
- [ ] 4.1.3 Mixed validator set, until pilot operators hold a majority
- [ ] 4.1.4 Recruit 30 to 100 users
- [ ] 4.1.5 Pilot registrar with play money
- [ ] 4.1.6 Pilot measurements
- [ ] 4.1.7 Governance dry runs
- [ ] 4.1.8 Pilot report and spec 0.3
- [ ] 4.1.9 Close-out code review of milestone 4.1

### 4.2 Phase gate

- [ ] 4.2.1 Phase 4 gate passed (`/phasegate`): six months run by pilot operators alone, every governance procedure used once, links and warnings understood

## Phase 5 — Adversarial testing and security audits

Details: [roadmap, Phase 5](05-roadmap.md#phase-5-adversarial-testing-and-security-audits)

### 5.1 Attack and audit

- [ ] 5.1.1 Run every attack exercise in the roadmap's table, with severity ratings
- [ ] 5.1.2 Independent audits of the chain, core cryptography, gateway and extension
- [ ] 5.1.3 Economic review of the fee, bid and auction rules
- [ ] 5.1.4 Formal or model-based checks of the key invariants
- [ ] 5.1.5 Fix, re-test, and publish the reports; spec 0.4
- [ ] 5.1.6 Close-out code review of milestone 5.1

### 5.2 Phase gate

- [ ] 5.2.1 Phase 5 gate passed (`/phasegate`): no open critical or high findings, and every attack passes

## Phase 6 — Governance, legal and funding setup

Details: [roadmap, Phase 6](05-roadmap.md#phase-6-governance-legal-and-funding-setup)

### 6.1 Organizations and rules

- [ ] 6.1.1 Early grant funding for Phases 0 to 5
- [ ] 6.1.2 Legal home: the stewarding foundation (OI-11)
- [ ] 6.1.3 Founding charter
- [ ] 6.1.4 Recruit founding validators under the regional cap
- [ ] 6.1.5 Public fund rules
- [ ] 6.1.6 Registrar accreditation, including bid escrow
- [ ] 6.1.7 Policies: abuse, disputes, legal requests, sanctions, privacy
- [ ] 6.1.8 Ratify the charter
- [ ] 6.1.9 Close-out review of milestone 6.1

### 6.2 Phase gate

- [ ] 6.2.1 Phase 6 gate passed (`/phasegate`): charter ratified, launch validators signed, two registrars accredited, fund audited

## Phase 7 — Public launch

Details: [roadmap, Phase 7](05-roadmap.md#phase-7-public-launch)

### 7.1 Launch

- [ ] 7.1.1 Spec 1.0, audited release 1.0 and signed builds
- [ ] 7.1.2 Public genesis ceremony
- [ ] 7.1.3 Fair opening for global names (sealed-bid window, then auctions)
- [ ] 7.1.4 Free personal names and key-carrying links from day one
- [ ] 7.1.5 Three gateway operators and two registrars live
- [ ] 7.1.6 Operations: on-call rotation, incident process, status page
- [ ] 7.1.7 Staged opening, then general availability
- [ ] 7.1.8 Launch guides and press kit
- [ ] 7.1.9 Close-out code review of milestone 7.1

### 7.2 Phase gate

- [ ] 7.2.1 Phase 7 gate passed (`/phasegate`): six months at 99.9% availability, no broken invariants, no drop-catch race

## Phase 8 — Browser adoption and standards

Details: [roadmap, Phase 8](05-roadmap.md#phase-8-browser-adoption-and-standards)

### 8.1 Adoption

- [ ] 8.1.1 Extensions in every major browser store, mobile apps, router and network resolver packages
- [ ] 8.1.2 Native resolver service in operating systems
- [ ] 8.1.3 Work with browser makers
- [ ] 8.1.4 IETF drafts and a registered URI scheme
- [ ] 8.1.5 Secure connections without a gateway
- [ ] 8.1.6 Bridges with today's DNS
- [ ] 8.1.7 Monthly adoption figures
- [ ] 8.1.8 Close-out code review of milestone 8.1

### 8.2 Phase gate

- [ ] 8.2.1 Phase 8 gate passed (`/phasegate`): a major browser engine resolves names natively, and most lookups skip public gateways
