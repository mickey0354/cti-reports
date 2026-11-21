[US bank and federal logins stolen off victims’ own PCs by a Russian-speaking operation](<https://hunt.io/blog/us-bank-irs-ssa-logins-stolen-russian-speaking-operator>)

[Learn More](<https://hunt.io/blog/us-bank-irs-ssa-logins-stolen-russian-speaking-operator>)[Hunt.io](<https://hunt.io/>)[Product](<https://hunt.io/products>)[Features](<https://hunt.io/features>)[OEM](<https://hunt.io/oem>)[Pricing](<https://hunt.io/pricing>)[About](<https://hunt.io/about>)[Blog](<https://hunt.io/blog>)[Login](<https://portal.hunt.io/sign-in>)[Get a Demo](<https://hunt.io/get-started>)To embed a website or widget, add it to the properties panel.[US bank and federal logins stolen off victims’ own PCs by a Russian-speaking operation](<https://hunt.io/blog/us-bank-irs-ssa-logins-stolen-russian-speaking-operator>)

[Learn More](<https://hunt.io/blog/us-bank-irs-ssa-logins-stolen-russian-speaking-operator>)[Hunt.io](<https://hunt.io/>)[Product](<https://hunt.io/products>)[Features](<https://hunt.io/features>)[OEM](<https://hunt.io/oem>)[Pricing](<https://hunt.io/pricing>)[About](<https://hunt.io/about>)[Blog](<https://hunt.io/blog>)[Login](<https://portal.hunt.io/sign-in>)[Get a Demo](<https://hunt.io/get-started>)To embed a website or widget, add it to the properties panel.[US bank and federal logins stolen off victims’ own PCs by a Russian-speaking operation](<https://hunt.io/blog/us-bank-irs-ssa-logins-stolen-russian-speaking-operator>)

[Learn More](<https://hunt.io/blog/us-bank-irs-ssa-logins-stolen-russian-speaking-operator>)[Hunt.io](<https://hunt.io/>)To embed a website or widget, add it to the properties panel.[Home](<https://hunt.io/>)

[Blog](<https://hunt.io/blog>)

SilkParasite Infrastructure: SpiceRAT Servers Tied to Energy and Government Targets Across Central Asia

# SilkParasite Infrastructure: SpiceRAT Servers Tied to Energy and Government Targets Across Central Asia

Published on

Sep 16, 2026

Disclosure note: ahead of publishing this research on September 9, 2026, we notified the affected organizations and the relevant national CERTs, sharing a TLP:AMBER advance copy and holding publication to allow review.

The domains and certificates described here are attacker-controlled impersonations, and the affected organizations are named as apparent targets of that impersonation, not as compromised parties. Notification was made where a contact channel was available and does not imply any recipient has reviewed or confirmed these findings.

---

This research was carried out jointly with researcher [Guy Yasur](<https://x.com/Shto_ota>). Together, we tracked a cluster of SpiceRAT command and control servers active from late 2025 through August 2026 across a small subset of European hosting providers. A TLS certificate issued by a Chinese state-affiliated certificate authority associated with the infrastructure impersonates Uzbekistan's state railway authority. Additionally, this cluster also shares registration-level relationships with hosts Bitdefender attributed to three separate malware families in its August 19, 2026 [SilkParasite](<https://www.bitdefender.com/en-gb/blog/businessinsights/silkparasite-tracking-china-nexus-apt-across-central-asia>) report.

Detection logic built from [Cisco Talos' 2024 SpiceRAT research](<https://blog.talosintelligence.com/new-spicerat-sneakychef/>) first flagged these servers in late 2025, and in mid-March 2026, we noticed a small group of C2's coming online within days of each other. This analysis relies on internet-wide scan data, and does not address malware behavior, delivery, or initial access.

## Key Findings

- Shared parent domains and an identical TLS certificate connect this infrastructure to hosts Bitdefender attributed to SpiceRAT, NodeEdgeRAT, and NomadRAT, three of the seven malware families documented in the SilkParasite report.
- The certificate imitating the Uzbekistan railway entity was issued by TLC, a certificate authority wholly funded by CAICT, a Chinese state research institute under the Ministry of Industry and Information Technology.
- A copy of RTX Corporation's (formerly Raytheon) homepage served as default content on SpiceRAT servers, with the page hash returning only 13 IP's in a HuntSQL query, all exclusive to the cluster.
- The impersonation of Uzbekistan railway also appears in Bitdefender's BloodAlchemy C2 domain, and in the certificate observed on Hunt.io's SpiceRAT servers.
- Identified domains spoof named entities including Türkmengaz, the Galkynysh gas field, Tojiktelecom, and Turkmenistan's Ministry of Foreign Affairs.
- Passive DNS pivots linked to this cluster show subdomain infrastructure dating to at least mid-2022, suggesting this activity has been ongoing for at least four years.

What follows examines each of these findings, beginning with the SpiceRAT servers observed prior to the SilkParasite publication.

## SpiceRAT Infrastructure Predating Bitdefender's Report

Hunt.io's C2 Infrastructure module tracks servers matching detection signatures for known malware families, including SpiceRAT. In mid-March 2026, we observed a cluster of five active SpiceRAT servers: [46.30.191\[.\]230](<https://portal.hunt.io/ip/46.30.191.230>), [188.190.29\[.\]126](<https://portal.hunt.io/ip/188.190.29.126>), [193.29.59\[.\]159](<https://portal.hunt.io/ip/193.29.59.159>), [31.58.220\[.\]250](<https://portal.hunt.io/ip/31.58.220.250>), and [171.22.16\[.\]187](<https://portal.hunt.io/ip/171.22.16.187>). The five were active together in mid-March 2026, across multiple hosting providers and countries.

Figure 01: Historical screenshot showing a cluster of five (after deduplication) SpiceRAT servers observed in March 2026.[C2 detections](<https://hunt.io/glossary/detect-c2>) establish what is running on a particular server, not who may be operating it. Grouping these hosts required a commonality, and the servers examined throughout this post are linked by at least one of three artifacts: a hostname, TLS certificate, or an identical page hash. These shared characteristics are stronger evidence of a shared operation than a shared malware family. Autonomous System (AS) names and reseller brands diverge across much of the infrastructure described in this analysis. The hosting section visited later addresses that in detail.

### Hostname Reuse Across Reported and Unreported Servers

ns2.asiainfo.it\[.\]com resolved to three [SpiceRAT](<https://hunt.io/malware-families/spicerat>) servers in three different countries: [185.122.185\[.\]36](<https://portal.hunt.io/ip/185.122.185.36>) in Estonia on 24 January 2026, [194.71.107\[.\]243](<https://portal.hunt.io/ip/194.71.107.243>) in Bulgaria on 30 January, and [188.190.29\[.\]126](<https://portal.hunt.io/ip/188.190.29.126>) on 26 February, and where it currently resolves as of this post's publication. Each IP is hosted on a separate hosting provider network.

The Bitdefender report lists manager.skycom\[.\]support among its SpiceRAT indicators. The same hostname resolves to two servers absent from BitDefender's IoC list: 194.68.225\[.\]168 and 194.14.217\[.\]119, both detected in late January 2026, exposing ports 80 and 443. As of this post's publication, the domain no longer resolves to either server. Four servers published in the SilkParasite research were already flagged by Hunt.io, with the earliest dating to 2025.

Figure 02: 185.122.185.36 IP intelligence data showing a SpiceRat detection on port 80### RTX Corporation Homepage Hosted on SpiceRAT Infrastructure

Requests to ns2.asiainfo.it\[.\]com on 188.190.29\[.\]126 returned a complete copy of RTX Corporation's homepage, including navigation, subsidiary links, and a stock ticker.

Figure 03: Screenshot of the RTX Corporation impersonation page hosted on ns2.asiainfo.it\[.\]comThe webpage contained no malicious code, and it is not unique to this server. Why this content was hosted on infrastructure detected as SpiceRAT is explored below.

## A Single Cloned Webpage Leads to Thirteen Servers

The RTX corporation homepage is a copy, but not a current one. A review of the page source showed that the stylesheet URLs still carried the build timestamps from when it was scraped, the most recent dated 5 January 2026. Each host that would later serve this webpage came online in the following weeks. The operator(s) captured the site once, and reused it as a template as the infrastructure grew in size.

For defenders, a page reused this way makes for an easy detection signature: byte-for-byte identical wherever it lands, presenting a single hash. After creating a quick HuntSQL query, we identified 13 hosts, and their breakdown and overlaps is the most interesting part.

Query:

```
SELECT * FROM
    ip.current
 WHERE
    html.body.hash.sha256  = =  "E9D0E8B8A33858A7A5A46F78D7A78F9AA7F9B029348D9B618C6A6A1937A39382"
  Copy
```

IPDomainResellerAS NameCountryLast SeenStatus185.243.114\[.\]124www\[.\]tm-mfa.comCrownCloudIP-ProjectsDE2026-07-31RTX page only188.243.115\[.\]156-CrownCloudIP-ProjectsDE2026-08-18RTX page only45.153.125\[.\]200--EDIS GmbHBG2026-08-18Bitdefender reported SpiceRAT194.68.44\[.\]133infrastructure.minings\[.\]blogEDIS GmbHM247 Europe SRLRO2026-08-17Bitdefender reported SpiceRAT2.58.14\[.\]9188.190.1\[.\]2085azure.uzrailwaystax\[.\]comCrownCloudGWY IT PTY LTDNL2026-08-13Hunt.io detected SpiceRAT (2026-08-13)31.59.185\[.\]224ns.panterstationary\[.\]online
 pro.taustas\[.\]com-CGI GLOBAL LIMITEDNL2026-08-20RTX page only2.58.15\[.\]172-CrownCloudGWY IT PTY LTDCH2026-08-20RTX page only188.190.18\[.\]208www.tmgaz-server\[.\]comEDIS GmbHRJ Network OUEE2026-08-05RTX page only46.30.188\[.\]54www.tojiktelecomtj\[.\]comCrownCloudGWY IT PTY LTDNL2026-08-27RTX page only31.58.209\[.\]28infoxxe.plan-mail\[.\]com
 (Jun-Aug 2026)
 mail.plan-mail\[.\]com
 (Jun-Aug 2026)CloudBackboneAS56971 CloudNL2026-08-20RTX page only45.153.125\[.\]20--EDIS GmbHBG2026-08-17Bitdefender reported SpiceRAT188.190.29\[.\]126ns2.asiainfo.it\[.\]com-EDIS GmbHBG2026-08-10Hunt.io detected SpiceRAT (Feb 2026)31.57.92\[.\]84-CloudBackboneAS56971 CloudLV2026-06-10RTX page onlyTable 1: 13 Servers hosting the RTX webpage.Figure 04: HuntSQL [results](<https://portal.hunt.io/sql?sql=SELECT%0A++*+FROM%0A++ip.current%0AWHERE%0A++html.body.hash.sha256+%3D%3D+%22E9D0E8B8A33858A7A5A46F78D7A78F9AA7F9B029348D9B618C6A6A1937A39382%22&run=true&page=0&size=25&sizeWasCapped=false&hl=true&ec=true&tf=30&hasExplicitTimeframe=false&tab=results>) querying the webpage hash for the copied RTX page.Three of the 13 appear in the Bitdefender report as SpiceRAT command and control: 45.153.125\[.\]200, 194.68.44\[.\]133, and 45.153.125\[.\]20. Two others, 188.190.29\[.\]126 and 2.58.14\[.\]95, also match Hunt.io's SpiceRAT detection signature. The remaining eight are tied by the page, and two specific nginx versions (1.29.3 & 1.31.3) seen across all hosts.

No other host in our dataset has been observed serving this webpage. The ten servers outside the SilkParasite report share artifacts with infrastructure that Bitdefender attributed to SpiceRAT directly, extending the reported footprint of the servers associated with the campaign.

### A Static Webpage With Default Content

The cloned page is served on port 80, while SpiceRAT's command channel operates separately on port 443. A review of the RTX source did not reveal any credential forms, payloads, or delivery mechanisms. Two of the five menu sections link to the genuine domain, while the others refresh the page, but modify the URL, indicating this is a likely static, self-contained decoy.

Why RTX was chosen is a separate question that we cannot make a determination at this time. A US defense contractor is an unusual choice to impersonate for infrastructure whose operational domains spoof and target Central Asian ministries and state enterprises. Two explanations are consistent with the evidence: the page was selected arbitrarily because it rendered cleanly, or it originates in shared tooling across operators, where the clone functions as a default deployment asset.

### Shared Certificate Artifact on Two Different Providers

On 29 July 2026, 188.190.18\[.\]208, one of the 13 new IPs, presented a self-signed certificate with the subject and issuer both set to CN=localhost, O=LokiDev. An identical certificate (matched by SHA-256) appeared on 185.243.114\[.\]238 (AS48314, IP-Projects, Germany) between 28 and 31 July. A HuntSQL query on the organization value confirmed the certificate appeared on these hosts and nowhere else.

185.243.114\[.\]238 resolved to a single domain, normativ.dushanbeidc\[.\]org, a NameCheap-registered domain impersonating Tajikistan's national IT-hub project. The domain registrar, hosting provider and country targeting align with the rest of the hosts and the SilkParasite report.

That the same certificate, private key included, appears on two hosts at two providers means both were built from common tooling, and the localhost common name suggests the servers may have been used for testing.

## One Certificate, Two Malware Families

TLS certificate hunting on this cluster turned a single SHA-256 match into a link across two malware families.

Of the thirteen RTX hosts, four also presented a TLS certificate on port 443. Its subject is named [azure.uzrailwaystax\[.\]com](<https://portal.hunt.io/domain/azure.uzrailwaystax.com>), a host impersonating Uzbekistan's railway authority. The same certificate, matched by SHA-256, appeared on eight separate hosts total.

IPResellerAS NameCountryFirst Seen
 (Certificate)Domains92.243.66\[.\]71-EDIS GmbHRU16-Jul-26-193.29.56\[.\]119CrownCloudIP-ProjectsDE05-Aug-26-2.58.14\[.\]95CrownCloudGWY IT PTY LTDNL16-Jan-26azure.uzrailwaystax\[.\]com188.190.18\[.\]208EDIS GmbHRJ Network OUEE05-Aug-26www.tmgaz-server\[.\]com171.22.16\[.\]187CrownCloudIP-ProjectsDE17-Jul-26help.hoster-kg\[.\]com193.29.57\[.\]182CrownCloudIP-ProjectsDE14-Jul-26-45.153.125\[.\]20-EDIS GmbHBG31-Jul-26-188.190.29\[.\]126-EDIS GmbHBG05-Mar-26ns2.asiainfo.it\[.\]com### Table 2: Hosts presenting the azure.uzrailwaystax\[.\]com certificate

A simple HuntSQL query was used to unearth the most recent servers hosting the spoofed domain certificate's SHA-256 hash (27E072B92B5AC9E3E2A6770BEF3E84BDF864B0611D3BC9CACA12BE2B1A63DAE4):

Query:

```
SELECT * FROM
  ip.current
 WHERE
  tls.cert.hash.sha256  = '27E072B92B5AC9E3E2A6770BEF3E84BDF864B0611D3BC9CACA12BE2B1A63DAE4'  Copy
```

Result:

Figure 05: HuntSQL [results](<https://portal.hunt.io/sql?sql=SELECT%0A++*+FROM%0A++ip.current%0AWHERE%0A++tls.cert.hash.sha256+%3D+%2727E072B92B5AC9E3E2A6770BEF3E84BDF864B0611D3BC9CACA12BE2B1A63DAE4%27&run=true&page=0&size=25&sizeWasCapped=false&hl=true&ec=true&tf=30&hasExplicitTimeframe=false&tab=results>) showing 8 servers identified hosting the azure.uzrailwaystax\[.\]com certificate SHA-256 fingerprint.Unlike the cloned webpage, the certificate was not a passive artifact. The certificate was issued on 23 December 2025 and deployed across hosts that came online through the following weeks, a similar window seen in the RTX infrastructure. Four of the eight also carry the RTX page: 45.153.125.20, 188.190.18.208, 188.190.29.126, and 2.58.14.95. Two were independently confirmed as SpiceRAT, one by Bitdefender (.20), and one by Hunt.io (.95).

### The Chinese Certificate Authority

The above certificate was issued by TLC DV TLS CA, operated by 泰尔认证中心有限公司 (TL Certification Center, TLC). TLC is wholly funded by the China Academy of Information and Communications Technology (CAICT), a research institute under China's Ministry of Industry and Information Technology.

The issuer is not itself an indicator. A query across our scan data for the past 30 days identified nearly 3,000 servers hosting TLC certificates. A domain-validated certificate impersonating a Central Asian state entity was obtained from a Chinese CA whose public presence is domestic and whose support channels run through a government affiliated institute. The selection of TLC suggests a deliberate one and an operator with access to a China-based procurement channel.

A broader query pairing the certificate's JA4X fingerprint with the TLC issuer field, filtered to the three ASNs most prevalent across the cluster, returned the seven hosts already identified through the SHA-256 match, plus two additional servers.

Query:

```
SELECT * FROM
    ip.current
 WHERE
    tls.cert.hash.ja4x  = 'a373a9f83c6b_7022c563de38_4eebb5e6ba4e' AND
    tls.cert.issuer.common_name  = 'TLC DV TLS CA' AND (
    asn.number  = 199959 OR  asn.number  = 57169 OR  asn.number  = 48314
)
  Copy
```

Result:

Figure 06: HuntSQL query [results](<https://portal.hunt.io/sql?sql=SELECT%0A++*+FROM%0A++ip.current%0AWHERE%0A++tls.cert.hash.ja4x+%3D+%27a373a9f83c6b_7022c563de38_4eebb5e6ba4e%27%0A++AND+tls.cert.issuer.common_name+%3D+%27TLC+DV+TLS+CA%27%0A++AND%28%0A++++asn.number+%3D+199959%0A++++OR+asn.number+%3D+57169%0A++++OR+asn.number+%3D+48314%0A++or+asn.number+%3D+205406%0A++%29&run=true&page=0&size=25&sizeWasCapped=false&hl=true&ec=true&tf=30&hasExplicitTimeframe=false&tab=results>)showing the hosts presenting the TLC certificate across the three prevalent ASNs.46.30.189\[.\]191 (AS199959), hosts a TLC-issued certificate for state.presldent\[.\]info, a typosquat of the word "president" consistent with the government impersonation seen across this infrastructure cluster. 193.29.57\[.\]159 presents tmk.natcommunzu\[.\]com, possibly a spoof of Uzbekistan's national communication sector.

Subdomain enumeration and passive DNS analysis of both domains revealed additional infrastructure on the same providers, with the earliest resolution dating back to mid-2022. A subdomain on natcommunzu\[.\]com, storage.natcommunzu\[.\]com, was hosted on 185.243.112\[.\]253, an Access2.IT server resold through CrownCloud not previously seen in this group of servers, and flagged by Hunt.io's SpiceRAT detection in late 2025. The full subdomain and resolution history is included in the IoC section.

### A Registration Link to NodeEdgeRAT

193.29.58\[.\]192 presents the certificate and resolves to help.hoster-kg\[.\]com, a domain that DNS history shows moving to this host on 8 January 2026, the same week the earliest SpiceRAT servers came online. Bitdefender attributed a sibling hostname, evo.hoster-kg\[.\]com, to NodeEdgeRAT. The two families are linked through shared registration of hoster-kg\[.\]com, not via a shared server.

The domain impersonated in the uzrailwaystax certificate mirrors Bitdefender's published BloodAlchemy C2 domain, uzrailway.devon-uz\[.\]com. Both spoof the same railway entity. The shared targeting, certificate, and infrastructure suggests a single operator selecting different tools for different tasks, or operators using a different tool on the same parent domain to accomplish a goal.

### A Similar Pattern Extends to a Third Malware Family

Several hosts in the cluster expose Remote Desktop on unusually high ports: 64350, 64330, 65535, and 65111. Querying for the above across the cluster's primary ASNs surfaced additional infrastructure matching the previously seen targeting and domain naming pattern.

A note on the protocol filter: modern RDP deployments are typically wrapped in TLS through Network Level Authentication. Scanners fingerprint the exposed service by the outer layer, so hardened RDP appears in scan data under the tls protocol rather than RDP.

The query below reflects that.

```
SELECT * FROM
 ip.current
 WHERE
 same_port(
   service.port  IN  ( 64350 ,  64330 ,  65535 ,  65111 ,  61256 )
 AND
 protocol.fingerprint  = 'tls'  )
 AND
 asn.number  IN  ( 199959 ,  57169 ,  48314 ,  9009 )
  Copy
```

Figure 07: HuntSQL results for the high-numbered ports query, returning 7 hosts running RDP-over-TLS across the cluster's primary ASNs.Two of the hosts returned carried domains matching the aforementioned patterns. 45.153.127\[.\]99 resolved to center.infocomkg\[.\]org and kg.tdtu\[.\]org. 45.86.162\[.\]141 resolved to mail.postmfa\[.\]com. The full result set is included in the Indicators of Compromise section.

kg.tdtu\[.\]org shares a parent domain with mineconom.tdtu\[.\]org, published in the SilkParasite report as a NomadRAT C2 indicator. The same registration-level relationship that linked the certificate to NodeEdgeRAT now extends to a third malware family cited in the report.

## Targeting Across Central Asia's Government and Energy Sectors

The different hosts across the clusters mentioned above resolve to domains impersonating Central Asian government bodies and state enterprises. Several additional IPs/hostnames surfaced through enrichment of Bitdefender's published indicators, while others were discovered enumerating infrastructure sharing the same hosting profile: CrownCloud and EDIS as resellers on IP-Projects and M247 address space, registered through NameCheap.

The full listing of the IPs and provider mappings can be found in the Indicators of Compromise section.

- help.galkynysh\[.\]net on 91.132.94\[.\]36 impersonates the Galkynysh gas field in Turkmenistan, one of the world's largest natural gas deposits. The host was reached through enrichment of a Bitdefender-published IP.
- tmgaz-server\[.\]com on 188.190.18\[.\]208 spoofs Türkmengaz, the state gas company that operates Galkynysh.
- tm-mfa\[.\]com on 185.243.114\[.\]124 impersonates Turkmenistan's Ministry of Foreign Affairs.
- tojiktelecomtj\[.\]com on 46.30.188\[.\]54 targets Tojiktelecom, Tajikistan's state telecommunications provider.
- gov.mpekz\[.\]online on 45.153.127\[.\]186 references a Kazakh government entity.

Additional domains impersonating Turkmen energy (sanly.oilgas-tm\[.\]com), Uzbekistan government administration (azure.adm-devon\[.\]com), and the residence of the Kyrgyzstan president (data.yntymak-ordo\[.\]com) were identified on the same infrastructure profile. Full domain and subdomain enumeration is included in the Indicators of Compromise section.

Bitdefender's targeting picture was derived from recovered lures and infection telemetry. The domains observed during our analysis of the infrastructure identify specific named entities across those same sectors, including Galkynysh, Türkmengaz, Tojiktelecom, and the Turkmenistan Ministry of Foreign Affairs.

## Parallels to Previous Central Asia Targeting

The SilkParasite report noted overlaps with FamousSparrow, a suspected China-nexus actor previously documented targeting hotels, government entities, and international organizations. The infrastructure examined here shares additional characteristics with IndigoZebra (also referred to as Speccom by ESET), in a separate cluster [reported by Check Point Research in 2021](<https://research.checkpoint.com/2021/indigozebra-apt-continues-to-attack-central-asia-with-evolving-tools/>) as targeting Central Asian government ministries and also assessed as suspected China-nexus.

IndigoZebra's infrastructure included kginfocom\[.\]com and post.mfa-uz\[.\]com; this cluster includes infocomkg\[.\]org and mail.postmfa\[.\]com. Both operators structured subdomains around common service names such as mail, service, and help.

Domain naming patterns and target lists circulate across China-nexus activity through shared tooling, vendor relationships, or independent convention. The overlap is noted here as context alongside the SilkParasite report's FamousSparrow reference.

The full indicator set is provided below.

## Indicators of Compromise

### Table 1: March 2026 SpiceRAT Cluster

IPHostnamePortsAS NameResellerCountryFirst Seen46.30.191\[.\]230-80, 443GWY IT PTY LTDCrownCloudNL2026-02-09188.190.29\[.\]126ns2.asiainfo.it\[.\]com80EDIS GmbH-BG2026-02-26193.29.59\[.\]159-80, 443IP-ProjectCrownCloudDE2026-03-0231.58.220\[.\]250-443AS56971 CloudCloudBackboneNL2026-03-04171.22.16\[.\]187ns1.wordcheck\[.\]info443Global Connectivity Solutions-CH2026-03-05### Table 2: RTX Page Hash Hosts

IPDomainResellerAS NameCountryLast SeenStatus185.243.114\[.\]124www\[.\]tm-mfa.comCrownCloudIP-ProjectsDE2026-07-31RTX page only185.243.115\[.\]156-CrownCloudIP-ProjectsDE2026-08-18RTX page only45.153.125\[.\]200--EDIS GmbHBG2026-08-18Bitdefender reported SpiceRAT194.68.44\[.\]133infrastructure.minings\[.\]blogEDIS GmbHM247 Europe SRLRO2026-08-17Bitdefender reported SpiceRAT2.58.14\[.\]95azure.uzrailwaystax\[.\]comCrownCloudGWY IT PTY LTDCH2026-08-13Hunt.io detected SpiceRAT (2026-08-13)31.59.185\[.\]224ns.panterstationary\[.\]online
 pro.taustas\[.\]com-CGI GLOBAL LIMITEDCH2026-08-20RTX page only2.58.15\[.\]172-CrownCloudGWY IT PTY LTDCH2026-08-20RTX page only188.190.18\[.\]208www.tmgaz-server\[.\]comEDIS GmbHRJ Network OUEE2026-08-05RTX page only46.30.188\[.\]54www.tojiktelecomtj\[.\]comCrownCloudGWY IT PTY LTDCH2026-08-27RTX page only31.58.209\[.\]28infoxxe.plan-mail\[.\]com
 mail.plan-mail\[.\]comCloudBackboneAS56971 CloudCH2026-08-20RTX page only45.153.125\[.\]20--EDIS GmbHBG2026-08-17Bitdefender reported SpiceRAT188.190.29\[.\]126ns2.asiainfo.it\[.\]com-EDIS GmbHBG2026-08-10Hunt.io detected SpiceRAT (Feb 2026)31.57.92\[.\]84-CloudBackboneAS56971 CloudLV2026-06-10RTX page only### Table 3: azure.uzrailwaystax\[.\]com Certificate Hosts

IPResellerProviderCountryFirst Seen
 (Certificate)Domains92.243.66\[.\]71-EDIS GmbHRU16-Jul-26-193.29.56\[.\]119CrownCloudIP-ProjectsDE05-Aug-26-2.58.14\[.\]95CrownCloudGWY IT PTY LTDNL16-Jan-26azure.uzrailwaystax\[.\]com188.190.18\[.\]208EDIS GmbHRJ Network OUEE05-Aug-26www.tmgaz-server\[.\]com171.22.16\[.\]187CrownCloudIP-ProjectsDE17-Jul-26www.wordcheck\[.\]info
 ns1.wordcheck\[.\]info193.29.57\[.\]182CrownCloudIP-ProjectsDE14-Jul-26help.hoster-kg\[.\]com
 (8-Jan-26 - 4-Sep-26)45.153.125\[.\]20-EDIS GmbHBG31-Jul-26-188.190.29\[.\]126-EDIS GmbHBG05-Mar-26ns2.asiainfo.it\[.\]com### Table 4: TLS certificate (azure.uzrailwaystax\[.\]com)

FieldValueSubject CNazure.uzrailwaystax\[.\]comIssuerTLC DV TLS CASerial81628176171941507003526847276457465393SHA-19297D5FD21EF21B16F5880CD4FAEA2AD1FB9EE39Valid from2025-12-23Valid to2026-12-23### Table 5: JA4X + Issuer Common Name Certificate Hosts & Subdomain Enumeration

DomainIPAS NameResellerFirst SeenLast Seenstate.presldent\[.\]info46.30.189\[.\]191GWY IT PTY LTDCrownCloud9-Dec-20254-Sep-2026cert.presldent\[.\]info46.30.191\[.\]214GWY IT PTY LTDCrownCloud8-Jan-20264-Sep-2026check.presldent\[.\]info45.86.163\[.\]87GWY IT PTY LTDCrownCloud8-Jan-202614-Jan-2026chief.presldent\[.\]info2.58.15\[.\]101GWY IT PTY LTDCrownCloud22-Nov-20239-Jul-2024it.presldent\[.\]info185.253.117\[.\]32HZ Hosting Ltd-7-Aug-202513-Aug-2025tmk.natcommunzu\[.\]com193.29.57\[.\]159IP-ProjectsCrownCloud12-Jan-20264-Sep-2026microsoft.natcommunzu\[.\]com46.30.190\[.\]170GWY IT PTY LTDCrownCloud22-Jun-20254-Sep-2026storage.natcommunzu\[.\]com185.243.112\[.\]253Access2.IT Group B.V.CrownCloud27-Jul-202230-Aug-2023support.natcommunzu\[.\]com185.243.112\[.\]220Access2.IT Group B.V.CrownCloud14-Dec-20238-Mar-2024uz.natcommunzu\[.\]com45.67.230\[.\]185UFO Hosting LLC-6-Oct-202310-Mar-2024### Table 6: Additional Servers Impersonating Central Asian Entities

IPDomainResellerAS NameCountry91.132.94\[.\]36help.galkynysh\[.\]net
kg.cwisuz\[.\]comEDIS GmbHOptimus IT d.o.o.SI46.30.188\[.\]54www.tojiktelecomtj\[.\]comCrownCloudGWY IT PTY LTDNL45.153.127\[.\]186gov.mpekz\[.\]onlineEDIS GmbHM247 Europe SRLUS185.243.114\[.\]238normativ.dushanbeidc\[.\]orgCrownCloudIP-ProjectsDE46.30.191\[.\]232normativ.sozandagon\[.\]orgCrownCloudGWY IT PTY LTDNL192.121.87\[.\]172data.yntymak-ord\[.\]comEDIS GmbHTrabia SRLMD193.29.58\[.\]217link.ytnymak-ord\[.\]comCrownCloudIP-ProjectsDE195.88.191\[.\]70center.yntymak-ordo\[.\]comCrownCloudGWY IT PTY LTDDE45.153.127\[.\]38azure.adm-devon\[.\]comEDIS GmbHM247 Europe SRLUS5.183.95\[.\]49uz.adm-devon\[.\]comCrownCloudGWY IT PTY LTDDE195.88.191\[.\]250sanly.oilgas-tm\[.\]comCrownCloudGWY IT PTY LTDDE### Table 7: High-Numbered Ports Observations & Subdomain Enumeration/Passive DNS

IPPortDomainResellerAS NameCountryFirst SeenLast Seen45.86.162\[.\]14165532mail.postmfa\[.\]comCrownCloudGWY IT PTY LTDNL9-Jan-20265-Sep-202645.153.127\[.\]9965111center.infocomkg\[.\]org
 kg.tdtu\[.\]orgEDIS GmbHM247 Europe SRLUS28-Jan-20265-Sep-2026194.14.217\[.\]199-mail.infocomkg\[.\]orgEDIS GmbHM247 Europe SRLRO21-Nov-20255-Sep-202683.242.96\[.\]242-service.infocomkg\[.\]org-Individual Entrepreneur Iugov Denis SergeevichRU12-Apr-20255-Sep-2026185.253.116\[.\]145-info.tdtu\[.\]org-HZ Hosting LtdFR23-Jul-202516-Jan-2026193.29.59\[.\]248-ud.tdtu\[.\]orgCrownCloudIP-ProjectsDE14-Feb-202523-Jul-20255.183.95\[.\]765535api.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDDE18-Mar-20265-Sep-202646.30.191\[.\]90-checkup.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDNL18-Mar-20265-Sep-20262.58.15\[.\]129-help.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDNL18-Mar-20265-Sep-202645.86.162\[.\]249-telecom.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDNL5-Jun-20265-Sep-2026## Summary

Malware families that Bitdefender's report treated as distinct, SpiceRAT, NodeEdgeRAT, and NomadRAT, share infrastructure at the registration level, pointing to either a single operator managing multiple toolsets or a support function shared across operators. That relationship was visible only from the network side. None of it required access to a compromised host, nor did it rely on malware samples themselves.

The targeting picture that emerges from this infrastructure, named ministries and state enterprises across five Central Asian countries dating back to at least mid-2022 suggests SilkParasite is a more recent label for an operation with much longer and wider footprint. Organizations in the affected sectors and regions can make use of the above indicators and observations to assess their own exposure.

If you're defending energy, government, or telecom infrastructure in the region, [book a demo](<https://hunt.io/get-started>) to see how these indicators track in Hunt.io.

Disclosure note: ahead of publishing this research on September 9, 2026, we notified the affected organizations and the relevant national CERTs, sharing a TLP:AMBER advance copy and holding publication to allow review.

The domains and certificates described here are attacker-controlled impersonations, and the affected organizations are named as apparent targets of that impersonation, not as compromised parties. Notification was made where a contact channel was available and does not imply any recipient has reviewed or confirmed these findings.

---

This research was carried out jointly with researcher [Guy Yasur](<https://x.com/Shto_ota>). Together, we tracked a cluster of SpiceRAT command and control servers active from late 2025 through August 2026 across a small subset of European hosting providers. A TLS certificate issued by a Chinese state-affiliated certificate authority associated with the infrastructure impersonates Uzbekistan's state railway authority. Additionally, this cluster also shares registration-level relationships with hosts Bitdefender attributed to three separate malware families in its August 19, 2026 [SilkParasite](<https://www.bitdefender.com/en-gb/blog/businessinsights/silkparasite-tracking-china-nexus-apt-across-central-asia>) report.

Detection logic built from [Cisco Talos' 2024 SpiceRAT research](<https://blog.talosintelligence.com/new-spicerat-sneakychef/>) first flagged these servers in late 2025, and in mid-March 2026, we noticed a small group of C2's coming online within days of each other. This analysis relies on internet-wide scan data, and does not address malware behavior, delivery, or initial access.

## Key Findings

- Shared parent domains and an identical TLS certificate connect this infrastructure to hosts Bitdefender attributed to SpiceRAT, NodeEdgeRAT, and NomadRAT, three of the seven malware families documented in the SilkParasite report.
- The certificate imitating the Uzbekistan railway entity was issued by TLC, a certificate authority wholly funded by CAICT, a Chinese state research institute under the Ministry of Industry and Information Technology.
- A copy of RTX Corporation's (formerly Raytheon) homepage served as default content on SpiceRAT servers, with the page hash returning only 13 IP's in a HuntSQL query, all exclusive to the cluster.
- The impersonation of Uzbekistan railway also appears in Bitdefender's BloodAlchemy C2 domain, and in the certificate observed on Hunt.io's SpiceRAT servers.
- Identified domains spoof named entities including Türkmengaz, the Galkynysh gas field, Tojiktelecom, and Turkmenistan's Ministry of Foreign Affairs.
- Passive DNS pivots linked to this cluster show subdomain infrastructure dating to at least mid-2022, suggesting this activity has been ongoing for at least four years.

What follows examines each of these findings, beginning with the SpiceRAT servers observed prior to the SilkParasite publication.

## SpiceRAT Infrastructure Predating Bitdefender's Report

Hunt.io's C2 Infrastructure module tracks servers matching detection signatures for known malware families, including SpiceRAT. In mid-March 2026, we observed a cluster of five active SpiceRAT servers: [46.30.191\[.\]230](<https://portal.hunt.io/ip/46.30.191.230>), [188.190.29\[.\]126](<https://portal.hunt.io/ip/188.190.29.126>), [193.29.59\[.\]159](<https://portal.hunt.io/ip/193.29.59.159>), [31.58.220\[.\]250](<https://portal.hunt.io/ip/31.58.220.250>), and [171.22.16\[.\]187](<https://portal.hunt.io/ip/171.22.16.187>). The five were active together in mid-March 2026, across multiple hosting providers and countries.

Figure 01: Historical screenshot showing a cluster of five (after deduplication) SpiceRAT servers observed in March 2026.[C2 detections](<https://hunt.io/glossary/detect-c2>) establish what is running on a particular server, not who may be operating it. Grouping these hosts required a commonality, and the servers examined throughout this post are linked by at least one of three artifacts: a hostname, TLS certificate, or an identical page hash. These shared characteristics are stronger evidence of a shared operation than a shared malware family. Autonomous System (AS) names and reseller brands diverge across much of the infrastructure described in this analysis. The hosting section visited later addresses that in detail.

### Hostname Reuse Across Reported and Unreported Servers

ns2.asiainfo.it\[.\]com resolved to three [SpiceRAT](<https://hunt.io/malware-families/spicerat>) servers in three different countries: [185.122.185\[.\]36](<https://portal.hunt.io/ip/185.122.185.36>) in Estonia on 24 January 2026, [194.71.107\[.\]243](<https://portal.hunt.io/ip/194.71.107.243>) in Bulgaria on 30 January, and [188.190.29\[.\]126](<https://portal.hunt.io/ip/188.190.29.126>) on 26 February, and where it currently resolves as of this post's publication. Each IP is hosted on a separate hosting provider network.

The Bitdefender report lists manager.skycom\[.\]support among its SpiceRAT indicators. The same hostname resolves to two servers absent from BitDefender's IoC list: 194.68.225\[.\]168 and 194.14.217\[.\]119, both detected in late January 2026, exposing ports 80 and 443. As of this post's publication, the domain no longer resolves to either server. Four servers published in the SilkParasite research were already flagged by Hunt.io, with the earliest dating to 2025.

Figure 02: 185.122.185.36 IP intelligence data showing a SpiceRat detection on port 80### RTX Corporation Homepage Hosted on SpiceRAT Infrastructure

Requests to ns2.asiainfo.it\[.\]com on 188.190.29\[.\]126 returned a complete copy of RTX Corporation's homepage, including navigation, subsidiary links, and a stock ticker.

Figure 03: Screenshot of the RTX Corporation impersonation page hosted on ns2.asiainfo.it\[.\]comThe webpage contained no malicious code, and it is not unique to this server. Why this content was hosted on infrastructure detected as SpiceRAT is explored below.

## A Single Cloned Webpage Leads to Thirteen Servers

The RTX corporation homepage is a copy, but not a current one. A review of the page source showed that the stylesheet URLs still carried the build timestamps from when it was scraped, the most recent dated 5 January 2026. Each host that would later serve this webpage came online in the following weeks. The operator(s) captured the site once, and reused it as a template as the infrastructure grew in size.

For defenders, a page reused this way makes for an easy detection signature: byte-for-byte identical wherever it lands, presenting a single hash. After creating a quick HuntSQL query, we identified 13 hosts, and their breakdown and overlaps is the most interesting part.

Query:

```
SELECT * FROM
    ip.current
 WHERE
    html.body.hash.sha256  = =  "E9D0E8B8A33858A7A5A46F78D7A78F9AA7F9B029348D9B618C6A6A1937A39382"
  Copy
```

IPDomainResellerAS NameCountryLast SeenStatus185.243.114\[.\]124www\[.\]tm-mfa.comCrownCloudIP-ProjectsDE2026-07-31RTX page only188.243.115\[.\]156-CrownCloudIP-ProjectsDE2026-08-18RTX page only45.153.125\[.\]200--EDIS GmbHBG2026-08-18Bitdefender reported SpiceRAT194.68.44\[.\]133infrastructure.minings\[.\]blogEDIS GmbHM247 Europe SRLRO2026-08-17Bitdefender reported SpiceRAT2.58.14\[.\]9188.190.1\[.\]2085azure.uzrailwaystax\[.\]comCrownCloudGWY IT PTY LTDNL2026-08-13Hunt.io detected SpiceRAT (2026-08-13)31.59.185\[.\]224ns.panterstationary\[.\]online
 pro.taustas\[.\]com-CGI GLOBAL LIMITEDNL2026-08-20RTX page only2.58.15\[.\]172-CrownCloudGWY IT PTY LTDCH2026-08-20RTX page only188.190.18\[.\]208www.tmgaz-server\[.\]comEDIS GmbHRJ Network OUEE2026-08-05RTX page only46.30.188\[.\]54www.tojiktelecomtj\[.\]comCrownCloudGWY IT PTY LTDNL2026-08-27RTX page only31.58.209\[.\]28infoxxe.plan-mail\[.\]com
 (Jun-Aug 2026)
 mail.plan-mail\[.\]com
 (Jun-Aug 2026)CloudBackboneAS56971 CloudNL2026-08-20RTX page only45.153.125\[.\]20--EDIS GmbHBG2026-08-17Bitdefender reported SpiceRAT188.190.29\[.\]126ns2.asiainfo.it\[.\]com-EDIS GmbHBG2026-08-10Hunt.io detected SpiceRAT (Feb 2026)31.57.92\[.\]84-CloudBackboneAS56971 CloudLV2026-06-10RTX page onlyTable 1: 13 Servers hosting the RTX webpage.Figure 04: HuntSQL [results](<https://portal.hunt.io/sql?sql=SELECT%0A++*+FROM%0A++ip.current%0AWHERE%0A++html.body.hash.sha256+%3D%3D+%22E9D0E8B8A33858A7A5A46F78D7A78F9AA7F9B029348D9B618C6A6A1937A39382%22&run=true&page=0&size=25&sizeWasCapped=false&hl=true&ec=true&tf=30&hasExplicitTimeframe=false&tab=results>) querying the webpage hash for the copied RTX page.Three of the 13 appear in the Bitdefender report as SpiceRAT command and control: 45.153.125\[.\]200, 194.68.44\[.\]133, and 45.153.125\[.\]20. Two others, 188.190.29\[.\]126 and 2.58.14\[.\]95, also match Hunt.io's SpiceRAT detection signature. The remaining eight are tied by the page, and two specific nginx versions (1.29.3 & 1.31.3) seen across all hosts.

No other host in our dataset has been observed serving this webpage. The ten servers outside the SilkParasite report share artifacts with infrastructure that Bitdefender attributed to SpiceRAT directly, extending the reported footprint of the servers associated with the campaign.

### A Static Webpage With Default Content

The cloned page is served on port 80, while SpiceRAT's command channel operates separately on port 443. A review of the RTX source did not reveal any credential forms, payloads, or delivery mechanisms. Two of the five menu sections link to the genuine domain, while the others refresh the page, but modify the URL, indicating this is a likely static, self-contained decoy.

Why RTX was chosen is a separate question that we cannot make a determination at this time. A US defense contractor is an unusual choice to impersonate for infrastructure whose operational domains spoof and target Central Asian ministries and state enterprises. Two explanations are consistent with the evidence: the page was selected arbitrarily because it rendered cleanly, or it originates in shared tooling across operators, where the clone functions as a default deployment asset.

### Shared Certificate Artifact on Two Different Providers

On 29 July 2026, 188.190.18\[.\]208, one of the 13 new IPs, presented a self-signed certificate with the subject and issuer both set to CN=localhost, O=LokiDev. An identical certificate (matched by SHA-256) appeared on 185.243.114\[.\]238 (AS48314, IP-Projects, Germany) between 28 and 31 July. A HuntSQL query on the organization value confirmed the certificate appeared on these hosts and nowhere else.

185.243.114\[.\]238 resolved to a single domain, normativ.dushanbeidc\[.\]org, a NameCheap-registered domain impersonating Tajikistan's national IT-hub project. The domain registrar, hosting provider and country targeting align with the rest of the hosts and the SilkParasite report.

That the same certificate, private key included, appears on two hosts at two providers means both were built from common tooling, and the localhost common name suggests the servers may have been used for testing.

## One Certificate, Two Malware Families

TLS certificate hunting on this cluster turned a single SHA-256 match into a link across two malware families.

Of the thirteen RTX hosts, four also presented a TLS certificate on port 443. Its subject is named [azure.uzrailwaystax\[.\]com](<https://portal.hunt.io/domain/azure.uzrailwaystax.com>), a host impersonating Uzbekistan's railway authority. The same certificate, matched by SHA-256, appeared on eight separate hosts total.

IPResellerAS NameCountryFirst Seen
 (Certificate)Domains92.243.66\[.\]71-EDIS GmbHRU16-Jul-26-193.29.56\[.\]119CrownCloudIP-ProjectsDE05-Aug-26-2.58.14\[.\]95CrownCloudGWY IT PTY LTDNL16-Jan-26azure.uzrailwaystax\[.\]com188.190.18\[.\]208EDIS GmbHRJ Network OUEE05-Aug-26www.tmgaz-server\[.\]com171.22.16\[.\]187CrownCloudIP-ProjectsDE17-Jul-26help.hoster-kg\[.\]com193.29.57\[.\]182CrownCloudIP-ProjectsDE14-Jul-26-45.153.125\[.\]20-EDIS GmbHBG31-Jul-26-188.190.29\[.\]126-EDIS GmbHBG05-Mar-26ns2.asiainfo.it\[.\]com### Table 2: Hosts presenting the azure.uzrailwaystax\[.\]com certificate

A simple HuntSQL query was used to unearth the most recent servers hosting the spoofed domain certificate's SHA-256 hash (27E072B92B5AC9E3E2A6770BEF3E84BDF864B0611D3BC9CACA12BE2B1A63DAE4):

Query:

```
SELECT * FROM
  ip.current
 WHERE
  tls.cert.hash.sha256  = '27E072B92B5AC9E3E2A6770BEF3E84BDF864B0611D3BC9CACA12BE2B1A63DAE4'  Copy
```

Result:

Figure 05: HuntSQL [results](<https://portal.hunt.io/sql?sql=SELECT%0A++*+FROM%0A++ip.current%0AWHERE%0A++tls.cert.hash.sha256+%3D+%2727E072B92B5AC9E3E2A6770BEF3E84BDF864B0611D3BC9CACA12BE2B1A63DAE4%27&run=true&page=0&size=25&sizeWasCapped=false&hl=true&ec=true&tf=30&hasExplicitTimeframe=false&tab=results>) showing 8 servers identified hosting the azure.uzrailwaystax\[.\]com certificate SHA-256 fingerprint.Unlike the cloned webpage, the certificate was not a passive artifact. The certificate was issued on 23 December 2025 and deployed across hosts that came online through the following weeks, a similar window seen in the RTX infrastructure. Four of the eight also carry the RTX page: 45.153.125.20, 188.190.18.208, 188.190.29.126, and 2.58.14.95. Two were independently confirmed as SpiceRAT, one by Bitdefender (.20), and one by Hunt.io (.95).

### The Chinese Certificate Authority

The above certificate was issued by TLC DV TLS CA, operated by 泰尔认证中心有限公司 (TL Certification Center, TLC). TLC is wholly funded by the China Academy of Information and Communications Technology (CAICT), a research institute under China's Ministry of Industry and Information Technology.

The issuer is not itself an indicator. A query across our scan data for the past 30 days identified nearly 3,000 servers hosting TLC certificates. A domain-validated certificate impersonating a Central Asian state entity was obtained from a Chinese CA whose public presence is domestic and whose support channels run through a government affiliated institute. The selection of TLC suggests a deliberate one and an operator with access to a China-based procurement channel.

A broader query pairing the certificate's JA4X fingerprint with the TLC issuer field, filtered to the three ASNs most prevalent across the cluster, returned the seven hosts already identified through the SHA-256 match, plus two additional servers.

Query:

```
SELECT * FROM
    ip.current
 WHERE
    tls.cert.hash.ja4x  = 'a373a9f83c6b_7022c563de38_4eebb5e6ba4e' AND
    tls.cert.issuer.common_name  = 'TLC DV TLS CA' AND (
    asn.number  = 199959 OR  asn.number  = 57169 OR  asn.number  = 48314
)
  Copy
```

Result:

Figure 06: HuntSQL query [results](<https://portal.hunt.io/sql?sql=SELECT%0A++*+FROM%0A++ip.current%0AWHERE%0A++tls.cert.hash.ja4x+%3D+%27a373a9f83c6b_7022c563de38_4eebb5e6ba4e%27%0A++AND+tls.cert.issuer.common_name+%3D+%27TLC+DV+TLS+CA%27%0A++AND%28%0A++++asn.number+%3D+199959%0A++++OR+asn.number+%3D+57169%0A++++OR+asn.number+%3D+48314%0A++or+asn.number+%3D+205406%0A++%29&run=true&page=0&size=25&sizeWasCapped=false&hl=true&ec=true&tf=30&hasExplicitTimeframe=false&tab=results>)showing the hosts presenting the TLC certificate across the three prevalent ASNs.46.30.189\[.\]191 (AS199959), hosts a TLC-issued certificate for state.presldent\[.\]info, a typosquat of the word "president" consistent with the government impersonation seen across this infrastructure cluster. 193.29.57\[.\]159 presents tmk.natcommunzu\[.\]com, possibly a spoof of Uzbekistan's national communication sector.

Subdomain enumeration and passive DNS analysis of both domains revealed additional infrastructure on the same providers, with the earliest resolution dating back to mid-2022. A subdomain on natcommunzu\[.\]com, storage.natcommunzu\[.\]com, was hosted on 185.243.112\[.\]253, an Access2.IT server resold through CrownCloud not previously seen in this group of servers, and flagged by Hunt.io's SpiceRAT detection in late 2025. The full subdomain and resolution history is included in the IoC section.

### A Registration Link to NodeEdgeRAT

193.29.58\[.\]192 presents the certificate and resolves to help.hoster-kg\[.\]com, a domain that DNS history shows moving to this host on 8 January 2026, the same week the earliest SpiceRAT servers came online. Bitdefender attributed a sibling hostname, evo.hoster-kg\[.\]com, to NodeEdgeRAT. The two families are linked through shared registration of hoster-kg\[.\]com, not via a shared server.

The domain impersonated in the uzrailwaystax certificate mirrors Bitdefender's published BloodAlchemy C2 domain, uzrailway.devon-uz\[.\]com. Both spoof the same railway entity. The shared targeting, certificate, and infrastructure suggests a single operator selecting different tools for different tasks, or operators using a different tool on the same parent domain to accomplish a goal.

### A Similar Pattern Extends to a Third Malware Family

Several hosts in the cluster expose Remote Desktop on unusually high ports: 64350, 64330, 65535, and 65111. Querying for the above across the cluster's primary ASNs surfaced additional infrastructure matching the previously seen targeting and domain naming pattern.

A note on the protocol filter: modern RDP deployments are typically wrapped in TLS through Network Level Authentication. Scanners fingerprint the exposed service by the outer layer, so hardened RDP appears in scan data under the tls protocol rather than RDP.

The query below reflects that.

```
SELECT * FROM
 ip.current
 WHERE
 same_port(
   service.port  IN  ( 64350 ,  64330 ,  65535 ,  65111 ,  61256 )
 AND
 protocol.fingerprint  = 'tls'  )
 AND
 asn.number  IN  ( 199959 ,  57169 ,  48314 ,  9009 )
  Copy
```

Figure 07: HuntSQL results for the high-numbered ports query, returning 7 hosts running RDP-over-TLS across the cluster's primary ASNs.Two of the hosts returned carried domains matching the aforementioned patterns. 45.153.127\[.\]99 resolved to center.infocomkg\[.\]org and kg.tdtu\[.\]org. 45.86.162\[.\]141 resolved to mail.postmfa\[.\]com. The full result set is included in the Indicators of Compromise section.

kg.tdtu\[.\]org shares a parent domain with mineconom.tdtu\[.\]org, published in the SilkParasite report as a NomadRAT C2 indicator. The same registration-level relationship that linked the certificate to NodeEdgeRAT now extends to a third malware family cited in the report.

## Targeting Across Central Asia's Government and Energy Sectors

The different hosts across the clusters mentioned above resolve to domains impersonating Central Asian government bodies and state enterprises. Several additional IPs/hostnames surfaced through enrichment of Bitdefender's published indicators, while others were discovered enumerating infrastructure sharing the same hosting profile: CrownCloud and EDIS as resellers on IP-Projects and M247 address space, registered through NameCheap.

The full listing of the IPs and provider mappings can be found in the Indicators of Compromise section.

- help.galkynysh\[.\]net on 91.132.94\[.\]36 impersonates the Galkynysh gas field in Turkmenistan, one of the world's largest natural gas deposits. The host was reached through enrichment of a Bitdefender-published IP.
- tmgaz-server\[.\]com on 188.190.18\[.\]208 spoofs Türkmengaz, the state gas company that operates Galkynysh.
- tm-mfa\[.\]com on 185.243.114\[.\]124 impersonates Turkmenistan's Ministry of Foreign Affairs.
- tojiktelecomtj\[.\]com on 46.30.188\[.\]54 targets Tojiktelecom, Tajikistan's state telecommunications provider.
- gov.mpekz\[.\]online on 45.153.127\[.\]186 references a Kazakh government entity.

Additional domains impersonating Turkmen energy (sanly.oilgas-tm\[.\]com), Uzbekistan government administration (azure.adm-devon\[.\]com), and the residence of the Kyrgyzstan president (data.yntymak-ordo\[.\]com) were identified on the same infrastructure profile. Full domain and subdomain enumeration is included in the Indicators of Compromise section.

Bitdefender's targeting picture was derived from recovered lures and infection telemetry. The domains observed during our analysis of the infrastructure identify specific named entities across those same sectors, including Galkynysh, Türkmengaz, Tojiktelecom, and the Turkmenistan Ministry of Foreign Affairs.

## Parallels to Previous Central Asia Targeting

The SilkParasite report noted overlaps with FamousSparrow, a suspected China-nexus actor previously documented targeting hotels, government entities, and international organizations. The infrastructure examined here shares additional characteristics with IndigoZebra (also referred to as Speccom by ESET), in a separate cluster [reported by Check Point Research in 2021](<https://research.checkpoint.com/2021/indigozebra-apt-continues-to-attack-central-asia-with-evolving-tools/>) as targeting Central Asian government ministries and also assessed as suspected China-nexus.

IndigoZebra's infrastructure included kginfocom\[.\]com and post.mfa-uz\[.\]com; this cluster includes infocomkg\[.\]org and mail.postmfa\[.\]com. Both operators structured subdomains around common service names such as mail, service, and help.

Domain naming patterns and target lists circulate across China-nexus activity through shared tooling, vendor relationships, or independent convention. The overlap is noted here as context alongside the SilkParasite report's FamousSparrow reference.

The full indicator set is provided below.

## Indicators of Compromise

### Table 1: March 2026 SpiceRAT Cluster

IPHostnamePortsAS NameResellerCountryFirst Seen46.30.191\[.\]230-80, 443GWY IT PTY LTDCrownCloudNL2026-02-09188.190.29\[.\]126ns2.asiainfo.it\[.\]com80EDIS GmbH-BG2026-02-26193.29.59\[.\]159-80, 443IP-ProjectCrownCloudDE2026-03-0231.58.220\[.\]250-443AS56971 CloudCloudBackboneNL2026-03-04171.22.16\[.\]187ns1.wordcheck\[.\]info443Global Connectivity Solutions-CH2026-03-05### Table 2: RTX Page Hash Hosts

IPDomainResellerAS NameCountryLast SeenStatus185.243.114\[.\]124www\[.\]tm-mfa.comCrownCloudIP-ProjectsDE2026-07-31RTX page only185.243.115\[.\]156-CrownCloudIP-ProjectsDE2026-08-18RTX page only45.153.125\[.\]200--EDIS GmbHBG2026-08-18Bitdefender reported SpiceRAT194.68.44\[.\]133infrastructure.minings\[.\]blogEDIS GmbHM247 Europe SRLRO2026-08-17Bitdefender reported SpiceRAT2.58.14\[.\]95azure.uzrailwaystax\[.\]comCrownCloudGWY IT PTY LTDCH2026-08-13Hunt.io detected SpiceRAT (2026-08-13)31.59.185\[.\]224ns.panterstationary\[.\]online
 pro.taustas\[.\]com-CGI GLOBAL LIMITEDCH2026-08-20RTX page only2.58.15\[.\]172-CrownCloudGWY IT PTY LTDCH2026-08-20RTX page only188.190.18\[.\]208www.tmgaz-server\[.\]comEDIS GmbHRJ Network OUEE2026-08-05RTX page only46.30.188\[.\]54www.tojiktelecomtj\[.\]comCrownCloudGWY IT PTY LTDCH2026-08-27RTX page only31.58.209\[.\]28infoxxe.plan-mail\[.\]com
 mail.plan-mail\[.\]comCloudBackboneAS56971 CloudCH2026-08-20RTX page only45.153.125\[.\]20--EDIS GmbHBG2026-08-17Bitdefender reported SpiceRAT188.190.29\[.\]126ns2.asiainfo.it\[.\]com-EDIS GmbHBG2026-08-10Hunt.io detected SpiceRAT (Feb 2026)31.57.92\[.\]84-CloudBackboneAS56971 CloudLV2026-06-10RTX page only### Table 3: azure.uzrailwaystax\[.\]com Certificate Hosts

IPResellerProviderCountryFirst Seen
 (Certificate)Domains92.243.66\[.\]71-EDIS GmbHRU16-Jul-26-193.29.56\[.\]119CrownCloudIP-ProjectsDE05-Aug-26-2.58.14\[.\]95CrownCloudGWY IT PTY LTDNL16-Jan-26azure.uzrailwaystax\[.\]com188.190.18\[.\]208EDIS GmbHRJ Network OUEE05-Aug-26www.tmgaz-server\[.\]com171.22.16\[.\]187CrownCloudIP-ProjectsDE17-Jul-26www.wordcheck\[.\]info
 ns1.wordcheck\[.\]info193.29.57\[.\]182CrownCloudIP-ProjectsDE14-Jul-26help.hoster-kg\[.\]com
 (8-Jan-26 - 4-Sep-26)45.153.125\[.\]20-EDIS GmbHBG31-Jul-26-188.190.29\[.\]126-EDIS GmbHBG05-Mar-26ns2.asiainfo.it\[.\]com### Table 4: TLS certificate (azure.uzrailwaystax\[.\]com)

FieldValueSubject CNazure.uzrailwaystax\[.\]comIssuerTLC DV TLS CASerial81628176171941507003526847276457465393SHA-19297D5FD21EF21B16F5880CD4FAEA2AD1FB9EE39Valid from2025-12-23Valid to2026-12-23### Table 5: JA4X + Issuer Common Name Certificate Hosts & Subdomain Enumeration

DomainIPAS NameResellerFirst SeenLast Seenstate.presldent\[.\]info46.30.189\[.\]191GWY IT PTY LTDCrownCloud9-Dec-20254-Sep-2026cert.presldent\[.\]info46.30.191\[.\]214GWY IT PTY LTDCrownCloud8-Jan-20264-Sep-2026check.presldent\[.\]info45.86.163\[.\]87GWY IT PTY LTDCrownCloud8-Jan-202614-Jan-2026chief.presldent\[.\]info2.58.15\[.\]101GWY IT PTY LTDCrownCloud22-Nov-20239-Jul-2024it.presldent\[.\]info185.253.117\[.\]32HZ Hosting Ltd-7-Aug-202513-Aug-2025tmk.natcommunzu\[.\]com193.29.57\[.\]159IP-ProjectsCrownCloud12-Jan-20264-Sep-2026microsoft.natcommunzu\[.\]com46.30.190\[.\]170GWY IT PTY LTDCrownCloud22-Jun-20254-Sep-2026storage.natcommunzu\[.\]com185.243.112\[.\]253Access2.IT Group B.V.CrownCloud27-Jul-202230-Aug-2023support.natcommunzu\[.\]com185.243.112\[.\]220Access2.IT Group B.V.CrownCloud14-Dec-20238-Mar-2024uz.natcommunzu\[.\]com45.67.230\[.\]185UFO Hosting LLC-6-Oct-202310-Mar-2024### Table 6: Additional Servers Impersonating Central Asian Entities

IPDomainResellerAS NameCountry91.132.94\[.\]36help.galkynysh\[.\]net
kg.cwisuz\[.\]comEDIS GmbHOptimus IT d.o.o.SI46.30.188\[.\]54www.tojiktelecomtj\[.\]comCrownCloudGWY IT PTY LTDNL45.153.127\[.\]186gov.mpekz\[.\]onlineEDIS GmbHM247 Europe SRLUS185.243.114\[.\]238normativ.dushanbeidc\[.\]orgCrownCloudIP-ProjectsDE46.30.191\[.\]232normativ.sozandagon\[.\]orgCrownCloudGWY IT PTY LTDNL192.121.87\[.\]172data.yntymak-ord\[.\]comEDIS GmbHTrabia SRLMD193.29.58\[.\]217link.ytnymak-ord\[.\]comCrownCloudIP-ProjectsDE195.88.191\[.\]70center.yntymak-ordo\[.\]comCrownCloudGWY IT PTY LTDDE45.153.127\[.\]38azure.adm-devon\[.\]comEDIS GmbHM247 Europe SRLUS5.183.95\[.\]49uz.adm-devon\[.\]comCrownCloudGWY IT PTY LTDDE195.88.191\[.\]250sanly.oilgas-tm\[.\]comCrownCloudGWY IT PTY LTDDE### Table 7: High-Numbered Ports Observations & Subdomain Enumeration/Passive DNS

IPPortDomainResellerAS NameCountryFirst SeenLast Seen45.86.162\[.\]14165532mail.postmfa\[.\]comCrownCloudGWY IT PTY LTDNL9-Jan-20265-Sep-202645.153.127\[.\]9965111center.infocomkg\[.\]org
 kg.tdtu\[.\]orgEDIS GmbHM247 Europe SRLUS28-Jan-20265-Sep-2026194.14.217\[.\]199-mail.infocomkg\[.\]orgEDIS GmbHM247 Europe SRLRO21-Nov-20255-Sep-202683.242.96\[.\]242-service.infocomkg\[.\]org-Individual Entrepreneur Iugov Denis SergeevichRU12-Apr-20255-Sep-2026185.253.116\[.\]145-info.tdtu\[.\]org-HZ Hosting LtdFR23-Jul-202516-Jan-2026193.29.59\[.\]248-ud.tdtu\[.\]orgCrownCloudIP-ProjectsDE14-Feb-202523-Jul-20255.183.95\[.\]765535api.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDDE18-Mar-20265-Sep-202646.30.191\[.\]90-checkup.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDNL18-Mar-20265-Sep-20262.58.15\[.\]129-help.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDNL18-Mar-20265-Sep-202645.86.162\[.\]249-telecom.hpsupporter\[.\]comCrownCloudGWY IT PTY LTDNL5-Jun-20265-Sep-2026## Summary

Malware families that Bitdefender's report treated as distinct, SpiceRAT, NodeEdgeRAT, and NomadRAT, share infrastructure at the registration level, pointing to either a single operator managing multiple toolsets or a support function shared across operators. That relationship was visible only from the network side. None of it required access to a compromised host, nor did it rely on malware samples themselves.

The targeting picture that emerges from this infrastructure, named ministries and state enterprises across five Central Asian countries dating back to at least mid-2022 suggests SilkParasite is a more recent label for an operation with much longer and wider footprint. Organizations in the affected sectors and regions can make use of the above indicators and observations to assess their own exposure.

If you're defending energy, government, or telecom infrastructure in the region, [book a demo](<https://hunt.io/get-started>) to see how these indicators track in Hunt.io.

Related Posts

Related Posts

Related Posts

[Threat Research](<https://hunt.io/blog/chinese-operators-claude-deepseek-government-intrusion>)Jul 14, 2026

•

16

min read

### [Suspected Chinese Operators Use Claude Code and DeepSeek to Target Government and Financial Systems Across Four Countries](<https://hunt.io/blog/chinese-operators-claude-deepseek-government-intrusion>)

[Read Article](<https://hunt.io/blog/chinese-operators-claude-deepseek-government-intrusion>)Threat Research

[Threat Research](<https://hunt.io/blog/open-directories-expose-publicly-available-tools-targeting-asian-organizations>)Jun 18, 2024

•

7

min read

### [Open Directories Expose Publicly Available Tools Targeting Asian Organizations](<https://hunt.io/blog/open-directories-expose-publicly-available-tools-targeting-asian-organizations>)

[Read Article](<https://hunt.io/blog/open-directories-expose-publicly-available-tools-targeting-asian-organizations>)Threat Research

[Threat Research](<https://hunt.io/blog/eastern-europe-malicious-infrastructure-report>)Jun 24, 2026

•

20

min read

### [Inside Eastern Europe's C2 Sprawl: 3,900+ Servers and 302 Providers Mapped (Updated)](<https://hunt.io/blog/eastern-europe-malicious-infrastructure-report>)

[Read Article](<https://hunt.io/blog/eastern-europe-malicious-infrastructure-report>)Threat Research

[Threat Hunting Platform](<https://hunt.io/>)

©2026 Hunt Intelligence, Inc.

Explore

[Product](<https://hunt.io/products>)

[Features](<https://hunt.io/features>)

[OEM Partners](<https://hunt.io/oem>)

[Pricing](<https://hunt.io/pricing>)

[Integrations](<https://hunt.io/integrations>)

Resources

[Blog](<https://hunt.io/blog>)

[Change log](<https://hunt.io/changelog>)

[Support Docs](<https://hunt.io/support>)

[API v3 Docs](<https://a.hunt.io/>)

[Service Status](<https://status.hunt.io/>)

Learn

[Malware Families](<https://hunt.io/malware-families>)

[Threat Actors](<https://hunt.io/threat-actors>)

[Threat Hunting Glossary](<https://hunt.io/glossary>)

[Threat Hunting eBooks](<https://hunt.io/threat-hunting-resources>)

Company

[About Us](<https://hunt.io/about>)

[Use Cases](<https://hunt.io/use-cases>)

[Testimonials](<https://hunt.io/reviews>)

[Press](<https://hunt.io/press>)

[Branding](<https://hunt.io/logo-and-branding>)

[Contact Us](<https://hunt.io/contact-us>)

[Terms and conditions](<https://hunt.io/terms-of-service>)

[Privacy Policy](<https://hunt.io/privacy-policy>)

[Threat Hunting Platform](<https://hunt.io/>)

©2026 Hunt Intelligence, Inc.

Explore

[Product](<https://hunt.io/products>)

[Features](<https://hunt.io/features>)

[OEM Partners](<https://hunt.io/oem>)

[Pricing](<https://hunt.io/pricing>)

[Integrations](<https://hunt.io/integrations>)

Resources

[Blog](<https://hunt.io/blog>)

[Change log](<https://hunt.io/changelog>)

[Support Docs](<https://hunt.io/support>)

[API v3 Docs](<https://a.hunt.io/>)

[Service Status](<https://status.hunt.io/>)

Learn

[Malware Families](<https://hunt.io/malware-families>)

[Threat Actors](<https://hunt.io/threat-actors>)

[Threat Hunting Glossary](<https://hunt.io/glossary>)

[Threat Hunting eBooks](<https://hunt.io/threat-hunting-resources>)

Company

[About Us](<https://hunt.io/about>)

[Use Cases](<https://hunt.io/use-cases>)

[Testimonials](<https://hunt.io/reviews>)

[Press](<https://hunt.io/press>)

[Branding](<https://hunt.io/logo-and-branding>)

[Contact Us](<https://hunt.io/contact-us>)

[Terms and conditions](<https://hunt.io/terms-of-service>)

[Privacy Policy](<https://hunt.io/privacy-policy>)

[Threat Hunting Platform](<https://hunt.io/>)

Explore

[Product](<https://hunt.io/products>)

[Features](<https://hunt.io/features>)

[OEM Partners](<https://hunt.io/oem>)

[Pricing](<https://hunt.io/pricing>)

[Integrations](<https://hunt.io/integrations>)

Resources

[Blog](<https://hunt.io/blog>)

[Change log](<https://hunt.io/changelog>)

[Support Docs](<https://hunt.io/support>)

[API v3 Docs](<https://a.hunt.io/>)

[Service Status](<https://status.hunt.io/>)

Learn

[Malware Families](<https://hunt.io/malware-families>)

[Threat Actors](<https://hunt.io/threat-actors>)

[Threat Hunting Glossary](<https://hunt.io/glossary>)

[Threat Hunting eBooks](<https://hunt.io/threat-hunting-resources>)

Company

[About Us](<https://hunt.io/about>)

[Use Cases](<https://hunt.io/use-cases>)

[Testimonials](<https://hunt.io/reviews>)

[Press](<https://hunt.io/press>)

[Branding](<https://hunt.io/logo-and-branding>)

[Contact Us](<https://hunt.io/contact-us>)

[Terms and conditions](<https://hunt.io/terms-of-service>)

[Privacy Policy](<https://hunt.io/privacy-policy>)

©2025 Hunt Intelligence, Inc.
