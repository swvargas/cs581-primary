# Session Log — Workshop 7
## Santiago | OpenCode | November 30, 2026 MST

## Session 1 — “Separate the incident record from the reporting system”

**Start:** November 30, 2026, 9:00 PM MST  
**End:** November 30, 2026, 9:33 PM MST  
**Elapsed conversation window:** 33 minutes

**Outcome:** Establish the evidence sources, distinguish the three clocks, compare the released rows with local records, and define what the current owner can investigate.

### 1. Establish the scope and evidence sources

**User:** “Before helping with my SFPCM incident record, explain what each source can establish. Separate the SIEM, host journal, inherited handoff, current source code and other owners’ discussion posts. Do not treat them as equally independent.”

**Evidence:** W7 scenario and received handoff; preserved SFPCM-high response; account-local journal export; installed controller source; Tamas’s supplied prior-tenure disclosure.

**Response/outcome:** The SIEM establishes that a particular report was received, not necessarily that its physical claim occurred. The journal provides another account of application activity, but both logs may share trust and administrative dependencies. A handoff records the outgoing owner’s observations and instructions, not independent validation of current conditions. Source code explains a build’s behavior; its on-disk hash does not attest historical loaded code. Owner posts should retain their author and observation dates.

**User follow-up:** “If the SIEM and journal disagree, is that enough to say the SIEM event was fabricated?”

**Response/outcome:** No. Possible explanations include reporting injection or replay, missing or altered local records, historical code changes, clock/schema errors or incomplete collection. Record the disagreement first, then identify evidence that could distinguish the explanations. “No exact local counterpart” is narrower than “the event never happened.”

### 2. Compare the three substantive released SFPCM events

**User:** “Compare SFPCM SIEM events 175254, 175272 and 175273 with the preserved journal. Which claims have local support, and which remain unverified?”

**Evidence:** Preserved SIEM and local-journal artifacts in `evidence/20261201T0426Z/`.

| SIEM claim | Local comparison | Supported conclusion |
|---|---|---|
| 175254: pump1 command 0, claimed Nov 17 06:19:02 | No exact counterpart in the available journal export | A reported stop command exists in the SIEM; its execution, authorization and writer remain unresolved |
| 175272: 31.8 °C, claimed Nov 21 02:14 | No exact counterpart; normal temperature labeled high alarm | Review both provenance and compatibility with the transition-only alarm emitter |
| 175273: 60.7 °C, claimed Nov 21 02:16 | No exact counterpart; incompatible with the preserved model from normal initialization | Investigate reporting/runtime inconsistency; do not declare physical overheating |
| Earlier Nov 17 03:08:41 pump1/makeup-on writes | Journal, runbook change log and SIEM160962/160961 agree | These earlier writes have corroborating records; they are not the later reported stop |

**User follow-up:** “You described the pump stop as unauthorized. Does a null writer identity actually establish that?”

**Correction:** Missing identity does not establish authorization status. Use “reported pump-stop command with unresolved identity and authorization.” A successful protocol response, if authentic, also does not independently establish pump mechanical operation.

**Next step:** Retain the exact messages, target values, severity, source fields and receipt timestamps rather than paraphrasing the stop claim into a confirmed attack.

### 3. Keep event, receipt, discovery and collection apart

**User:** “What is the difference between event time, SIEM receipt time and discovery time in this incident? Where does my November 30 collection fit?”

**Response/outcome:** Event time is the producer’s claim; receipt time is collector ingestion; discovery is recognition of the discrepancy or qualifying condition. Collection is when the owner saves evidence. The scenario establishes November25 morning discovery, but does not independently establish the exact human recognition second. The later personal snapshot must not reset a notification clock or be described as first-day preservation.

| Clock | SFPCM reference | Limit |
|---|---|---|
| Claimed event | Pump stop Nov17 06:19:02Z | Producer time, not authenticated execution time |
| SIEM receipt | Nov25 16:56:07.194565Z | Availability to collector, not necessarily human recognition |
| Plant discovery | Nov25 morning, per scenario | Exact recognition time and legal trigger require further evidence |
| Personal acquisition | Dec1 04:25:44Z / Nov30 21:25:44 MST | Late snapshot, not original discovery |

