# Access granted: Backstage at an ARTEX financial campaign

Agentic offensive framework used to compromise more than 100 targeted organizations within approximately one month[Threat Research](<https://www.sophos.com/en-us/blog/category/threat-research>)[ARTEX](<https://www.sophos.com/en-us/blog/tag/artex>)[Agentic AI](<https://www.sophos.com/en-us/blog/tag/agentic-ai>)[AI](<https://www.sophos.com/en-us/blog/tag/ai>)In November 2026, Counter Threat Unit™ (CTU) researchers identified an internet-facing server exposing operational data from an active intrusion campaign involving an agentic offensive framework (AOF) known as ARTEX. Given a target domain, ARTEX can perform subdomain discovery, resolve infrastructure, fingerprint ports and services, match known vulnerabilities, harvest credentials, and attempt exploitation up to remote code execution (RCE). The use of ARTEX allows threat actors to examine a greater proportion of an organization's external attack surface and to move from discovery to exploitation with limited human involvement.

The campaign involved approximately 100 organizations and as many as 16 intrusion tasks running concurrently between October 9 and November 11. Approximately 80% of the named targets operate in the financial sector, including a concentration of payment and banking organizations in Southeast Asia.

## The ARTEX framework

ARTEX is an agentic offensive framework, not a malware family. It directs LLM agents that run conventional reconnaissance and exploitation tools, log findings in a structured format, and produce per-target reports and inventories. The task data does not show the automated component deploying a custom implant or loader. The only persistence mechanism recorded against a target is an opportunistic web shell. The exposed host also contained an AdaptixC2 backdoor, indicating that the operators possessed conventional post-exploitation capabilities alongside ARTEX.

### Exposed infrastructure

The campaign data was exposed from a host at 85\[.\]202\[.\]161\[.\]25. Port 9999 on this host ran a Python SimpleHTTPServer, which publishes a browsable directory listing. Alongside the campaign data, the listing showed .X11-unix/, .ICE-unix/, and .font-unix/. These are standard contents of the /tmp directory on a Linux host, so the server was sharing the host's scratch directory. An operator almost certainly started an ad hoc web server there and left it running. Everything that had built up in /tmp was exposed: the task database, aggregated findings, per-target report directories, the operators' own administrative scripts, a private key, and a Windows backdoor.

Port 8888 on the same host served an OpenAI-compatible API exposing /v1/chat/completions, /v1/models, and /health endpoints. The service identified itself as "Azure AI Key Proxy" version 1.0.0, used Python 3.12 and aiohttp, and advertised DeepSeek-V4-Flash, GPT-4o-mini, and GPT-5-mini. The service described the /health endpoint as reporting "proxy health and key pool status," indicating that the gateway managed a pool of API credentials. Port 22 served SSH.

The operators' administrative scripts disclose the framework's server-side layout. ARTEX is installed under /opt/artex/, with separate trees for task data, agent session transcripts, logs, a modular "skills" subsystem, and a retest directory for revalidating previously reported findings. The orchestrator runs in a container and exposes an authenticated administrative REST API on the loopback interface at port 8787. Agent configuration parameters include a maximum turn count, a wall-clock run limit, a determination of whether web search and an interactive shell are available to the agent, and a maximum parallelism setting.

### A second operator-controlled host

CTU™ researchers identified a second host (45\[.\]249\[.\]89\[.\]172) that serves a dual role. Port 8888 on this host returned the same bespoke gateway fingerprint as the primary node: the same “Azure AI Key Proxy” service name and version, the same aiohttp stack, and the same three model list. The same host presents characteristics of a C2 team server, which is the central server the operators use to issue tasks and receive results from their implants. These characteristics include the following:

- Go-default “404 page not found” responses on ports 80, 443, 8443, and 9999 sharing an identical response body
- Self-signed TLS certificates with the common name “dc-https-443”
- Subject alternative names of localhost and 127\[.\]0\[.\]0\[.\]1
- A malformed SSH banner on port 54444 that differs from the host's genuine SSH service on port 22

### Post-exploitation capability

The exposed directory contained a 6 MB 64-bit Windows executable named msdtc.exe. This filename is associated with the Microsoft Distributed Transaction Coordinator (MSDTC) service. CTU researchers identified the executable as an AdaptixC2 backdoor. [AdaptixC2](<https://github.com/Adaptix-Framework/AdaptixC2>) is an open-source C2 framework. This executable was observed on victims’ systems, but “msdtc.exe” was changed to a randomly generated filename.

The binary is written in Go and was built from a locally modified source tree. Its retained dependency metadata reveals its capabilities: interactive pseudo-terminal handling for shell access, screen capture, Windows API access, and MessagePack serialization for C2 messaging. MessagePack traffic helps identify this family because several other commodity frameworks use JSON instead.

Neither this sample nor the AdaptixC2 family is referenced in the task database or the security findings data, so the exposed campaign records do not document its use against any target. Its association with the campaign rests on colocation and on the infrastructure link. It is possible that deployment of the final payload was conducted manually by operators rather than as part of the ARTEX tasking.

## Orchestration, autonomy, and scale

ARTEX uses the concept of a “task record,” which pairs a target with a natural-language goal, a prompt template, a status, timestamps, a running token count, a count of findings by severity, and two integers: the number of goals the system considers met and the total number set. These last two fields best illustrate the framework's autonomy — the operators defined what success looked like, and the system decided for itself when it had been achieved. Of the 124 task records that define at least one goal, 114 record every goal as met. Figure 1 summarizes the activity metrics recorded in the task database.

Figure 1: Screenshot of campaign activity metrics recorded in the exposed ARTEX task database

The token figures in Figure 1 are self-reported by the framework's counters and are not independently verified. Input tokens are the text sent to the model (e.g., the prompt, instructions, accumulated context), while output tokens are the text the model generates back. Cache tokens are a subset of the input: the portion of the prompt the provider had stored from a previous call and didn’t need to reprocess.

The financial cost of this consumption is unclear. The exposed data does not show the commercial terms under which the operators obtained model access, the gateway served at least three models with per-task failover, and the records do not attribute tokens to individual models. However, the figures reveal the operating style. Output tokens make up only around one percent of the total, which is typical of a long-running tool-calling loop that resubmits a large working context at every step.

To understand how much work ARTEX delegated to its agents, CTU researchers examined a file named worker_count.txt, which contains a single integer in 61 task-report directories. The values vary widely: the median is 46, the largest is 2,178, and the total across the 61 directories is 9,315. The exposed data does not define the field. Based on ARTEX’s planner-worker architecture, it likely records a cumulative measure of worker executions or sessions associated with each task, rather than the number of workers operating concurrently. The figures indicate substantial variation in recorded worker activity between tasks, with one task potentially triggering thousands of worker executions over its lifetime. Retries, reopened work, or other implementation details may contribute to the totals.

CTU researchers also examined the report directories to establish what the framework produced for its operators. The directories contain varying combinations of an asset inventory in CSV format, a credential inventory in JSON, and vulnerability and penetration test reports in Markdown; only four of the 61 contain every output type. The reports mix Chinese and English language and follow a stable structure that includes evidence chains, severity ratings, and remediation advice. These characteristics are consistent with ARTEX’s evidence and reporting architecture and indicate that this deployment produced structured outputs that could be used directly by its operators.

### Prompt templates and operator-imposed constraints

Task metadata is written in simplified Chinese. One recurring description reads 一站式全流程渗透模板-已添加铁律约束 ("one-stop full-process penetration template — iron law constraints added"), and a longer variant present in 108 of the 143 records enumerates the chain as domain entry, subdomain discovery, IP resolution, port fingerprinting, CVE matching, credential harvesting, and deep exploitation verification. Goals are phrased in blunt operational terms; for example, 拿下rce！进入内网 ("get RCE! enter the internal network"). Of the 143 records, 126 state remote code execution or CVE validation as an objective and 111 state internal-network access.

The phrase 铁律约束 ("iron law constraints") denotes behavioral guardrails injected into the model prompts and appears in 130 task records. The guardrails are prescriptive and, notably, largely restrictive. Recurring clauses prohibit scanning of unauthorized addresses and internet-wide scanning. They restrict database interaction to read-only queries and forbid installing backdoors or altering configuration. They also forbid restarting services or shutting down hosts. Request rates are kept low to avoid triggering web application firewalls. Finally, remote code execution must be demonstrated with harmless out-of-band proofs such as a unique DNS callback, rather than by executing meaningful commands. Sixty-four records instruct the agent to automatically exclude mainland-Chinese IP address ranges. Several of them reference a local allocation list at /etc/ispip.clang.cn/all_cn.txt.

## Targeting

After normalization, CTU researchers identified 103 distinct named target organizations; the true figure is probably marginally higher as the 143 task records contain 106 distinct non-empty values in the target-name field. An additional 25 records contain an empty name field and are identifiable only from their associated report directories, and a small number of values are duplicate variants or test entries. Figure 2 shows the sector distribution of the 103 identified target organizations.

Figure 2: Sector distribution of the 103 distinct named target organizations in the ARTEX task database

Of the named organizations, 80% are in the financial services sector and 75% are specifically digital-asset or payment platforms. The campaign was global in reach but regionally concentrated; at least 14 of the named organizations were headquartered in or primarily served Southeast Asian markets. At least seven Indonesian payment, e-wallet, and digital banking providers were affected, and other Southeast Asian targets were located in Thailand, Vietnam, the Philippines, and Malaysia. Other impacted regions included the Middle East, South Asia, and West Africa. The remaining organizations are predominantly international cryptocurrency, decentralized finance, and payments brands with no single national market. The inclusion of gaming and gambling organizations is likely due to that sector's use of payment intermediation and cryptocurrency rather than to specific targeting.

Task creation was steady, spread across 26 distinct days with a peak of 12 new targets in a single day. CTU researchers observed no clean separation into campaign phases; attacks against cryptocurrency, payments, banking, and gaming targets occurred in parallel, and several targets were revisited under new task records with revised prompt templates. The pattern is consistent with a continuously fed queue rather than with discrete, objective-driven waves. Three tasks were still running when the data was exposed.

## Tactics, techniques, and procedures

Table 1 summarizes the techniques that CTU researchers confirmed in the exposed dataset.

TechniqueMITRE ATT&CK® mappingObserved behaviorAsset discovery and fingerprinting[T1590](<https://attack.mitre.org/techniques/T1590/>), [T1595.001](<https://attack.mitre.org/techniques/T1595/001/>), [T1595.002](<https://attack.mitre.org/techniques/T1595/002/>), [T1595.003](<https://attack.mitre.org/techniques/T1595/003/>), [T1596.001](<https://attack.mitre.org/techniques/T1596/001/>), [T1596.003](<https://attack.mitre.org/techniques/T1596/003/>), [T1594](<https://attack.mitre.org/techniques/T1594/>)Large-scale subdomain enumeration from multiple data sources, certificate transparency and brute force; port and service fingerprinting; directory and cloud storage bucket enumeration; JavaScript retrieval and parsing for API endpoints and secretsSSRF-based internal enumeration[T1046](<https://attack.mitre.org/techniques/T1046/>), [T1190](<https://attack.mitre.org/techniques/T1190/>)A server-side request forgery sink in a public web application used to reach private address space, with open and closed internal ports distinguished by response latencyTime-based blind SQL injection[T1190](<https://attack.mitre.org/techniques/T1190/>)

Boolean and timing oracles against an unauthenticated API parameter, confirmed on Microsoft SQL Server using a WAITFOR DELAY constructDatabase privilege assessment[T1190](<https://attack.mitre.org/techniques/T1190/>), [T1069](<https://attack.mitre.org/techniques/T1069/>)IS_SRVROLEMEMBER queries used to establish that the application's database principal held server administrator rightsCommand execution via database[T1059.003](<https://attack.mitre.org/techniques/T1059/003/>), [T1059.004](<https://attack.mitre.org/techniques/T1059/004/>)xp_cmdshell used for operating-system command execution on Microsoft SQL Server; sys_exec and sys_eval user-defined functions used for the equivalent on an end-of-life MySQL instanceLateral movement via linked servers[T1021](<https://attack.mitre.org/techniques/T1021/>)

Microsoft SQL Server linked-server definitions abused to execute statements, including command execution, against a second database host across a trust the application already heldWeb shell persistence[T1505.003](<https://attack.mitre.org/techniques/T1505/003/>)

A minimal PHP command shell written into a network backup share mounted from a compromised database server, reachable if the share is served by a web serverCredential harvesting[T1552.001](<https://attack.mitre.org/techniques/T1552/001/>)

Connection strings and secrets recovered from the following: application configuration files, historical commits in exposed Git repositories, an exposed legacy database administration console, SSH credentials, and cloud provider and third-party API keysLegacy platform credential recovery[T1552.001](<https://attack.mitre.org/techniques/T1552/001/>), [T1078](<https://attack.mitre.org/techniques/T1078/>)Library members retrieved over FTP from an IBM AS/400 midrange system and decoded from EBCDIC (code page 037) to recover cloud service credentialsSession token forging and replay[T1552.001](<https://attack.mitre.org/techniques/T1552/001/>), [T1606](<https://attack.mitre.org/techniques/T1606/>), [T1550.001](<https://attack.mitre.org/techniques/T1550/001/>)Signing key for session tokens recovered from exposed application source and used to mint administrator and super-administrator tokens, which passed signature verification on replay but were rejected at a server-side authorization checkTable 1: Techniques confirmed in the exposed ARTEX operational data

### Discovery and exploitation chaining

The chaining between stages is where ARTEX's autonomy is most visible. In the best-evidenced case, a single continuously running task mapped more than 30 subdomains of one target, found an internet-facing integration API, and used a Boolean oracle to identify an injectable parameter. The use of a Boolean oracle means that ARTEX sent the application pairs of true and false test inputs, and based on different replies to each concluded that the parameter was passing input straight into a database query. The ability to identify injectable parameters and blindly interrogate them to elicit additional information is a strength of agentic frameworks like ARTEX. It then confirmed the backend product and privilege level, discovered an existing database trust relationship, and used this relationship to gain command execution on a second host, recording each intermediate result as a structured finding as it went. A separate branch of the same engagement progressed from an exposed administration console to credentials in its configuration file, then to command execution on an end-of-life database server via user-defined functions, and finally to a web shell staged in a mounted backup share. Figure 3 shows the attack chain from this example. All stages were chained by the framework without operator direction, and each step was conditioned on the previous result.

Figure 3: An attack chain used against a single target

Two points matter for defenders. First, the attacks exploited old, well-known weaknesses caused by poor configuration rather than new vulnerabilities. Examples include unsafe database queries, overprivileged database accounts, linked servers left in place after they were no longer needed, enabled operating system commands, a mid-2010s administration tool reachable on a flat internal network, and secrets stored in configuration files and commit history. Second, the campaign succeeded through breadth of coverage, not advanced skill. The prompt templates require the agent to fingerprint every reachable host, check each component it finds against several known CVEs, and record a reason for any asset it skips. Organizations that assume attackers will probe only the obvious entry points are poorly prepared for this approach.

### Limitations of available evidence

In almost every case, the recorded objective stops at proving remote code execution and reaching an internal network. The guardrails forbid destructive action and restrict database access to reads. CTU researchers found no evidence in the exposed data of typical cybercriminal activity such as bulk data exfiltration, ransomware deployment, destructive tooling, extortion communications, or cryptocurrency theft. The only persistence artifact recorded against a target in the task data is a single opportunistic web shell. However, the campaign produced an inventory of validated access paths, credentials, and internal network maps across approximately 100 organizations, and that inventory is directly usable by whoever has access to it. The exposure of the operators' server means it is also available to third parties. More importantly, the presence of a staged AdaptixC2 backdoor on the same host demonstrates that the operation had conventional interactive post-exploitation capabilities that the task records do not describe.

### Reliability of the framework's self-assessment

CTU researchers identified a clear case where the framework failed. One vulnerability finding is recorded as high severity for a workflow-automation platform at a digital-asset organization on the basis that the detected version was prior to the patched version. However, the version numbers were compared incorrectly. The detected version was in fact higher than the patched version, so the target was never in the affected range. The same finding's evidence shows the target correctly rejected all three bypass attempts the agent made, returning signature-verification failures and a metadata error. The false finding demonstrates that the framework can misinterpret version data and retain a conclusion contradicted by its own evidence.

## Attribution considerations

There is insufficient evidence to attribute this activity to a known threat group. The observable facts are limited and point in more than one direction. Language artifacts indicate the working language of the operators and the provenance of the tooling; they do not indicate affiliation, sponsorship, or nationality. The mainland China exclusion is consistent with operators managing domestic legal exposure, but it is equally consistent with a Chinese-developed security product shipping a default domestic-scope guard.

The targeted sectors and lack of monetization could indicate early-stage financially motivated attacks or economic intelligence collection. The use of a commodity C2 framework is also ambiguous, as both state-sponsored threat groups and cybercriminals use publicly available tooling.

CTU researchers considered three hypotheses:

1. The activity could represent state-sponsored espionage intended to map financial infrastructure and establish access for later use.
2. The activity could represent a financially motivated operation that is building an inventory of access for direct exploitation or resale.
3. The activity is an unauthorized research effort.

The operators' lack of operational security — demonstrated by a world-readable directory index exposing an entire campaign's data on the same host that runs the orchestrator and holds its administrative credentials — suggests that the activity was not conducted by a mature threat group or an authorized security testing firm. However, it is possible that the operators were just careless.

## Conclusion and recommendations

The exposed ARTEX-driven campaign data provides an unusually detailed view of an autonomous intrusion capability in operational use. ARTEX combined established techniques, including server-side request forgery, blind SQL injection, database-mediated command execution, linked-server lateral movement, web shells, and credential harvesting from configuration files and version-control history. A prompt-templated framework using commercial language models sustained activity against approximately 100 organizations for at least 5 weeks, targeted as many as 16 organizations in parallel, assessed task-completion criteria, and generated structured access inventories.

The automated framework was only one component of the operation. An AdaptixC2 backdoor staged on the exposed host and a second operator-controlled server combining model orchestration with C2 listeners indicate that the operators also possessed interactive post-exploitation capabilities. However, the task database does not show the backdoor being deployed against a target. ARTEX's self-assessment was also unreliable in at least one case, where an incorrect version comparison produced a high-severity vulnerability finding contradicted by the agent's own evidence.

CTU researchers assess with [high confidence](<https://www.sophos.com/en-us/about/counter-threat-unit/confidence-assessment>) that agentic offensive frameworks like ARTEX will become commonplace. They lower the skill and labor needed to probe an organization's full external attack surface, so thoroughness will no longer be limited by operator time. Defenders should expect the following:

- More persistent, wider reconnaissance. Forgotten development systems, abandoned subdomains, and third-party delegations will be tested as routinely as primary production services.
- Faster progression from discovery to access. Old configuration weaknesses will be found and chained within hours.
- SQL injection as a growing access vector. Disclosed CVEs can be patched, but the vast number of custom web applications worldwide offers a broad attack surface that agentic offensive frameworks are well suited to exploit.
- Little advantage from obscurity. Obscurity and "low-priority" asset status will offer less protection.

Organizations in the financial, payments, and digital-asset sectors should assume that agentic offensive frameworks can systematically examine infrequently reviewed assets and repeatedly test known exploitation paths. Organizations should prioritize securing web applications and enhancing database security, including privilege and audit configuration, egress visibility from application and database tiers, validation of server-side URL retrieval, and removal and rotation of secrets exposed in configuration files and repository history.

Database telemetry is particularly relevant to this activity because most confirmed escalation paths passed through a database. Defenders should monitor for activity associated with SQL attacks:

- Deliberate time-delay constructs in queries
- Server-role membership checks initiated by application service accounts
- Invocation or enablement of xp_cmdshell
- Creation of MySQL user-defined functions
- Statements executed through linked-server relationships

Organizations should disable these capabilities where they are not required, restrict application principals from server-administrator roles, and inventory and remove database trust relationships when the business integration that required them ends.

Defenders should also monitor outbound traffic from application and database tiers because ARTEX used out-of-band callbacks to confirm exploitation. Server-side features that retrieve user-supplied URLs should resolve and validate destinations against an allow list and should block access to loopback, link-local, and private address ranges unless explicitly required.

Additionally, organizations should identify and rotate exposed secrets stored in configuration files, repository history, and legacy administration consoles. External attack-surface management should include development and staging systems, abandoned subdomains, and third-party platform delegations because ARTEX systematically enumerated assets beyond primary production services.

## Countermeasures and indicators

The Taegis™ countermeasure listed in Table 2 detects activity associated with this threat.

NameTaegis GUIDAdaptixC2 Framework Communication - Outbound4f037d47-0548-455a-a298-a0a5940e6235Table 2: Taegis countermeasure for this threat

The following Sophos countermeasure also relates to the analyzed activity:

- ATK/AdaptixC2-U

The [ARTEX blog post](<https://www.sophos.com/en-us/blog/artex-attackers-apply-agentic-ai>) published on November 10 lists additional Sophos protections.

The threat indicators in Table 3 can be used to detect activity related to this threat. Note that IP addresses can be reallocated. The IP addresses may contain malicious content, so consider the risks before opening them in a browser.

IndicatorTypeContext85\[.\]202\[.\]161\[.\]25IP addressPrimary operational host in the ARTEX autonomous intrusion campaign; hosted the orchestrator, its LLM gateway and the exposed open directory45\[.\]249\[.\]89\[.\]172IP addressSecond ARTEX-associated host; served the same bespoke LLM gateway fingerprint on port 8888 alongside AdaptixC2 command and control listeners527b66e91b4b7d382fadffc6127e07b0c0543ef1c2d18ac0f16dfde9da8934d5SHA256 hashAdaptixC2 backdoor staged as msdtc.exe on the exposed ARTEX host; detected by Sophos as ATK/AdaptixC2-Uddffc01fd55a2139e3cf9820625f82d4070e586fSHA1 hashAdaptixC2 backdoor staged as msdtc.exe on the exposed ARTEX host46e6d7b5ed6f14b6d8d4de59d449e8d6MD5 hashAdaptixC2 backdoor staged as msdtc.exe on the exposed ARTEX hostTable 3: Indicators for this threatTable 3: Indicators for this threat

## About the Author(s)

[Sophos Counter Threat Unit Research Team

Sophos Counter Threat Unit™ (CTU) researchers are recognized authorities in the cybersecurity field, regularly contributing expert analysis to global media, publishing technical analyses for the security community, and presenting about emerging threats at leading security conferences. Backed by Sophos’ advanced security technologies and a broad network of intelligence contacts and partners, the CTU™ plays a critical role in identifying and tracking threat actors and analyzing anomalous activity, uncovering new attack techniques, threats, and major shifts in the threat landscape.](<https://www.sophos.com/author/sophos-counter-threat-unit-research-team>)
