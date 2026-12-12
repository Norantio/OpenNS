# DNS v2: a decentralized, coin-free naming system

Design notes for a new naming system for the internet. Names can't be seized, stolen or hoarded, everyone gets unlimited free names, and names still open in today's browsers.

> **Status:** early concept, published for outside review. Nothing here is built yet. Every number and choice is open to challenge.

## The problem

Human-readable names are scarce while address space is not. Short and dictionary `.com` names are effectively all taken, about a third of `.com` names show no use, and every alternative namespace so far (Namecoin, ENS, Handshake) repeated the land grab. Squatting is an incentive problem, not a technology problem. Today's DNS also brings outages, hijacked registrar accounts, domain theft, and sites that go dead or get locked.

## The approach in brief

- **A completely new, decentralized system** rather than a patch on DNS. It bridges to DNS through gateways so stock browsers work on day one.
- **Three name tiers.** Key names and personal namespaces are free and unlimited. Only short global names are scarce, and their holding fee tracks demand within a published cap.
- **Four layers:** access, resolution (peer-to-peer, no root server), naming, and content (IPFS, ordinary hosts or existing DNS sites).
- **Building blocks reused, not rebuilt:** the GNU Name System spec (RFC 9498) for personal zones, IPFS for content, and ENSv2's registry structure as a reference for global names.
- **No coins or tokens anywhere.** Global names live on a purpose-built BFT chain (CometBFT with a proof-of-authority module). Fees are paid in ordinary money through registrars.
- **Validators run by nonprofits, one vote each.** A region that wants a presence funds its own nonprofit. Funding pays for operations and never buys voting weight. A public fund supports regions that can't fund one.

## Documents

Read them in order. Each builds on the one before.

| # | Document | What it covers |
| --- | --- | --- |
| 1 | [Research survey](docs/01-research-survey.md) | Why names are scarce, existing approaches, comparison and gaps |
| 2 | [Design brief](docs/02-design-brief.md) | Goals, requirements, four-layer architecture, name economics, hard problems |
| 3 | [Building blocks and ledger decisions](docs/03-building-blocks-and-ledger.md) | What to reuse from GNS, IPFS and ENS, and the choice of a purpose-built chain |
| 4 | [Coin-free naming chain](docs/04-naming-chain-governance.md) | Consensus, membership and funding rules, risks and safeguards |

## Open questions

These are undecided, and input is especially welcome:

1. **Regional cap:** the largest share of validators any one region may hold. The placeholder is 10%.
2. **Launch validator count:** how many founding nonprofits the chain should start with.
3. **Bid escrow without a coin:** registrars, a clearing house, or both.
4. **Fee curve:** the demand-based fee rate, cap schedule and grace period, which are to be tuned by simulation.
5. **Abuse handling:** who maintains opt-in blocklists, and how a wrong listing is appealed without rebuilding a central authority.
6. **Key recovery:** guardians, backup keys, and whether to offer optional custodial recovery.

## How to give feedback

- **Questions, ideas and open-ended debate:** start a thread in [Discussions](https://github.com/Norantio/dns-v2/discussions).
- **A specific flaw, error or broken source:** open an [issue](https://github.com/Norantio/dns-v2/issues/new/choose) and name the document and section.
- **Suggested wording or corrections:** open a pull request against the Markdown in `docs/`.

See [CONTRIBUTING.md](CONTRIBUTING.md) for more detail. Critical reviews are the most useful kind, especially of the economics and governance.

## License

The text and diagrams are licensed under [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). You may share and adapt them for any purpose, including commercially, as long as you give credit.
