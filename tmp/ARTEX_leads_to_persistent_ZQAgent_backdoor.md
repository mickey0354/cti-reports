[Maxime Thiebaut](<https://blog.nviso.eu/author/maxime-thiebaut/>)[Reverse Engineering](<https://blog.nviso.eu/category/reverse-engineering/>), [Respond](<https://blog.nviso.eu/category/respond/>)November 23, 2026November 23, 202610 MinutesOver the last few months, NVISO has responded to an increasing amount of intrusions leveraging adversary LLM tools such as ARTEX. Several industry peers have [corroborated](<https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks>)[1](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#74d88533-9690-4116-8f30-6009e258c8c6>) this increased activity, with LLM-driven tools excelling at exploitation and credential abuse. LLM-driven intrusions have to date maintained a relatively consistent attack-chain commonly permitting containment through the isolation of its initial-access vector and the subsequent extensive revocation of compromised and staged credentials.

Amplified by the speed and noise of LLMs, these intrusions are often experienced as smash-and-grab operations, rarely resulting in long-lasting footholds beyond collected and staged credentials. However, as part of a recent incident response engagement, NVISO observed ARTEX deploying ZQAgent, a new backdoor providing its operator with a long-lasting foothold within the target environment. The usage of a persistent backdoor by LLM-driven tools deviates from their current autonomous nature and is instead believed to be the result of operator-specific instructions.

The usage of LLMs is still [rarely observed](<https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/>)[2](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#506d94e7-f8ac-4eac-9a97-6c4cd7a2252d>) in traditional backdoor deployment operations, we see no reason that, over the near future, the usage of LLMs would not widely spread to these historically conventional operations.

## ZQAgent

ZQAgent, named through ARTEX artifacts, is a new stealthy backdoor providing adversaries with commonly desired capabilities such as arbitrary code execution, filesystem operations, network tunneling and more. NVISO observed ZQAgent’s deployment in Belgium, initially under `/tmp/zqa/systemd-timesyncd`, with [similar samples](<https://www.virustotal.com/gui/file/0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f>)[3](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#ecbe1818-79fd-4e82-be2d-18c4f4481ccc>),[4](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#abafcac1-744b-4b90-96e1-dac4325c494a>) reported from Taiwan. As part of our incident response activities, NVISO was able to confirm all known samples were configured to use `37.122.150\[.\]15` and `bloonspace\[.\]com` for command and control; We currently associate this infrastructure with FOG0003.

ZQAgent’s decrypted configuration.Network intelligence contributed by Team Cymru further suggests that FOG0003 likely deployed ZQAgent within Asia, affecting government and human-rights organizations.

### Runtime Evasion

To hinder detection, ZQAgent migrates itself in memory to a temporary anonymous file. This migration results in the apparent filename `/memfd:a (deleted)`, also observed in the earlier discussed public samples.

ZQAgent’s temporary anonymous file allocation.ZQAgent’s public samples, named “memfd:a (deleted)”.Once ZQAgent copied itself to the temporary anonymous file, the backdoor restarts as a detached process impersonating the [`dbus-daemon` utility](<https://linux.die.net/man/1/dbus-daemon>)[5](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#21228852-b6ba-441d-bdbf-33ccb117d6d7>).

ZQAgent’s command-line spoofing.ZQAgent’s command-line spoofing results in the following spoofed process, without being linked to the original executable.

```
/usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only
```

```
/usr/bin/dbus-daemon  --session  --address=systemd:  --nofork  --nopidfile  --systemd-activation  --syslog-only
```

Additional runtime evasion strategies include the dynamic encryption of configuration settings, only temporarily decrypted when evaluated, as well as the usage of multiple network encryption layers (e.g., ChaCha20 variants).

### Operator Capabilities

ZQAgent provides its operators with a wide variety of capabilities. The below operation codes constitute most of ZQAgent’s features.

CodesActions`0x04`, `0x08`Get and change the current working directory through `getcwd` and `chdir``0x0A`, `0x15`Update some of ZQAgent’s runtime configuration`0x0C`Move a file, similar to the usage of `cp``0x0E`List a directory’s content, similar to the usage of `ls``0x0F`List mounted filesystem types`0x11`Remove a file or directory, similar to the usage of `rm``0x12`Rename a file through `rename``0x16`Get the current user context, similar to the usage of `id``0x18`Read a file’s first 2048 bytes, conceptually similar to the usage of `head``0x1B`Create a directory through `mkdir``0x1C`Enable, disable or check [ZQAgent’s persistence](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#Persistence>)`0x25`, `0x26`, `0x27`Blocking TCP connection management (connecting, sending, closing)`0x29`Get an arbitrary process’ statistics through `/proc``0x2A`Terminate an arbitrary process through `kill``0x2B`Start a command as a managed process using `/bin/sh -c``0x2E`List all managed processes`0x2F`Terminate a managed process`0x34`Create a memory-only (i.e., `memfd`) managed process`0x3E`, `0x3F`, `0x40`, `0x41`, `0x42`, `0x43`, `0x45`, `0x46`Non-blocking TCP/UDP connection management (connecting, listening, sending, closing, …)`0x47`Allocate a new managed shell (i.e., `/bin/bash` or, if unavailable, `/bin/sh`)`0x48`Write to a managed shell’s standard inputZQAgent’s operation codes and associated capabilities.#### Persistence

ZQAgent’s persistence is twofold, leveraging both services and cron jobs while time-stomping all staged artifacts. When enabled, ZQAgent copies itself under an attacker-controlled name within any of the following paths:

- For `root`, under `/usr/lib/systemd/%s`
- For any other user, under `$HOME/.local/share/%s`  - If the `HOME` environment variable is not defined, under `/tmp/.local/share/%s`

ZQAgent subsequently creates the associates service, which references the above staged binary through the `ExecStart` statement. The service definition is staged at any of the following paths:

- For `root`, as `/etc/systemd/system/%s.service`
- For any other user, as `$HOME/.config/systemd/user/%s.service`  - If the `HOME` environment variable is not defined, as `/tmp/.config/systemd/user/%s.service`

The below snippet shows the differences between ZQAgent’s `root` and non-`root` service template.

```
 [Unit]
 Description=Device event journal daemon
-After=multi-user.target
+After=default.target

 [Service]
 Type=simple
 ExecStart=%s
 Restart=always
 RestartSec=30
 StandardOutput=null
 StandardError=null

 [Install]
-WantedBy=multi-user.target
+WantedBy=default.target
```

```
 [Unit]  Description=Device event journal daemon -After=multi-user.target +After=default.target   [Service]  Type=simple  ExecStart=%s  Restart=always  RestartSec=30  StandardOutput=null  StandardError=null   [Install] -WantedBy=multi-user.target +WantedBy=default.target
```

Once ZQAgent staged itself and the service definition, the backdoor enables the service through `systemctl`, using the `--user` flag if not running as `root`.

```
systemctl [--user] daemon-reload
systemctl [--user] enable %s.service
```

```
systemctl  [--user] daemon-reload systemctl  [--user] enable %s.service
```

When not running as `root`, ZQAgent ensures it can outlive regular user sessions by calling `[loginctl enable-linger](<https://man7.org/linux/man-pages/man1/loginctl.1.html>)`[6](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#0271c7ad-4077-4192-a045-d29f0018d7c2>).

Next to services, ZQAgent also deploys a cron job to achieve persistence. While `root` sessions deploy the following template under `/etc/cron.d/%s`, non-root sessions append the user’s existing cron definitions through the [`crontab` binary](<https://man7.org/linux/man-pages/man5/crontab.5.html>)[7](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#fa928da4-3141-4cf4-875a-13e0cf072d25>).

```
SHELL=/bin/sh
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
@reboot root %s >/dev/null 2>&1
```

```
SHELL = /bin/sh PATH = /usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin @reboot  root  %s  > /dev/null  2>&1
```

## Conclusions

Over the last few months, NVISO has responded to several LLM-driven intrusions. Compromises such as those achieved through ARTEX often exhibit relatively common attack-paths; Initial access is often gained through exploitation or compromised credentials while the rest of the attack-path consists of rapidly abusing both misconfigurations as well as lingering credentials. While LLMs do deploy custom artifacts, these are often intended at lowering the complexity of their lateral movement (e.g., internal web-shells, SSH credentials, …). The containment of these relatively-common attack-paths is often achieved by isolating the initial-access vector, providing responders with sufficient time to revoke compromised/staged credentials and cleaning-up remaining artifacts.

The recently observed deployment of novel backdoors during LLM-driven intrusions however raises concerns over the evolution of these LLM attack-paths. Historically conventional cyber-operations such as ransomware or espionage would drastically benefit from this approach; We see no reason that the usage of LLMs would not spread to these operations.

To date, ransomware remains a time-consuming activity for human operators, accentuated by slow initial access vectors as well as complex privilege escalation and lateral movement efforts. These time-consuming activities have often benefited mature organizations, providing them with sufficient time to contain and eradicate threats. For espionage, significant effort was historically required to identify and compromise specialized appliances. Recent trends however outline the increasing possibility that LLMs may further reduce the [time-to-ransom from hours](<https://www.huntress.com/cybersecurity-101/topic/time-to-ransom>)[8](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#f39d66ef-fb48-4358-86ba-851de4a8471c>) to minutes, while espionage campaigns will likely be able to scope wider attack-surfaces.

LLMs have over the last few months changed the balance of defensive cost imposition, and organizations have yet to react. These new cost-effective attacker capabilities will require organizations to aggressively harden their stance. Most notably, organizations will need to significantly harden their perimeters (e.g., increased segmentation, mandatory asset security telemetry, EASM, …) and drastically reduce response times. Historically frowned upon solutions such as automated asset isolation are back under consideration now that attacker speeds outpace human reaction.

## Indicators of Compromise

TypeIndicatorNoteIP`37.122.150\[.\]15`FOG0003 ZQAgent Command & ControlDomain`bloonspace\[.\]com`FOG0003 ZQAgent Command & ControlSHA256`c5d1358ece7dff7834507a29f59fdc35a1a2afa3045ae8d754fb497f6f999296`ZQAgentSHA256`0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f`ZQAgent (Public `03197`)SHA256`a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357`ZQAgent (Public `a49f4`)SHA1`f585e980a16e52b8da2d2328dc5688cb0a1dc5cd`ZQAgentSHA1`7e9fd6f02d35806af0b7447038322fdf0eed4318`ZQAgent (Public `03197`)SHA1`2cbeaed3a591219c0eca708b4cb9f4e249231b89`ZQAgent (Public `a49f4`)MD5`8211127a7bc385bc784822d22f69c426`ZQAgentMD5`e9a03f331f3d737a2dcf479a54b94fd7`ZQAgent (Public `03197`)MD5`97669d76529bc5efd4fa6506de13fb71`ZQAgent (Public `a49f4`)## YARA

```
rule FOG0003_ZQAgent_backdoor : FOG0003 ZQAgent TA0011 T1071 T1071_001 {
    meta:
        author      = "Maxime THIEBAUT (NVISO)"
        description = "Detects strings unique to the ZQAgent backdoor"
        url         = "https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/"
        sha256      = "0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f"
        sha256      = "a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357"
        created     = "2026-11-15"

    strings:
        $persist_unknown    = "unknown subcommand (1=install 2=remove 3=check)"
        $persist_ok_root    = "autostart installed (cron): %s -> %s (runs at boot, not started now)"
        $persist_invalid    = "invalid name (allowed: [A-Za-z0-9_.@-], without .service suffix)"
        $persist_remove     = "autostart removed: %s (unit %s, binary %s, cron %s)"
        $cnc_header         = "%s %s HTTP/1.1\r\n%sUser-Agent: %s\r\nAccept: */*\r\nConnection: close\r\n%.*sContent-Length: %lu\r\n\r\n"
        $process_spoof      = "\x00/usr/bin/dbus-daemon\x00--session\x00--address=systemd:\x00--nofork\x00--nopidfile\x00--systemd-activation\x00--syslog-only\x00\x00"
        $override           = "\x00AX_SELF_PATH\x00"
        $template_user      = "[Unit]\nDescription=Device event journal daemon\nAfter=default.target\n\n[Service]\nType=simple\nExecStart=%s"
        $template_root      = "[Unit]\nDescription=Device event journal daemon\nAfter=multi-user.target\n\n[Service]\nType=simple\nExecStart=%s"
        $cron               = "SHELL=/bin/sh\nPATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin\n@reboot root %s >/dev/null 2>&1\n"

    condition:
        filesize < 10MB and uint32(0) == 0x464c457f and any of them
}

rule FOG0003_ZQAgent_persistence_service : FOG0003 ZQAgent TA0003 T1543 T1543_002 {
    meta:
        author      = "Maxime THIEBAUT (NVISO)"
        description = "Detects the ZQAgent backdoor's persistence service"
        url         = "https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/"
        sha256      = "0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f"
        sha256      = "a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357"
        created     = "2026-11-14"

    strings:
        $head_user  = "[Unit]\nDescription=Device event journal daemon\nAfter=default.target\n\n[Service]\nType=simple\nExecStart="
        $head_root  = "[Unit]\nDescription=Device event journal daemon\nAfter=multi-user.target\n\n[Service]\nType=simple\nExecStart="
        $tail       = "\nRestart=always\nRestartSec=30\nStandardOutput=null\nStandardError=null\n\n[Install]\nWantedBy=default.target\n"

    condition:
        filesize < 5KB and any of ($head_*) at 0 and $tail
}

rule FOG0003_ZQAgent_persistence_cron_root : FOG0003 ZQAgent TA0003 T1053 T1053_003 {
    meta:
        author      = "Maxime THIEBAUT (NVISO)"
        description = "Detects the ZQAgent backdoor's persistence cron job"
        url         = "https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/"
        sha256      = "0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f"
        sha256      = "a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357"
        created     = "2026-11-14"

    strings:
        $head = "SHELL=/bin/sh\nPATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin\n@reboot root "
        $tail = " >/dev/null 2>&1\n"

    condition:
        filesize < 5KB and $head at 0 and $tail
}
```

```
rule  FOG0003_ZQAgent_backdoor  :  FOG0003  ZQAgent  TA0011  T1071  T1071_001  {  meta:  author  =  "Maxime THIEBAUT (NVISO)"  description  =  "Detects strings unique to the ZQAgent backdoor"  url  =  "https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/"  sha256  =  "0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f"  sha256  =  "a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357"  created  =  "2026-11-15"   strings:         $persist_unknown     =  "unknown subcommand (1=install 2=remove 3=check)"         $persist_ok_root     =  "autostart installed (cron): %s -> %s (runs at boot, not started now)"         $persist_invalid     =  "invalid name (allowed: [A-Za-z0-9_.@-], without .service suffix)"         $persist_remove      =  "autostart removed: %s (unit %s, binary %s, cron %s)"         $cnc_header          =  "%s %s HTTP/1.1\r\n%sUser-Agent: %s\r\nAccept: */*\r\nConnection: close\r\n%.*sContent-Length: %lu\r\n\r\n"         $process_spoof       =  "\x00/usr/bin/dbus-daemon\x00--session\x00--address=systemd:\x00--nofork\x00--nopidfile\x00--systemd-activation\x00--syslog-only\x00\x00"         $override            =  "\x00AX_SELF_PATH\x00"         $template_user       =  "[Unit]\nDescription=Device event journal daemon\nAfter=default.target\n\n[Service]\nType=simple\nExecStart=%s"         $template_root       =  "[Unit]\nDescription=Device event journal daemon\nAfter=multi-user.target\n\n[Service]\nType=simple\nExecStart=%s"         $cron                =  "SHELL=/bin/sh\nPATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin\n@reboot root %s >/dev/null 2>&1\n"   condition:  filesize  <  10 MB  and  uint32 ( 0 )  ==  0x464c457f  and  any  of  them }  rule  FOG0003_ZQAgent_persistence_service  :  FOG0003  ZQAgent  TA0003  T1543  T1543_002  {  meta:  author  =  "Maxime THIEBAUT (NVISO)"  description  =  "Detects the ZQAgent backdoor's persistence service"  url  =  "https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/"  sha256  =  "0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f"  sha256  =  "a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357"  created  =  "2026-11-14"   strings:         $head_user   =  "[Unit]\nDescription=Device event journal daemon\nAfter=default.target\n\n[Service]\nType=simple\nExecStart="         $head_root   =  "[Unit]\nDescription=Device event journal daemon\nAfter=multi-user.target\n\n[Service]\nType=simple\nExecStart="         $tail        =  "\nRestart=always\nRestartSec=30\nStandardOutput=null\nStandardError=null\n\n[Install]\nWantedBy=default.target\n"   condition:  filesize  <  5 KB  and  any  of  ($head_*) at 0 and $tail }  rule  FOG0003_ZQAgent_persistence_cron_root  :  FOG0003  ZQAgent  TA0003  T1053  T1053_003  {  meta:  author  =  "Maxime THIEBAUT (NVISO)"  description  =  "Detects the ZQAgent backdoor's persistence cron job"  url  =  "https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/"  sha256  =  "0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f"  sha256  =  "a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357"  created  =  "2026-11-14"   strings:         $head  =  "SHELL=/bin/sh\nPATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin\n@reboot root "         $tail  =  " >/dev/null 2>&1\n"   condition:  filesize  <  5 KB  and  $head  at  0  and  $tail }
```

## References

1. [https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks](<https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#74d88533-9690-4116-8f30-6009e258c8c6-link>)
2. [https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/](<https://www.crowdstrike.com/en-us/blog/vapor-panda-uses-artex-to-scale-global-campaign/>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#506d94e7-f8ac-4eac-9a97-6c4cd7a2252d-link>)
3. [https://www.virustotal.com/gui/file/0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f](<https://www.virustotal.com/gui/file/0319739869e1aadb2d598152a0290215c057c8364257f3a84a42164cf863019f>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#ecbe1818-79fd-4e82-be2d-18c4f4481ccc-link>)
4. [https://www.virustotal.com/gui/file/a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357](<https://www.virustotal.com/gui/file/a49f43d0ae373cb35df2cb7a5542bc58234764dad15a628d28a5c67fc6834357>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#abafcac1-744b-4b90-96e1-dac4325c494a-link>)
5. [https://linux.die.net/man/1/dbus-daemon](<https://linux.die.net/man/1/dbus-daemon>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#21228852-b6ba-441d-bdbf-33ccb117d6d7-link>)
6. [https://man7.org/linux/man-pages/man1/loginctl.1.html](<https://man7.org/linux/man-pages/man1/loginctl.1.html>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#0271c7ad-4077-4192-a045-d29f0018d7c2-link>)
7. [https://man7.org/linux/man-pages/man5/crontab.5.html](<https://man7.org/linux/man-pages/man5/crontab.5.html>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#fa928da4-3141-4cf4-875a-13e0cf072d25-link>)
8. [https://www.huntress.com/cybersecurity-101/topic/time-to-ransom](<https://www.huntress.com/cybersecurity-101/topic/time-to-ransom>)[↩︎](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/#f39d66ef-fb48-4358-86ba-851de4a8471c-link>)

Maxime Thiebaut Incident Response & Threat Researcher Expert within NVISO CSIRT. He spends most of his time performing defensive research and responding to intrusions. Previously, Maxime worked on the SANS SEC699 course. Besides his coding capabilities, Maxime enjoys reverse engineering samples observed in the wild.

- [ARTEX leads to persistent ZQAgent backdoorNovember 23, 2026](<https://blog.nviso.eu/2026/11/23/artex-fog0003-zqagent-backdoor/>)
- [ARTEX führt zu einer dauerhaften ZQAgent-BackdoorNovember 23, 2026](<https://blog.nviso.eu/2026/11/23/https-blog-nviso-eu-2026-11-20-artex-fog0003-zqagent-backdoor-de/>)
- [You name it, VMware elevates it (CVE-2025-41244)September 29, 2025](<https://blog.nviso.eu/2025/09/29/you-name-it-vmware-elevates-it-cve-2025-41244/>)
- [Hunting Chromium NotificationsSeptember 6, 2024](<https://blog.nviso.eu/2024/09/06/hunting-chromium-notifications/>)
- [MEGAsync Forensics and Intrusion AttributionSeptember 4, 2024](<https://blog.nviso.eu/2024/09/04/megasync-forensics-and-intrusion-attribution/>)

PublishedNovember 23, 2026November 23, 2026
