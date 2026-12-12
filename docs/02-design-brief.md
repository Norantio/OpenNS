---
type: spec
status: draft
summary: Design brief: goals, requirements, four-layer architecture, name tiers and economics
created: 2026-12-11
related:
  - 01-research-survey.md
---
# Decentralized naming system: design brief

Dec 11, 2026 · [@Norantio](https://github.com/Norantio) · Status: draft for review

## Goal and design principles

The goal is a decentralized naming system for everyone. No registrar or root operator can take a name down, steal it or hoard it. It must still work in ordinary browsers from day one. Earlier attempts such as [Namecoin](https://blog.citp.princeton.edu/2015/05/21/an-empirical-study-of-namecoin-and-lessons-for-decentralized-namespace-design), ENS and Handshake failed on economics and adoption, not on cryptography. Those two problems therefore drive the design.

1. **Owners hold keys, not accounts.** Control of a name is a cryptographic key, so theft means stealing a key, not phishing a registrar login.
2. **Abundance by default.** Every person gets unlimited free names in their own space. Only short, global, memorable names are scarce, and they carry ongoing costs that track demand.
3. **No single point of failure.** Resolution runs over a peer-to-peer network and local caches, so no server, company or country can take it down.
4. **Bridge first, native later.** Names must resolve in today's browsers through DNS gateways while native support is built.
5. **Mechanism design before code.** Squatting, griefing and abuse are handled by the rules of the system, not by goodwill.

## Requirements

Each of today's pain points maps to one requirement the system must meet and a way to test it.

| Pain point today | Requirement | How we would test it |
| --- | --- | --- |
| Outages | Names resolve with no central server; cached answers keep working when the network is split | Resolution still succeeds with any single node, company or region offline |
| Hacking and domain theft | Only the key holder can change a name; changes are signed and publicly logged | A stolen registrar or email login gives no control over the name |
| Lost keys | Owner can recover control through guardians or a time-locked backup key | Recovery works without any company's help, and a thief cannot use it quickly |
| Dead sites | Content can be addressed by hash and mirrored by anyone; names can point to it | A site stays reachable after its original host disappears |
| Locked or seized sites | No single party can freeze or transfer a name | Takedown needs either the owner's key or a broad, published process |
| Limited availability | Unlimited free names under every owner; scarce short names cost more to hoard | A new user gets a usable name in seconds at no cost |
| Squatting | Holding costs for short global names track demand | Idle, contested names return to circulation within a set period |
| Phishing and abuse | Look-alike names are flagged, and clients can apply shared blocklists | Reported phishing names stop resolving in mainstream clients within hours |
| No browser support | Names work through DNS gateways on day one | A stock browser can open a name with no extension installed |

## Architecture

The system has four layers, and only the naming layer holds anything scarce.

```mermaid
%% Names resolve through four layers with no central server
flowchart TB
  subgraph Access
    A1["Stock browser<br/><small>name.gateway-tld over DNS</small>"]
    A2["Native client<br/><small>resolves names directly</small>"]
    A3["Apps and devices<br/><small>SDK and local resolver</small>"]
  end
  subgraph Resolution
    R1["DNS bridge<br/><small>wildcard gateway, many operators</small>"]
    R2["Peer-to-peer lookup<br/><small>DHT, no root server</small>"]
    R3["Local cache<br/><small>signed records, works offline</small>"]
  end
  subgraph Naming
    N1["Personal namespace<br/><small>free, unlimited, key = owner</small>"]
    N2["Global short names<br/><small>ledger, demand-based fees</small>"]
    N3["Petnames<br/><small>your own labels for others</small>"]
  end
  subgraph Content
    C1["Content-addressed<br/><small>hash links, mirrored by anyone</small>"]
    C2["Ordinary hosts<br/><small>IP addresses, servers, CDNs</small>"]
    C3["Existing DNS sites<br/><small>names can point to any URL</small>"]
  end
  Access -- looks up --> Resolution
  Resolution -- reads signed records --> Naming
  Naming -- points to --> Content
```

*Figure: system layers (access, resolution, naming, content).*

A lookup starts in a browser, a native client or an app. Stock browsers reach names through a DNS bridge: a wildcard gateway domain that translates `name.gateway-tld` into a lookup, the way [eth.limo](https://eth-limo.gitbook.io/documentation/introduction/what-is-eth.limo/gateway-basics) does for ENS. Several independent operators would run gateways, so no one gateway is a choke point. Native clients skip the bridge and query a peer-to-peer network directly, as the [GNU Name System](https://www.rfc-editor.org/rfc/rfc9498.html) does.

Every record is signed by the name's key, so a resolver can verify an answer no matter which peer served it. Signed records can be cached and keep working offline. Records can point to content-addressed data, to ordinary servers, or to existing DNS sites, so moving over does not require rebuilding a website.

## Name economics

Names come in three tiers. Only the top tier is scarce, and it is the only tier that costs money to hold.

| Tier | Example | Cost | Who controls it | Scarce? |
| --- | --- | --- | --- | --- |
| Key name | `k51qzi5u…` (a public key) | Free | The key holder | No: unlimited |
| Personal namespace | `shop.nick.k51…` or `shop.nick` via petname | Free | The owner of the parent key | No: unlimited under each owner |
| Global short name | `nick` | Annual fee that tracks demand, within a published cap | Key holder, while fees are paid | Yes |

Rules for global short names, drawn from the [first research survey](01-research-survey.md):

1. **Demand-based fees.** Anyone can place a binding, funded bid on a name. Sustained bids raise its yearly fee, roughly 0.5% of the bid value, as in Buterin's [ENS fee proposal](https://gwern.net/doc/www/vitalik.eth.limo/c3d78678f21fd6235b4adeaf71203a15fe0957b5.html). Names nobody bids on stay at a minimal fee.
2. **Fee caps on a schedule.** A fee can rise only along a published curve, so holders know their worst-case cost years ahead.
3. **Owner chooses.** The owner may sell to the bidder or keep the name and pay the higher fee. No forced transfers.
4. **Fair expiry.** An unpaid name enters a 90-day grace period, then a public declining-price auction. No drop-catch race.
5. **Revenue to a public fund.** Fees pay for gateways and resolver infrastructure, and the surplus goes to a fund governed in the open.

The exact fee rate, cap curve and grace period are placeholders to be tuned by simulation.

## Duplicate names and shared links

*Decided by the author, 12 Dec 2026.*

Duplicates are allowed everywhere except the global tier. Every name hangs off an owner's key, so the system always knows which one is meant.

| Tier | Duplicates? | How they stay distinct |
| --- | --- | --- |
| Personal names | Allowed: anyone can make `bakery` in their own space | Each is tied to a different key, so "bakery under Alice's key" and "bakery under Bob's key" never collide |
| Petnames (your own nicknames) | Allowed: they exist only on your device | Your `bakery` points wherever you chose. Trusted names can chain, so `bakery.alice` means whatever Alice calls her bakery |
| Global short names | Not allowed: exactly one of each | The naming chain stores it, and validators reject a second registration |

### Rule: links carry the key

A shared name must mean the same thing to the sender and the reader. Shared links therefore always carry the owner's key underneath and show a friendly label on top, such as "bakery (Alice's)".

- Opening a link goes to exactly what the sender meant, whatever names the reader has saved.
- If the label doesn't match what the reader has saved for that key, or the reader's own `bakery` points to a different key, the client shows a warning.
- The key is part of the link, but people never need to read or type it.

### Typed names

When someone types a bare name themselves, it resolves in this order:

1. Their own petname
2. Names under keys they follow
3. The global registry

### Look-alikes

Confusable and mixed-script names, such as `bank` written with a Cyrillic `а`, are blocked at the global tier. In the personal tiers they do little harm, because a name only matters to someone who chose to trust its key.

### Why this rule

Two alternatives were rejected:

- **Global name first for shared links.** This is simple, but it pushes everyone toward the scarce global tier and brings back the land-grab pressure.
- **Personal names first everywhere.** This is private and flexible, but links break whenever two people use the same name for different things. That is the main reason the GNU Name System never caught on for sharing.

With key-carrying links, personal names stay fully useful and links stay reliable. A global name becomes a convenience, not a requirement, which takes demand off the scarce tier. The cost is longer links under the hood.

## Managing records

The owner's key does the registrar's job. You edit records in an app, the app signs them with your key, and nobody else can change them. The full comparison with today's DNS setup methods, and the gaps, is in [Managing records and replacing today's DNS setup](06-managing-records.md).

- **Where records live.** For a global name, the naming chain holds only which key owns it and which zone key signs its records. The records themselves, such as addresses, mail and text records, sit in the owner's zone: a small signed list published to the peer-to-peer network. Personal names work the same way without the chain.
- **Changing a record** means publishing a newly signed list. It takes seconds and has no chain fee.
- **Pointing at an IP address.** Add an address record, as with A or AAAA today: `bakery → 203.0.113.5`.
- **Pointing at a hosting provider.** Either add an alias record that points at the host's name or key, like a CNAME, so the host can change its servers without you; or delegate a label such as `www` to the host's key, or give it a scoped sub-key that can sign only certain records. You can revoke either at any time, and the host can never transfer your name.
- **Content-addressed sites.** For content on IPFS, add a content record instead of an address.
- **Keeping records online.** Signed records expire unless republished. Your own device, or a republishing service that stores the signed records but never holds your key, keeps them live.
- **Dashboards are optional.** Registrars and hosting companies can still offer registrar-style panels as a convenience, but they hold no power over the name.

## Hard problems

Three problems decide whether the design works. Each has a candidate answer, and none is fully solved anywhere today.

### Key recovery

If keys replace accounts, losing a key must not mean losing a name. The candidate answer is social recovery. The owner names several guardians, and a majority of them can rotate the name to a new key after a waiting period. Buterin's [advice on guardians](https://cointelegraph.com/news/diversified-set-of-guardians-required-for-safe-self-custody-vitalik-buterin) is to pick people who don't know each other, so they're less likely to collude, and to test them yearly.

- A **time lock** of several days on any recovery gives the real owner time to cancel a fraudulent one.
- A **backup key** kept offline is an alternative for people without trusted guardians.
- Open issue: optional custodial recovery, through a service the owner picks, for people who want it, without making it the default.

### Abuse and phishing

No central takedown is the system's strength and its biggest risk. A study of phishing on IPFS found 10,489 phishing content hashes over 11 months. Of the 588 gateways that served them, 573 were missing from public gateway lists ([Lancaster University](https://eprints.lancs.ac.uk/id/eprint/235601)). Content that can't be deleted can't be taken down either.

The candidate answer is to separate the record from what clients do with it:

- **Shared, opt-in blocklists.** Clients and gateways subscribe to published abuse lists, the way browsers use Safe Browsing today. A blocked name still exists but stops resolving for subscribers.
- **Gateway rules.** Gateway operators are ordinary web services, so they follow law and can refuse to serve abuse.
- **Look-alike warnings.** Clients flag names that visually resemble popular names, and show the key's age and history.
- Open issue: who maintains blocklists, and how to appeal a wrong listing, without rebuilding a central authority.

### Sybil resistance for free names

Free, unlimited key names cannot be hoarded in a way that matters, since each one is just a key. The risk is free *readable* names under a shared parent, such as a free `nick.community` space. One person could claim thousands. Personhood credentials can limit claims to one per person ([Personhood credentials study, 2025](https://arxiv.org/html/2502.16375v1)). The study found real trade-offs in privacy, in who issues the credential, and in excluding people without documents or devices.

- Candidate answer: keep free names under personal keys, which need no personhood check. Use personhood only for an optional small free allowance of readable names in shared spaces.

## Building blocks: GNS, IPNS and ENS

Each existing system solves one layer well and none solves all of them, so a combination is the most practical path.

|  | GNU Name System | IPNS (IPFS) | ENS |
| --- | --- | --- | --- |
| What a name is | A label in a personal zone, reached through zones you trust | A public key pointing to content | A global name such as `nick.eth`, recorded on Ethereum |
| Strengths | Fully decentralized, no fees, encrypted lookups, nothing to squat | Large ecosystem, public gateways, content survives its host | Readable global names, mature tooling, wallet support |
| Weaknesses | No global names, tiny adoption, hard to deploy | Unreadable names, records expire unless republished, slow lookups | Heavy squatting, tied to Ethereum fees, lookups often via a few node providers |
| Best fit in this design | Personal namespace and petnames | Content layer and key names | Global short-name tier |

### Combining them

A combined system is feasible, because all three rest on the same idea: records signed by a key. What has to be designed is the glue between them.

1. **One key per owner.** Today each system uses its own key format. A new system would pick one signing key, likely Ed25519, which GNS and IPNS already support, and use it across all three tiers.
2. **One record format.** A single signed record type that can say "this name points to content hash X, server Y or DNS name Z". Every resolver and gateway verifies it the same way.
3. **Zones from GNS.** Personal namespaces and petnames work as in GNS: free, unlimited and private.
4. **Content from IPFS.** Sites are stored by hash so anyone can mirror them, and key names follow the IPNS model, with automatic republishing handled by the client.
5. **A global registry like ENS, with new economics.** Short global names live on a ledger, either a fork of the ENS contracts or a purpose-built chain, with the demand-based fees above instead of length-based pricing.
6. **One gateway for all of it.** A wildcard DNS gateway, like eth.limo, serves any tier to stock browsers.

The main risks are complexity, since three stacks must work as one, and choosing the ledger for the global tier. A purpose-built chain avoids Ethereum's fees and baggage but has to earn its own security and trust.

## Next steps

1. **Settle the combination.** Decide how much of GNS, IPNS and ENS to reuse versus rebuild, and choose the ledger for the global tier.
2. **Simulate the name economics.** Model squatters, real users and griefers under different fee rates and caps, and check that idle names return to circulation.
3. **Write a draft protocol spec.** Cover the record format, the signing and recovery rules, and how a gateway translates a DNS name.
4. **Build a prototype.** A resolver, a gateway on a test domain and a simple browser extension, enough to open a real site by its new name.

## Sources

- [Domain name scarcity: research survey](01-research-survey.md)
- [Kalodner et al., An empirical study of Namecoin (2015)](https://blog.citp.princeton.edu/2015/05/21/an-empirical-study-of-namecoin-and-lessons-for-decentralized-namespace-design)
- [RFC 9498: The GNU Name System](https://www.rfc-editor.org/rfc/rfc9498.html)
- [eth.limo: gateway basics](https://eth-limo.gitbook.io/documentation/introduction/what-is-eth.limo/gateway-basics)
- [Vitalik Buterin: demand-based recurring fees on ENS](https://gwern.net/doc/www/vitalik.eth.limo/c3d78678f21fd6235b4adeaf71203a15fe0957b5.html)
- [Cointelegraph: Buterin on choosing recovery guardians](https://cointelegraph.com/news/diversified-set-of-guardians-required-for-safe-self-custody-vitalik-buterin)
- [Netting Phish in the IPFS Ocean (Lancaster University)](https://eprints.lancs.ac.uk/id/eprint/235601)
- [Personhood Credentials: Human-Centered Design Recommendation (2025)](https://arxiv.org/html/2502.16375v1)
