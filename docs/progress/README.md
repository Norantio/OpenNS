---
type: progress
status: living
summary: Where we left off, and the plain-English record of what's been done, newest first
created: 2026-12-12
---
# Progress

## Where we left off

<!-- Rewritten at the end of every session by /handoff. Keep it to a few lines. -->

**12 December 2026.** The design docs and the nine-phase roadmap are published, and the repo now uses the step system. Records management and a survey of today's DNS setup methods are written up. **Current step:** 0.1.8, the close-out review of the published design. **Next:** start milestone 0.2 by proposing values for the open parameters (OI-01 to OI-05), then the specs in 0.3. No code is written until the Phase 0 gate passes.

## Phases

| Phase | What it's for | Status | Detail |
|---|---|---|---|
| **0 — Specification and decisions** | Reviewed specs, set parameters, economic simulation and threat model | **In progress.** | [plan](../phases/phase0.md) |
| **1 — Local testnet** | A working coin-free naming chain on 4 to 7 validators, with play money | Not started. | [roadmap](../05-roadmap.md#phase-1-local-testnet-for-the-naming-chain) |
| **2 — Resolver and gateway** | Personal names, the resolver, a browser gateway and extension | Not started. | [roadmap](../05-roadmap.md#phase-2-resolver-personal-names-and-browser-gateway) |
| **3 — Public testnet** | Every part running together in public | Not started. | [roadmap](../05-roadmap.md#phase-3-integrated-alpha-and-public-testnet) |
| **4 — Friendly pilot** | Real organizations running nodes, a few dozen real users | Not started. | [roadmap](../05-roadmap.md#phase-4-friendly-pilot-with-real-organizations) |
| **5 — Attack and audit** | Red-team exercises, external audits and fixes | Not started. | [roadmap](../05-roadmap.md#phase-5-adversarial-testing-and-security-audits) |
| **6 — Governance, legal and funding** | Foundation, charter, founding validators, registrars, public fund | Not started. | [roadmap](../05-roadmap.md#phase-6-governance-legal-and-funding-setup) |
| **7 — Public launch** | Production chain, live registrars and gateways | Not started. | [roadmap](../05-roadmap.md#phase-7-public-launch) |
| **8 — Browser adoption** | Native support in browsers and operating systems, open standards | Not started. | [roadmap](../05-roadmap.md#phase-8-browser-adoption-and-standards) |

## Latest updates

Newest first. Each item is one bold lead-in and one plain sentence, with a link to the full story.

- **12 December 2026**
  - **Project renamed OpenNS:** the concept and its repo now go by OpenNS instead of DNS v2, and every doc and link uses the new name. → [README](../../README.md)
  - **Solutions chosen for the record-management gaps (step 0.2.7 done):** layered defences against gateway certificates, a linked domain for email, client-side steering and failover, and reverse DNS kept in PTR with a matched claim. → [06-managing-records.md](../06-managing-records.md#summary)
  - **Managing records written up (step 0.1.7 done):** how owners edit records with their key instead of a registrar, and how this system would replace each of today's DNS setup methods, with an honest list of gaps. → [06-managing-records.md](../06-managing-records.md)
  - **Project system set up (step 0.1.6 done):** the step roadmap, this progress log, the open-items tracker, the Ideas Inbox and the docs checker are in place, and the decisions made so far are logged. → [Roadmap](../ROADMAP.md)
  - **Development roadmap published (step 0.1.5 done):** nine phases from specification to browser adoption, with public launch about 30 months in. → [05-roadmap.md](../05-roadmap.md)
- **11 December 2026**
  - **Design published for review (steps 0.1.1 to 0.1.4 done):** the research survey, design brief, building-block choices and coin-free chain design went up in the public repo under CC BY 4.0. → [Documents](../INDEX.md)