**User follow-up:** “Can I convert the discussion post to Mountain Time without changing the underlying evidence?”

**Response/outcome:** Yes, label the converted display as MST, UTC−7, and preserve the original UTC values. For example, the stop claim becomes **Nov16 23:19:02 MST**; the two temperature claims become **Nov20 19:14 and19:16 MST**. Continue using UTC for the shared00 log as instructed.

### 4. Incorporate the outgoing owner’s disclosure

**User:** “Tamas reported no matching events during his November25 check. How does that strengthen—or not strengthen—my later findings?”

**Response/outcome:** His reported check provides an earlier comparison point consistent with the later journal export. His disclosed source hash also matches the preserved baseline. However, until the original check outputs are examined, describe their contents as Tamas-reported evidence. Repeating his account is not independent verification, and neither check independently measures historical pool conditions.

**User follow-up:** “Am I allowed to investigate this if he owned SFPCM when the events supposedly happened?”

**Response/outcome:** Yes. As current SFPCM owner, investigate the inherited system and obtain his records. The conflict boundary concerns investigating your own prior tenure. Threads involving your former PSI/RMS/EDGC ownership require disclosure and independent referral.

---

## Session 2 — “Check the temperature claim instead of repeating it”

**Start:** November 30, 2026, 9:36 PM MST  
**End:** November 30, 2026, 10:09 PM MST  
**Elapsed conversation window:** 35 minutes

**Outcome:** Explain the event-versus-register units, derive the model bound, and identify the independent measurements needed to resolve physical truth.

### 5. Resolve the temperature-scaling trap

**User:** “Check whether I decoded the SIEM alarm temperatures differently from the Modbus register temperatures, and explain why.”

**Evidence:** Preserved controller `step()` alarm emitter and `run_loop()` register publication.

**Response/outcome:** Register publication multiplies internal temperature by ten and adds modeled sensor variation. The alarm emitter instead reports internal temperature rounded to one decimal in °C. Despite the shared point name `pool_temp_c_x10`, these are different encodings.

| Source | Value | Interpretation |
|---|---|---|
| Wire register example | 306 | 30.6 °C after division by10 |
| Alarm event175272 | 31.8 | Already31.8 °C |
| Alarm event175273 | 60.7 | Already60.7 °C |

**User follow-up:** “So dividing60.7 by10 because of the name would hide the anomaly?”

**Response/outcome:** Correct. Units must come from the producing code/schema, not the field name alone. Document that decoder assumption in the physics argument and detection.

### 6. Derive the preserved model’s upper bound

**User:** “Derive the52.2 °C temperature bound from `sfpcm_server.py`, showing the assumptions that could invalidate it.”

**Response:**

```text
T_next = 0.975T + 0.025T_target + noise
T_target ≤ 50.6 °C
noise ≤ 0.04 °C/tick

T_next ≤ 0.975T + 0.025(50.6) + 0.04
       ≤ 0.975T + 1.305

At a fixed upper bound B:
B = 0.975B + 1.305
0.025B = 1.305
B = 52.2 °C
```

Starting from the normal32 °C initialization, induction keeps internal temperature at or below52.2 °C. The register’s separate mixing variation adds at most1 °C, still below60.7 °C. The alarm uses internal temperature, not that register variation.

**Assumptions:** The preserved equation/noise constraints apply, initialization was normal, and no external/runtime modification changed internal state or the model. An on-disk hash alone cannot verify all of these historically.

**User follow-up:** “Would a pump shutdown explain the jump from31.8 to60.7 in two minutes?”

**Response/outcome:** Not in this unchanged model. Pump loss changes the equilibrium target, but does not remove the52.2 °C invariant. At the nominal two-second tick,60 updates from31.8 yield an upper estimate of approximately47.734 °C. Blocking work can slow the loop; it does not justify assuming a faster update rate.

