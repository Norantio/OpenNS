---
type: overview
status: draft
summary: Research survey: why names are scarce, existing approaches, comparison and gaps
created: 2026-12-11
related: []
---
# Domain name scarcity: research survey

Dec 11, 2026 · [@Norantio](https://github.com/Norantio) · Status: draft for review

## Summary

Names are scarce because ownership is close to permanent and cheap to keep. There is no shortage of characters. A .com name costs $10.97 a year wholesale, and roughly a third of sampled .com names show no use at all. Every alternative namespace tried so far, from Namecoin to ENS, has repeated the land grab, because squatting is an incentive problem, not a technology problem.

The approaches fall into four families: policy rules, pricing mechanisms, alternative namespaces, and designs that make global names matter less. No live system yet combines demand-based holding costs with compatibility with today's browsers. That gap is the most promising opening for a DNS v2 concept.

## The problem in numbers

About 411.6 million domains were registered at the end of Q3 2026, and .com alone holds 169.8 million of them ([DNIB Q3 2026](https://finviz.com/news/406991/dnibcom-reports-internet-has-4116-million-domain-name-registrations-at-the-end-of-the-third-quarter-of-2026)). Short and dictionary .com names are effectively all taken. IPv6, by contrast, has about 3.4 × 10^38 addresses.

| Signal | Figure | Source |
| --- | --- | --- |
| .com wholesale price | $10.97/yr from Nov 2026, up 7%; capped at +7% a year in the last 4 years of each 6-year term | [Domain Name Wire](https://domainnamewire.com/2026/04/23/breaking-verisign-raising-wholesale-com-prices/) |
| Unused .com names | About 1 in 3 of a 100,000-domain random sample (2019) | [CircleID](https://circleid.com/posts/20190201_study_finds_a_third_of_com_domains_completely_unused) |
| Expired-name races | About 10% of deleted .com names are re-registered the same day; drop-catch firms control over 75% of accredited registrars | [USENIX Security 2017](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/lauinger) |
| Cybersquatting disputes | Over 6,200 WIPO cases in 2025, a record | [WIPO](https://www.wipo.int/en/web/amc/w/news-domain-name-disputes/2026/news_0001) |
| New top-level domains | Over 1,600 applications in ICANN's 2026 round, which closed 12 Aug 2026 | [ICANN](https://www.icann.org/en/announcements/details/icann-2026-round-closes-with-more-than-1600-new-gtld-applications-13-08-2026-en) |

Three structural causes stand out:

- **Holding is cheap and indefinite.** A flat fee of about $11 a year lets a portfolio sit idle for decades, and the price has no link to demand.
- **Disputes only cover trademarks.** The UDRP and anti-cybersquatting laws protect brands. A squatter holding a generic word or an unregistered startup name is acting within the rules.
- **New space is costly to create.** Opening a TLD takes an ICANN round years apart and a large application fee. New gTLDs also inherit the same squat-and-hold economics.

## Existing solutions by approach

### 1. Policy rules

- **More top-level domains.** ICANN's [2026 round](https://www.icann.org/en/announcements/details/icann-2026-round-closes-with-more-than-1600-new-gtld-applications-13-08-2026-en) drew over 1,600 applications. It adds space but not new rules for holding names inside it. Of new gTLD websites, Verisign once found 41% parked ([Domain Incite](https://domainincite.com/17166-verisign-41-of-new-gtld-sites-are-parked)).
- **Reserved private-use space.** ICANN reserved [.internal](https://www.theregister.com/2024/08/08/dot_internal_ratified/) in 2024 for names that never need global registration. It shows names can be carved out of the market by rule.
- **Use or eligibility rules.** Some country-code registries limit who may register, for example by requiring a local presence. Enforcing "use" at scale remains an open question, since a parked page counts as a website.
- **Dispute processes.** The [UDRP](https://www.wipo.int/en/web/amc/w/news-domain-name-disputes/2026/news_0001) is fast and cheap for trademark owners but does nothing for generic names.

### 2. Pricing mechanisms

- **Length-based pricing.** [ENS](https://docs.ens.domains/dao/proposals/6.43/) charges $640/yr for 3-character names, $160 for 4, and $8 for 5 or more. Short names cost more to hold, but the price ignores demand for a specific name.
- **Demand-based recurring fees.** Vitalik Buterin's [ENS fee proposal](https://gwern.net/doc/www/vitalik.eth.limo/c3d78678f21fd6235b4adeaf71203a15fe0957b5.html) has bidders set a name's valuation, with an annual fee of about 0.5% of it, capped by a schedule that rises over time. Names nobody bids on stay nearly free.
- **Harberger tax (self-assessed price, always for sale).** Owners declare a price, pay tax on it, and must sell at that price ([overview](https://en.wikipedia.org/wiki/Harberger_Tax), [Harberger Staking for ENS](https://medium.com/@jpthor/harberger-staking-improving-the-ens-market-e8f79a96f5ca)). It kills idle holding but makes ownership insecure, and forced sales invite impersonation.
- **Expiry auctions.** Expired names go through a declining-price auction instead of a drop-catch race. ENS uses a temporary premium on expired names; DNS leaves this to private drop-catch firms.

### 3. Alternative namespaces

- **Namecoin** (2011). A [Princeton study](https://blog.citp.princeton.edu/2015/05/21/an-empirical-study-of-namecoin-and-lessons-for-decentralized-namespace-design) found only 28 of about 196,000 names had real, non-squatted content. Its lesson is that a namespace needs sound mechanism design first.
- **ENS** (.eth). About 466,000 names by 2020, with only about 22% ever holding a record and over 33,000 brand or typo squats ([arXiv 2104.05185](https://ar5iv.labs.arxiv.org/html/2104.05185)). ENS applied for .ens in ICANN's 2026 round to gain browser support.
- **Handshake** (decentralized root zone). Namecheap ended Handshake support in June 2026, and HNS has fallen over 99% from its peak ([Web Hosting Today](https://webhosting.today/2026/06/11/namecheap-ends-handshake-tld-support-as-web3-domain-projects-retreat/)). Unstoppable Domains now earns over 90% of its business from ordinary DNS names.

### 4. Making global names matter less

- **Petnames and the GNU Name System.** [RFC 9498](https://www.rfc-editor.org/rfc/rfc9498.html) gives each user a local namespace, with names delegated through people they trust. Nothing is globally scarce, because no single global list exists.
- **Key-based or self-certifying names.** Names that are public keys or content hashes, such as IPFS and IPNS addresses, are unlimited but unreadable. They pair well with petnames.
- **Handles on top of DNS.** Bluesky's [AT Protocol](https://bsky.social/about/blog/3-6-2023-domain-names-as-handles-in-bluesky) uses a domain as a verified handle and gives free subdomains to everyone else. Identity is anchored in DNS while the scarce part is shared.

## Comparison

No approach scores well on both squatting resistance and compatibility with today's browsers; the ones that fight squatting hardest are the least deployed. Ratings are this survey's judgment from the sources above.

| Approach | Adds available names | Resists squatting | Works in today's browsers | Holder security | Deployed at scale |
| --- | --- | --- | --- | --- | --- |
| New gTLD rounds | Medium | Low | Yes | High | Yes |
| Use or eligibility rules | Low | Medium | Yes | Medium | Some ccTLDs |
| UDRP and trademark law | None | Brands only | Yes | High | Yes |
| Length-based pricing | Low | Low to medium | No (ENS) | High | ENS |
| Demand-based capped fees | Medium | High | Not yet | Medium to high | Proposal only |
| Harberger tax | High | High | Not yet | Low | Experiments only |
| Expiry auctions | Low | Medium | Yes | High | Partly |
| Blockchain namespaces | Medium | Low | No | High | Declining |
| Petnames and GNS | Unlimited | High | No | High | Niche |
| Key or content-hash names | Unlimited | High | Via gateways | High | IPFS |
| Handles on top of DNS | High (subdomains) | Medium | Yes | Medium | Bluesky |

## Gaps and promising directions

The strongest opening is to pair demand-based holding costs with names that still resolve in ordinary browsers. Five directions are worth testing in the next phase:

1. **Demand-based holding fees inside a DNS TLD.** A new gTLD, or a registry within one, could apply capped, bid-driven renewal fees to DNS names. Unused names nobody wants stay cheap; contested idle names become costly to hoard. This is the one mechanism that has not been tried where browsers already work.
2. **Fair expiry.** Replace drop-catch races with a public declining-price auction, with proceeds funding the registry or a public good, so expired names reach users rather than catch services.
3. **Layered naming.** Combine a short human name (petname or handle) with a key-based or content-hash name underneath, as GNS and Bluesky handles do. The scarce global layer then matters less, and everyone gets a stable address.
4. **Measurable "use it or lose it".** Define use by signals a registry can check automatically, such as live services, mail records or traffic, and give holders a long grace period. The hard part is avoiding easy fake use.
5. **Abundant free namespaces under neutral parents.** Expand the .internal idea to public, free subdomain spaces with verified identity, so individuals and new projects never need to buy a scarce name.

## Open questions: first answers

All three questions have workable answers on paper. The hardest constraint is a contract term: ICANN's standard registry agreement requires uniform renewal prices unless the higher price was disclosed when the name was first registered. A demand-priced TLD would therefore have to launch with that rule from day one.

### Stopping griefing (rivals bidding up a name's fee)

The core defense is that every bid is a real, binding offer. A rival who bids up a name's valuation can be made to buy it at that price, which makes griefing expensive.

- **Binding, collateralized bids.** Bids lock funds for a minimum period, as in Buterin's [ENS proposal](https://gwern.net/doc/www/vitalik.eth.limo/c3d78678f21fd6235b4adeaf71203a15fe0957b5.html). The owner can accept, so a fake high bid risks a forced purchase.
- **Fee caps on a schedule.** The annual fee can rise only along a fixed curve, so no single bid can spike costs. Holders know their worst-case cost years ahead.
- **Low tax rate.** Posner and Weyl's [Harberger paper](https://www.law.nyu.edu/sites/default/files/upload_documents/Property%20Monopoly.pdf) suggests rates below the natural turnover rate. That keeps most of the anti-hoarding effect while protecting holders who invest in their name. They name domain names as a straightforward case.
- **Holding period.** The same paper suggests owners can lock a name for up to a year or two at a declared price. For domains, that is a grace window before any sale.
- **Reject-and-pay, not forced sale.** Unlike a pure Harberger tax, the owner may refuse any bid and simply pay the higher fee. This avoids forced transfers of a live site or brand, which Buterin flags as a fraud risk.

Open issue: a well-funded rival can still raise a small owner's costs within the cap. A free personal tier, such as one name per verified person below a fee floor, would need testing.

### Governing fee caps and revenue

The real cost of running a domain is about $1 a year, while wholesale prices run up to $11 ([Web Hosting Today](https://webhosting.today/2026/08/06/running-a-domain-costs-about-a-dollar-a-year-here-is-what-eight-registries-charge-for-it/)). Existing registries show three models for the surplus:

| Model | Example | Where surplus goes |
| --- | --- | --- |
| For-profit operator | .com (Verisign) | Shareholders; 67.7% operating margin |
| Nonprofit funding a cause | .org (PIR) | $61.3M in grants, mostly to the Internet Society |
| Cost-recovery cooperative | .de (DENIC) | Kept near cost, about €1 per domain |

For a demand-priced TLD, the cleanest design is a nonprofit registry that publishes its fee curve in the registry agreement and sends surplus to a named public-goods fund. Changes to caps would need a public comment period and a long notice period, so holders can plan.

Open issue: demand-based fees could raise far more than PIR-style markups. A mechanism to return excess revenue, such as lower base fees or registrant rebates, would prevent the registry becoming a new toll road.

### Getting browsers, operating systems and registrars on board

DNS-compatible names are the only realistic path. Alternative roots have not won native support: Brave, the main browser that tried, [deprecated built-in IPFS](https://discuss.privacyguides.net/t/ipfs-gateway-not-in-brave/20895) in August 2024, and ENS applied for an ICANN TLD instead.

- **Be an ICANN TLD.** A name in the root zone resolves everywhere with no browser changes. The next round is the entry point.
- **Public Suffix List.** Browsers use the [Public Suffix List](https://publicsuffix.org/learn/) to isolate cookies between sites. Any new TLD, or a free subdomain space, must be listed there.
- **Universal Acceptance.** Long new TLDs are accepted in email forms on about 90% of tested websites, up from 78% in 2017; short ones reach 97% ([UASG 2025](https://uasg.tech/wp-content/uploads/2025/06/UASG-10-Year-and-2025-UA-Readiness-Report.pdf)). A short TLD string helps.
- **Registrars.** Registrars would need to show bids and a changing renewal price at checkout. The registry agreement's [renewal pricing rule](https://www.namepros.com/threads/is-post-drop-premium-reclassification-technically-forbidden.1340932/post-9302577) allows non-uniform renewals only with clear disclosure at initial registration. That rule is quoted second-hand on a forum and should be checked against the [2026 base agreement](https://itp.cdn.icann.org/en/files/registry-agreements/base-registry-agreement-12-03-2026-en.docx).

Open issue: the 2026 round has closed, so a new demand-priced TLD would wait for the next round. A faster test is a second-level space inside an existing TLD that someone already operates.

## Sources

- [DNIB: 411.6 million registrations, Q3 2026](https://finviz.com/news/406991/dnibcom-reports-internet-has-4116-million-domain-name-registrations-at-the-end-of-the-third-quarter-of-2026)
- [Domain Name Wire: Verisign raising .com wholesale price (Apr 2026)](https://domainnamewire.com/2026/04/23/breaking-verisign-raising-wholesale-com-prices/)
- [CircleID: a third of .com domains unused (2019)](https://circleid.com/posts/20190201_study_finds_a_third_of_com_domains_completely_unused)
- [Lauinger et al., Game of Registrars, USENIX Security 2017](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/lauinger)
- [WIPO: 2025 record year for domain disputes](https://www.wipo.int/en/web/amc/w/news-domain-name-disputes/2026/news_0001)
- [ICANN: 2026 round closes with over 1,600 applications](https://www.icann.org/en/announcements/details/icann-2026-round-closes-with-more-than-1600-new-gtld-applications-13-08-2026-en)
- [The Register: .internal reserved for private use (2024)](https://www.theregister.com/2024/08/08/dot_internal_ratified/)
- [ENS EP 6.43: ENSv2 pricing](https://docs.ens.domains/dao/proposals/6.43/)
- [Vitalik Buterin: demand-based recurring fees on ENS](https://gwern.net/doc/www/vitalik.eth.limo/c3d78678f21fd6235b4adeaf71203a15fe0957b5.html)
- [Kalodner et al., An empirical study of Namecoin (2015)](https://blog.citp.princeton.edu/2015/05/21/an-empirical-study-of-namecoin-and-lessons-for-decentralized-namespace-design)
- [Xia et al., Ethereum Name Service: the Good, the Bad, and the Ugly](https://ar5iv.labs.arxiv.org/html/2104.05185)
- [Web Hosting Today: Namecheap ends Handshake support (Jun 2026)](https://webhosting.today/2026/06/11/namecheap-ends-handshake-tld-support-as-web3-domain-projects-retreat/)
- [RFC 9498: The GNU Name System](https://www.rfc-editor.org/rfc/rfc9498.html)
- [Bluesky: domain names as handles](https://bsky.social/about/blog/3-6-2023-domain-names-as-handles-in-bluesky)
- [Wikipedia: Harberger tax](https://en.wikipedia.org/wiki/Harberger_Tax)
- [Harberger Staking for ENS](https://medium.com/@jpthor/harberger-staking-improving-the-ens-market-e8f79a96f5ca)
- [Domain Incite: 41% of new gTLD sites parked](https://domainincite.com/17166-verisign-41-of-new-gtld-sites-are-parked)

* [Posner and Weyl, Property Is Only Another Name for Monopoly (2017)](https://www.law.nyu.edu/sites/default/files/upload_documents/Property%20Monopoly.pdf)
* [Web Hosting Today: running a domain costs about a dollar a year (Aug 2026)](https://webhosting.today/2026/08/06/running-a-domain-costs-about-a-dollar-a-year-here-is-what-eight-registries-charge-for-it/)
* [Domain Name Wire: how .org funds the Internet Society (2019)](https://domainnamewire.com/2019/04/24/how-icann-uses-the-org-registry-to-fund-the-internet-society/)
* [Public Suffix List](https://publicsuffix.org/learn/)
* [UASG 2025 Universal Acceptance Readiness Report](https://uasg.tech/wp-content/uploads/2025/06/UASG-10-Year-and-2025-UA-Readiness-Report.pdf)
* [Privacy Guides forum: Brave deprecates IPFS (2024)](https://discuss.privacyguides.net/t/ipfs-gateway-not-in-brave/20895)
* [NamePros: registry agreement renewal pricing clause](https://www.namepros.com/threads/is-post-drop-premium-reclassification-technically-forbidden.1340932/post-9302577)
* [ICANN base registry agreement (Mar 2026)](https://itp.cdn.icann.org/en/files/registry-agreements/base-registry-agreement-12-03-2026-en.docx)
