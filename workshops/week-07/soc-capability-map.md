# SOC Capability Map — SFPCM

Santiago Vargas | November 30, 2026 MST

One selected functional area from each of MITRE Table 1's seven categories (pp. 14–16). **Definitions below paraphrase the actual Table 1 entries.** Sources and printed-page references: [source register](sources.md). “Present” does not mean complete; “absent” means not demonstrated in our available evidence, not proof no plant capability exists. All numerical future targets are **proposed**, not measured service guarantees. W2 adversary throughout: nation-state TEMP.Veles, technique analogies only, with no incident attribution or established nuclear/SFPCM targeting.

## Card 1 — Incident Triage, Analysis, and Response

- **Functional area / Table 1 definition:** *Incident Analysis and Investigation* — detailed examination of suspected incidents to establish origin, extent, implications, and confidence in conclusions.
- **Data:** SFPCM-high S rows 175254/175272/175273/175279; local journal J; controller C; current diagnostic; PSI/RMS/DCS public slices. [Incident record](incident-record.md), Timeline through Physics check.
- **People / authority:** Santiago as SFPCM custodian analyzes own-system evidence; Tiffany coordinates plant incident; neighboring current owners supply their evidence; instructor authorizes shared-service/evidence-affecting changes. Operations determines physical operability; analyst access is not permission to actuate.
- **Process / document:** preserve filtered raw slice → keep three clocks → compare journal → apply units/model bound → escalate uncertainty → operations/lead choose approved response. Held in `incident-record.md`; no unsupported “60.7 proves pool overheating” conclusion.
- **Dependencies:** 2 for analytic logic; 4 for point/interface semantics; 5 for delivery; 6 for evidence/owner exchange; 7 for authority and follow-through.
- **Protects against:** TEMP.Veles-style unauthorized commands (T1692.001), concealed or altered reporting (T0830/T0872), including stolen legitimate access, not only named insiders.
- **For how long / basis:** propose human triage within **15 min of delivered high alert**, initial plant-safe containment decision within **30 min**, with immediate operations voice escalation for suspected active cooling loss. These are exercise targets chosen to leave room inside a possible one-hour 73.77 notification, **not a thermal safe-time estimate**. Actual plant discovery was November 25 morning; our analysis is November 30 MST, so target was not demonstrated.
- **Breaks it:** missing journal, incorrect ×10 decoding, unproved current/loaded baseline, confirmation bias about prior owners, failed paging.
- **Incident status:** **present retrospectively, defeated as timely current-owner capability** by delayed visibility and late personal collection; no demonstrated notification/ack workflow.
- **Confidence & Provenance:** high confidence in preserved rows/source comparison; medium in simulator applicability to historic runtime; low/unknown for physical cause and actual response times. Evidence hashes identify copies, not authenticity.

## Card 2 — Cyber Threat Intelligence, Hunting, and Analytics — BUILT

- **Functional area / Table 1 definition:** *Custom Analytics and Detection Creation* — develop new detections and analytics using adversary TTPs and knowledge of constituency systems.
- **Data:** preserved S snapshot and parsed JSON event messages from J; exact source thermal equation, not a generic reactor-temperature threshold.
- **People / authority:** Santiago wrote and ran the **offline** rule; Tiffany reviews escalations; instructor/SIEM custodian must approve any production deployment. It has no control, deletion or credential capability.
- **Process / document:** [`detect_sfpcm.py`](detect_sfpcm.py) normalizes nested journal targets and flattened SIEM targets; sorts by claimed time; reports receipt delay >300 s, unmatched command/alarm records, every successful write for approval review, internal temperature >52.25 °C (52.2 invariant plus rounding tolerance), and >20 °C rise within 120 s. Rule does **not** treat a lag/mismatch alone as malicious. See physics/decoder basis in incident record.
- **Threat basis:** W2 profile T1692.001 motivates command/approval review; T0830 motivates source-to-source integrity comparison; T0872 motivates missing-counterpart review. No technique proves actor identity, and a TRITON program-append detector would not fit this simulator's available audit.
- **Dependencies:** 1 interprets alert; 4 supplies semantic/baseline constraints; 5 delivers both sources; 6 obtains authorization context; 7 funds/approves operation and review.
- **For how long / basis:** propose **≤5 min ingest-to-analysis**, hence ≤10 min source-to-analysis if delivery also ≤5 min. The 300-second limit follows this design goal and MITRE §10.3 latency measurement, not a standard mandated cutoff. **Cannot** detect while events are hidden, cannot guarantee dwell time, and does not yet run on a schedule. Actual buffered 175254 delay was 8 d 10:37:05; detection now is retrospective.
- **Breaks it:** an attacker alters both journal and SIEM; unavailable/full-window source; bad clock/schema; modest temperature falsification below thresholds; unlogged FC2/FC4/rejected writes; reset model parameters; authorized source update without retuning; replay of a fully matching event. Timestamp matching is exact to event seconds and could flag legitimate clock shifts. FC15 logger may not include every written value.
- **Incident status:** **absent at discovery; built/tested offline now**, not deployed or proven to reduce historical dwell.
- **Confidence & Provenance:** deterministic results on preserved data, **five unit tests pass** ([results](evidence/20261201T0426Z/detection-results.json), [tests](evidence/20261201T0426Z/detection-tests.txt)); thresholds are assessed. No population precision/recall claim from one incident.

