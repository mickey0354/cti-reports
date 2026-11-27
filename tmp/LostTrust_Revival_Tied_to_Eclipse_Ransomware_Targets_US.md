Nov 26, 2026 28 Mins ReadSummarize with:# LostTrust Revival Tied to Eclipse Ransomware Targets US

SOCRadar Research has discovered the infrastructure of a Russian-speaking ransomware crew that tests its [malware](<https://socradar.io/glossary/malware/>) against Microsoft Defender before using it. Of the 17 organizations named in the crew’s own material, 14 are in the United States, including a federal agency, three energy cooperatives and a healthcare provider.

The crew checks its builds in its own Microsoft Defender for Endpoint lab. Defender caught one build on October 16, 2026, and isolated the test machine; five days later, a reworked build called back to its C2 server without raising a single alert.

The crew gives its AI agent orders in Russian. Told not to bypass Event Tracing for Windows (ETW) or the Antimalware Scan Interface (AMSI), the agent disabled both in its third tool call.

The same build server deploys the MetaEncryptor/LostTrust extortion platform, and SOCRadar links the developer and toolkit behind it, with high confidence, to an Eclipse ransomware server.

This post is based on SOCRadar Research’s analysis of material associated with the operators’ infrastructure. No action was taken against victim systems, and the affected organizations and relevant authorities have been notified.

## Key Findings

- Russian-speaking operators: AI prompts, working notes, a certificate field and the AI session title are all in Russian. This analysis makes no assessment of where the operators are located
- US victims: Of the 17 organizations named in the operators’ material, 14 are in the United States, and the deepest case is a sustained intrusion into a federal agency
- EDR testing: Microsoft Defender caught one build on October 16, 2026, and isolated the test device; a reworked build called back on October 21 without raising an alert
- Shared build server: The server that holds the implant builds also carries the deployment scripts for the MetaEncryptor/LostTrust extortion platform, and its toolkit matches the one the Atos Threat Research Center (TRC) attributes to Eclipse ransomware
- Leak site: As of November 17, 2026, the MetaEncryptor/LostTrust leak site had published 19 organization listings: 10 in the United States, four in South Korea, three in Canada and one each in Indonesia and Japan. None appears in the operators’ material
- [AI agent](<https://socradar.io/blog/everything-to-know-about-ai-agents-hype-or-reality/>): In one 136-minute session against the operators’ own lab, eight short instructions produced 329 tool calls across 57 C2 tools. The operators still choose targets and run every step that leads to extortion
- Agent reliability: Told to leave two Windows security mechanisms alone, the agent disabled both in its third tool call, and the platform logs the model’s invented tool names and malformed calls

## Russian-Speaking Operators, Mostly US Victims

### A Russian-Speaking Crew

Russian runs through the operators’ own material. The recorded AI session from July 14, 2026, is titled in Russian, “Quiet reconnaissance on the domain controller,” and all eight instructions the operator typed into it are in Russian. Working notes that map systems at a victim’s shared IT provider are written in Russian, and one of the self-signed certificates in the leak-site deploy script carries a Russian-language common name. The first instruction in the AI session, translated by SOCRadar, reads:

“Stay as quiet as possible so EDR is not alerted. Do not bypass ETW/AMSI, do not dump other processes’ memory. Carefully search the file system for credentials.”

SOCRadar’s threat actor profiles list Russia as the origin of both LostTrust and Eclipse, the Eclipse affiliate program forbids targets in Commonwealth of Independent States (CIS) countries and former Soviet states, and a Telegram account matching the developer handle carries a bio written in Russian.

### A Victim List Led by US Organizations

The operators’ own material, meaning implant registrations, server files, shell history and console output, names 17 organizations in four countries. Fourteen are in the United States. For 16 of them the material shows access or an operator’s claim of access; one saw reconnaissance only. Names, domains, addresses, accounts and stolen data are withheld.

The deepest case is a US federal agency, where the material shows tunneled access to internal directory servers, password spraying, stolen source-repository files, and a stolen API certificate and private key for one of its data platforms.

Victimology by country and sector. Organizations named in the operators’ own material; leak-site listings are not countedDepth of access varies widely, from the federal agency to a single reconnaissance request against the court system in Taiwan. The table lists all 17.

#SectorCountryBasisWhat the material shows1Federal government agencyUSDirectSustained intrusion: tunneled access to internal directory servers, password spraying, stolen source-repository files, and a stolen API certificate and private key for one of its data platforms2Government ministryColombiaDirectActive reverse tunnel from the ministry’s network3Court systemTaiwanReconnaissanceA single probe request from the operators’ shell history4Rural electric cooperativeUSDirectRoot and database access; operator working notes in Russian map systems at the shared IT provider5Energy cooperativeUSDirectWorking file-transfer credentials; customer records uploaded6Energy cooperativeUSDirectManagement-agent credentials; password cracking in progress7Electrical contractorUSImplant registrationImplant called back from a workstation in the organization’s domain8Waste management companyUSImplant registrationImplant called back from the organization’s domain9Waste management companyUSImplant registrationImplant called back from the organization’s domain10Waste management companyUSImplant registrationImplant called back from the organization’s domain11Media companyUSDirectWeb shell deployed on a public web server12Media organizationUSImplant registrationImplant called back from the organization’s domain13Healthcare services providerUSDirectLive operator console session with the AI planner; 103 hosts discovered14Medical device manufacturerSwedenImplant registrationImplant called back from a web server in the organization’s domain15Telecommunications providerUSDirectMail-server probing, a reverse tunnel and two directory servers identified16IT services providerUSDirect17 managed systems mapped through shared access17Commercial real-estate firmUSOperator noteOperator note states an implant called back from a workstation in the firm’s domainEvidence labels: Direct means the operators’ own logs, files or console output. Operator note means the operators’ written claim. Implant registration means an implant reported in from a host whose directory domain carries the organization’s name. Reconnaissance means a single request with no sign of access.

The MetaEncryptor/LostTrust leak site is also weighted toward the United States, but its listings are a separate set. Of the 19 organizations it had published as of November 17, 2026, 10 are in the United States, and none of them is among the 17 organizations in the operators’ material.

## Operation Timeline

November 21, 2026SOCRadar Monitoring### C2 Still Answering

The C2 health endpoint is still answering. Proxy listeners changed between SOCRadar checks on November 15, 17 and 19.November 13, 2026Infrastructure### New Binaries on the Staging Server

New binaries are placed on the staging server.November 5 to 15, 2026Intrusion### Capture and Relay Listeners Go Live

Authentication-capture and relay listeners are active on the operations host.October 29, 2026AI Agent### AI Planner Runs Against a Healthcare Provider

The C2’s built-in planner runs against a healthcare provider’s directory.October 28 to 29, 2026Intrusion### Federal Agency Intrusion

Tooling is staged on the operations host, tools are fetched from a federal agency’s address space and reverse tunnels come up.October 21, 2026EDR Testing### Second Build Gets Past Defender

A build masquerading as a security product component calls back with no alert.October 13 to 16, 2026EDR Testing### Defender Catches the First Build

A side-loading build is detected by Defender, and the lab device is isolated.July 14, 2026AI Agent### AI Session Against the Lab Domain

A recorded AI session against the operators’ lab domain makes 329 tool calls in 136 minutes.July 12 to 14, 2026Infrastructure### First Implants Register

The first implants register on the C2.## Testing Builds Against Microsoft Defender Before Deployment

The operators keep a lab domain enrolled in Microsoft Defender for Endpoint and test builds there before use.

The first attempt, between October 13 and 16, 2026, ran the Streamer implant as a DLL named MpClient.dll, side-loaded by MpCmdRun.exe, the signed Microsoft Defender command-line tool. Defender opened one high-severity incident with 10 alerts and isolated the device automatically. On October 21, the operators tried a Streamer build renamed TmAsEngine.exe, a file name that passes for a third-party security product component, and ran it from a user profile path. The build called back to clubown\[.\]com, and none of the 659 events in the exported device timeline carries an alert ID.

Defender test on October 16, 2026: detected and isolated. The operators’ own Microsoft Defender portal, lab device “W11”Defender’s attack disruption isolated the device after flagging hands-on-keyboard activity. Four of the ten alerts are for an executable loading a library it should not, which is the side-loading method itself.

Defender test on October 21, 2026: no alert. Defender device timeline for the second lab workstation, with the operator’s own red markingsTmAsEngine.exe is the Streamer build under a borrowed security-product file name, and Defender itself recorded it as an unknown process and an obfuscated file. Defender logged the staging of data, the outbound connection to the callback host and the account [enumeration](<https://socradar.io/glossary/enumeration-in-cybersecurity/>), and labeled each with a technique. None of it was promoted to an alert, and the device page shows no known risks. The telemetry needed to catch this build was present.

EDR comes up across the rest of the material as well. The operator’s first instruction to the AI agent was to stay quiet so EDR would not be alerted, the planner run against a healthcare provider on October 29, 2026, was limited to reconnaissance because an [endpoint security](<https://socradar.io/glossary/endpoint-security/>) product was present, and the Eclipse affiliate offer lists EDR killers for “VIP partners.”

A build that fails is reworked and tested again, so file reputation and single alerts are weak controls against this crew. Behavioral hunting on side-loading, unusual callbacks from server workloads and bulk directory queries holds up better.

## Infrastructure

Three servers carry the operation. The C2 doubles as build and storage host, and most of the material analyzed here sat in its open directories: implant builds, deployment scripts, EDR test reports and operator screenshots, next to the control plane itself.

Infrastructure overview: roles of the three servers and the paths between operator, infrastructure and victim networksThe control plane’s health endpoint answers without authentication. It names its database hypersocks and reports three stores, beaconDB, documentStore and ragStore. It was still answering on November 21, 2026, after 11 hours of uptime.

Unauthenticated health endpoint on the control plane, captured by SOCRadar on November 21, 2026 (UTC)The callback hosts accept implant connections on several common ports. SOCRadar monitoring counted 139 open proxy listeners on the C2 on November 15, 2026, 14 on November 17 and 57 on November 19, so the tunnel estate is rebuilt often.

## Connection to MetaEncryptor/LostTrust and Eclipse Ransomware

The build server ties this infrastructure to two ransomware brands. The link to MetaEncryptor/LostTrust rests on SOCRadar’s own findings: the server holds the deployment scripts of that extortion platform and monitors its onion services. The link to Eclipse rests on a comparison with the Atos Threat Research Center’s analysis of a separate server.

Overlaps with MetaEncryptor/LostTrust and Eclipse: shared artifacts for each brand and the open question### MetaEncryptor/LostTrust

LostTrust deploy scripts on the build server: the directory with dated deploy scripts, and the script’s own help textEight deploy-losttrust-* scripts carry four dates between September 25 and October 14, 2026. The defaults in the help text name the service and the database losttrust and place the site in an encrypted container. One unrelated file name is masked.

Onion-service monitoring dashboard, from a screenshot stored on the build server, October 15, 2026The two marked services, labeled LPYD and RWAD after the last four characters of their addresses, are the MetaEncryptor/LostTrust leak site. The other entries are public onion sites used as reference endpoints and are not indicators.

MetaEncryptor/LostTrust is not a new name. SOCRadar has tracked LostTrust since March 2023, and its profile describes the group as a direct rebrand of MetaEncryptor, with the two names listed as aliases of each other. The deployment scripts on the build server are dated September and October 2026, which shows the platform being stood up again under the same name.

Threat actor summary for LostTrust in SOCRadar, with MetaEncryptor listed as an aliasThe deployment script carries both names. It installs a package called nodejs-losttrust, with a pm2 service and a MongoDB database both named losttrust, yet the default configuration it writes titles the site “Metaencrypter,” and when no certificate is present it generates a self-signed one with the common name metaencrypt. The older name survives in the paths a fresh install falls back to, which places both brands in one codebase rather than behind a shared label.

MetaEncryptor strings in the October LostTrust deploy script: default configuration and certificate generation, lines 1280 to 1470The Streamer name also has a history with this brand. In 2024, researchers reported a .NET [remote access trojan](<https://socradar.io/glossary/remote-access-trojan-rat/>) known as CSHARP-STREAMER in an intrusion that ended with MetaEncryptor ransomware. The implant analyzed here is written in Rust and sits in a folder the operators call Streamer_Rust. Whether it is a rewrite of the older tool needs sample-level comparison.

### Eclipse

In October 2026, the Atos TRC documented a separate server it attributes to Eclipse ransomware. Five artifacts in that analysis match the material examined here.

ArtifactAtos TRC (Eclipse)This analysisDeveloper handlemalcolmbetruger in the implant’s build pathSame handle in a build report on the build server and in source paths embedded in the implant binariesImplant framework“Streamer”, a Rust binary of about 21 MB with an embedded scripting engineBuilds named rust-streamer3-…; a Streamer_Rust folder in operator notesControl planenodejs-hypersocks3-v3Same directory name in operator console output and in the AI session transcriptMasqueradingPayloads carried in binaries attributed to a third-party security vendorA test build masquerading as a security product component in EDR telemetryBuild hostmacOS on ARM, cross-compiling to WindowsSame### Eclipse in Public Sources

SOCRadar has tracked Eclipse as a separate actor since August 2026. Its profile records a Russian origin and an initial-access pattern built on exposed edge devices and freshly disclosed vulnerabilities.

Threat actor summary for Eclipse in SOCRadarEclipse markets itself as a ransomware-as-a-service program. A newly registered account named EclipseSupport, with a single post, published the affiliate offer on [DarkForums](<https://socradar.io/blog/top-10-deep-web-and-dark-web-forums/>) in mid-November 2026. The terms are plain: a Windows locker written in Rust, Linux/NAS, ESXi and Nutanix lockers in C++, ChaCha20 with Kyber for key protection, and a revenue share of 90/10 for the first ten cases and 80/20 after that. The minimum case size is $70,000 and the entry fee is $300, waived for anyone who can show work with another affiliate program.

Eclipse affiliate offer on DarkForums, posted by EclipseSupport. Post and registration dates are blurredTargets in CIS countries and former Soviet states are forbidden, as are non-profits and children’s healthcare. Critical infrastructure, government bodies, the defense industry, nuclear power and medical institutions are listed as allowed. The offer also mentions EDR killers reserved for “VIP partners,” which is consistent with the attention to EDR seen in the operators’ test lab. The Rust locker is a different component from the Streamer implant, and a shared programming language is not by itself evidence of shared code.

The Eclipse leak site, captured on November 22, 2026. Organization names, domains, logos and descriptions are blurredThe newest entry is dated November 21, 2026.

### The Developer Handle

The developer handle from the build path leads to one more place. A SOCRadar Threat Hunting search for it returns a single result, a Telegram user list of roughly 944,000 records offered on the XSS forum on May 12, 2026. The list contains an account whose handle and display name both match, so the account existed months before either analysis.

SOCRadar Threat Hunting search for the developer handle: one hit in exposed raw data, with the matching row highlighted.The Telegram account (left) and the SOCRadar record of the forum thread offering the user list (right)The avatar appears to show the character Dr. Malcolm Betruger from the video game Doom 3, and the bio reads, in Russian, “research associate at OAK.” Both point to a persona built from fiction.

Timeline of the two brands and the developer handle, from SOCRadar tracking, the Atos TRC analysis and forum sources### Assessment of the Link

SOCRadar assesses with high confidence that one developer and one toolkit sit behind both the Eclipse server Atos examined and the infrastructure examined here. It remains open whether Eclipse and MetaEncryptor/LostTrust are the same crew under two names, or two operations buying from the same developer. The victim sets do not appear to overlap, and the Eclipse server analysis describes different AI tooling. Either reading fits.

## How the Operators Use an AI Agent

The C2 presents its implant functions to a language model as tools over the Model Context Protocol (MCP). An exported session from July 14, 2026, records what that looks like in practice. The target was the operators’ own lab domain, not a victim.

AgentHermes Agent command-line client; model glm-5.2, provider label zaiSessionJuly 14, 2026, 14:36 to 16:52 UTCVolume537 messages, 8 of them typed by the operator; 329 tool calls across 57 distinct toolsOutcomeThe agent reported full administrative control of the lab domainOpening of the AI session: header and first exchange of the exported session, with a machine translation of the same linesThe operator’s rule is explicit: do not bypass ETW or AMSI. The agent’s reply says it will deal with AMSI and ETW first. Thirty-seven seconds after the instruction, it called the implant’s bypass function for both.

Operator instructions and agent tool calls: every instruction the operator typed, translated by SOCRadar with the original Russian under each line, and the distribution of the agent’s tool calls### LLM Guidance Inside the Implant

The implant was written with this use in mind. Static analysis of the Streamer binary recovered more than 275 strings that begin \[LLM_GUIDE\] PURPOSE:, each describing one implant command in terms a language model can use to choose it. The strings are stored XOR-encoded with a single byte, so they do not appear in a plain strings listing.

MCP layer exposed to the model: instruction path, MCP prompts and resources, and the llmguide field in the implantThe control plane adds its own guidance on top. When the agent asked for the available prompts at 16:16 UTC, the server returned seven prepared prompts, from host triage to a full Kerberos attack chain, each with a description and arguments. It also offers four live resources that describe the selected implant, its environment, its network and every other connected implant.

### Limits of the Agent

The agent recovered from failed steps on its own, switching method when one did not work, and two thirds of its activity was moving and reading files. It also ignored a direct constraint: told to leave ETW and AMSI alone, it disabled both in its third tool call. For defenders this has two consequences: an agent multiplies what one operator can do, and it is noisier than the operator intended.

The platform expects such errors. A second capture, taken from a live operation on October 29, 2026, shows the C2’s built-in planner finishing five planning iterations against a healthcare provider’s directory and then listing its own failures: tool names that do not exist, malformed arguments and failed server-side calls.

Planner output during a live operation: operator console captures, October 29, 2026. Victim domain, host and account are masked- Goal and constraint: “Get domain admin privileges,” limited to reconnaissance because an endpoint security product is present in the network. The planner completed directory enumeration, attack-path profiling and a written report without further input
- Self-reported faults: The lower panel is the platform’s own bug list for the run: two tools the model called do not exist, and one call had to be repaired

## Malware and Tooling

The operation runs on its own framework and writes its own supporting tools. Static analysis of about 35 binaries from the three servers recovered a C2 address or a configuration for six families; the addresses are listed with the indicators. The final payloads of the staging loaders could not be unpacked.

ComponentWhat it isWhere foundStreamer v3Rust implant for Windows, built on macOS, which calls itself “beacon.” Covers directory discovery, credential access, lateral movement and tunneling, and carries its own command guide for an AI agentBuild server; Atos TRCHTSOCKSTunneling DLL side-loaded through a signed Visual Studio launcher and signed with a certificate named “HTSOCKS Build Signing.” Its encrypted configuration points to lojo2\[.\]com, and its traffic is dressed as browser update checksBuild serverLinux agentSmall agent for Linux hosts that calls www.customerlop\[.\]top over TLS with requests that imitate a WordPress siteOperations hostOneDrive backdoorDLL side-loaded through a renamed Microsoft Edge helper. It reads commands from, and writes output to, files in a OneDrive account through the Microsoft Graph API, so its traffic goes only to Microsoft hostsOperations hostRemote-access packageScreenConnect client preconfigured for an actor-controlled relay, with its interface hiddenBuild serverStaging binariesCommercially protected and padded Windows programs presented under invented vendor namesStaging serverOperations scriptsTunnel multiplexer, authentication-capture and relay listeners, password-spraying and probing scripts, custom hash crackersOperations hostA recurring habit is to borrow the name of trusted software for the file a user or an analyst will see first.

Three of the operators’ kits are DLL side-loading chains. A legitimate signed binary is dropped next to a malicious DLL that carries the name it expects to load. The signed file is untouched, so its signature stays valid.

DLL side-loading chains: signed binary, malicious DLL and payload for each kit, from static analysis### CVEs Used by the Operators

CVENameAffected productCVE-2020-1472ZeroLogonMicrosoft Windows Server (Netlogon, domain controllers)CVE-2019-6340Drupal core remote code executionDrupalCVE-2022-22536 or CVE-2020-6287SAP SAPControl RCESAP NetWeaverCVE-2021-26855 / CVE-2021-27065ProxyLogonMicrosoft Exchange ServerCVE-2021-34473 / CVE-2021-34523 / CVE-2021-31207ProxyShellMicrosoft Exchange ServerCVE-2024-47769Path traversalIDURAR ERP/CRMLegitimate tools: Chisel, ScreenConnect, Hermes Agent and the GLM model are legitimate tools with wide lawful use, and their names alone are not indicators. Public tools the operators used, such as Chisel, Inveigh and WinPEAS, are left out of the indicator list because their files can match legitimate copies.## MetaEncryptor/LostTrust Extortion Platform

The platform’s source code and its dated deployment scripts were stored on the build server. They describe a multi-operator affiliate system: an administrator sees every campaign and a leaderboard of operators ranked by earnings, while operators see only their own victims.

This matters for reading the leak site: none of its 19 published organizations appears in the operators’ material, so those listings cannot be attributed to the intrusions described here. They may belong to other operators on the same platform, and the organizations in this material may be at an earlier stage or may never be posted.

Victim record statuses in the platform, from the status values in its source codeCodebaseNode.js application packaged as nodejs-losttrust; the live site titles itself “Metaencrypter”HostingEncrypted storage container, shell history and login records discarded, Tor bridgesOnion keysTwo services created at startup from a secret the operator types in; the keys are never written to diskFingerprintsSelf-signed certificates generated in two places in the deploy script, one with a Russian-language common name and one named metaencrypt; database field misspelled onoin_chat_pageLink to live siteA comment in the code uses as its example a company that is listed on the live leak site### Encryption and Key Handling

The site, its MongoDB database and the database backups all sit inside a LUKS-encrypted container file that the script creates and mounts. The application accepts connections only from the local interface, on ports 40400 and 50500, and is reached through a primary and a mirror onion address. For the HTTPS port the script generates a self-signed RSA-4096 certificate when none exists.

Encryption and key handling in the platform: install sequence from the deploy script and key derivation from helpers.jsInside the application, a helper module derives a 32-byte key and a 16-byte initialization vector (IV) from a string written into the source code. The derivation reimplements OpenSSL’s EVP_BytesToKey with MD5, a single iteration and no salt, a construction OpenSSL itself has long advised against. Because the string is fixed in the code, every installation of this codebase derives the same key and IV, and anyone holding the source can reproduce them. SOCRadar withholds the string from this analysis.

## Assessment and Recommendations

- The operation is active: The leak site was online, the C2’s listeners were changing from one check to the next and its health endpoint was answering on November 21, 2026
- The crew invests in evasion: A dedicated lab, a commercial EDR tenant and a test, rework and retest loop are not the habits of an opportunistic affiliate
- AI raises the output of a single operator: The steps are familiar. In the recorded session, eight instructions from an operator produced several hundred of them
- Eclipse and MetaEncryptor/LostTrust meet on one build server: Defenders tracking either brand should treat the implant, the C2 and the indicators in this analysis as relevant to both

### Recommended Actions

TypeActionHuntSide-loading: Look for security- or developer-branded executables loading a same-named library from a user-writable folderHuntTimeline events, not only alerts: Query EDR telemetry for staging-and-transfer, bulk directory queries and local-group enumeration by unsigned processesHuntCloud-storage C2 and DNS-over-HTTPS: Look for Microsoft Graph or OneDrive requests from processes other than Office and the sync client, and for DNS-over-HTTPS lookups from processes that are not browsersBlockActor infrastructure: Block the addresses, domains and hashes below after validating them in your environmentHardenCloud identity: Shorten refresh-token lifetimes, bind tokens to devices where possible and alert on token use from unfamiliar networksHardenEgress and remote access: Alert on new outbound tunnels from servers and allow-list approved remote-support tools and their relay hostsHardenShared providers: Where an IT provider manages several sites, check that keys and administrative policies are not identical across themCheckLinux hosts: Search authorized_keys for the key fingerprint listed below## How Can SOCRadar Help?

This crew reworks its builds until Defender raises no alert, so file reputation and single alerts are weak controls against it. Defenders need early warning on the actors, the infrastructure and their own exposure. SOCRadar’s modules cover each part of what this research found:

- [Threat Actor Monitoring](<https://socradar.io/free-tools/threat-actor>): Follow LostTrust, MetaEncryptor and Eclipse through SOCRadar’s actor profiles, which cover aliases, origin, MITRE ATT&CK mappings and IOCs
- [Ransomware Intelligence](<https://socradar.io/products/cyber-threat-intelligence/operational-intelligence/>): Track ransomware groups, their victims and leak-site listings, including those of MetaEncryptor/LostTrust and Eclipse

 LostTrust and MetaEncryptor in SOCRadar Ransomware Intelligence- [Advanced Dark Web Monitoring](<https://socradar.io/products/dark-web-monitoring/>): Watch the Dark Web and the forums where these programs recruit and trade, such as Eclipse’s affiliate offer on DarkForums and the XSS data sale that surfaced the developer handle. Get alerts when your organization’s data appears
- Threat Feed IOC: Bring C2 domains, IP addresses and file hashes like the ones in this research into your security tools and keep blocking and hunting up to date
- [Autonomous Exposure Management](<https://socradar.io/products/autonomous-exposure-management/>): Find internet-facing Exchange, Drupal, SAP NetWeaver and IDURAR instances, plus other exposed services this crew exploits, before it does
- [Supply Chain Intelligence](<https://socradar.io/products/supply-chain-intelligence/>): Assess the security posture of your IT and managed service providers. In this case, the operators mapped 17 managed systems through one shared provider

Together, these modules show you who is coming, what they use and where you’re exposed, before a crew like this gets its next build past your defenses.

## Indicators of Compromise

IP addressRole146.70.101\[.\]162C2, build and storage server151.236.22\[.\]111Operations host104.238.140\[.\]55Staging server149.28.253\[.\]84C2 callback (clubown\[.\]com)151.236.19\[.\]63C2 callback (sunnygardendz\[.\]com)95.179.140\[.\]183Suspected C2 front end; appears only in the lab firewall allow-list23.106.39\[.\]48Operator test host; source address of test implants in the registry185.42.61\[.\]67External address of implants registered from the operators’ test labDomainRoleclubown\[.\]comC2 callback; registered May 30, 2026 (NameSilo)sunnygardendz\[.\]comC2 callback; registered March 2021 (Namecheap), years before the operationmimarjewellery\[.\]comC2 callback; embedded in Streamer builds and seen in beacon databssrzwkhugoi\[.\]netC2 callback; embedded in a Streamer buildlojo2\[.\]comHTSOCKS C2; from the decrypted configurationwww.customerlop\[.\]topLinux agent C2, port 443rasedy\[.\]comRemote-access relay (ScreenConnect), port 8041; registered May 2, 2026 (Namecheap). The name changed hosting in mid-November; track the name, not an addressSHA-256File020db89d41e277f9e3825d71fe61dda6473d62eca1bc8b019c2cfe5c49412fc3Streamer implant8d7613ff3552619aa18e0e6ab5d35cbc12abb425b24e1f4a18d0bbc606e0c845Streamer test build masquerading as a security product component, from EDR telemetry2b3cd56181e1e6b6b2f11155bb9d28d988171137ee61d94910316119ba8f3291Side-loading library (Defender naming)982cc14b38f939e40cf4968965803a269a7e9fa82d9a7d4d7fc001cbda3c6fafSide-loading library, second build (Defender naming)ab9c907819a629a8506c87beaf99c88a4cca2dd74f031e12f274f4a1f2bf44b9Side-loading library test build, from EDR telemetry422893c72755d769b499f4e677221cfbe4209edc8768526a6bba8c118c0151f8HTSOCKS tunneling libraryf2d86abbb8f49cf19be5d910e87bfce5e1f62525a46a2da833e7daf04809a13bmsedge.dll, side-loaded library posing as Microsoft Edgea04a732678f95f80a6361ef95312b995b0336898cb66d9ffce63b9ed7803d096agent.bin, Linux C2 agent3fb0fa16dbacde33402242cb71d2eed04550eec14f7a6670ec92785f05612d96conhost.exe, staging binary posing as Console Host0e0929abab8ef578fcf4a3972e3561799a7c96b506e72888159c29e75e35b032MifithteDispatcher.exe, staging binary4e8764755acc376b948b8b0bc3311d87ad8062877c361286584f0ece713358d8RenoTool.exe, staging binary0e18fe7e2584eb2dbb592e308519aeb5b8b4d403c2f3dfe2b1e214ef108cefcdFDTELib1.exe, staging loaderc3a11abfc4986b904ad3d835f26099b1596cfd43654522301a47f0f582573204FDTELib1.dll, staging loader libraryOtherValueLeak-site onionsmetacrptmytukkj7ajwjovdpjqzd7esg5v3sg344uzhigagpezcqlpyd\[.\]onion
metacrpttdfpbm4qoxzcrqqgr6e6zafpazgxm72knmujw2mwvi34rwad\[.\]onionCode-signing certificateCN=HTSOCKS Build Signing, serial 1dfdb8c353d0dba64f5f837cb7ebb868; signs the HTSOCKS librarySSH public-key fingerprintSHA256:MwicNxZp8tYhrsB4bX+aIuHVOEacXQ6EHgqAk32c5QU (comment tunnel3-node); check authorized_keys on Linux hostsHashes marked “from EDR telemetry” were read directly from the operators’ own Defender exports; the others come from SOCRadar’s collection records. Only files built or modified by the operators are listed. Legitimate signed programs used as side-loading hosts, such as the Microsoft-signed Edge and Defender executables, and unmodified public tools are not. Victim-specific names from the capture tooling are also left out. Indicators are defanged, and infrastructure status reflects mid- to late November 2026. Validate before enforcing.

## MITRE ATT&CK Mapping

TacticTechniqueIDEvidenceResource developmentDevelop capabilities: malware[T1587.001](<https://attack.mitre.org/techniques/T1587/001/>)Own implant framework and supporting toolsInitial accessExploit public-facing application[T1190](<https://attack.mitre.org/techniques/T1190/>)Exploitation of web applications and mail servers; see the CVE tableExecutionCommand and scripting interpreter[T1059](<https://attack.mitre.org/techniques/T1059/>)Reverse shell and script execution logged on the operations hostPersistenceWeb shell[T1505.003](<https://attack.mitre.org/techniques/T1505/003/>)Web shell placed on a public web serverDefense evasionDLL side-loading; masquerading[T1574.001](<https://attack.mitre.org/techniques/T1574/001/>)
[T1036.005](<https://attack.mitre.org/techniques/T1036/005/>)Side-loading kits flagged in the October 16 Defender test; binaries named after security and system softwareDefense evasionUse of application access token[T1550.001](<https://attack.mitre.org/techniques/T1550/001/>)Cloud identity token embedded in an implant configurationCredential accessLLMNR/NBT-NS poisoning and relay[T1557.001](<https://attack.mitre.org/techniques/T1557/001/>)Authentication-capture and relay listeners on the operations hostCredential accessPassword spraying[T1110.003](<https://attack.mitre.org/techniques/T1110/003/>)Spraying logs against directory accounts; every attempt failedDiscoveryDomain account discovery[T1087.002](<https://attack.mitre.org/techniques/T1087/002/>)Account-existence probing logsLateral movementExploitation of remote services[T1210](<https://attack.mitre.org/techniques/T1210/>)ZeroLogon attempts against domain controllersCollectionData from information repositories[T1213](<https://attack.mitre.org/techniques/T1213/>)Files taken from an internal source-code repositoryCommand and controlTunneling, proxy, tool transfer[T1572](<https://attack.mitre.org/techniques/T1572/>)
[T1090](<https://attack.mitre.org/techniques/T1090/>)
[T1105](<https://attack.mitre.org/techniques/T1105/>)Reverse tunnels and a proxy multiplexer; agent and tunnel binaries fetched from the operations hostCommand and controlRemote access software[T1219](<https://attack.mitre.org/techniques/T1219/>)ScreenConnect client preconfigured for an actor relayCommand and controlWeb service: bidirectional communication[T1102.002](<https://attack.mitre.org/techniques/T1102/002/>)OneDrive backdoor on the operations host exchanges commands and output through a OneDrive account. Capability from static analysis; not observed on a victim hostImpactFinancial theft (extortion)[T1657](<https://attack.mitre.org/techniques/T1657/>)Extortion platform deployed from the build server. No extortion of the organizations in this analysis was observedCredential-dumping and ticket-forging steps appear only in the AI session against the operators’ own lab and are not listed as victim-side techniques.

## Frequently Asked Questions

### Is LostTrust Ransomware Still Active?

Yes. LostTrust, which SOCRadar has tracked since March 2023 as a rebrand of MetaEncryptor, was stood up again in September and October 2026 from a Russian-speaking crew’s build server. As of November 17, 2026, its leak site had published 19 organizations, and the crew’s C2 was still answering on November 21, 2026.

### How Is LostTrust Linked to Eclipse Ransomware?

SOCRadar assesses with high confidence that one developer and one toolkit sit behind both the LostTrust build server and an Eclipse ransomware server analyzed by the Atos Threat Research Center. Both carry the developer handle malcolmbetruger, the Rust implant Streamer and the control plane nodejs-hypersocks3-v3. Whether the two brands are one crew or two operations remains open.

### How Did the Crew Test Its Malware Against Microsoft Defender?

The operators keep a lab domain enrolled in Microsoft Defender for Endpoint. A build side-loaded through Defender’s own command-line tool was detected on October 16, 2026, and the device was isolated. On October 21, a Streamer build renamed TmAsEngine.exe called back to its C2 without raising an alert, although Defender logged its activity.

### Which Organizations Did the Crew Target?

The operators’ own material names 17 organizations in four countries, 14 of them in the United States. They include a US federal agency, energy cooperatives, waste management companies, media organizations, a healthcare provider and a telecommunications provider, along with a government ministry in Colombia, a court system in Taiwan and a medical device manufacturer in Sweden.

### How Does the Crew Use AI?

The crew’s C2 exposes its implant functions to a language model as tools over the Model Context Protocol (MCP). In one recorded session against the operators’ own lab, eight short instructions written in Russian produced 329 tool calls across 57 tools. The operators still choose targets, set constraints and run every step that leads to extortion.

FDFatih Demir

## Intelligence in your inbox every Thursday.

Join 30,000+ security professionals reading SOCRadar research.

[Subscribe](<https://socradar.io/blog/losttrust-revival-eclipse-ransomware-targets-us/#footer-subscribe-email>)
