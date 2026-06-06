# Threat Intelligence Reports

**Author:** Nikita Akimov (@andawakin)  
**Repository:** https://github.com/andawakin/threat-intelligence-reports  
**Scope:** Public-source defensive threat intelligence  
**TLP:** CLEAR

This repository contains structured public-source threat intelligence reports focused on adversary tradecraft, victimology, confidence assessment, ATT&CK mapping, and defensive recommendations.

## Reports

| # | Report | Actor | Confidence |
|---:|---|---|---|
| 1 | [APT29 Cloud and Diplomatic Tradecraft Profile](reports/2026-06-apt29-cloud-diplomatic-tradecraft/report.md) | APT29 | Medium-High |
| 2 | [Volt Typhoon Living-off-the-Land Critical Infrastructure Profile](reports/2026-06-volt-typhoon-lotl-critical-infrastructure/report.md) | Volt Typhoon | Medium-High |
| 3 | [APT41 Dual Espionage and Cybercrime Tradecraft Profile](reports/2026-06-apt41-dual-espionage-cybercrime/report.md) | APT41 | Medium-High |
| 4 | [Lazarus Group Financial Theft and Espionage Profile](reports/2026-06-lazarus-group-financial-espionage-profile/report.md) | Lazarus Group | Medium-High |
| 5 | [Sandworm Destructive and ICS-Risk Profile](reports/2026-06-sandworm-destructive-ics-risk-profile/report.md) | Sandworm Team | Medium-High |
| 6 | [APT28 Military Intelligence Phishing and Credential Operations Profile](reports/2026-06-apt28-military-intelligence-phishing-profile/report.md) | APT28 | Medium-High |
| 7 | [Turla Long-Term Espionage and Stealth Tradecraft Profile](reports/2026-06-turla-long-term-espionage-profile/report.md) | Turla | Medium-High |
| 8 | [OilRig Middle East Espionage Tradecraft Profile](reports/2026-06-oilrig-middle-east-espionage-profile/report.md) | OilRig | Medium-High |
| 9 | [Kimsuky DPRK Social Engineering and Espionage Profile](reports/2026-06-kimsuky-dprk-social-engineering-profile/report.md) | Kimsuky | Medium-High |
| 10 | [APT33 Aviation and Energy Espionage Profile](reports/2026-06-apt33-aviation-energy-espionage-profile/report.md) | APT33 | Medium |

## Repository Structure

```text
reports/
  YYYY-MM-actor-profile/
    report.md
    sources.md
    iocs/iocs.csv
    data/techniques.csv
    attack-navigator/layer.json
docs/
  methodology.md
  confidence-rubric.md
  writing-guide.md
  report-review-checklist.md
templates/
  actor-profile-template.md
  ioc-template.csv
  techniques-template.csv
scripts/
  build_attack_layer.py
  validate_iocs.py
```

## ATT&CK Navigator Layers

Each report includes an ATT&CK Navigator layer in `attack-navigator/layer.json`.

| Score | Meaning |
|---:|---|
| 1 | Low confidence or limited reporting |
| 2 | Medium confidence or supported behavior |
| 3 | High confidence or central tradecraft |

## Analytic Standards

1. Separate facts, assessments, assumptions, and intelligence gaps.
2. Use confidence language consistently.
3. Prioritize TTPs and behavioral observables over stale indicators.
4. Keep the analysis defensive, source-based, and non-operational.

## Disclaimer

All content is based on public sources and is intended for defensive analysis. The repository does not include exploit instructions, weaponized code, or operational guidance that would enable misuse.
