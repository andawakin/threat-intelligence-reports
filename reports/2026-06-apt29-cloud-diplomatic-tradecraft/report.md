# APT29 Cloud and Diplomatic Tradecraft Profile

**Date:** 2026-06-06  
**Author:** Nikita Akimov (@andawakin)  
**Report type:** Threat Actor Profile  
**Actor:** APT29  
**Confidence:** Medium-High  
**TLP:** CLEAR  
**Repository:** https://github.com/andawakin/threat-intelligence-reports  
**Sources:** Public reporting only

---

## Executive Summary

- I assess APT29 as a high-priority espionage actor for organizations with diplomatic, government, research, and cloud identity exposure.
- The most defensible public-source themes are diplomatic phishing, cloud account abuse, mailbox collection, and OAuth or service-principal manipulation.
- I prioritize identity telemetry, email access logs, cloud audit events, and payload-delivery chains over short-lived network indicators.
- Overall confidence is medium-high because multiple public sources support the core tradecraft themes while campaign boundaries and vendor naming remain imperfect.

---

## Key Judgments

| Judgment | Confidence | Rationale |
|---|---|---|
| APT29 remains a persistent espionage threat to government and diplomatic targets. | High | This is supported by long-running MITRE, Mandiant, Microsoft, and government reporting. |
| Cloud identity abuse is a central defensive concern for this actor. | High | Public reporting highlights password spraying, OAuth abuse, valid accounts, and mailbox access. |
| Diplomatic phishing operations show adaptation in delivery and anti-analysis controls. | Medium | Mandiant reporting supports this theme, but exact delivery logic varies by campaign. |

---

## Actor Overview

| Field | Assessment |
|---|---|
| Primary motivation | Espionage |
| Public attribution | Public reporting associates this activity with Russia's SVR. |
| Common aliases | APT29, Cozy Bear, The Dukes, Midnight Blizzard, NOBELIUM, UNC2452 |
| Common targets | Government, diplomacy, policy, research, think tanks, and cloud-enabled enterprise environments. |
| Overall confidence | Medium-High |

---

## Alias Handling

I treat public threat actor names as analytical labels, not perfect identities. Different vendors may group, split, or rename activity clusters differently. I use aliases to connect public reporting, but I do not assume that every activity under every alias is identical unless the cited source explicitly supports that relationship.

---

## Intelligence Requirements

1. Which behaviors are most important for defenders to monitor?
2. Which ATT&CK techniques are central to the actor profile?
3. What evidence supports the assessment?
4. What uncertainty remains because the report uses public sources only?

---

## Background

This report summarizes public-source reporting on **APT29** and translates it into a defensive CTI format. I focus on behavior, victimology, confidence, and detection opportunities instead of treating the actor profile as a static list of malware names or indicators.

The goal is to make the actor's public tradecraft understandable, defensible, and operationally useful without overclaiming attribution or exposing offensive implementation details.

---

## Victimology and Targeting

| Category | Observation |
|---|---|
| Sectors / organizations | Government, diplomacy, policy, research, think tanks, and cloud-enabled enterprise environments. |
| Likely motivation | Espionage |
| Public attribution | Public reporting associates this activity with Russia's SVR. |
| Defensive implication | Prioritize actor-relevant TTP coverage, identity visibility, endpoint telemetry, and source-based hunting. |

---

## Tradecraft Analysis

### Initial Access

I assess initial access by reviewing public reporting on phishing, credential activity, exploitation, and exposed infrastructure. I avoid assuming a single initial access path across all campaigns because actor tradecraft changes over time.

### Execution and Persistence

I focus on behaviors defenders can observe: suspicious script execution, unusual service creation, legitimate tool abuse, signed binary misuse, web shell activity, or cloud identity changes. These behaviors are more durable than individual file hashes.

### Defense Evasion

I map defense evasion only where the behavior is supported by public reporting or clearly tied to the actor's published tradecraft. Generic evasion techniques are not treated as actor-specific evidence.