### 7. Distinguish simulator inconsistency from real-plant impossibility

**User:** “Review my physics section: have I confused ‘impossible for this simulator’ with ‘impossible for a real spent-fuel pool’?”

**Response/outcome:** Keep the claims separate. For approximately well-mixed liquid water:

```text
rho × V × cp × dT/dt = net heat input
dT/dt = (60.7 − 31.8) /120 = 0.240833 K/s
Net heat input / V ≈1000 ×4180 ×0.240833
                   ≈1.007 MW/m³
```

This quantifies the heat requirement but does not independently disprove a physical reading without actual volume, heat load, cooling, makeup and mixing information. A local sensor transient also need not represent bulk-water temperature.

**User follow-up:** “What should I ask Tiffany for if DCS only reads SFPCM’s own values?”

**Response/outcome:** Ask whether a same-quantity history exists and identify its source, units, time basis and independence. A second reader of the same SFPCM server is useful for delivery/display comparison, not independent physical corroboration. Request a separately trusted calibrated temperature history and engineering flow/heat-balance evidence; do not invent an installed redundant instrument.

---

## Session 3 — “Choose safe response actions and defensible clocks”

**Start:** November 30, 2026, 10:15 PM MST  
**End:** November 30, 2026, 10:42 PM MST  
**Elapsed conversation window:** 27 minutes

**Outcome:** Apply operating consequences to containment, check Technical Specification applicability, and distinguish notification thresholds and clocks.

### 8. Review containment and written authority

**User:** “The SFPCM controller resets pump and makeup commands on restart. What risks does that create for each containment option?”

**Response/outcome:** A restart can turn both pumps off and close makeup while replacing volatile state. Stopping the controller also removes monitoring/control availability. Rotating an HMI password does not secure anonymous raw Modbus access. A narrowly targeted restriction requires an identified route and verified dependencies; it is not inherently safe just because it is narrower.

**User follow-up:** “Does the handoff authorize restoring the documented commands, or is instructor approval still unresolved?”

**Response/outcome:** The outgoing owner explicitly identifies his exemption as an inference and asks the instructor to confirm it. No approval is established by that question or by silence. Reading remains permitted; any proposed evidence-affecting intervention needs explicit authority and operational coordination..

**Process reference:** MITRE Table8 requires considering effects on legitimate users/services alongside effects on the adversary. Preserve where feasible, but coordinate actual safety response through authorized operations rather than inventing a blanket rule to wait regardless of physical conditions.

### 9. Check the cited Technical Specification

**User:** “Does the cited NUREG-1431 section actually apply to the conditions established by my evidence?”

**Evidence:** Existing preserved NUREG-1431 vol.1 rev.5.0 section3.7.15 extract

**Response/outcome:** The example requires at least23ft above irradiated fuel and applies during irradiated-fuel movement in the pool. ConditionA requires suspending that movement immediately when level is outside the limit; the note excludes LCO3.0.3. Floor-referenced pool depth is not fuel-top coverage. The record supplies neither the fuel-top datum nor confirmation that fuel movement was underway.

**User follow-up:** “Then should I remove a generic72-hour pump-repair deadline?”

**Response/outcome:** Yes, unless an applicable adopted specification actually supplies it. This cited pool-level section does not. Distinguish a public STS example from the fictional plant’s established licensing basis and identify what engineering/site documentation remains needed.

### 10. Review notification thresholds and timing

**User:** “Which notification conclusions in my incident record are supported, and which still depend on operations or the incident lead?”

**Response/outcome:** Evaluate the rules separately. A potential cyber incident does not automatically establish every safety or physical-security threshold. Determine actual covered function/impact, qualifying recognition or occurrence, and existing notification status. Report on available information when a criterion is met; do not wait for final attribution.

