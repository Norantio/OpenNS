---
type: spec
status: draft
summary: Coin-free naming chain: consensus, nonprofit validators with equal votes, funding and safeguards
created: 2026-12-11
related:
  - 03-building-blocks-and-ledger.md
---
# Coin-free naming chain: design and governance

Dec 11, 2026 · [@Norantio](https://github.com/Norantio) · Status: draft for review

## Summary

Global short names will live on a coin-free chain run by regional nonprofits. Each nonprofit operates one validator with equal voting power, and no coin or token exists anywhere in the system. A region that wants a presence funds its own nonprofit, much as the five [Regional Internet Registries](https://www.nro.net/about/rirs/) already run IP address allocation as member-funded nonprofits.

- **No coin.** Validators are known organizations, so nobody has to be paid in tokens to behave honestly.
- **Funding cannot buy power.** Money pays for a nonprofit's operations but never adds voting weight.
- **Records stay safe if a minority fails.** BFT consensus keeps records correct as long as fewer than a third of validators are faulty or captured.
- **Fees in ordinary money.** Registrars take payment, and fees go to a public fund that covers shared costs and helps regions that can't fund themselves.

## How it fits together

Money and control flow along separate paths. Funders pay for nonprofits, and nonprofits run validators, but each validator gets one equal vote.

```mermaid
%% Regions fund nonprofits; money never buys votes
flowchart LR
  F["Regional funders<br/><small>governments, ISPs, foundations</small>"] -- fund --> NP["Nonprofit<br/><small>one per region, equal voting power</small>"]
  NP -- run --> V["Validator node<br/><small>BFT consensus, no coin</small>"]
  V -- write --> CH[("Naming chain<br/><small>global short names, signed public log</small>")]
  H["Name holders<br/><small>people and organizations</small>"] -- pay --> R["Registrars<br/><small>take payment in normal money</small>"]
  R -- register, renew, bid --> CH
  R -- fees --> PF["Public fund<br/><small>shared costs, regional support</small>"]
  PF -- fills funding gaps --> NP
```

*Figure: funding and control (who pays, who runs, who writes).*

Name holders pay registrars in ordinary money. Registrars write registrations, renewals and bids to the chain, and send fees to the public fund, which fills gaps where a region has no funder.

## Consensus and software

The chain can be built on existing open-source software that already runs without a token.

- **CometBFT for consensus.** CometBFT's validator set is [curated by the application](https://docs.cosmos.network/cometbft/next/docs/core/Validators), set at launch and changed only by the chain's own rules. Validators may have equal voting power. Records are final once more than two-thirds of validators sign a block, with no waiting for confirmations.
- **Cosmos SDK with its proof-of-authority module.** The [PoA module](https://cosmos.network/blog/inside-the-poa-module) runs a chain with no token. An administrator, which can be a multisig, adds, removes or rotates validators, and governance votes are weighted by validator power, not tokens. Here the administrator would be the members themselves, acting by supermajority vote.
- **Naming logic as the chain's application.** The application holds the global name registry: who owns each name, which zone key it points to, current bids and fees, and expiry. It follows ENSv2's registry and resolver structure as a reference.
- **Fees and bids off-chain.** No money moves on the chain. Registrars take payment in ordinary money and submit signed transactions. Bids are held in escrow by registrars or a clearing house, and the chain records each bid and its outcome.

## Membership and funding rules

The rules aim for a membership that is spread out, run by nonprofits, and impossible to buy.

| Rule | Detail | Why |
| --- | --- | --- |
| Nonprofit operators only | Each validator is run by an independent nonprofit with a published charter and audited accounts | Keeps profit motives and state ownership out of consensus |
| One validator, one vote | Every validator has equal voting power, however well funded | Funding pays for operations, never for influence |
| Regional funding | Governments, ISPs or foundations in a region fund that region's nonprofit, through a public agreement | A region gets local presence and resilience by paying for it |
| Regional cap | No region may hold more than a set share of validators, for example 10% | Stops any one region or bloc nearing a third of the votes |
| Admission by supermajority | New members need a two-thirds vote of existing members against published technical and governance criteria | Growth stays open but can't be packed |
| Removal | Double-signing is detected and penalized automatically; other breaches need a two-thirds vote | Misconduct has a consequence without a central authority |
| Public fund | Name fees cover shared costs and support nonprofits in regions that can't fund one | Poorer regions aren't left out |

> **Open question for the author:** the 10% regional cap and the number of validators at launch are placeholders and have not been set yet. Feedback on both is welcome in [Discussions](https://github.com/Norantio/OpenNS/discussions).

The 10% cap is a placeholder. Region boundaries could start from the five RIR service regions and split further as membership grows.

## Risks and safeguards

The biggest risk is that a funder controls its nonprofit. BFT limits the damage. A single captured validator can't change records, and forging a record would take more than two-thirds of all validators.

| Risk | What could happen | Safeguard |
| --- | --- | --- |
| A funder pressures its nonprofit | Its validator refuses some transactions or goes offline | Other validators still produce blocks; one validator can't alter records |
| Regional blocs collude | If more than a third coordinate, they can halt the chain; more than two-thirds could rewrite it | Regional cap; members spread across many jurisdictions; every block is public and signed, so misconduct is provable |
| Local blocking | A country blocks gateways or resolvers inside its borders | Signed records can come from any peer or cache; this mirrors today's DNS blocking and can't affect other regions |
| Slow start | Too few members at launch | Launch with a founding group of established internet nonprofits; the public fund pays for early members in underfunded regions |
| Legal pressure | Sanctions or court orders reach a member | Members in many jurisdictions; the chain records ownership only, and abuse is handled by opt-in client blocklists |

This is similar to how the DNS root works today: [12 independent organizations](https://www.root-servers.org) run the 13 root server identities, across more than 1,800 server instances.

## Open questions and next steps

- [ ] Set the regional cap and the starting number of validators
- [ ] Decide how bids are escrowed without a coin: registrars, a clearing house, or both
- [ ] Draft a founding charter covering admission criteria, voting rules and the public fund
- [ ] Build a test network with CometBFT and the PoA module, with a few validators and the name registry application
- [ ] Identify founding nonprofits to approach, such as internet registries, universities and digital-rights groups

## Sources

- [NRO: the five Regional Internet Registries](https://www.nro.net/about/rirs/)
- [CometBFT docs: validators](https://docs.cosmos.network/cometbft/next/docs/core/Validators)
- [Cosmos: Inside the PoA module](https://cosmos.network/blog/inside-the-poa-module)
- [Root Server System operational information](https://www.root-servers.org)
- [Step 1: building blocks and ledger decisions](03-building-blocks-and-ledger.md)
- [Decentralized naming system: design brief](02-design-brief.md)