### Credential Access and Discovery

Credential and discovery activity often provides higher-fidelity hunting opportunities than malware names. I prioritize sequences that combine authentication anomalies, host discovery, privilege use, and collection behavior.

### Command and Control

I describe C2 at a defensive level: protocols, infrastructure patterns, proxying, cloud/CDN abuse, and logging opportunities. I do not include operational instructions.

### Collection, Exfiltration, and Impact

I distinguish collection-focused espionage from financial theft and destructive impact. This prevents the report from overstating actor intent when public evidence only supports part of the intrusion lifecycle.

---

## MITRE ATT&CK Mapping

| Tactic | Technique | ID | Evidence | Confidence |
|---|---|---|---|---|
| Credential Access | Password Spraying | T1110.003 | Low-and-slow password spraying is a recurring cloud-access concern. | High |
| Initial Access / Persistence | Valid Accounts: Cloud Accounts | T1078.004 | Cloud account abuse is central to the defensive model. | High |
| Persistence | Account Manipulation | T1098 | OAuth, service principal, and permission changes are high-value hunting targets. | High |
| Collection | Remote Email Collection | T1114.002 | Mailbox access and remote email collection are recurring public-source concerns. | High |
| Execution | Cloud API | T1059.009 | Cloud APIs such as Microsoft Graph are relevant to cloud operations. | Medium |
| Initial Access | Spearphishing Link | T1566.002 | Diplomatic phishing operations are documented in public reporting. | High |
| Defense Evasion | Obfuscated Files or Information | T1027 | Payload staging and anti-analysis controls support this mapping. | Medium |
| Command and Control | Web Protocols | T1071.001 | Web-based delivery and communications are recurring themes. | Medium |

ATT&CK Navigator layer: `attack-navigator/layer.json`.

---

## Indicators and Observables

See `iocs/iocs.csv`.

This file is an **IOC and observable table**. For mature APT reporting, not every useful item is an atomic domain, IP, or hash. Many high-value entries are behavioral observables, sequence indicators, or risk indicators. I mark those explicitly so they are not mistaken for actor-unique indicators.

---

## Detection Opportunities

| Objective | Data source | Detection idea | ATT&CK |
|---|---|---|---|
| New OAuth application or service principal with mailbox or directory permissions | Identity / cloud logs | Hunt for `new_oauth_app_with_mail_permissions` as a source-based cloud observable and correlate with surrounding activity. | Source-specific mapping |
| Distributed failed sign-ins across many accounts followed by one or more successful logins | Identity / cloud logs | Hunt for `low_and_slow_password_spray` as a source-based identity observable and correlate with surrounding activity. | Source-specific mapping |
| Rare app or principal accessing mail via Graph/EWS at unusual volume | Identity / cloud logs | Hunt for `rare_graph_api_mail_access` as a source-based cloud observable and correlate with surrounding activity. | Source-specific mapping |

---

## Defensive Recommendations

1. Prioritize TTP-based detections over one-time indicator blocking.
2. Centralize identity, endpoint, DNS, proxy, VPN, email, and cloud audit logs.
3. Build correlation rules around sequences, not isolated commands.
4. Tune detections to the sector and victimology described in this report.
5. Review privileged accounts, service accounts, and cloud application permissions.
6. Use public indicators for enrichment and retrospective hunting, not as the only control.
7. Document assumptions and confidence when sharing findings.

---

## Intelligence Gaps

- Public reporting may not reflect the actor's current tooling.
- Vendor aliases may overlap but not map perfectly.
- Some techniques are campaign-specific and should not be generalized to all activity.
- Public indicators may be stale by the time the report is published.
- More confidence would require direct telemetry, incident data, or multiple independent confirmations.

---

## Analytic Confidence

Overall confidence: **Medium-High**.

I assign this confidence level based on source quality, corroboration, technique specificity, and uncertainty around public reporting boundaries. Actor-level assessments are usually more stable than campaign-level assumptions.

---

## Sources

See `sources.md`.