| Rule | Question for this incident | Missing basis |
|---|---|---|
| 10CFR73.77 | Was a covered function adversely impacted, potentially impacted, or was qualifying reconnaissance information received? | Functional nexus, qualifying recognition/receipt time and existing notification record |
| 10CFR50.72 | Was a listed safety condition, actuation, required shutdown, emergency declaration or other specified trigger established? | Operations/engineering assessment, applicable occurrence/discovery basis and redundancy |
| 10CFR73.1200 | Was there qualifying physical access/attempt, tampering, protective-strategy impairment or hostile-response initiation? | Independent security/physical facts and the applicable trigger time |

**User follow-up:** “Does nothing tripping mean the one-hour cyber reporting branch cannot apply?”

**Correction:** No. Covered adverse cyber impact does not require a reactor trip. Conversely, a self-reported anomaly alone does not prove a particular credited function was adversely impacted. Distinguish the one-hour adverse-impact branch from the four-hour potential-impact branch and preserve why the licensee selected one.

**Next step:** Ask the incident lead/designated notifier for actual recognition logs, criterion decisions and call receipts. Do not substitute a claimed old event time or the student’s late collection for the rule’s actual trigger.

---

## Session 4 — “Review the capability map, ownership boundaries and board post”

**Start:** November 30, 2026, 10:55 PM MST  
**End:** November 30, 2026, 11:20 PM MST  
**Elapsed conversation window:** 25 minutes

**Outcome:** Check seven-category coverage, assess the offline detector’s limits, and turn the full report into a concise shared-board contribution without inventing confirmations.

### 11. Check Table1 coverage and capability dependencies

**User:** “Check my seven capability cards against MITRE Table1. Did I choose one actual functional area from each category?”

**Response/outcome:** Review category coverage against the primary table rather than treating seven tool names as seven SOC functions. The selected areas are incident analysis/investigation, custom analytics/detection creation, insider threat, asset mapping/composite inventory, OT security capability engineering/management, situational awareness/communications and metrics. Definitions should be accurate quotations or explicitly identified paraphrases.

**User follow-up:** “Is the detector enough to claim the plant can respond within five minutes?”

**Correction:** No. An offline rule does not establish scheduling, reliable ingestion, delivered paging, staffing or accepted response authority. Keep proposed targets separate from achieved times. The collector backlog can defeat otherwise fast analysis, and two logs controlled through the same trust boundary do not automatically provide independent assurance.

**Dependency conclusion:** Inventory supplies semantics; collection supplies timely evidence; detection creates leads; investigation evaluates them; communications connects evidence to authorized action; independent prior-tenure review addresses conflicts; management measures and funds the loop. The14-day analysis must state its assumptions, not describe observed adversary dwell that has not been established.

### 12. Review the detection and its tests

**User:** “Does my offline detection test demonstrate what I claim? Identify blind spots and benign events it flags.”

**Evidence:** Existing `detect_sfpcm.py`, `test_detection.py` and saved detection/test outputs.

**Response/outcome:** The saved five-test result supports deterministic behavior on that dataset, not broad operational effectiveness or attacker attribution.

| Rule behavior | Useful result | Limit |
|---|---|---|
| Compare SIEM and journal targets/times | Flags substantive released rows without exact counterparts | Clock/schema drift or incomplete journal can create mismatches |
| Receipt-lag threshold | Identifies late visibility | Does not distinguish malicious suppression from collector failure |
| Review successful commands | Finds consequential changes for approval checking | Also flags documented authorized writes |
| Thermal invariant and two-minute step | Flags60.7°C/model inconsistency | Historical runtime changes or subtle within-bound falsification may evade or invalidate assumptions |
| Retain historical mismatch alerts | Avoids silently discarding inconsistent records | Requires context to avoid calling older scenario material a new W7 attack |

**User follow-up:** “What would an adversary have to defeat to remain unnoticed for14days?”

**Response/outcome:** State the modeled scope. If every promptly reviewed observation depends on one evidence path, suppressing that path can create a single point of failure. That is a conditional architecture analysis, not proof that the collector was adversary-controlled or that an actor actually remained14days. Independently staffed local/physical review would change the minimum set of capabilities the adversary must bypass.

