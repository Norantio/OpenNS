---
type: spec
status: draft
summary: Building blocks reused from GNS, IPFS and ENS, and the choice of a purpose-built chain
created: 2026-12-11
related:
  - 02-design-brief.md
  - 04-naming-chain-governance.md
---
# Step 1: building blocks and ledger decisions

Dec 11, 2026 · [@Norantio](https://github.com/Norantio) · Status: draft for review

> **Note (later decision):** this document predates the rule that the system has no coins or tokens of any kind. Where it says the purpose-built chain "needs its own token", that is superseded by [the coin-free chain design](04-naming-chain-governance.md): validators are nonprofits with equal votes, and fees are paid in ordinary money. The same applies to the mention of Ethereum smart accounts for recovery. The text is kept as written for the record.

## Decisions at a glance

We recommend reusing the specifications and networks of GNS, IPFS and ENS, rather than their full software stacks. Global names will go on a purpose-built chain (decided by Nick, 11 Dec 2026), behind a swappable interface. The other rows are proposals for [the design brief](02-design-brief.md) and are open to change.

| Decision | Recommendation | Main reason |
| --- | --- | --- |
| Personal zones and petnames | Adopt the GNS spec (RFC 9498), reimplemented on a libp2p network | The spec is solid, but the GNUnet software is early-adopter only |
| Peer-to-peer lookup | libp2p Kademlia DHT, the network IPFS already runs | Large, working network with many implementations |
| Content | IPFS as is | Solves dead sites; nothing to change |
| Global short names | Decided: a purpose-built chain with demand-based fees built into its rules; ENSv2's registry and resolver structure as a reference design | Full control of rules and fees, with no dependence on Ethereum |
| Ledger portability | Put the global registry behind an interface, with a transparency log as the fallback | Avoids being locked to Ethereum if fees or politics change |
| Signing keys | Ed25519 for zones and content; the global name points at the zone key | GNS and IPNS already use it |
| Record format | GNS record sets plus one new content-pointer record | Already supports delegation and DNS record types |

## What to reuse and what to build

Most of the system can be reused. The new work is the glue between the layers, the demand-based pricing and the gateway.

- **GNS: reuse the spec, not the software.** [RFC 9498](https://www.rfc-editor.org/rfc/rfc9498.html) defines zones, delegation and encrypted records. The reference software, GNUnet, reached [version 0.27](https://www.phoronix.com/news/GNUnet-0.27-Released) in March 2026. Its own release notes call it suitable only for early adopters, citing a tiny network and known transport issues. Reimplementing the GNS record logic on top of libp2p gets the design without that stack.
- **IPFS and IPNS: reuse as is.** IPNS names are self-certifying ed25519 keys. DHT records expire after 48 hours, so clients must republish them; Kubo does this every 4 hours by default ([IPFS docs](https://docs.ipfs.tech/concepts/ipns)). Our client would handle that automatically. Content stays on IPFS unchanged.
- **ENS: fork the registry contracts.** ENS [scrapped its own L2](https://www.theblock.co/news/ecosystems/2026-02-06-ens-labs-scraps-namechain-l2-shifts-ensv2-fully-ethereum-mainnet-388932) in February 2026 and is deploying ENSv2 on Ethereum mainnet, with subname registries. We would keep the registry and resolver structure and replace the pricing and expiry rules.
- **Gateway: build new, learn from eth.limo.** A wildcard DNS gateway translates `name.gateway-tld` into a lookup, the way [eth.limo](https://eth-limo.gitbook.io/documentation/introduction/what-is-eth.limo/gateway-basics) does for ENS. Ours must resolve all three tiers and be easy for anyone to run.
- **New work:** the shared client and resolver, the content-pointer record, the demand-based pricing contract, and recovery rules for zone keys.

## Ledger for global names

Decision: a purpose-built chain. It gives full control over naming rules and fees. The cost is that it must bootstrap its own validators and token, which is where Namecoin and Handshake struggled, so the chain design must address that directly. The comparison below is kept for the record.

| Option | Security | Cost to users | Decentralization | Crypto dependence | Precedent |
| --- | --- | --- | --- | --- | --- |
| **Ethereum mainnet** | Very high; inherits Ethereum's validators | Low and falling; registration gas fell about 99% in a year | High | Yes: fees paid in ETH, though a registrar could accept card payments | ENSv2 is moving here |
| Ethereum L2 rollup | High, but adds an operator and bridge | Lowest | Medium until fully decentralized | Yes | ENS dropped this plan in 2026 because running an L2 cost more than it saved |
| Purpose-built chain (chosen) | Must bootstrap its own validators | Set by us | Depends on validator spread | Yes: needs its own token | Namecoin and Handshake struggled to gain users |
| Federated transparency log | Operators can delay or refuse entries, but can't forge them unnoticed | Lowest; no token | Medium: several independent operators plus auditors | None | IETF [Key Transparency](https://datatracker.ietf.org/doc/html/draft-ietf-keytrans-architecture/), Certificate Transparency |

The transparency log option follows the IETF Key Transparency design. An append-only log records every name change, and independent auditors sign its state. Safety needs a strict majority of auditors that do not collude, so at least three.

Whichever ledger is chosen, the client should talk to it through one small interface: look up a name, register, renew, bid and transfer. That keeps the ledger swappable.

## Keys and records

Each owner has two kinds of key with separate jobs. A zone key signs everything the owner publishes. An account on the ledger owns any global name and points it at the zone key.

- **Zone key (Ed25519).** It signs the owner's zone records and IPNS-style content pointers. GNS and IPNS both already use this key type, so one key works for both.
- **Ledger account.** On Ethereum this is a smart account, which can carry social recovery with guardians and a time lock, as in the brief. Losing the zone key is then recoverable: the account re-points the global name at a new zone key.
- **Record format.** Use GNS record sets, which already carry delegation to other zones and ordinary DNS record types. Add one new record type, a content pointer that names an IPFS hash or IPNS key.
- **Example lookup for `shop.nick`.** The ledger maps `nick` to Nick's zone key. The DHT returns the signed record for `shop` in that zone. The record points to an IPFS hash, and the content loads from any peer that holds it.

Open items for the draft spec: how often zone records are republished, how long records stay valid, and whether zone keys should rotate on a schedule.

## Sources

- [RFC 9498: The GNU Name System](https://www.rfc-editor.org/rfc/rfc9498.html)
- [Phoronix: GNUnet 0.27 released (Mar 2026)](https://www.phoronix.com/news/GNUnet-0.27-Released)
- [IPFS docs: InterPlanetary Name System](https://docs.ipfs.tech/concepts/ipns)
- [The Block: ENS scraps Namechain L2, moves ENSv2 to mainnet (Feb 2026)](https://www.theblock.co/news/ecosystems/2026-02-06-ens-labs-scraps-namechain-l2-shifts-ensv2-fully-ethereum-mainnet-388932)
- [eth.limo: gateway basics](https://eth-limo.gitbook.io/documentation/introduction/what-is-eth.limo/gateway-basics)
- [IETF draft: Key Transparency Architecture](https://datatracker.ietf.org/doc/html/draft-ietf-keytrans-architecture/)
- [Decentralized naming system: design brief](02-design-brief.md)
