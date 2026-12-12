---
type: spec
status: draft
summary: How owners manage records without a registrar, and how each of today's DNS setup methods would be replaced
created: 2026-12-12
related:
  - 02-design-brief.md
  - 03-building-blocks-and-ledger.md
  - 04-naming-chain-governance.md
---
# Managing records, and replacing today's DNS setup

Dec 12, 2026 · [@Norantio](https://github.com/Norantio) · Status: draft for review

## Summary

In this system the owner's key does the registrar's job. You edit records in an app, the app signs them with your key, and nobody else can change them. Today, the same work is spread across registrars, nameservers, DNS hosting companies, DNSSEC keys and certificate authorities.

- **The chain holds only ownership.** For a global name, the naming chain stores which key owns it and which zone key signs its records. Nothing else goes on the chain.
- **Records live in a signed zone.** Addresses, mail settings, text records and content pointers sit in your zone, a small signed list that is published to the peer-to-peer network. Personal names work the same way, without the chain.
- **Edits are free and fast.** Changing a record means publishing a newly signed list. It takes seconds and has no chain fee, because the chain is not involved.
- **Hosts get limited, revocable access.** You can hand a hosting provider a part of your name, such as `www`, without ever giving it the power to transfer the name.

Most of what people do with DNS today carries over directly. Four things don't, and each now has a chosen solution (decided 2026-12-12):

- **Gateway certificates:** layered defences stop a gateway operator from getting a certificate for your name. See [Domain verification](#domain-verification-and-acme-dns-01).
- **Email:** you link a domain in today's DNS and keep email there for now, with native mail later. See [Email](#email-authentication-spf-dkim-dmarc).
- **Per-visitor answers and failover:** the client picks among your servers, and a single label can still use today's GeoDNS. See [Traffic steering](#traffic-steering-geodns-load-balancing-and-failover).
- **Reverse DNS:** PTR records stay where they are, and a signed address claim shows your name only when the PTR record agrees. See [Reverse DNS](#reverse-dns).

The smaller gaps are collected in [Gaps and open questions](#gaps-and-open-questions).

## How records work here

### Who stores what

| Piece | Where it lives | Who can change it | Cost to change |
| --- | --- | --- | --- |
| Global name → owner and zone key | Naming chain | The owner key, through a signed chain transaction | Covered by the name's holding fee; no fee per change |
| Personal name → zone | Under the owner's key, no chain | The owner key | Free |
| Records (addresses, mail, text, content) | The zone, published to the network | The zone key, or a sub-key the owner delegated | Free |
| Your nicknames for other people's keys | Your own devices | You | Free |

```mermaid
%% Editing a record never touches the chain
flowchart LR
  O["Owner's app<br/><small>holds the zone key</small>"] -- signs new record list --> Z["Signed zone<br/><small>records with expiry times</small>"]
  Z -- published to --> N["Peer-to-peer network<br/><small>DHT, mirrored by republishers</small>"]
  C["Naming chain<br/><small>name → owner and zone key</small>"] -. read once, then cached .-> R["Resolver"]
  N -- signed records --> R
  R -- verifies signature against zone key --> B["Browser, app or gateway"]
```

*Figure: the chain says which key speaks for a name; the network carries what that key signed.*

### What an edit looks like

1. You open the key manager app (or the command-line tool) and change `www` to a new address.
2. The app signs the whole record set for that label with your zone key and sets an expiry time on it.
3. The app publishes the signed set to the network, and any republishing service you use picks it up.
4. Resolvers that fetch the name from now on get the new set. Resolvers that cached the old set keep it until its expiry time, as with a TTL today.

No company sits in the middle, so there is no account to phish and no support desk that can be talked into changing your records.

### Keeping records online

Records in the network expire unless they are republished. IPNS records, for example, drop out of the DHT after 48 hours, and Kubo republishes them every 4 hours by default ([IPFS docs](https://docs.ipfs.tech/concepts/ipns)). Somebody therefore has to be online to keep a zone alive. There are three ways to do that:

- **Your own device** republishes while it is on. This suits personal names but not a business.
- **A republishing service** stores the signed records and pushes them out on schedule. It cannot change them, because it never holds your key. This is the closest thing to today's "DNS hosting", and many operators can offer it.
- **A delegated sub-key** held by a provider lets it sign fresh records for the part of the zone you gave it. This is for providers who need to change records on their own, such as a host moving servers.

### Ways to hand control to someone else

| Method | Today's closest equivalent | What the other party can do | How you take it back |
| --- | --- | --- | --- |
| Alias record | CNAME | Nothing; you point at their name or key, and they change their own records | Edit the alias |
| Label delegation | NS records for a subdomain | Run everything under one label, such as `shop` or `www`, with their own key | Remove the delegation; their records stop being trusted once your old signed list expires |
| Scoped sub-key | An API token limited to some records | Sign only the record types and labels you listed | Publish a revocation; same expiry limit |
| Hand over the name | Registrar transfer | Everything | A global name moves only by a signed chain transaction |

Label delegation already exists in the GNU Name System as a delegation record that points a label at another zone key ([RFC 9498](https://www.rfc-editor.org/rfc/rfc9498.html)). Scoped sub-keys are new and need a spec (OI-13).

## Record types

Most of today's record types carry over unchanged, because GNS record sets can hold ordinary DNS record types. The DNSSEC types disappear, because every record is already signed by the zone key.

| Today | What it does today | Here |
| --- | --- | --- |
| A, AAAA | Name to IPv4 or IPv6 address | Same records, signed by the zone key |
| CNAME | This name is an alias for another name | An alias record (GNS calls it REDIRECT) that points at a name or a key. As today, it must be the only record on its label |
| ALIAS, ANAME, CNAME flattening | Alias at the top of a domain, faked by the DNS provider | Can be a real feature: an address-only alias that the resolver follows, allowed next to other records. A spec choice for step 0.3.2 |
| MX | Where mail for the name goes | Same record. Only matters to mail servers that can read it (see [Email](#email-authentication-spf-dkim-dmarc)) |
| TXT | Free text: verification, SPF, DKIM and more | Same record |
| SRV | Host and port for a service | Same data, carried in a GNS BOX record that holds port and protocol |
| HTTPS, SVCB | Connection hints: protocol versions, ports, alternative endpoints, encrypted handshake keys | Same records. Useful here for priorities and fallbacks between hosts |
| CAA | Which certificate authorities may issue for the name | Kept for names reached through gateways. Native clients don't need it, because they check the site's key against the zone |
| TLSA (DANE) | Pins a server's TLS key in DNS | Kept, and finally practical, because the zone key is the root of trust. This is how native clients connect securely without a certificate authority |
| NS, glue | Hands a domain to nameservers | A delegation record to another zone key, or a GNS2DNS record that hands a label back to today's DNS servers |
| DS, DNSKEY, RRSIG, NSEC | DNSSEC chain of trust and signatures | Not needed. The chain proves name → key, and the key signs every record |
| SOA | Zone serial number and timers | Not needed. Each record set carries its own expiry, and a newer signed set replaces an older one |
| PTR | IP address to name | No equivalent (see [Reverse DNS](#reverse-dns)) |
| *(new)* Content pointer | — | IPFS hash or IPNS key for content-addressed sites |
| *(GNS)* NICK, LEHO | — | The name a zone suggests for itself, and the legacy hostname to send to old web servers |

## Configuration methods, one by one

Each method below says how it works today, how this system would do the same job, and what is worse here, if anything.

### Registrar control panels

**Today.** You rent a name from a registrar, which writes it into the registry for that top-level domain. The registrar's web panel is where you set nameservers, and often records too. Your control of the name is a login with that registrar, so a phished password or a talked-round support agent can lose you the name.

**Here.** The key manager app replaces the panel, and the key replaces the login. Registrars still exist for global names, because they take payment for holding fees and bids in ordinary money ([chain design](04-naming-chain-governance.md)). They could also offer a dashboard as a convenience. Neither role gives them power over the name: a registrar can't change records, and it can't transfer the name without a transaction signed by the owner key.

**Weaker here.** Losing the key is worse than forgetting a password, because there is no "forgot password" link. Recovery through guardians, a time lock and an offline backup key (OI-09) has to be easy enough that people actually set it up.

### Nameserver delegation, NS and glue

**Today.** The registry's zone lists your nameservers (NS records) and, when they sit inside your own domain, their addresses (glue). Every lookup walks down from the root servers through the top-level domain to your nameservers. Delegation data is held in two places, the parent and the child, which can disagree. The IETF's [DELEG draft](https://datatracker.ietf.org/doc/draft-ietf-deleg/) (version 13, in working group last call in October 2026) is an attempt to fix that.

**Here.** There are no nameservers to delegate to. The chain points a global name at a zone key, and that one fact replaces the root, the top-level domain and the NS records. Delegating a subdomain is a signed delegation record inside your zone. Delegation can't go out of sync, because it lives in one place, signed by one key.

**Weaker here.** Nothing important. A name that still needs servers in today's DNS can use a GNS2DNS record for that label.

### Managed DNS providers and their APIs

**Today.** Companies such as Cloudflare, Route 53 and NS1 run your nameservers, give you a web panel and an API, and add features: fast global anycast, health checks, traffic steering and DDoS protection. You sign in with an account and API tokens.

**Here.** The provider's job splits in two. Serving lookups fast is done by the peer-to-peer network, caches and republishing services, which any number of operators can run. Making changes is done by whoever holds a key: you, or a provider holding a scoped sub-key. A common, open API between the key manager app and these services would let you switch provider without moving your name.

**Weaker here.** A DHT lookup is slower than an anycast DNS server on a cold cache. The resolver speed targets in step 2.1.11 have to show this is acceptable, with caching and gateways doing most of the work.

### DNS as code: Terraform, octoDNS, DNSControl

**Today.** Teams keep records in a Git repository and use tools such as [octoDNS](https://github.com/octodns/octodns), [DNSControl](https://github.com/StackExchange/dnscontrol) or Terraform to push them to one or more providers through their APIs.

**Here.** The same workflow fits well, and gets simpler. The command-line tool (step 2.1.9) reads a zone file or YAML, signs it and publishes it. Plugins for octoDNS, DNSControl and Terraform would let teams keep their current files. The continuous-integration job holds a scoped sub-key, not the main key, so a leaked CI secret can only change the records it was allowed to.

**Weaker here.** Nothing important, once the plugins exist.

### Zone files and running your own nameserver

**Today.** People who run BIND, Knot or PowerDNS edit a zone file and serve it themselves, often with secondary servers that copy the zone by zone transfer (AXFR and IXFR).

**Here.** A zone file can be imported as it is: the tool converts it to signed record sets. There is no server to run and no zone transfer, because every node in the network can hold and serve the signed records, and republishing services act as the "secondaries".

**Weaker here.** Nothing for public names. For private names, see [Split horizon](#split-horizon-and-private-names).

### Dynamic DNS

**Today.** A home router or small script tells a dynamic DNS service when the home's IP address changes, and the service updates an A record.

**Here.** The router or script holds a scoped sub-key for one label, such as `home`, and republishes a new signed address record when the IP changes. No account with a dynamic DNS company is needed.

**Weaker here.** Cached copies keep the old address until they expire, so a dynamic label should use a short expiry, as people do with short TTLs today.

### DNSSEC and DS records

**Today.** DNSSEC signs records, and a DS record at the parent links each zone's key to the one above it, up to the root. It is optional, so most domains don't use it. Key rollovers need the parent's DS record updated, which is a common cause of outages.

**Here.** Every record is signed, always. The chain proves which zone key a global name uses, so there is no DS record and no chain of signatures up to a root. Rolling to a new zone key is one chain transaction for a global name, or a new key published under the parent for a personal name.

**Weaker here.** Nothing. This is one of the clearest gains.

### Domain verification and ACME DNS-01

**Today.** Services prove you control a domain by asking you to publish a TXT record: Google, Microsoft 365, many SaaS tools, and certificate authorities through the ACME DNS-01 challenge. A newer challenge, [DNS-PERSIST-01](https://letsencrypt.org/2026/02/18/dns-persist-01), lets you publish one standing TXT record that authorizes a named CA and account, instead of a new token each time. Let's Encrypt announced support in February 2026, and Google Trust Services in September 2026 ([Google](https://developers.google.com/public-key-infrastructure/updates/september2026-dns-persist-01)).

**Here.** For services that know the system, verification is simpler and stronger: you sign the service's challenge with your zone key, or the service checks a signed TXT record directly. For services that only speak today's DNS, a gateway answers their DNS queries for `name.gateway-tld` with the TXT records from your zone, so a CA can issue a certificate for the gateway form of your name.

**Weaker here.** The gateway form of a name is under the gateway operator's domain. That operator could pass a DNS-01 challenge for it too, so a dishonest operator could get a certificate for your name on its gateway.

**Solution: layered defences** *(decided 2026-12-12)*. No single layer is enough, but together they make cheating both hard and visible.

1. **CAA from your zone.** Your zone carries a CAA record that names your certificate authority and, using the `accounturi` parameter of [RFC 8657](https://www.rfc-editor.org/rfc/rfc8657.html), your own ACME account. Gateways must serve it unchanged for your gateway name, so a CA refuses anyone else's account, including the gateway's. The key manager app adds this record for you when you ask for a certificate. A zone with no CAA record gets a gateway-served CAA that allows no issuance at all.
2. **Certificate Transparency alerts.** Every public certificate is logged. Your key manager app watches the logs for your gateway names and alerts you to any certificate not issued to your account. Independent monitors check all gateway names against their zones, and a gateway caught cheating is dropped from the extension's and gateway directory's list of trusted gateways.
3. **Key check in the extension and native clients.** Your zone carries a TLSA record with your server's key. The extension and native clients check the server's key against it, so a certificate obtained by a gateway fails for them whatever the CA says.
4. **Several independent gateways.** Your name has a form under each gateway, so a dishonest operator can only touch its own form.

A gateway that lies about CAA for its own domain can still get a certificate, but it is caught by the logs and loses its listing. The rest of the risk goes away as browsers resolve names natively. The gateway spec (step 0.3.8) sets the operator rules and the default CAA.

### Email authentication: SPF, DKIM, DMARC

**Today.** Mail servers look up MX records to deliver mail and TXT records to check it: SPF lists which servers may send, DKIM publishes signing keys, and DMARC sets the policy. MTA-STS and BIMI add more records.

**Here.** All of these are MX and TXT records, so they carry over unchanged in your zone. A mail provider that needs to rotate DKIM keys can hold a scoped sub-key for its `_domainkey` labels.

**Weaker here.** Mail servers resolve today's DNS, not this system. Mail to `you@name.gateway-tld` works only if a gateway serves those records, and big mail providers judge senders partly by the reputation of the domain, which a shared gateway domain makes hard.

**Solution: linked domain now, native later** *(decided 2026-12-12)*.

1. **Linked domain.** You link a domain you already have in today's DNS, such as `bakery.com`, to your name. The link needs a record on both sides: your zone names the domain, and the domain carries a TXT record at `_openns.bakery.com` with your zone key. Clients treat the pair as one identity only when both records agree, so nobody can claim your domain, or your name, alone. Email stays on the linked domain, where delivery and sender reputation already work.
2. **Gateway mail records.** Gateways also serve your MX, SPF, DKIM and DMARC records for `name.gateway-tld`. That is enough for receiving mail, and for small senders who accept weaker delivery.
3. **Native mail later.** Plugins for mail servers and a standard way for them to resolve native names are part of the bridges with today's DNS in step 8.1.6.

### Traffic steering: GeoDNS, load balancing and failover

**Today.** A managed provider answers the same name differently by visitor location, by server load or by health checks, and can switch traffic away from a dead server within seconds.

**Here.** Records are signed lists that everyone sees the same way, so they can't change per visitor. The same goals are reached in other ways:

- **Several addresses with priorities.** Publish all servers, with HTTPS and SVCB records saying which to try first, and let the client pick the fastest that answers.
- **Anycast and CDNs.** Point at a CDN's addresses, which already route each visitor to a nearby server without help from DNS.
- **Delegate one label to a steering service.** A provider with a sub-key for `www` re-signs records when health checks fail. A GNS2DNS record can also hand a label to a provider's GeoDNS servers in today's DNS.

**Weaker here.** A signed list can't give per-visitor answers, and changing it is only as fast as the expiry you set.

**Solution: the client picks, with a fallback hatch** *(decided 2026-12-12)*. Steering moves from the DNS server to the client, which can see for itself which server answers.

1. **List every server.** HTTPS and SVCB records list all your servers with a priority, an optional weight for spreading load, and a region hint such as `eu-west`.
2. **The client chooses.** The resolver library prefers servers in or near its own region, races the top candidates as browsers already do with [Happy Eyeballs](https://www.rfc-editor.org/rfc/rfc8305.html), remembers which ones failed, and moves to the next at once. Failover therefore happens in the client within a second, without waiting for any record to change. Gateways do the same on behalf of stock browsers.
3. **Hosts re-sign for long outages.** A host holding a scoped sub-key for the label can drop a dead server from the list. Steered labels use short expiries, with a floor the spec sets after the Phase 2 measurements.
4. **Fallback hatch.** A label that needs a provider's GeoDNS can still be handed to it with a GNS2DNS record. Clients mark such a label as not signed end to end.

Region hints are less precise than a provider's GeoDNS, and weights spread load only on average. CDNs and anycast cover the cases that need more.

### Split horizon and private names

**Today.** Companies serve one set of answers inside the office network and another outside, and keep internal names (such as `intranet.corp`) away from the public.

**Here.** Personal names and nicknames already give each person and organization private names for their own use. GNS also encrypts each record so that only someone who already knows the name can read it ([RFC 9498](https://www.rfc-editor.org/rfc/rfc9498.html)). A company that wants names that never leave its network can keep a zone that is only served by its own resolver.

**Weaker here.** Encrypted records hide names from people who don't know them, but don't control who may look them up. Real access control for internal names is better left to the company's existing internal DNS, which this system doesn't need to replace.

### Reverse DNS

**Today.** PTR records map an IP address back to a name. They are run by whoever holds the IP block: the regional internet registry hands control to the ISP or cloud provider. Mail servers check that a sender's IP has a matching PTR record.

**Here.** There is no reverse map. A server can publish a signed claim that its key runs a certain address, but only the holder of the IP block can prove that address is theirs.

**Weaker here.** Only the holder of the IP block can prove an address is theirs, and today they do that with PTR records.

**Solution: keep PTR, add a matched claim** *(decided 2026-12-12)*. PTR records stay with IP holders in today's DNS. Your zone may carry a signed address claim listing the IP addresses your servers use. Tools such as the command-line tool, logs and mail checks show your name for an address only when both sides agree: your zone claims the address, and the address's PTR record points to your linked domain or to a gateway form of your name. A claim alone shows nothing, so nobody can attach your name to an address they don't control.

### TTLs, caching and propagation

**Today.** Each record has a TTL saying how long resolvers may cache it. "Propagation" is simply old cached copies running out. Lowering a TTL before a move is a standard trick.

**Here.** Each signed record set has an expiry time that does the same job, and a resolver may cache it until then. Publishing to the DHT takes seconds. Records also stay valid offline until they expire, so a cached site keeps working through a network split.

**Weaker here.** Nothing important. One difference: a record with a long expiry that an attacker copied stays valid until it expires, even after you change it. A resolver keeps the newest set it has seen, so this only fools resolvers that never saw the new one.

### Transfers, locks and expiry

**Today.** Moving a domain between registrars needs an authorization code and is blocked for 60 days after some changes. Registry lock adds a manual check before any change. Unpaid domains expire, go through grace and redemption periods, and are often caught by drop-catch services the moment they are released.

**Here.**

- **Changing records** never involves anyone but you, so there is nothing to lock.
- **Changing registrar** for billing is not a transfer of the name. The name stays with your key, and you just pay through another registrar.
- **Transferring a global name** to a new owner is one chain transaction signed by the owner key. An owner can opt into a time lock so that any transfer waits a set number of days, and a guardian or backup key can cancel it. This plays the role of registry lock, with no company involved.
- **Expiry** follows the fee rules: a 90-day grace period, then a public declining-price auction instead of a drop-catch race (OI-04).
- **Personal names** never expire and can't be transferred on their own, because they hang off the owner's key. You can delegate them, or hand over the key.

**Weaker here.** A stolen key with no time lock set can transfer a global name immediately. The key manager app should offer the time lock by default.

### Ownership lookups: WHOIS and RDAP

**Today.** WHOIS and RDAP show who registered a domain, though most contact details are now redacted for privacy. Abuse reports go to the registrar.

**Here.** The chain is public: anyone can see which key owns a global name and when its fee is due, without any personal data. An owner can publish an optional, signed contact record. The registrar that takes payment knows who paid, as today, and the abuse rules in OI-08 say how reports reach owners.

**Weaker here.** There is no required contact, so reporting abuse on a personal name goes through the opt-in blocklists rather than a registrar.

## Gaps and open questions

These are the places where this system does worse than today's DNS, or depends on something not yet designed.

| Gap | Why | Mitigation | Where it's handled |
| --- | --- | --- | --- |
| Per-visitor answers (GeoDNS) | Signed record lists are the same for everyone | Decided: the client picks by region hint, priority and weight; GNS2DNS hatch for single labels | Steps 0.3.2, 0.3.5 and 2.1.11 |
| Fast failover | Bounded by record expiry and republishing | Decided: clients race servers and fail over at once; hosts re-sign for long outages | Steps 0.3.5 and 2.1.11 |
| Email delivery | Mail servers use today's DNS, and sender reputation sticks to domains | Decided: linked domain in today's DNS; gateway mail records; native mail later | Steps 0.3.2, 0.3.8 and 8.1.6 |
| Gateway trust for certificates | The gateway operator controls the gateway domain and could get a certificate for your gateway name | Decided: CAA bound to your account, CT alerts, TLSA check in clients, several gateways | Step 0.3.8 |
| Reverse DNS | Only IP block holders can prove an address | Decided: keep PTR; signed address claim shown only when PTR agrees | Step 0.3.2 |
| Always-on publishing | Records expire unless republished | Republishing services that never hold the key | Step 0.3.2 |
| Revocation delay for sub-keys | Old signed records stay valid until they expire | Short expiries on delegated labels | OI-13 |
| Lost keys | No account to reset | Guardians, time lock and backup key | OI-09 |
| Cold lookup speed | A DHT is slower than anycast DNS on a cold cache | Caches, gateways and resolver tuning | Step 2.1.11 |

## What this adds to the specs

- **Record format (step 0.3.2):** the alias rules, including an address-only alias at the top of a zone; HTTPS and SVCB priorities, weights and region hints; the linked-domain record and its `_openns` TXT counterpart; the signed address claim; the optional contact record; expiry rules for delegated and steered labels; and an import format for zone files.
- **Keys and identity (step 0.3.1):** scoped sub-keys and their revocation (OI-13), and the optional transfer time lock.
- **Resolution (step 0.3.5):** how the client chooses and races servers, and how it marks labels handed to today's DNS.
- **Gateway (step 0.3.8):** serving TXT, MX, CAA and other records to today's DNS; the default no-issuance CAA; operator rules; and how a cheating gateway is delisted.
- **Key manager app and command-line tool (step 2.1.9):** zone-file import, plugins for octoDNS, DNSControl and Terraform, and a republishing service API.

## Sources

- [RFC 9498: The GNU Name System](https://www.rfc-editor.org/rfc/rfc9498.html)
- [IPFS docs: IPNS](https://docs.ipfs.tech/concepts/ipns)
- [IETF draft: DELEG](https://datatracker.ietf.org/doc/draft-ietf-deleg/)
- [RFC 8657: CAA account and method binding](https://www.rfc-editor.org/rfc/rfc8657.html)
- [RFC 8305: Happy Eyeballs version 2](https://www.rfc-editor.org/rfc/rfc8305.html)
- [Let's Encrypt: DNS-PERSIST-01](https://letsencrypt.org/2026/02/18/dns-persist-01)
- [Google Trust Services: DNS-PERSIST-01 support](https://developers.google.com/public-key-infrastructure/updates/september2026-dns-persist-01)
- [octoDNS](https://github.com/octodns/octodns)
- [DNSControl](https://github.com/StackExchange/dnscontrol)
- [Design brief](02-design-brief.md) · [Building blocks and ledger](03-building-blocks-and-ledger.md) · [Coin-free naming chain](04-naming-chain-governance.md)
