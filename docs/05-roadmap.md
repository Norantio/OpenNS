---
type: plan
status: draft
summary: Development roadmap: nine phases from specification to browser adoption, with gates and a timeline
created: 2026-12-12
related:
  - ROADMAP.md
---
# OpenNS development roadmap

Dec 12, 2026 · [@Norantio](https://github.com/Norantio) · Status: draft for review

## Overview

OpenNS goes from written design to public launch in nine phases over roughly three to four years, and browser adoption continues after that. Every phase ends with a gate: a short list of checks that must pass before the next phase starts. No code is written until Phase 0 has produced a reviewed specification.

The estimates assume a small core team of two to four developers, plus outside help for audits, law and governance. A larger team shortens the build phases but not the governance and legal work, which depends on outside organizations.

### Guiding principles

- **Specify before building.** Each component gets a written spec and test vectors before implementation, so independent teams can build compatible software.
- **No coins or tokens, anywhere.** The chain, the fees, the bids and the bug bounties use ordinary money or play money. Any library that brings in a token is removed or replaced.
- **Reuse proven parts.** CometBFT and the Cosmos SDK proof-of-authority module for consensus, the GNS spec (RFC 9498) on libp2p for personal zones, IPFS for content, and an eth.limo-style gateway for browsers.
- **Widen slowly.** Work moves from one machine, to a team-run testnet, to friendly organizations, to the public. Each widening happens only after the previous stage holds up.
- **Attack it before others do.** Adversarial testing and external audits are a full phase, not an afterthought.
- **Build in the open.** Specs, code, test results and governance decisions are published in the public repo, with feedback through Issues and Discussions.

### Phase map

| Phase | What it delivers | Rough length |
| --- | --- | --- |
| 0. Specification | Reviewed specs, set parameters, economic simulation, threat model | 3 to 4 months |
| 1. Local testnet | A working naming chain on 4 to 7 validators, with play-money fees and bids | 2 to 3 months |
| 2. Resolver and gateway | Personal names, the option C resolver, a browser gateway and extension | 3 to 5 months, overlapping Phase 1 |
| 3. Public testnet | All parts running together in public, with SDKs and docs | 4 to 6 months |
| 4. Friendly pilot | 3 to 5 real organizations running nodes, a few dozen real users | 6 to 9 months |
| 5. Adversarial testing and audits | Red-team results, external audits, fixes | 3 to 4 months, overlapping Phase 4 |
| 6. Governance, legal and funding | Legal entity, founding charter, founding validators, registrars, public fund | 12 to 18 months, starting in Phase 3 |
| 7. Public launch | Genesis of the production chain, live registrars and gateways | 3 to 6 months |
| 8. Browser adoption and standards | Native support in browsers and operating systems, IETF drafts | Ongoing, 2 to 5 years |

## Phase 0: Specification and decisions

Phase 0 turns the four design documents into specifications precise enough that two teams could build compatible software from them. It also settles every open number, and checks the fee rules in simulation before anyone writes chain code.

**Steps**

1. **Keep a decision log.** Add a `decisions/` folder to the repo with one short record per decision: what was decided, by whom, when, and what was rejected. Start with the decisions already made: coin-free chain, nonprofit validators with equal votes, option C resolution, GNS on libp2p, IPFS for content.
2. **Set the open parameters.** Each gets a proposed value, a reason, and a range for simulation:
   - per-region validator cap (placeholder 10%) and number of validators at launch
   - how bids are escrowed without a coin: registrars, a clearing house, or both
   - holding-fee rate (placeholder 0.5% of the standing bid per year), the fee cap curve, and the minimum fee
   - grace period after non-payment (placeholder 90 days) and the shape of the declining-price auction
   - minimum length and allowed scripts for global names
3. **Write the specifications**, each with examples and test vectors:
   1. *Keys and identity:* Ed25519 zone keys, the ledger account that owns global names, key rotation, and recovery through guardians, a time lock and an optional offline backup key.
   2. *Record format:* GNS record sets plus the new content-pointer record (IPFS hash, IPNS key, URL or IP), with signing, expiry, size limits and the republish interval.
   3. *Name syntax and normalization:* allowed characters, Unicode normalization, length limits, mixed-script and confusable blocking at the global tier, and a reserved-names list.
   4. *Link format:* how a shared link carries the owner key under a friendly label, in a native form and in a gateway form a stock browser can open.
   5. *Resolution:* the option C order (own nickname, then followed keys, then global), caching, offline behavior, and when the mismatch warning appears.
   6. *Naming chain application:* the state it holds and every transaction type, such as register, renew, bid, accept bid, transfer, re-point to a new zone key, expire and auction, plus which accounts may send each one.
   7. *Fees, bids and auctions:* how bids raise fees, the cap curve, the owner's choice to sell or keep, expiry and the auction, and how money moves off-chain through registrars.
   8. *Gateway:* how `name.gateway-domain` maps to a lookup, TLS certificates, caching, and the rules gateway operators follow.
   9. *Ledger interface:* the small interface (look up, register, renew, bid, transfer) that keeps the chain swappable for a transparency log.
4. **Simulate the economics.** Build an agent-based model with ordinary users, squatters, speculators and griefers who bid only to raise someone's fee. Run it across the parameter ranges from step 2. The target is that idle, contested names return to circulation within a set period, and that ordinary holders' fees stay predictable.
5. **Write the threat model.** List attackers (squatters, phishers, rogue validators, colluding regions, governments, thieves of keys, compromised registrars or gateways) and what each could do to every component. Every later phase tests against this list.
6. **Pick languages and code license.** Go fits the Cosmos SDK chain. The core library that every client uses needs to run in browsers too, so Rust or TypeScript compiled to WebAssembly is the likely choice. The docs are CC BY 4.0; code needs a software license such as Apache 2.0.
7. **Open public review.** Publish the specs as version 0.1 with a 30-day comment period in Discussions, then revise.

**Deliverables:** decision log, nine spec documents with test vectors, simulation code and report, threat model, version 0.1 published.

**Gate to Phase 1:** every parameter has a value, the simulation meets its target, and review comments are answered or logged as open issues.

## Phase 1: Local testnet for the naming chain

Phase 1 proves the core rules of the global tier on 4 to 7 validators that the team runs itself: names stay unique, bids and fees behave as specified, and the chain keeps running when validators fail. All money is play money.

**Steps**

1. **Set up the code repository.** Monorepo layout, continuous integration, code review rules, and a test suite that runs on every change.
2. **Scaffold a coin-free chain.** A Cosmos SDK application on CometBFT with the proof-of-authority module, and the token-related modules removed or disabled. Validators have equal voting power.
3. **Run it locally.** A one-command setup that starts 4 to 7 validators on one computer with containers, and a variant for a few small cloud machines in different regions.
4. **Build the name registry module.** It stores each global name, its owner account, the zone key it points to and its expiry. It rejects duplicates and names that break the normalization rules from Phase 0.
5. **Add registrar accounts.** Only accredited registrar accounts can submit paid actions. A stub registrar service keeps play-money balances off-chain and signs transactions for users.
6. **Add bids, fees and expiry.** Binding bids raise a name's yearly fee along the cap curve. The owner can accept a bid or keep the name and pay. Unpaid names enter the grace period, then the declining-price auction. A test clock speeds up time so a year runs in minutes.
7. **Add validator governance.** Admission and removal by a two-thirds vote, enforcement of the regional cap, and automatic penalties for double-signing.
8. **Expose a query interface** with proofs, so a resolver can check an answer against a recent block without trusting the node that served it.
9. **Test it hard.**
   - Unit and property tests for the invariants: one owner per name, fees never above the cap, no transfer without the owner's signature or a finished auction.
   - Fault tests: stop one and then two of seven validators, split the network, restart nodes from scratch.
   - Replays of the Phase 0 simulation's bidding patterns against the real chain.
10. **Measure it.** Transactions per second, time to finality, storage size at 1 million and 10 million names, and the cost of running one validator.

**Deliverables:** chain software, local and cloud setup scripts, test suite, benchmark report.

**Gate to Phase 3:** all invariants hold in every fault test, the chain survives up to two of seven validators failing, and storage and cost projections are acceptable for a nonprofit operator.

## Phase 2: Resolver, personal names and browser gateway

Phase 2 builds everything a person touches: free personal names, the resolver that follows the option C order, and the gateway and extension that let an ordinary browser open a name like `bakery.alice` or a key-carrying link. It can start once the Phase 0 specs are done, alongside Phase 1.

**Steps**

1. **Core library.** One shared library for keys, records, signing, verification and name normalization, checked against the Phase 0 test vectors. It compiles for servers, desktops, phones and browsers, so every client verifies answers the same way.
2. **Personal zones on libp2p.** Publish and look up signed zone records on the libp2p distributed hash table, following the GNS spec so lookups don't reveal which name was asked for. Clients republish records automatically before they expire.
3. **Nicknames and follows.** A local store for the user's own nicknames and the keys they follow, with encrypted sync between their devices and import and export.
4. **The resolver.** It resolves typed names in the option C order, verifies every record's signature, checks global names against chain proofs, caches answers and keeps working offline with cached records.
5. **Content fetching.** Follow content-pointer records to IPFS content, IPNS keys, ordinary URLs or IP addresses.
6. **Shared links and warnings.** Create links that carry the owner key under a friendly label. On opening, show the mismatch warning when the label differs from what the reader saved, or when the reader's own name points to a different key.
7. **Browser gateway.** A wildcard gateway, so `bakery.alice.gateway-domain` resolves and serves the content over HTTPS in a stock browser. It runs as a public service and as a local mode on the user's own machine.
8. **Browser extension** for Chromium browsers and Firefox. It resolves names without a public gateway, shows the owner label and key status in the address area, and shows warnings.
9. **Key manager app and command-line tool.** Create keys, publish a site, manage names, follow keys and set up recovery guardians.
10. **Demo registrar site.** Register, renew and bid on global names on the Phase 1 testnet with play money.
11. **Speed and reliability tests.** Lookup time from cache and from the network, behavior with the chain or the hash table unreachable, and republishing under churn.

**Deliverables:** core library, resolver, personal-zone node, gateway, extension, key manager, command-line tool, demo registrar.

**Gate to Phase 3:** a stock browser opens a global name, a personal name, a followed name and a key-carrying link end to end. Cached lookups take under 50 ms. The team sets the network lookup target from Phase 0 and meets it.

## Phase 3: Integrated alpha and public testnet

Phase 3 runs every part together in public for the first time, on a testnet the team operates across several regions. Anyone can register names with play money, build on it and report problems, and the testnet may be reset with notice.

**Steps**

1. **Deploy the testnet.** 7 to 10 validators on different cloud providers and continents, at least two public gateways, and bootstrap nodes for the personal-name network.
2. **Monitoring and transparency.** A public block explorer, a status page, dashboards for lookup speed and uptime, and alerts for the team.
3. **Developer kits and docs.** SDKs in JavaScript or TypeScript, Go and Rust, a quick-start guide (publish a site under a free name in ten minutes), and API references generated from the specs.
4. **Open registration with play money.** A public faucet of play money, clear notice that names and balances may be wiped, and a published reset schedule.
5. **Usability studies.** Moderated sessions with 10 to 20 people who are not technical. Tasks: create a name, publish a page, share a link, spot a warning, set up and use recovery. Record where people get confused.
6. **Load and soak tests.** Simulated traffic at ten times the expected pilot load for at least a week.
7. **Small paid bug bounty.** Rewards in ordinary money for bugs found on the testnet, with clear scope and rules.
8. **Spec version 0.2.** Fold in what implementation and testing taught, and mark which parts are now stable.

**Deliverables:** public testnet, explorer and status page, SDKs and docs, usability report, load test report, spec 0.2.

**Gate to Phase 4:** 90 days without a chain halt or a broken invariant, at least 80% of usability tasks completed unaided, and no open critical bugs.

## Phase 4: Friendly pilot with real organizations

Phase 4 hands validator nodes to 3 to 5 real organizations in different regions and brings in a few dozen real users. It is the first test of the system with operators the team does not control, and the first dry run of governance.

**Steps**

1. **Recruit pilot operators.** Aim for a mix such as a university networking lab, a public library or library network, a digital-rights nonprofit and an internet exchange or regional registry, spread across at least three continents. Sign a short pilot agreement covering duties, data and exit.
2. **Onboard operators.** Runbooks, a validator key ceremony with hardware security modules, monitoring setup, and a shared incident channel.
3. **Mixed validator set.** Pilot operators run validators alongside the team's, then the team steps back until pilot operators hold a majority.
4. **Recruit 30 to 100 users.** Include people who are not technical. Each publishes a real page and shares links with others.
5. **Run a pilot registrar.** Fees and bids stay in play money. A small trial with real money waits until the legal entity and registrar rules from Phase 6 exist.
6. **Measure.** Lookup speed by region, uptime, time to recover from a validator outage, squatting and abuse attempts, how often the mismatch warning appears and whether people understand it, and recovery success.
7. **Governance dry runs.** Admit a new validator by vote, remove one, rotate a validator key, change a parameter, and run an abuse-blocklist appeal from start to finish.
8. **Pilot report.** Publish results, operator feedback and the list of changes, then release spec 0.3.

**Deliverables:** pilot agreements, operator runbooks, pilot metrics, governance dry-run records, pilot report, spec 0.3.

**Gate to Phase 7 (with Phases 5 and 6):** pilot operators ran the chain for at least 6 months without the team's help, every governance procedure worked at least once, and users rate links and warnings as understandable.

## Phase 5: Adversarial testing and security audits

Phase 5 attacks the system on purpose, using the Phase 0 threat model as the checklist, and pays outside experts to audit it. It runs during the second half of the pilot, on a copy of the pilot network so real users are not disrupted.

**Attack exercises**

| Attack | How it is tested | Passes when |
| --- | --- | --- |
| Squatting at scale | Scripted agents register thousands of short names and hold them | Contested idle names return to circulation within the target period |
| Fake or griefing bids | Bids made only to raise an owner's fee, then withdrawn | Bids are binding and funded, so griefing costs the attacker more than the victim |
| Look-alike names | Confusable and mixed-script registrations, and look-alike personal names in shared links | Global tier rejects them; clients warn on the rest |
| Rogue validator | One validator censors transactions, signs twice or goes offline | Chain keeps running, double-signing is penalized, censorship is detected |
| Colluding third of validators | One third plus one stop signing together | Chain halts safely without wrong records, and recovers once they return |
| Stolen keys | Attacker holds a zone key or ledger account key | Owner recovers through guardians within the time lock, and the thief cannot use recovery first |
| Recovery abuse | Colluding or tricked guardians try to take a name | The time lock gives the owner time to cancel, and the owner is notified |
| Compromised registrar | Registrar submits transfers users never asked for | Owner signature is required, and the registrar's access can be revoked by vote |
| Gateway attacks | A gateway serves altered content or a wrong record | Extension and native clients detect the bad signature; gateway rules allow removal |
| Network attacks | Sybil and eclipse attacks on the personal-name network | Lookups still return correctly signed records, or fail visibly |
| Regional blocking | A country blocks gateways and nodes | Users elsewhere are unaffected, and cached signed records still work locally |
| Privacy leaks | Observers watch lookups | Personal-name lookups don't reveal the name asked for, as in the GNS spec |

**Steps**

1. Run each exercise above and write up what broke, with a severity rating.
2. Commission independent audits of the chain application, the core library's cryptography, the gateway and the extension.
3. Ask a mechanism-design or economics group to review the fee, bid and auction rules.
4. Check the most important invariants with formal or model-based methods: one owner per name, fee caps, and no transfer without authorization.
5. Fix the findings, re-test, and publish the audit reports and the attack write-up.

**Deliverables:** attack report, audit reports, economic review, fixes, spec 0.4.

**Gate to Phase 7:** no open critical or high findings, and every attack in the table passes.

## Phase 6: Governance, legal and funding setup

Phase 6 creates the organizations and rules the system needs to run without its founders: a legal home, a founding charter, the founding validator nonprofits, accredited registrars and the public fund. It is the longest phase because it depends on outside organizations, so it starts during Phase 3 and runs alongside the pilot.

**Steps**

1. **Early funding.** Apply for open-internet grants to pay for Phases 0 to 5. Candidates to check include [NLnet](https://nlnet.nl), the [Sovereign Tech Agency](https://www.sovereign.tech) and the [Internet Society Foundation](https://www.isocfoundation.org). No investor money that expects a token or a return.
2. **Legal home.** With legal advice, choose a nonprofit form and country for a stewarding foundation that holds the specs, the trademark of the project's name and the public fund. It does not run the chain and has no extra vote.
3. **Founding charter.** Admission criteria, one validator one vote, the regional cap, removal rules, how parameters and the charter itself change, conflicts of interest, and transparency duties such as published accounts and meeting records.
4. **Recruit founding validators.** Approach established internet nonprofits, universities and digital-rights groups in every region until the launch count is reached under the regional cap. Use pilot operators as the core. Draft standard funding agreements between regional funders and their nonprofit.
5. **Public fund rules.** How fee income is collected, audited and spent on shared costs such as gateways, audits and support for nonprofits in regions that can't fund one.
6. **Registrar accreditation.** Technical tests, payment handling, customer identity checks where the law requires them, consumer protection, and how bid money is held in escrow by registrars or a clearing house.
7. **Policies.** Abuse reports and opt-in blocklists with an appeal process, a dispute process for trademark claims on global names, how requests from courts and police are handled, sanctions compliance, and a privacy policy.
8. **Ratify.** Founding members vote the charter into force, and the stewarding foundation publishes it.

**Deliverables:** grant funding, stewarding foundation, ratified charter, signed founding validators, public fund rules, registrar accreditation program, published policies.

**Gate to Phase 7:** the charter is ratified, the launch count of validators is signed under the regional cap, at least two registrars are accredited, and the fund has an audited account.

## Phase 7: Public launch

Phase 7 starts the production chain with the founding validators and opens registration to everyone in stages. The opening is designed so that the first weeks are not a land grab.

**Steps**

1. **Final release.** Spec 1.0, audited software release 1.0, and signed builds.
2. **Genesis ceremony.** Founding validators generate keys in a public, recorded ceremony and sign the genesis file, which sets the validator set, parameters and reserved names.
3. **Fair opening for global names.** Instead of first come, first served, open with a sealed-bid window (for example 30 days) for all names. Contested names go to auction and uncontested ones to their single applicant. Rate limits per account apply after that. The exact launch rules are a decision for Phase 0 or Phase 6.
4. **Free names from day one.** Personal names and key-carrying links need no registration, so anyone can use them at launch with no fee.
5. **Gateways and registrars go live.** At least three independent gateway operators and two accredited registrars, all accepting ordinary money.
6. **Operations.** A 24-hour on-call rotation shared among validators, an incident process, a public status page and post-incident reports.
7. **Staged opening.** Pilot users and invited groups first for about four weeks, then general availability.
8. **Launch communications.** Plain-language guides, a press kit and a website built on the system itself.

**Deliverables:** production chain, release 1.0, live gateways and registrars, operations process, public guides.

**Launch success measures (first 6 months):** 99.9% resolution availability, no broken invariants, contested names allocated without a drop-catch race, and the usage targets set in Phase 6.

## Phase 8: Browser adoption and standards

Phase 8 moves names from gateways and extensions into browsers and operating systems themselves, and turns the specs into open standards. Gateways stay as the fallback for years, so this phase is about removing the middle step, not about making the system work.

**Steps**

1. **Reach more devices.** Publish the extension in every major browser store, release mobile apps with a built-in resolver, and package the resolver for home routers and network-wide resolvers that people already run.
2. **Native resolution in operating systems.** A local resolver service that any app can use, starting with Linux packages and moving to desktop and mobile platforms.
3. **Work with browser makers.** Start with browsers that have already shipped support for other decentralized naming systems, then approach the larger engines with usage data from the pilot and launch. Offer a ready-to-use library and the security audits.
4. **Standards work.** Write IETF Internet-Drafts for the record format, the link format and resolution. Register a URI scheme with IANA for key-carrying links. Consider [RFC 9476](https://www.rfc-editor.org/rfc/rfc9476.html), which reserves `.alt` for names outside DNS, as the suffix for native names.
5. **Secure connections without a gateway.** Define how a browser trusts a site reached by a key-based name, either by checking the key directly or through an agreed way to get certificates.
6. **Bridges with today's DNS.** A record that lets a current domain point to a OpenNS name, and a way for domain holders to prove they own a domain so they can link it to their key.
7. **Track adoption.** Monthly published figures for active names, lookups, gateway share against native resolution, and the number of browsers and operating systems with built-in support.

**Deliverables:** extensions and apps on all major platforms, OS resolver packages, Internet-Drafts, registered URI scheme, DNS bridge record, adoption reports.

**Long-term goal:** at least one major browser engine resolves names natively, and most lookups no longer pass through a public gateway.

## Cross-cutting workstreams

Six kinds of work run through every phase rather than belonging to one.

| Workstream | What it covers | Starts |
| --- | --- | --- |
| Security | Threat model kept current, code review, dependency checks, signed releases, bug bounty, incident response | Phase 0 |
| Privacy | Lookups that don't reveal names, minimal data kept by gateways and registrars, published data rules | Phase 0 |
| Usability and accessibility | Plain wording for links and warnings, screen-reader support, translated interfaces, regular tests with people who are not technical | Phase 2 |
| Documentation and community | Specs, guides and decision log in the public repo; Issues and Discussions for feedback; regular public updates | Phase 0 |
| Operations | Monitoring, runbooks, backups, upgrade procedures that validators can follow without the core team | Phase 1 |
| Team and funding | Hiring or recruiting contributors, grant reports, budget per phase | Phase 0 |

## Timeline, decision gates and open questions

Public launch lands about 30 months after Phase 0 starts. The build work could finish sooner, but launch waits on the charter, the founding validators and accredited registrars from Phase 6.

```mermaid
%% Public launch comes about 30 months in, paced by governance setup
gantt
  title Rough plan in months from the start of Phase 0 (core team of 2 to 4 developers)
  dateFormat X
  axisFormat %s
  section Build
  0. Specification            :p0, 0, 4
  1. Local testnet            :p1, 4, 7
  2. Resolver and gateway     :p2, 5, 10
  3. Public testnet           :p3, 10, 16
  section Prove
  4. Friendly pilot           :p4, 16, 25
  5. Attack and audit         :p5, 20, 25
  6. Governance and legal     :p6, 12, 30
  section Launch
  7. Public launch            :crit, p7, 30, 36
  8. Browser adoption (ongoing) :p8, 36, 48
```

*Figure: roadmap timeline (months from the start of Phase 0).*

The build phases (0 to 3) run back to back with some overlap, the pilot and audits share their final months, and governance runs underneath from month 12. Browser adoption starts at launch and continues for years.

### Gates in order

1. **Spec gate (month 4):** parameters set, simulation meets its target, review comments answered.
2. **Prototype gate (month 10):** chain invariants hold under faults, and a stock browser opens every kind of name.
3. **Testnet gate (month 16):** 90 days stable, usability tasks at 80% or better, no critical bugs.
4. **Launch gate (month 30):** pilot ran 6 months without the team, audits clear, charter ratified, validators and registrars signed.

### Open decisions for the author

| Decision | Needed by | Current placeholder |
| --- | --- | --- |
| Per-region validator cap | Phase 0 | 10% |
| Number of validators at launch | Phase 0, confirmed in Phase 6 | Not set |
| How bids are escrowed without a coin | Phase 0 | Registrars, a clearing house, or both |
| Holding-fee rate, cap curve and grace period | Phase 0, after simulation | 0.5% of bid per year, 90-day grace |
| Launch rules for global names | Phase 0 or Phase 6 | 30-day sealed-bid window, then auctions |
| Code license | Phase 0 | Apache 2.0 suggested |
| Language for the shared client library | Phase 0 | Rust or TypeScript compiled to WebAssembly |
| Country and legal form of the stewarding foundation | Phase 6 | Not set |
| Team size and how Phases 0 to 5 are funded | Before Phase 1 | Grants, two to four developers |

### Sources

- [Research survey](01-research-survey.md)
- [Design brief](02-design-brief.md)
- [Step 1: building blocks and ledger decisions](03-building-blocks-and-ledger.md)
- [Coin-free naming chain: design and governance](04-naming-chain-governance.md)