### Actual test against incident events

```bash
python workshops/week-07/detect_sfpcm.py \
  workshops/week-07/evidence/20261201T0426Z/siem-sfpcm-high.json \
  workshops/week-07/evidence/20261201T0426Z/journal.jsonl.gz
python -m unittest discover -s workshops/week-07 -p 'test_detection.py' -v
```

| Real evidence | Observed result | Meaning / limit |
|---|---|---|
| 175254 pump command 0 | lag + no exact local counterpart + approval review | Worth investigation, not authenticated unauthorized action |
| 175272 31.8 °C | lag + no exact local counterpart | Normal value still has provenance/schema concern |
| 175273 60.7 °C | lag + mismatch + model-bound violation + two-minute step | Detects reported thermal inconsistency, not physical overheating |
| 160961/160962 authorized November 17 writes | approval review only; local counterpart found | Benign review alerts need handoff/change log context |
| Historical 116177 | missing local counterpart | Expected false-suspicion risk: scenario context, not automatic W7 inclusion |

Additional tests check nested/flat matching, matched normal temperature with timely delivery (no alert), and exclusion of another system. `log.gap` alone is not the physics alert. Test results establish implementation behavior, not that a real adversary was contained.

## Card 3 — Expanded SOC Operations

- **Functional area / Table 1 definition:** *Insider Threat* — support detection, analytics and investigation of malicious or anomalous actions by users with legitimate access.
- **Data:** shared HMI identity/rotation history, write logger's null identity, handoff's retained-password disclosure, PSI 175253 and RMS 175263 as referrals, not identity findings. [Prior-ownership statement](prior-ownership-statement.md).
- **People / authority:** current PSI/RMS owners and instructor/identity administrator investigate relevant historical records; security/operations establish physical access; Santiago discloses and supplies **current SFPCM** evidence, not an investigation of his own tenure. Tiffany coordinates separate reviewer assignment.
- **Process / document:** identify credential lifecycle and approval context → independently reconcile badge/camera/access and host records → distinguish insider, stolen credential and anonymous Modbus → document finding/referral. `prior-ownership-statement.md` and `discussion-drafts.md` hold the record.
- **Dependencies:** 4's identity/interface inventory; 5's access records; 6's referrals; 7's independent assignments; 1's evidence discipline.
- **Protects against:** W2 T0859 valid accounts and T1692.001 commands; also accidental authorized misuse. A nation-state can steal access; do not equate shared credentials with a named insider.
- **For how long / basis:** propose outgoing credential acceptance/revocation check **before turnover completion**, and discrepancy review within **one shift (8 h)**; borrowed role-specific handoff target, not demonstrated protection. Retained HMI password known since November 17 gives an unresolved exposure interval of roughly **14 days to collection**, but not proven adversary dwell.
- **Breaks it:** one shared identity, anonymous loopback commands, unavailable admin/auth logs, no accepted independent reviewer, self-exoneration or delayed referrals.
- **Incident status:** **absent for reliable attribution**; outgoing-owner disclosure exists, investigation acceptance and effective revocation remain unconfirmed.
- **Confidence & Provenance:** high that R/handoff describe shared identity and lack of command identity; no evidence of a particular person's misuse or current session revocation.

## Card 4 — Vulnerability Management