### 13. Review prior ownership and the interface sheet

**User:** “Review my prior-ownership statement for self-exoneration, unsupported responsibility claims and missing independent referrals.”

**Response/outcome:** Disclose prior tests, access lifecycle and unresolved proposals without claiming they caused the incident or prove innocence. Claimed events after an ownership period do not automatically exclude persistence from earlier changes. A named recipient is not an accepted investigator. Record who actually accepts, when and with what scope; otherwise keep the referral open.

**User:** “Compare my interface sheet with the received handoff. Separate verified connections, historical connections and unanswered owner confirmations.”

**Response/outcome:** Separate current HMI/controller traffic, command writes, event export and internal parameter handling from disabled historical DCS polling and expired/inactive partner gateways. Identify the DCS connect-only claim as inherited observation pending current-owner confirmation. Do not invent a PSI network connection from a physical pool-door event. Every edge needs source, units/scaling, rate, direction, lost/stale behavior, classification and confirmation provenance.

### 14. Prepare the shared-board contribution

**User:** “Review my discussion post for unsupported claims, unclear timestamps and questions another owner could actually answer. Make it closer in length to the other owners’ evidence posts.”

**Response/outcome:** Use exact released-event messages, a short host comparison, the bounded physics conclusion and specific requests. Put the full containment/notification/capability analysis in the repository rather than overwhelming the evidence reply. Acknowledge Tamas’s disclosure without claiming his original outputs were examined. Keep own-tenure disclosures in the relevant system threads and add cross-system actions/open requests to the common00 log.

**User follow-up:** “Can I write that the interface is confirmed because it appears in the handoff?”

**Correction:** No. Attribute the handoff’s description and mark current-neighbor confirmation pending. A draft post does not establish a sent request, a reply, an accepted investigation or approval. Use actual posting times for the00 log; never backdate a question to the original incident date.

**Publication boundary:** No Canvas posting or notification is established by preparing text. Attach the raw evidence to the system thread where required; a local path alone does not make it available to classmates.

---

## Reflection

**What worked:**

Questions tied to named events and source statements made the review concrete. Asking what a source could establish prevented an anonymous SIEM claim from becoming an attributed physical action. Challenging the temperature decoder and deriving the bound made the physics argument reproducible instead of relying on an unexplained “impossible” label.

**What did not work:**

Broad requests for a finished report encouraged conclusions stronger than the evidence. The consequential distinctions were easy to lose: current versus historical state, source hash versus loaded runtime, inherited instruction versus written authority, proposed detector versus deployed response, and drafted referral versus accepted investigation.

**How the primary sources changed the questions:**

The event-producing code was necessary to resolve temperature scaling. The thermal recurrence supplied a model-specific limit, but could not replace real-pool engineering data. NUREG-1431 applicability and the fuel-top datum mattered more than attaching an arbitrary completion time. MITRE’s functional definitions and response-effects model shifted the review from a list of tools to dependencies, people and operational consequences.

**What remains unresolved:**

- Independent physical temperature/level/flow history and actual functional impact.
- Historical loaded-code and event-origin provenance.
- Original outgoing-owner check outputs, if not yet examined.
- Current neighboring-owner interface confirmations.
- Accepted independent review of the student’s former tenures.
- Actual qualifying notification clocks, decisions and receipts.
- Demonstrated production detector scheduling, feed health and staffed acknowledgment.

**What to do differently:**

Preserve the filtered first-day slice, record exact provenance as evidence is obtained, request interface/owner confirmation early, and maintain the common action log while investigating. Use clarification prompts to test conclusions.

## Time Summary


| Activity | Actual time |
|---|---|
| Reading and source verification | 2 Hours |
| AI conversation windows | 120 minutes |
| Independent writing/editing | 1 Hour |
| Approved host observation | 1 Hour |
| Total, without double counting | 6 Hours |
