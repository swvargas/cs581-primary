# W7 source register

Retrieval date: **2026-12-01 UTC / 2026-11-30 MST**. Printed page citations, not PDF viewer numbers.

## MITRE (2022)

Knerler, Parker, Zimmerman, *11 Strategies of a World-Class Cybersecurity Operations Center*.

- [MITRE publication/PDF](https://www.mitre.org/sites/default/files/2022-04/11-strategies-of-a-world-class-cybersecurity-operations-center.pdf). Search found this official source; direct Python request returned 403.
- Successfully downloaded identical-title MITRE publication from the [Western Australia government SOC mirror](https://soc.cyber.wa.gov.au/pdfs/11-strategies-of-a-world-class-cybersecurity-operations-center.pdf), extracted with `pdftotext -layout`. Do not describe the successful download as MITRE-hosted.
- Table 1, pp. 14–16: seven categories and functional areas. The capability-card definitions are **paraphrases** of the selected entries, not invented category definitions.
- Executive Summary pp. 1–2: system mission, authority, people/process/technology as an operating capability rather than a shopping list.
- §2.1 pp. 41–44: written authority and charter, countermeasures, artifacts and supporting responsibilities. A role proposal or inherited inference is not signed permission.
- §4.4 pp. 113–114: maintained SOPs, institutional knowledge, downed-feed and departure continuity.
- Strategy 5 pp. 125–150: evidence-qualified triage/analysis, response tradeoffs and tracking. Table 8 p. 141 supplies response action/effects model. §5.5 pp. 142–143 supplies findings metadata. §5.8 p. 148 addresses incident response and OT; §5.9 pp. 149–150 is the recap. Analytic bias and unsupported action matter to our prior-tenure referral.
- §7.7 pp. 231–234: OT availability, operating baselines, physical security correlation, passive-versus-active monitoring. We used file/journal reads and one bounded own-system diagnostic, not live attack replay.
- §10.3 pp. 308–315: feed health and latency, response/operational metrics, percentile/median and quality caveats. Our targets are **design proposals**, not MITRE mandates or achieved SLAs.

## Technical Specifications — live NRC PDF

[NUREG-1431 vol. 1 rev. 5.0](https://www.nrc.gov/docs/ML2125/ML21259A155.pdf), printed 3.7.15-1. Successful Python HTTPS GET, PDF text extracted locally. Exact section and full-PDF SHA-256 are preserved in [`evidence/20261201T0426Z/nureg1431-3.7.15.txt`](evidence/20261201T0426Z/nureg1431-3.7.15.txt).

LCO ≥23 ft over fuel top; applicability during irradiated-fuel movement; Condition A/A.1 suspend movement **immediately**; LCO 3.0.3 not applicable. Neither plant-at-power nor pump stoppage automatically enters this section. It is a public example, not proof of this plant's adopted specifications. No generic pool pump restoration deadline is inferred.

## Regulations — live eCFR retrieval

All three **successfully read through the webfetch tool** at these URLs, displaying Title 10 current through November 27, last amended November 25, 2026. Relevant text was inspected in the session, including all trigger, timing, notification and follow-up clauses used in the incident record.

- [10 CFR 50.72](https://www.ecfr.gov/current/title-10/section-50.72): (a)(3), (b)(1), (b)(2)(i)/(iv)/(xi), (b)(3)(ii)/(v)/(vi)/(xiii), (c).
- [10 CFR 73.77](https://www.ecfr.gov/current/title-10/section-73.77): (a)(1) one hour after discovery of adverse-impact attack; (a)(2) four-hour potential-impact/personnel-access/agency-notice branches; (a)(3) eight hours after receipt/collection of preplanning information; (b) 24-hour corrective-action recording; (c) notification/deduplication; (d) specified 60-day written follow-up and retention.
- [10 CFR 73.1200](https://www.ecfr.gov/current/title-10/section-73.1200): (a) 15-minute hostile-response/notice trigger; (c) one-hour significant facility events; (e) four-hour facility events; (g) eight-hour failures/tampering; (o) notification, (p) supplemental information, (s) avoiding duplicate communications. Current rule contains 2026 amendments and is used as retrieved, not an obsolete 73.71 citation.

**Important archive limitation:** separate urllib requests in `collect-evidence.py` returned HTTP-success **Federal Register Request Access** HTML for all three. Those `10cfr-*.html` artifacts are intentionally retained as failed-retrieval evidence and are **not copies of regulatory text**. Their equal hashes reflect the same access notice. A separate NRC HTML request also returned 403. No access controls were bypassed. Live regulatory-text success refers to webfetch, not these scripted files. Obtain a browser PDF/text export for a complete offline regulatory archive before final filing. eCFR is authoritative but unofficial; license applicability is an additional determination.

## Adversary basis

The built detection uses the existing [W2 TEMP.Veles profile](../week-02/adversary-profile.json): ICS T1692.001 unauthorized command messages, T0830 adversary-in-the-middle, T0872 indicator removal. Public technique application to SFPCM is an **inferred threat model**, not evidence TEMP.Veles attacked this plant. The assignment allows a W2-technique detection **or** a newly searched CISA advisory; we chose W2, so no invented current advisory/product applicability is needed.
