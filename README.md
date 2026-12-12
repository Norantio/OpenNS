# OpenNS: a decentralized, coin-free naming system

*OpenNS was called DNS v2 until December 2026. Old links to `Norantio/dns-v2` redirect here.*

A concept for a new naming system for the internet. Names can't be seized, stolen or hoarded, everyone gets unlimited free names, and names still open in today's browsers.

> **Status:** concept and design stage, published for outside review. Nothing is built yet. See [Current status](#current-status).

**Contents:** [Issues with today's DNS](#issues-with-todays-dns) · [Proposed solutions](#proposed-solutions) · [Current status](#current-status) · [Documents](#documents) · [Give feedback](#how-to-give-feedback)

---

## Issues with today's DNS

### Name scarcity and squatting

Human-readable names are scarce even though address space is not. IPv6 has about 3.4 × 10^38 addresses, but short and dictionary `.com` names are effectively all taken.

| Signal | Figure |
| --- | --- |
| Registered domains | About 411.6 million at the end of Q3 2026, 169.8 million of them `.com` ([DNIB](https://finviz.com/news/406991/dnibcom-reports-internet-has-4116-million-domain-name-registrations-at-the-end-of-the-third-quarter-of-2026)) |
| Unused `.com` names | About 1 in 3 in a 100,000-domain sample ([CircleID](https://circleid.com/posts/20190201_study_finds_a_third_of_com_domains_completely_unused)) |
| Drop-catch races | About 10% of deleted `.com` names are re-registered the same day ([USENIX Security 2017](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/lauinger)) |
| Cybersquatting disputes | Over 6,200 WIPO cases in 2025, a record ([WIPO](https://www.wipo.int/en/web/amc/w/news-domain-name-disputes/2026/news_0001)) |

The root cause is incentives, not technology:

- **Holding is cheap and indefinite.** About $11 a year lets a portfolio sit idle for decades, and the price ignores demand.
- **Disputes only protect trademarks.** Holding a generic word or an unregistered startup's name is within the rules.
- **New space is slow and costly.** New top-level domains come in ICANN rounds years apart, and they inherit the same squat-and-hold economics.
- **Alternatives repeated the land grab.** Only 28 of about 196,000 Namecoin names had real content ([Princeton](https://blog.citp.princeton.edu/2015/05/21/an-empirical-study-of-namecoin-and-lessons-for-decentralized-namespace-design)). ENS saw heavy brand and typo squatting, and Handshake support is fading.

### Fragility and control

- **Outages.** Resolution depends on central servers and providers.
- **Hacking and domain theft.** A stolen registrar or email login can hand over a name.
- **Dead sites.** Content disappears when its one host does.
- **Locked or seized sites.** A single registrar, registry or government can freeze or transfer a name.
- **Phishing.** Look-alike names are easy to register and slow to remove.

## Proposed solutions

A completely new, decentralized system, not a patch on DNS. It bridges to DNS through gateways so that stock browsers work on day one.

| Issue | Proposed solution |
| --- | --- |
| Limited availability | **Three name tiers.** Key names and personal namespaces are free and unlimited. Only short global names are scarce. |
| Squatting | **Demand-based holding fees** for global names. Binding bids raise a name's yearly fee (about 0.5% of the bid) along a published cap. The owner can sell or keep the name and pay more. Unpaid names go through a 90-day grace period and a public auction instead of a drop-catch race. |
| Outages | **Peer-to-peer resolution** over a DHT, with signed records that can be cached and work offline. No root server. |
| Hacking and theft | **Owners hold keys, not accounts.** Every record is signed, and changes are publicly logged. |
| Lost keys | **Social recovery** through guardians with a time lock, or an offline backup key. |
| Dead sites | **Content addressed by hash** (IPFS), so anyone can mirror a site. |
| Locked or seized sites | **No single party can freeze or transfer a name.** Global names live on a chain run by many independent nonprofits. |
| Duplicate names | **Names hang off keys.** Personal names and petnames can repeat freely, and only the global tier is unique. Shared links carry the owner's key under a friendly label, so they always open what the sender meant. |
| Phishing | **Opt-in shared blocklists**, look-alike warnings, and gateway rules. A blocked name stops resolving for subscribers without a central takedown. |
| No browser support | **DNS gateways** translate `name.gateway-tld` into a lookup, run by many operators. |

### Architecture

```mermaid
flowchart TB
  subgraph Access
    A1["Stock browser"]
    A2["Native client"]
    A3["Apps and devices"]
  end
  subgraph Resolution
    R1["DNS bridge"]
    R2["Peer-to-peer lookup"]
    R3["Local cache"]
  end
  subgraph Naming
    N1["Personal namespace<br/><small>free, unlimited</small>"]
    N2["Global short names<br/><small>naming chain, demand-based fees</small>"]
    N3["Petnames"]
  end
  subgraph Content
    C1["IPFS content"]
    C2["Ordinary hosts"]
    C3["Existing DNS sites"]
  end
  Access -- looks up --> Resolution
  Resolution -- reads signed records --> Naming
  Naming -- points to --> Content
```

### Building blocks

- **Personal zones:** the GNU Name System spec ([RFC 9498](https://www.rfc-editor.org/rfc/rfc9498.html)), reimplemented on libp2p.
- **Lookup:** the libp2p Kademlia DHT that IPFS already runs.
- **Content:** IPFS as is.
- **Keys and records:** Ed25519 zone keys, GNS record sets plus one new content-pointer record.
- **Global names:** a purpose-built chain, with ENSv2's registry structure as a reference design.

### Governance: no coins, nonprofit validators

- **No coins or tokens anywhere.** Fees are paid in ordinary money through registrars.
- **BFT consensus** (CometBFT with the Cosmos SDK proof-of-authority module). Records stay correct as long as fewer than a third of validators fail.
- **One validator per nonprofit, one equal vote.** A region that wants a presence funds its own nonprofit, much as the five Regional Internet Registries work today. Funding never buys voting weight.
- **Regional cap** on validator share, and admission or removal by a two-thirds vote.
- **A public fund** from name fees covers shared costs and supports regions that can't fund a nonprofit.

## Current status

**Stage:** concept and design. No code, test network or organization exists yet.

### Done

- [x] Research survey of name scarcity and existing approaches
- [x] Design brief: requirements, architecture, name economics, hard problems
- [x] Building blocks chosen (GNS spec, libp2p, IPFS, ENSv2 as reference)
- [x] Ledger chosen: a purpose-built chain for global names
- [x] Chain design and governance: coin-free, nonprofit validators, equal votes
- [x] Development roadmap: nine phases from specification to browser adoption ([roadmap](docs/05-roadmap.md))
- [x] Managing records, and how each of today's DNS setup methods would be replaced ([details](docs/06-managing-records.md))

### Decided

- A completely new decentralized system rather than a patch on DNS
- No coins or tokens of any kind
- Validators run by regionally funded nonprofits, each with one equal vote
- Duplicate names are allowed in the personal and petname tiers, and the global tier is unique. Shared links always carry the owner's key with a friendly label and warn on a mismatch. A typed bare name resolves to your own nickname first, then keys you follow, then the global name. Confusable and mixed-script names are blocked at the global tier. ([details](docs/02-design-brief.md#duplicate-names-and-shared-links))
- Gaps in replacing today's DNS setup: layered defences stop gateways getting certificates for your name, email uses a linked domain for now, clients pick among servers for steering and failover, and reverse DNS stays in PTR with a matched claim ([details](docs/06-managing-records.md#summary))

### Open questions

- [ ] **Regional cap:** the largest share of validators any region may hold (placeholder: 10%)
- [ ] **Launch validator count:** how many founding nonprofits to start with
- [ ] **Bid escrow without a coin:** registrars, a clearing house, or both
- [ ] **Fee curve:** fee rate, cap schedule and grace period, to be tuned by simulation
- [ ] **Abuse handling:** who maintains blocklists, and how wrong listings are appealed
- [ ] **Key recovery:** whether to offer optional custodial recovery

### Next steps

The full plan, with every phase's steps and gates, is in the [development roadmap](docs/05-roadmap.md). Progress is ticked step by step in the [Roadmap checklist](docs/ROADMAP.md), with a plain-English record in [progress](docs/progress/README.md) and open questions in [open items](docs/decisions/OPEN-ITEMS.md). The first steps are:

1. Simulate the name economics: squatters, real users and griefers under different fee rates and caps
2. Draft a founding charter: admission criteria, voting rules and the public fund
3. Write a draft protocol spec: record format, signing and recovery rules, gateway translation
4. Build a test network with CometBFT and the proof-of-authority module, plus the name registry
5. Build a prototype: resolver, gateway on a test domain, and a browser extension
6. Identify founding nonprofits to approach: internet registries, universities and digital-rights groups

## Documents

Read them in order. Each builds on the one before.

| # | Document | What it covers |
| --- | --- | --- |
| 1 | [Research survey](docs/01-research-survey.md) | Why names are scarce, existing approaches, comparison and gaps |
| 2 | [Design brief](docs/02-design-brief.md) | Goals, requirements, four-layer architecture, name economics, hard problems |
| 3 | [Building blocks and ledger decisions](docs/03-building-blocks-and-ledger.md) | What to reuse from GNS, IPFS and ENS, and the choice of a purpose-built chain |
| 4 | [Coin-free naming chain](docs/04-naming-chain-governance.md) | Consensus, membership and funding rules, risks and safeguards |
| 5 | [Development roadmap](docs/05-roadmap.md) | Nine phases from specification to browser adoption, with steps, deliverables, gates and a timeline |
| 6 | [Managing records and replacing today's DNS setup](docs/06-managing-records.md) | How owners edit records with their key instead of a registrar, and how each of today's DNS setup methods would be replaced, with the gaps |

## How to give feedback

- **Questions, ideas and open-ended debate:** start a thread in [Discussions](https://github.com/Norantio/OpenNS/discussions).
- **A specific flaw, error or broken source:** open an [issue](https://github.com/Norantio/OpenNS/issues/new/choose) and name the document and section.
- **Suggested wording or corrections:** open a pull request against the Markdown in `docs/`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for more. Critical reviews are the most useful kind, especially of the economics and governance.

## License

The text and diagrams are licensed under [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). You may share and adapt them for any purpose, including commercially, as long as you give credit.
