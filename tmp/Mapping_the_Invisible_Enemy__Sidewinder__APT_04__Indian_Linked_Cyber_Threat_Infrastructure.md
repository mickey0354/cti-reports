[Skip to content](<https://alpha-cyber.com/mapping-the-invisible-enemy-sidewinder-apt-04-indian-linked-cyber-threat-infrastructure/#main>)[Threat Reports](<https://alpha-cyber.com/tag/threat-reports/>)TLP:CLEAR# Mapping the Invisible Enemy: Sidewinder (APT-04) Indian-Linked Cyber Threat Infrastructure

Six Alpha Cyber investigations into Sidewinder (APT-04) consolidated into one report: a single timeline, one ATT&CK mapping, and every published indicator in one blockable table.

[Alpha Cyber Research](<https://alpha-cyber.com/about/research/>)·19 Sept 2026·12 min read·updated 18 Oct 2026- [APT](<https://alpha-cyber.com/topics/apt/>)
- [Rootkit](<https://alpha-cyber.com/topics/rootkits/>)
- [Ransomware](<https://alpha-cyber.com/topics/ransomware/>)
- [Phishing](<https://alpha-cyber.com/topics/phishing/>)

Key facts about this reportSection[Threat Reports](<https://alpha-cyber.com/tag/threat-reports/>)Published19 Sept 2026Updated18 Oct 2026StatusActive. The report follows Sidewinder across six Alpha Cyber investigations from July 2025 to February 2026, and nothing in it says the activity stopped.HandlingTLP:CLEARTopicsAPT, Rootkit, Ransomware, PhishingCVEs referencedCVE-2017-0199Indicators49 defanged, in the table below the report[How evidence, confidence and status are marked](<https://alpha-cyber.com/about/research/standards/>)

## Case file: Research case file

- Threat Intelligence
- Cyber Intelligence

Published research, not a client engagement.

ProblemSidewinder, tracked here as APT-04, had been the subject of six separate investigations. Read one at a time, each looked like its own campaign with its own blocklist, and each blocklist expired.ScopeSix Alpha Cyber investigations of one actor, seven months apart from the first to the last.MethodThe six investigations consolidated into one account, with the infrastructure mapped by role and the delivery chain compared across all six. It is one of the reports built with the Seed Map method.EvidenceInfrastructure and behaviour: reused backend scripts, consistent government-impersonation tradecraft and continuity of victimology, with the indicators published in the report.FindingsThe delivery route changed about once a quarter, from document exploits to spoofed portals, shortcut files and finally a rootkit. The targeting and the credential objective never changed.LimitationsThe evidence is infrastructure and behaviour, not identity, and no individual is named. The attribution is stated at 60 percent confidence, and one designator question is left open.OutcomeNot publishedWhat Alpha Cyber deliveredDetection guidance, recommendations, a MITRE ATT&CK mapping and the indicators of compromise.Summary finding. Sidewinder, tracked here as APT-04, is a single espionage operation that Alpha Cyber followed across six investigations between July 2025 and February 2026. This report consolidates all six. The pattern that matters for defenders is not any one payload. It is that the group holds its targeting fixed on South and Southeast Asian government, military, energy and telecom networks while it replaces its delivery route roughly every quarter. In mid 2025 the route was weaponized Office documents exploiting CVE-2017-0199. By late summer it was more than a dozen spoofed defence-agency portals on free hosting. By October it was Windows shortcut files proxying execution through mshta. By February 2026 the same operation was delivering the Tedy rootkit and an Android package, and beaconing to public time-service APIs to blend with ordinary traffic. A hash blocklist has never held against this actor for a full quarter. What holds is blocking the infrastructure listed below at DNS, proxy and firewall, enforcing phishing-resistant MFA on webmail, and hunting the two execution behaviours that survive every rebuild: mshta launched from a user-opened shortcut, and outbound beacons to time APIs from hosts with no reason to synchronise time over HTTP.This report is a seed map: one confirmed indicator in, the infrastructure behind it out, and the line where the evidence stops stated below. [How a seed map is built](<https://alpha-cyber.com/about/research/seed-map/>).

## Background

Sidewinder is an advanced persistent threat that Alpha Cyber tracks as APT-04 and that is widely attributed to state-linked actors operating from India. It has been active for several years. Its published victimology is consistent across every investigation we have run: government, military, energy and telecom organisations across South and Southeast Asia, with a recurring concentration on Bangladesh, Pakistan and Sri Lanka, and with logistics, telecom and financial organisations appearing alongside the government targets. The concentration is regional, but the reach is not: our October 2025 investigation recorded government institutions and private organisations targeted globally. The consequences we have documented are espionage, data theft and operational disruption. Our own reporting has carried three designators for this operation over fourteen months: APT-04, APT-C-24 and APT-C-17. We have not published the correlation evidence that reconciles the two APT-C numbers, and this report does not assert that the mapping is settled. Where a reader needs a single handle, use APT-04.

Infrastructure is the right unit of analysis for this actor because the payload is the part that changes. Operations rest on modular malware loaders, overlapping command-and-control domains, and phishing infrastructure built to impersonate government or military entities. Four delivery and hosting techniques recur across the whole period: rotating domain names and IP addresses hosted on bulletproof VPS providers; payloads staged behind decoy government-themed URLs; weaponized Microsoft Office documents exploiting known CVEs; and layered command-and-control that operates through CDN fronting or subdomain hijacking. That combination lets the group shift attack vector quickly, evade detection, and keep persistent surveillance on high-value targets without rebuilding its tradecraft.

The method behind these investigations is deliberately unglamorous. Starting from a single known command-and-control domain, we pivot in VirusTotal to the IP addresses, URLs and files associated with it, then correlate outward until new domains and document hashes attach to the same campaign. Every indicator in this report reached the table that way, from a published Alpha Cyber investigation. Nothing here is modelled, inferred from a shared hosting provider, or carried over from a third-party report.

## What the research shows

What the six investigations showed, taken together rather than one at a time.

## Figure 1. Six investigations, one operation

Seven months separate the first and last entries. The targeting is identical at both ends. Only the route in changed.

- The command-and-control domain advisory.army-govbd.info anchored the mid-2025 phishing wave against government, military and critical infrastructure targets in Bangladesh, Pakistan and Sri Lanka. Documents mimicking official government communications exploited CVE-2017-0199 to reach it.
- Once a document executes, the victim device connects to attacker-controlled command-and-control, which issues commands, exfiltrates data and deploys additional malware modules. The initial payload is a foothold, not the objective.
- Server-side polymorphism, obfuscated code and geofencing mean the payload a researcher retrieves is not the payload a targeted victim receives. Only targeted victims are served the live chain, which is why sample-only analysis understates this actor.
- The decoy documents are mundane by design: CRC.docx and Briefing on Ongoing Projects.docx, staged behind domains such as modpak-info.services and pmd-office.info, with final-stage payloads hosted on mailmofagovmm.mofa.email.
- More than a dozen phishing domains impersonating defence agencies, police forces and defence contractors were deployed on free hosting services including Netlify, which gave the operators rapid refresh and redundancy when a page was pulled.
- The fake Zimbra web sign-in pages carry hidden JavaScript that posts submitted credentials to attacker-controlled domains such as mailbox3-inbox1-bd.com. Captured credentials are funnelled to centralised collection points on servers in Europe.
- The same backend scripts, /2135.php and /idef.php, are reused across multiple spoof sites. That is a template the operators redeploy rather than rebuild, and it is why a blacklisted site reappears under a new name within days.
- Fake Outlook and Zimbra instances on govmm.org, govnp.org and andc.govaf.org, together with three 000webhostapp hostnames, extended credential harvesting beyond the Bangladesh cluster and into Nepal-facing and Afghanistan-facing government branding.
- The October 2025 wave moved to Windows shortcut files classified SLF:Win32/LnkFileWithMshta.A. The LNK executes a script that leverages mshta for remote code execution, which keeps the malicious logic off disk. Thirteen MD5 hashes from that wave are in the indicator table.
- By February 2026 the operation impersonated India's Income Tax Department and delivered the Tedy rootkit through a surl.li shortened link. The payload, rootkit.exe, hides files and processes from the operating system.
- An Android package, TeleVibe.apk, extended collection to mobile devices, which puts the same campaign on two platforms at once.
- Beaconing to worldtimeapi.org and timeapi.io hides command-and-control check-in inside traffic that looks like time synchronisation. Both are legitimate public services, so neither belongs on a blocklist without a baseline first.
- Infrastructure links to Mirai suggest co-opted IoT devices operating as a proxy layer in front of the real servers. Some payloads in the same campaign were flagged with ransomware or file-coding characteristics.
- Detection lag is the recurring failure across all six investigations. While gfmqvip.vip was actively serving malware, only 12 of 93 engines flagged it.

## Figure 2. The delivery chain, as observed across all six investigations

Only the Delivery and Execution stages changed between July 2025 and February 2026. The three stages around them did not.

## Figure 3. Six evasion mechanisms and the control each one defeats

Each mechanism blinds one control independently. Defeating one tells you nothing about the other five.

## Figure 4. Credential phase (2025) against implant phase (2026)

The objective in 2025 was a credential. The objective in 2026 is a foothold on the host and the phone. Same targeting, larger ask.

## Figure 5. Engine coverage of gfmqvip.vip while it was serving malware

Coverage this thin is the argument for blocking on your own published indicator set rather than waiting for consensus.

## Figure 6. Published Sidewinder infrastructure by role

## Attribution

We assess with moderate confidence that this activity is a single operation, and we carry the public attribution to state-linked actors operating from India rather than asserting it independently. The evidence in our six investigations is infrastructure and behaviour: reused backend scripts, consistent government-impersonation tradecraft, and continuity of victimology. It is not identity evidence, and no individual is named. Readers should note the unresolved designator question stated in the background: our reporting has used APT-04, APT-C-24 and APT-C-17 for this activity, and we have not published the correlation that reconciles the last two.

Confidence: Low. The India attribution is carried from unnamed public reporting rather than asserted, no individual is named, and the APT-C-24 and APT-C-17 designators remain unreconciled.

> While gfmqvip.vip was actively serving malware, 12 of 93 engines flagged it. A blocklist you inherit is a blocklist that is already late.

## Assessment

The operational lesson from consolidating these six investigations is that Sidewinder rebuilds its delivery route far faster than most defenders rebuild their blocklists. Between July 2025 and February 2026 the group cycled through Office-document exploitation, disposable spoofed portals on free hosting, shortcut files that proxy execution through a signed Windows binary, and finally a rootkit delivered behind a URL shortener. A control keyed to any one of those routes had a useful life of roughly a quarter. A control keyed to the constants, government impersonation, credential capture, and a small set of reused backend templates, would have held across the whole period.

The 2026 shift is a change in ask, not a change in target. Through 2025 the objective was a credential: a fake Zimbra page, hidden JavaScript, a collection point in Europe. In February 2026 the objective is a foothold, with a rootkit that hides files and processes, an Android package for mobile collection, and command-and-control disguised as time synchronisation. Ransomware or file-coding characteristics appear in some payloads of that campaign. We do not assess whether that indicates a second revenue line or cover for an espionage objective; both readings fit the published evidence, and we have not seen an encryption event to settle it.

The alias question is worth stating plainly rather than smoothing over. Three designators appear across our own source reporting for this activity, and this consolidation does not resolve them. Treating them as certainly equivalent would be exactly the kind of bridging claim that turns a tracking convenience into an attribution error. Where this report groups their indicators together, it is because the operations share victimology, government-impersonation tradecraft and infrastructure patterns, not because the designator mapping has been proven.

The two IPv4 addresses published in the August 2025 investigation, 146\[.\]70\[.\]118\[.\]226 and 146\[.\]79\[.\]118\[.\]226, differ by a single octet. Both were published, but the second routes to a US children’s hospital network (routing checked on 18 October 2026), so it is almost certainly a transcription of the first. Do not block it.

## Recommendations

1. Block every indicator in the table below at the firewall, proxy, endpoint and DNS layers. Exclude the three legitimate services flagged as relays; baseline those instead.
2. Enforce phishing-resistant MFA on all webmail, including Outlook and Zimbra deployments. Every credential-harvest campaign in this report ends at a sign-in page, and MFA is the control that survives a convincing one.
3. Block or quarantine LNK shortcut files arriving by inbound email and web download, and alert on mshta.exe launched with a URL or .hta argument by explorer.exe or an Office process.
4. Baseline outbound requests to worldtimeapi.org and timeapi.io. A server that has never queried a time API over HTTP and suddenly does so on an interval is the beacon, not the blocklist entry.
5. Patch CVE-2017-0199 and disable automatic update of embedded OLE links in Office. The exploit is years old and still carried this actor's mid-2025 wave.
6. Monitor for newly registered domains that impersonate your own agency, police force or contractor branding, and watch free-hosting providers specifically. This actor deploys there because refresh is faster than takedown.
7. Filter inbound mail and detonate attachments in a sandbox before delivery, and run security-awareness training that uses these lures specifically: a spoofed defence-ministry briefing is not a generic phishing exercise.
8. Monitor network traffic against threat-intelligence feeds and run periodic security audits of the webmail and public-facing estate. Every campaign in this report reached a user through a service the organisation already published.
9. Hunt for the reused backend paths /2135.php and /idef.php across web telemetry. They identify the template rather than the instance, so they survive a domain change.

## Detection

Hunting query (Microsoft KQL; adapt the field names and baseline against your own data):

// 1. mshta proxying execution from a user-opened shortcut or Office document DeviceProcessEvents | where FileName =~ "mshta.exe" | where InitiatingProcessFileName in~ ("explorer.exe", "winword.exe", "excel.exe", "outlook.exe") | where ProcessCommandLine has_any ("http://", "https://", ".hta") | project Timestamp, DeviceName, InitiatingProcessFileName, ProcessCommandLine, AccountName // 2. Time-API beaconing: regular-interval callers that are not workstations DeviceNetworkEvents | where RemoteUrl has_any ("worldtimeapi.org", "timeapi.io") | summarize Calls = count(), Distinct = dcount(bin(Timestamp, 1m)) by DeviceName, InitiatingProcessFileName | where Calls > 20 | order by Calls descPortable YARA rule:

rule Sidewinder_LNK_Mshta_Launcher { meta: author = "Alpha Cyber Research" description = "Windows shortcut that proxies execution through mshta with a remote argument" reference = "https://alpha-cyber.com/mapping-the-invisible-enemy-sidewinder-apt-04-indian-linked-cyber-threat-infrastructure/" tlp = "CLEAR" strings: $mshta = "mshta" ascii wide nocase $url1 = "http://" ascii wide nocase $url2 = "https://" ascii wide nocase condition: uint32(0) == 0x0000004C and uint32(4) == 0x00021401 and filesize < 200KB and $mshta and any of ($url*) }## MITRE ATT&CK mapping

Each technique is tied to the specific artefact it was observed in; nothing is asserted without an observable. Mapped against MITRE ATT&CK v19.2.

TacticTechnique IDTechnique nameObservableResource DevelopmentT1583.001Acquire Infrastructure: DomainsRotating domains on bulletproof VPS providers, including modpak-info.services and pmd-office.info.Resource DevelopmentT1583.006Acquire Infrastructure: Web ServicesSpoofed defence portals deployed on Netlify and three 000webhostapp hostnames.Resource DevelopmentT1608.001Stage Capabilities: Upload MalwareFinal-stage payload staged at mailmofagovmm.mofa.email/hybridwarfare-866394/file.rtf.ReconnaissanceT1598.003Phishing for Information: Spearphishing LinkFake Outlook and Zimbra sign-in pages on govmm.org, govnp.org and andc.govaf.org.Initial AccessT1566.001Phishing: Spearphishing AttachmentCRC.docx and Briefing on Ongoing Projects.docx, mimicking official government communications.Initial AccessT1566.002Phishing: Spearphishing Linksurl.li shortened link delivering rootkit.exe in the Income Tax Department campaign.ExecutionT1203Exploitation for Client ExecutionCVE-2017-0199 in weaponized Office documents across the mid-2025 wave.ExecutionT1204.002User Execution: Malicious FileLNK shortcut files classified SLF:Win32/LnkFileWithMshta.A, 13 MD5s listed below.ExecutionT1218.005System Binary Proxy Execution: Mshtamshta invoked by the shortcut to fetch and run remote script content.Defense EvasionT1014RootkitTedy rootkit, delivered as rootkit.exe, hides files and processes from the operating system.Defense EvasionT1027Obfuscated Files or InformationObfuscated code plus server-side polymorphism, so no two retrievals match.Defense EvasionT1480.001Execution Guardrails: Environmental KeyingGeofencing restricts delivery of the live payload to targeted victims only.Defense EvasionT1036.005Masquerading: Match Legitimate Name or LocationDomains and portals impersonating defence ministries, police forces and India's Income Tax Department.Credential AccessT1056.003Input Capture: Web Portal CaptureHidden JavaScript on the fake Zimbra sign-in posts credentials to mailbox3-inbox1-bd.com.Command and ControlT1071.001Application Layer Protocol: Web ProtocolsVictim beacons to advisory.army-govbd.info for tasking, exfiltration and module delivery.Command and ControlT1102Web ServiceCheck-in traffic to worldtimeapi.org and timeapi.io, disguised as time synchronisation.Command and ControlT1090.004Proxy: Domain FrontingLayered C2 operating through CDN fronting and subdomain hijacking.Command and ControlT1090.003Proxy: Multi-hop ProxyMirai-linked infrastructure suggests co-opted IoT devices in front of the real servers.ExfiltrationT1041Exfiltration Over C2 ChannelTeleVibe.apk collects and exfiltrates from Android devices over the same channel.ImpactT1486Data Encrypted for ImpactSome February 2026 payloads flagged with ransomware or file-coding characteristics. No encryption event observed.## Indicators of compromise

Defenders can block or hunt the following:

TypeIndicatorNotedomainadvisory\[.\]army-govbd\[.\]infoC2 for the mid-2025 South Asia phishing wavedomainmodpak-info\[.\]servicesPayload downloaddomainpmd-office\[.\]infoPayload downloadurlmailmofagovmm\[.\]mofa\[.\]email/hybridwarfare-866394/file\[.\]rtfFinal-stage payloaddomaingovmm\[.\]orgFake Outlook and Zimbra credential portaldomaingovnp\[.\]orgSpear-phishing against government sectorsdomainandc\[.\]govaf\[.\]orgSpear-phishing against government sectorshostnamefmaildd\[.\]000webhostapp\[.\]comFake email login pagehostnamemtatdd\[.\]000webhostapp\[.\]comFake email login pagehostnamenmailddt\[.\]000webhostapp\[.\]comFake email login pageipv446\[.\]183\[.\]184\[.\]245Phishing and social engineering infrastructureipv4146\[.\]70\[.\]118\[.\]226Spoofed defence-portal campaignnot an indicator146\[.\]79\[.\]118\[.\]226Routes to a US children’s hospital network; almost certainly a transcription of the address above. Do not blockdomainmailbox3-inbox1-bd\[.\]comCredential POST target of the hidden Zimbra JavaScripturlhxxp://mailbox-inbox-bd\[.\]com/gov\[.\]phSpoofed government sign-inurlhxxps://mailbox-inbox-bd\[.\]com/gov\[.\]phSpoofed government sign-in, TLS varianturlhxxp://mailbox-inbox-bd\[.\]com/pol/pol3\[.\]phpSpoofed police sign-inurlhxxps://mailbox-inbox-bd\[.\]com/pol/pol3\[.\]phpSpoofed police sign-in, TLS varianturlhxxps://mailbox-inbox-bd\[.\]com/dgdp/109y\[.\]phpSpoofed defence-procurement sign-inurlhxxps://dgdp\[.\]cloud\[.\]secured\[.\]file\[.\]updatemind52\[.\]com/FOWSMNclDefence-procurement lure on a deep subdomain chainurlhxxps://mail\[.\]gov\[.\]bd\[.\]account\[.\]file\[.\]updatemind52\[.\]com/CeqKyQXzGovernment webmail lure on a deep subdomain chainpath/2135\[.\]phpReused spoof-site backend scriptpath/idef\[.\]phpReused spoof-site backend scriptdomaingfmqvip\[.\]vipFebruary 2026 core infrastructure; 12 of 93 engines flagged it while it served malwaredomainsurl\[.\]liLegitimate URL shortener used to deliver rootkit.exe; do not block outrightdomainworldtimeapi\[.\]orgLegitimate time service abused for beaconing; baseline, do not blockdomaintimeapi\[.\]ioLegitimate time service abused for beaconing; baseline, do not blockfilenameCRC\[.\]docxDecoy phishing documentfilenameBriefing on Ongoing Projects\[.\]docxDecoy phishing documentfilenamerootkit\[.\]exeTedy rootkit payloadfilenameTeleVibe\[.\]apkAndroid package for mobile exfiltrationmd5e9726519487ba9e4e5589a8a5ec2f933Infrastructure-mapping investigationmd5d36a67468d01c4cb789cd6794fb8bc70Infrastructure-mapping investigationmd5313f9bbe6dac3edc09fe9ac081950673Infrastructure-mapping investigationmd5a694ccdb82b061c26c35f612d68ed1c2Additional DOCXmd5f42ba43f7328cbc9ce85b2482809ff1cAdditional DOCXmd51912b2d5e88d8dc277c7890bb4a318e0LNK wave, October 2025md5193a676eb9f32a8106ac4282eca90385LNK wave, October 2025md52e382c82d055e6e3a5feb9095d759735LNK wave, October 2025md53a97695937d9501423f100d76af24cc1LNK wave, October 2025md53c92342e979a1b69abb3b2031c2dfa26LNK wave, October 2025md55ce07c6ce99724105168272cc4e90a30LNK wave, October 2025md55dd45b3cdf793c9f2d74209f58e555d6LNK wave, October 2025md565c7b3577358f1d3ce4a004d4f73f35dLNK wave, October 2025md56a36e86888e7f935f10fba64bd3bca0fLNK wave, October 2025md56ad920494159cc05939306eaf4e0e24aLNK wave, October 2025md56b0d026c57528db28cb9673248041e4aLNK wave, October 2025md56ff8bdc2193284cb386aef100a7ab1acLNK wave, October 2025md573a0170ea882989f6ffc3b4726a3ee56LNK wave, October 2025## Conclusion

Six investigations over seven months describe one operation that changes its delivery route about as often as a quarter turns, and never changes who it is after. That is the whole argument for consolidating them: read one at a time, each looks like a discrete campaign with a discrete blocklist, and each blocklist expires. Read together, the durable controls are obvious and short. Phishing-resistant MFA defeats the credential objective regardless of how convincing the portal is. Alerting on mshta launched from a shortcut defeats the execution route regardless of which domain hosts it. Baselining time-API traffic surfaces the beacon regardless of what the payload is called. Block the indicators below, because they are real and current, but build the three behavioural controls first, because they are what will still be working when this actor rebuilds again.

Keep reading

## Related research

Threat Reports### [Ted: The Backdoor That Edits Your Load Balancer's Own Statistics So the Traffic Was Never There](<https://alpha-cyber.com/ted-backdoor-haproxy-curlrat/>)

Researchers found a version-matched HAProxy rebuild carrying one extra C plugin. It reads TLS-decrypted requests, serves payloads to chosen visitors, and subtracts its own traffic from ten HAProxy counters.

Read the report →28 Sept 2026·27 min read·Linux · APTThreat Reports### [Silver Fox and the Signed-Driver Arsenal](<https://alpha-cyber.com/silver-fox-and-the-signed-driver-arsenal/>)

Silver Fox is widely said to run a Go-based RAT. The evidence shows Go only in a stager and a fake installer. What the group does run is an arsenal of 13 or more signed, vulnerable drivers used to kill, blind or hide from security products, and a one-byte edit that keeps a Microsoft signature valid while the file hash changes.

Read the report →28 Sept 2026·15 min read·Rootkit · BackdoorThreat Reports### [Confucius and the South Asian Attribution Problem](<https://alpha-cyber.com/confucius-and-the-south-asian-attribution-problem/>)

Confucius is usually described as an India-funded group targeting Pakistan, China and the energy sector. The sources support Pakistan; the rest traces to one vendor post and fits BITTER better. This report sets out who says what about India, why attribution in South Asia keeps moving, and how the group's 2024-25 phishing waves traded exploits for user execution and a Python backdoor.

Read the report →28 Sept 2026·16 min read·APT · PhishingWho ran this work

## The service behind the research

[### Threat Actor Profiling

Who is likely to target you and how they operate: motivations, capabilities and TTPs, delivered as briefings, technical playbooks and IOCs for your detection systems.

See the service→](<https://alpha-cyber.com/services/threat-actor-profiling/>)## The weekly digest

One email a week with the research published that week: titles, summaries and links. Nothing else, and nothing in a quiet week.

Contact

## Talk to someone who has seen this before.

You speak directly to the practitioner doing the work, wherever in the world you operate.

[Request a threat actor profile](<https://alpha-cyber.com/about/contact/?need=threat-actor>)Or email [contact@alpha-cyber.com](<mailto:contact@alpha-cyber.com>)

## Cookies for measurement

We would like to measure how this site is used, with Google Analytics. It is off until you agree, and declining changes nothing about what you can read here. See the [privacy policy](<https://alpha-cyber.com/privacy-policy/>).