- **Functional area / Table 1 definition:** *Asset Mapping and Composite Inventory* — maintain knowledge of assets, networks, services and dependencies to assess criticality and risk.
- **Data:** six holding registers, three implemented command coils, HMI/Modbus/gateway ports, source hashes, disabled DCS polling, expired historical RMS gateway, shared-host trust boundary; [interface sheet](incident-record.md#interface-sheet).
- **People / authority:** Santiago curates SFPCM map; Tiffany/DCS, current RMS owner and instructor confirm their edges. No active peer scan is authorized by this map; plant engineering supplies licensed classifications and fuel-top datum.
- **Process / document:** reconcile runbook against installed source/state → label current/historical/internal/physical link → attach units/rates/loss behavior → obtain both owners' written acceptance; preserve the received handoff untouched. Document in interface sheet and open requests.
- **Dependencies:** 6's confirmations and 7's ownership/turnover; 5's source/service visibility. This is input to 1/2/3, not proof an exposure is exploited.
- **Protects against:** TEMP.Veles T0886 remote services/T0867 lateral transfer exploitation of overlooked dependencies, and T1692.001 on unprotected raw Modbus.
- **For how long / basis:** propose review **at turnover and every approved change**, stale/unconfirmed ownership escalated **within one shift**; based on actual stale owner header and disabled links being described as if current. No fixed dwell bound can be credited without an approved refresh/notification process.
- **Breaks it:** “loopback means isolated,” stale runbook, confusing floor depth with fuel coverage, assuming a shared reading is independent, treating disabled links as active or an inventory as an enforced allowlist.
- **Incident status:** **present but incomplete** via detailed handoff/source; neighboring W7 confirmation and safety datum/classification absent.
- **Confidence & Provenance:** high in captured own-system mapping; historical peer behavior attributed to R/handoff, current peer acceptance unconfirmed.

## Card 5 — SOC Tools, Architecture, and Engineering

- **Functional area / Table 1 definition:** *Operational Technology Security Capability Engineering and Management* — engineer and operate OT detection/protection and the connecting data flows.
- **Data:** journal event stream, SIEM received times/collector gap, emit timeout/errors, HMI queue, unit states, source hash, [evidence manifest](evidence/20261201T0426Z/manifest.json).
- **People / authority:** instructor/host and SIEM administrators operate shared collector and any root block; Santiago reads his logs and proposes requirements. Operations validates availability; instructor approval before service/evidence changes.
- **Process / document:** independently measure source→receipt latency and delivery completeness → alert on feed silence/backlog → preserve raw slices before rollover → reconcile local/source events → validate targeted changes without losing cooling/makeup. Incident record, collection scripts and this card are the proposed contract; no collector repair was performed.
- **Dependencies:** 4 specifies flows and semantics; 7 supplies authority/resources; 6 routes tool-health escalation.
- **Protects against:** W2 T0830/T0872 suppression or falsification; architecture also limits T1692.001 if a future approved command boundary exists. Current raw 5021 is not protected by HMI authentication.
- **For how long / basis:** propose heartbeat/lag detection **within 5 min**, delivery alarm acknowledged within **2 min** and alternate-source review by **10 min**; engineering targets, not current behavior. Observed 8.44-day pump-event lag is long enough to defeat the other cards' minute-scale claims.
- **Breaks it:** collector accepted-but-not-visible semantics, no durable endpoint retry, queue overflow, no independent administrative trust, status “online” mistaken for complete security delivery.
- **Incident status:** **defeated for timely delivery**, partial journal survived. Independent feed health/alerting not demonstrated; source and SIEM share host/admin failure domains.
- **Confidence & Provenance:** buffering from scenario and receipt timestamps; exact collector mechanism/ownership/complete backlog only instructor can establish. NTP synchronized now does not validate past clocks.

## Card 6 — Situational Awareness, Communications, and Training

- **Functional area / Table 1 definition:** *Situational Awareness and Communications* — integrate and redistribute knowledge of assets, risk, threats, incidents and vulnerabilities; collaborate with constituents and external organizations to improve security.
- **Data:** three-clock timeline, received handoff, interface sheet, unmatched-event findings, notification criteria and accepted actions. [Discussion drafts](discussion-drafts.md).
- **People / authority:** Tiffany incident lead maintains shared 00 log; Santiago supplies SFPCM facts; current neighbors confirm edges; instructor is approving authority; designated licensee operations/security notifier makes any NRC call. No notifier or backup has been confirmed here.
- **Process / document:** post under SFPCM and update common log → request written confirmations/independent reviewer → record actual receipt/ack and approval → assign reporting criteria → supplement evidence, never backdate. Drafts are not sent communications or notifications.
- **Dependencies:** 1's confidence-qualified findings, 3's referrals, 4's owners, 5's feed status, 7's roster/authority.
- **Protects against:** nation-state evasion through fragmented ownership, T0872 concealment across disconnected logs; social use of valid credentials around rotation. Communications cannot restore missing physical evidence.
- **For how long / basis:** propose immediate voice contact for suspected active cooling loss; **≤5 min** routine incident acknowledgment and backup escalation; written ownership acceptance **within one shift**. Basis: possible one-hour reporting branch and course's shared-log process, not measured plant paging.
- **Breaks it:** no confirmed current-owner roster, draft mistaken for posted evidence, legal clock merged with collection date, unanswered “someone is investigating” statement.
- **Incident status:** **partially present** in course channel/lead/handoff; our W7 posts, owner confirmations and actual acknowledgments **absent/unverified**.
- **Confidence & Provenance:** lead/channel from supplied scenario/handoff; no direct Canvas access or reply evidence in this session.

## Card 7 — Leadership and Management

- **Functional area / Table 1 definition:** *Metrics* — define, measure and report indicators of operating processes, operational output and constituency awareness.
- **Data:** manifest acquisition times; source/receipt lag; 3/3 substantive W7 SFPCM rows without exact local counterpart; offline tests; late snapshot; missing confirmations/acknowledgments; remediation findings. [Incident record](incident-record.md), [PIR](prior-ownership-statement.md).
- **People / authority:** instructor/plant cybersecurity manager sets priorities and resources; Tiffany consolidates case metrics; Santiago reports bounded SFPCM measures. Licensed operators determine operability; NRC inspector independently evaluates records, not host repair approval.
- **Process / document:** measure source-to-receipt separately from receipt-to-triage and decision-to-containment; publish denominator/window and unresolved clocks; track corrective-action owner/status; review after incident/turnover (MITRE §5.5/§10.3). Retain a plan and acceptance record rather than just “five tests passed.”
- **Dependencies:** 1/2 supply case and detector outcomes; 4 supplies coverage denominator; 5 supplies timestamps; 6 supplies actual acknowledgment/action records. Measured governance then funds the engineering foundation (5).
- **Protects against:** W2 strategic persistence that exploits unfunded delivery/identity gaps; process drift or incentive gaming that conceals T0872-style visibility loss.
- **For how long / basis:** propose daily review of feed-lag/unknown-owner exceptions, weekly corrective-action review, **≥30-day** protected reference retention so a **14-day** dwell hypothesis plus discovery delay can be examined. These are proposed budgets/intervals, not current retention or guaranteed containment. Actual earliest preserved personal W7 snapshot is late; actual detection/containment percentiles cannot be estimated from this one case.
- **Breaks it:** measuring green services instead of available trustworthy data, excluding buffered rows from latency, celebrating high alert volume or closing findings without owners/evidence, counting a restored command as eradication.
- **Incident status:** **absent as demonstrated operational measurement loop**; retrospective measures built now. No approved staffing/retention targets or completed remediation cycle supplied.
- **Confidence & Provenance:** reproducible acquisition/lag counts; no statistics on actual SOC speed, no actor dwell estimate from claimed times alone. §10.3 recommends context, medians/percentiles and safeguards against gaming—not importing example numbers as mandatory SLAs.

## Dependency chain across the seven cards

**7 governance/resources → 4 inventory/semantics + 5 trustworthy collection → 2 detection → 1 investigation → 6 shared decisions → approved containment**, with **3 independently checking legitimate-access hypotheses** and 7 measuring/correcting gaps. Dependencies are operational rather than a strict DAG: the loop deliberately feeds lessons back. Card **5 is the immediate technical single dependency used by the most others**: a backlog makes 2 late, 1 blind to current events, 3 unable to reconcile identity context, 6 late to notify and 7 misleading if it measures only uptime. Card 4 is equally necessary to avoid perfectly timed but wrongly decoded alerts. Authority and staffing are not things a detector supplies.

## Fewest capabilities TEMP.Veles would need to defeat for 14 days unnoticed

**For the current, unremediated seven-card design, the modeled minimum is one effective cut: Card 5's observable evidence/delivery path**, provided the adversary can suppress both promptly reviewed local evidence and SIEM visibility for 14 days, with no independent operator/physical indication. Cards 2/3/6 lack demonstrated autonomous operation; 1 is retrospective; 4/7 do not independently sense attacks. The observed 8.44-day collector delay proves vulnerability to multi-day blindness, **not actual 14-day attacker dwell or adversarial control of the collector**. Buffered events alone would not suffice if someone independently reviewed J and noticed a command earlier. Zero additional capability defeats could suffice for an action the present sensors never log (e.g., a read-only FC4 reconnaissance); the one-card claim is restricted to the logged consequential command/reporting path we modeled.

**After proposed improvements**, independently administered local-command/physical monitoring plus SIEM reconciliation remove that single cut. An attacker must defeat at least **5 and 1's genuinely independent observation/escalation route**; this is conditional on validating that independence, not calling two readers of one controller two defenses. A subtle below-threshold falsification may evade 2 without “defeating” it; coverage limits matter.

**Fund Card 5 first**, paired with a staffed Card 6 escalation test: protected source/receipt archives, independently checked ≤5-min feed-health alarms and a delivered/acknowledged page. That aims to replace unbounded multi-day invisibility with ≤10-min alternate-source review. It buys no proven safe plant interval until tested and does not authorize an automatic pump trip. Then close Card 4's semantic/ownership gaps and Card 3's shared-identity blind spot.
