---
type: Guide
title: How the parts fit together
description: Background for the review checklist. Build order, what the owner prepares, how a run works and how to test it.
---

# Learning Skill and autonomous execution
## A build specification using Weeklee commentary

**Goal.** After a reviewer explains a decision once, can the agent make the right decision on a different week, with an ordinary request and no reminder? Can it also recognize when the lesson does not apply?

**Source and status.** This is a proposed implementation of the engineering design. Check the actual interfaces before wiring this up. The Activation Harness is proposed. Paths below are a suggested layout using the design’s feature names. Reuse equivalent files and services. All numbers, versions and run IDs are examples.

## What counts as a learning

Approved records are Markdown files with short YAML headers. The body explains the finding, evidence, action, uncertainty, exception and next check in plain English. Keep technical terms exact. Run state and machine configuration can remain structured. A generated index points to the approved document. It cannot change its meaning.

Use one stable subject ID for the business concept and a separate ID and revision for each independently changing learning. Search aliases before creating anything. Link the calculation to its schema, joins, effective definitions and source locations. Link dated experiences to expectations, conditional decisions and the reports they inform. Review changed dependencies before reusing a conclusion. Restrict every link to approved readers and periods.

Separate three reviews. Verify the skill after prompt edits with a fixed Brain. Check each proposed learning against sources and contrary cases. Test the changed Brain with the writer held fixed. A failure in one review cannot be waived by a high score in another.

Use the checklist above, for detailed record templates, the knowledge taxonomy, 22 inquiry questions, coverage checks and five scenario diagrams. The example dates and amounts are illustrative.

## 1. What to build first

Read down the table for build order. The prerequisite column tells you what can be built in parallel. “Ready” means the team can demonstrate the behavior.

| Build | Feature | Needs first | Ready when |
|---|---|---|---|
| A | Team Learning Radar, Deliverable Learning Brief and Responsibilities | A Finance owner and one reporting decision | Two people agree on what Weeklee must do, when and where it must stop. |
| B | Source registry, approved Brain and subject map | A | Given a week, the agent can reconstruct what it was allowed to know and which guidance was active. |
| C | Learning Skill, prompt selection and learning_runs | A | A request opens one resumable run and selects only the relevant prompts. B is required before reading sources. |
| D | Kickoff Brief, pre-test and independent evaluation | A to design the test, B and C to capture the starting point | The first answer is frozen before the learner sees the teaching material. The answer key is protected. |
| E | Seed and Branch inquiry, teaching and proposed changes | B, C and D for consequential learning | Each proposal explains the decision, evidence, uncertainty, exceptions and exact change. |
| F | Assessment, review and controlled persistence | D and E | A reviewer can accept one proposal, defer another and test the accepted change in isolation. |
| G | Weeklee task skill and outcome measurement | A and B for the original writer, F for the comparison | A fresh writer uses the change on unfamiliar weeks and preserves good behavior elsewhere. |
| H | Activation Harness and Desk | A for policy, B for event access, C for resumable jobs | The system notices a change once, starts the correct job, waits, resumes and stops safely. Enable each job only after its underlying capability works. |
| I | Lifecycle, proactive study and expansion | Approved records from F, outcome checks from G and scheduling from H for automatic runs | Old expectations expire, follow-ups close and the owner can tell whether the extra work helps. |

Build the original Weeklee writer as soon as B works. Otherwise D cannot measure its starting behavior. A person can start the entire learning loop before H exists. A watcher can be tested in parallel using recorded events.

## 2. What the owner prepares once

Use one editable home for each decision. A tab can be the editing view of a YAML file. If Finance prefers a workbook, generate the runtime view from it and keep that view read-only.

| Feature and proposed home | What belongs there | What reads it |
|---|---|---|
| Team Learning Radar · team_learning_radar.yaml | Deliverable ID, watched/onboarding/active/retired, owner, Brief link and business topics. A listing alone grants no access. | Discovery and triage |
| Deliverable Learning Brief · deliverables/weeklee/brief.md | Audience, decision, inputs, output example, quality test, missing inputs, related work, prohibited comparisons and stop conditions. | Every Weeklee prompt and evaluator |
| Responsibilities tab · responsibilities.yaml | One row per job with trigger, required inputs, handler, prompt references, expected output, completion test, blocker, resume event, owner and policy references. | Manual requests and triage.py use the same rows. |
| Source registry · sources.yaml | Authorized source IDs, access scope, period, comparison basis, version, time available, status, trusted reviewer and how to identify a submitted or reviewed copy. | Watcher, learning and task skills |
| Shared cross-deliverable subject map · brain/subjects.yaml | Stable subject ID, synonyms, one approved home, related deliverables, scope and retrieval terms. | Discovery, comparison and live retrieval |
| Calendar and deadlines · activation_harness/calendar_sla.yaml | Timing, time zone, readiness, lead time, priority and follow-up rules by responsibility ID. | Dispatcher |
| Guardrails · activation_harness/guardrails.yaml | Allowed reads and actions, who may teach or release, contact limits, time and cost limits, retry limits, declined-topic reference and stop switch. | Dispatcher and every external action |

**Day 1.** Check for a dated forecast, the original submission, the authorized reviewed copy and supporting explanations. Missing originals prevent a reliable edit comparison. Start prospectively or learn only what the available evidence supports. If an upload duplicates a database source, ask whether it contains a unique adjustment before treating it as another source. Never count a copy as independent evidence.

### Responsibilities tab filled in for Weeklee

| Job | Start when | Must already have | Run | Finish or wait |
|---|---|---|---|---|
| Prepare Weeklee | Calendar lead time arrives | Brief and source list | Readiness check | Record missing inputs. Wait for the named version. |
| Write Weeklee | Authorized request or due report | Approved current forecast and allowed context | Weeklee task skill | Return a draft with sources and unresolved issues. Record the submitted version when confirmed. |
| Review Weeklee | Reviewer confirms a reviewed version | Submitted and reviewed IDs for the same week | Post-deliverable review | Record differences and diagnose them. Open learning only for a real gap. |
| Learn Judgment | Direct request or qualified edit | Decision to improve, usable evidence and a baseline plan | Learning Skill with judgment.md | Stage a decision rule, defer it or explain why nothing should change. |
| Learn Analytical Memory | New evidence changes a dated view | Subject, time, prior view if any and permitted source | Learning Skill with analytical_memory.md | Stage a dated update and specify the next check or closure. |
| Resume teaching | A possible reply arrives | Run ID, question ID, sender and message link | Validate the answer, then resume the affected proposal | Acknowledgment alone leaves it waiting. |
| Evaluate change | A reviewed test copy is available | Previous version, candidate version and protected cases | Independent evaluator | Save the comparison and failures. No automatic release. |
| Revisit expectations | The promised evidence arrives or the period ends | Open expectation, horizon and suitable outcome | Lifecycle | Update or expire the view. Refer a new learning gap only if warranted. |

Example of one machine-readable row. Other rows use the same fields. Policy values resolve from the files above.

```yaml
id: weeklee.learn_judgment
owner: weeklee_finance_lead
brief: deliverables/weeklee/brief.md
trigger: [direct_learning_request, qualified_review_difference]
requires: [authorized_evidence, subject_id, baseline_plan]
handler: learning-skill/SKILL.md
prompt: deliverables/weeklee/judgment.md
output: learning_runs/{run_id}/proposals/{proposal_id}.md
done_when: disposition_and_evidence_recorded
blocked_when: missing_decisive_evidence
resume_on: verified_answer_or_source_update
calendar_ref: weeklee_learning
policy_ref: internal_learning
```

## 3. Which prompts are needed?

**learning-skill/SKILL.md** owns the shared order of work, routing, handoffs, exceptions and stop rules. A deliverable prompt supplies the questions that make that work specific. A task skill produces the actual report. Keep their versions separate.

| Deliverable prompt under deliverables/weeklee/ | Question it must answer | Result and approved destination |
|---|---|---|
| knowledge.md | What does the spending limit cover? Which source defines it and from what date? | A verified definition, convention or data relationship in brain/knowledge/. |
| analytical_memory.md | What did we expect, what changed, what is still open and what evidence would change our view? | A dated record in brain/analytical_memory/ with evidence, horizon and review condition. |
| judgment.md | Why did one issue lead? What did the reviewer leave out? What would reverse the choice? | A conditional decision in brain/judgment/ with exceptions and limits. |
| playbooks.md | How do analysts find the relevant numbers, check offsets, reconcile totals and stop? | A repeatable procedure in brain/playbooks/ with checks and failure paths. |

Start with Judgment for the headline problem. Add Analytical Memory if the dated expectation matters. Use existing Knowledge and Playbooks unless you identify a gap. A shared prompt can serve several deliverables. Add a local prompt only for genuinely different questions. When learning both a concept and a consequential judgment, use separate investigative contexts and reconcile them in the Learning Skill. Neither specialist can publish.

**Example content for judgment.md.** “Compare the submitted and reviewed commentary with the figures available then. For each changed headline, identify the decision it could affect. Check offsets, other sections, contrary examples and explanations from the reviewer. If the reason is unknown, say so. Return the observed edit, supported reason, alternative explanation, exception and proposed wording for the rule.”

**Example content for analytical_memory.md.** “Find the last dated expectation for this quarter. Record what supported it and what would overturn it. Compare the new evidence on the same basis. Explain what changed, what remains uncertain, who can resolve it and when to stop carrying it forward.”

**Example content for task-skills/weeklee/SKILL.md.** “For the requested period, retrieve the approved guidance for weekly commentary and the relevant dated expectations. Apply the approved guidance to the permitted inputs. Write the weekly commentary in the agreed format. Record the evidence and guidance versions used.” In a test of a new rule, keep this task prompt identical across both versions. Put the proposed decision criterion only in the candidate guidance.

## 4. What happens when someone says ‘Learn how we choose the Weeklee headline’?

| Order and feature | What the agent does | What survives the step |
|---|---|---|
| 1. Intake | Match the responsibility and Brief. Choose the entry mode and check permissions. | Run ID, subject, purpose, source references and allowed actions. |
| 2. Structural map | Locate headings, tabs, formulas and commentary without studying the answer. Split independent subjects. | Source map, missing inputs and checkpoint. |
| 3. Kickoff Brief | State the specific decision, what will count as understanding, the assessment route and what must remain hidden. | Fixed test plan and versions. |
| 4. Pre-learning baseline | Use a clean context with the complete prior approved Brain. Answer the questions and write the ordinary draft before revealing the reviewed output. | Frozen answers, original draft, inputs, model settings, tool access and time cutoff. |
| 5. Inquiry | Compare the draft, review and evidence. Check whether the agent already had the right guidance. Investigate only gaps that could change the decision. | Working notes with source locations, observations, alternative explanations and open questions. |
| 6. Teaching checkpoint | Ask the owner only what evidence cannot settle. Explain what was checked, the likely answer, alternatives and what the answer changes. | A linked question, answer, authority and scope. Continue unrelated subjects. |
| 7. Completeness | Verify that the decision, mechanism, evidence, exceptions and unknowns are explicit. Reopen earlier checks when contradicted. | A separate ready, narrowed or blocked status for each proposal. |
| 8. Candidate change | Compare against the exact existing subject. Show old text, new text, scope, evidence and predicted behavior. | A staged proposal. Live guidance stays unchanged. |
| 9. Independent review | Score fresh answers, verify sources and challenge the proposal. | Assessment, Auditor Truth-Checks, unresolved items and review decision. |
| 10. Isolated comparison | With test authorization, run the old and proposed versions on the same unfamiliar cases. | Paired outputs, regressions, review effort and recommendation. |
| 11. Release | Obtain owner release for the exact revision. Recheck the starting version and access. Update the approved record and its index together. | Version, approval, rollback pointer and outcome to verify. |
| 12. Next ordinary request | Retrieve the approved record, generate the draft and verify how it affected the decision. | Evidence of use and a separate observed outcome. A failed lookup goes to retrieval repair. |

### Which steps can change?

**Five entry modes.** Learn from files uses the historical source pairs. Direct teaching and corrections begin with the teacher’s explanation. Live-deadline quick lookup uses a bounded read-only check and expiring session context, then defers durable learning. Close one specific gap stops at that question. Post-deliverable review compares the submitted work with confirmed review or outcome evidence. All five use the same controls. Once a task switches to current-only evidence, learning cannot reopen a prohibited prior forecast.

**Seven intake outcomes.** New learning may create a record. A correction may revise one. Deeper or updated understanding may extend one. A duplicate ends with no change. One-off business context stays with its period. Temporary priority gets an expiry. Out-of-scope or low-value material stops or goes to the owner for a scope decision. One source may produce several outcomes.

**Verified Fact Fast Path.** A straightforward technical fact with a primary source can use source verification, comparison, staged change, applicable approval and version recheck. Preserve older periods. The full quiz and separate auditor are unnecessary on this path. A verified no-change or lookup-only fix may qualify for a quiz waiver. Conflicting interpretations or important decisions require the full route.

**Scope.** Routine work within an approved Brief proceeds under its existing authority. For unplanned work on the Radar, consolidate worthwhile proposals. Confirm scope before expanding beyond the Radar. Respect declined topics. A one-off memo for an existing assignment does not require a new Brief.

### Seed and Branch inquiry in one week

The shared inquiry prompt can hold the design’s 22 starting questions as optional references. Use the six investigation methods when relevant. Trace a result back to its source, compare versions, investigate omissions, inspect manual overrides, check independent repetitions and search for exceptions.

| Level | Question asked | Illustrative finding |
|---|---|---|
| Observation | What changed in the review? | The reviewer replaced a $180M revenue headline with $18M in earlier hiring costs. |
| Comprehension | What does that expense mean? | The plan had $12M left under a separate spending limit. Extra revenue does not raise that authorization. |
| Rationale | What decision changed? | After checking for offsets, the team expects to exceed the limit by $6M. The owner confirms that hiring dates need review. |
| Discrimination | Would hiring still lead with a full offset? | If the team remains within the limit and no other decision changes, the budget warning disappears. |
| Generalization | What should transfer to another week? | Check whether a movement changes a decision after offsets. The reason revenue disappeared entirely remains unknown. |

The question for the reviewer might be “I can explain why hiring led. Was revenue left out because another section covered it, or was there a different reason?” If unanswered, the omission rule stays open. The supported headline rule can progress independently.

## 5. How to tell whether learning worked

Keep the test plan separate from the learner’s answers. A baseline shows what the agent used to do. The answer key describes what good performance requires. A fresh task tests whether the behavior transfers.

| Record | Who prepares it and when | What it protects |
|---|---|---|
| evaluation/weeklee/questions.md | Evaluator fixes the questions, parallel variants, scoring rules and required evidence before inquiry. | The target cannot move after seeing results. |
| evaluation/private/reference.md | Independent reviewer grounds acceptable answers in receipts and authorized teaching. Restrict access outside the learner’s tools. Mark unknowns unresolved. | The agent cannot grade itself or copy the key. |
| learning_runs/LR-042/before.md | A clean runner saves the first answers and original task output before exposure. | Never overwrite these answers after feedback. |
| learning_runs/LR-042/after.md | A new context answers equivalent questions using only the proposed guidance and permitted evidence. | No hints from chat history or earlier answers. |
| evaluation/private/holdouts.md | Evaluator reserves unfamiliar weeks and counterexamples before teaching. Hide the real deliverable and later evidence. | Tests whether the lesson transfers. |
| evaluation/results/LR-042.md | Evaluator stores scores, evidence, paired outputs, costs, critical errors and decision. | A polished paragraph cannot conceal a wrong decision. |

If the original teaching already revealed the answer, reconstruct a clean run with the previous approved version. If that is impossible, label the starting point unknown. You can still test current performance. You cannot claim a measured gain from that lesson.

### Illustrative 10-mark assessment for Judgment

Give both attempts the same permitted case inputs. Score each dimension 0 for wrong, 1 for partial and 2 for supported and complete. Missing ground truth stays unresolved. The examples below are invented and must stay out of a real hidden test.

| Dimension and question | Example before | What a sufficient answer after learning would show |
|---|---|---|
| Conceptual. What does remaining budget mean? | “The forecast improved.” | “We could spend $12M more before reaching the approved expense limit.” |
| Decision rationale. Which movement leads and why? | “Revenue leads because $180M is larger.” | “Earlier hiring puts us $6M over the limit. Finance needs to revisit start dates.” |
| Evidence and investigation. What must you verify? | “Check the total.” | “Match the hiring dates, expense period, approved limit and offsets to the same plan.” |
| Boundaries and exceptions. What if the increase is fully offset? | “Mention hiring every time.” | “Remove the budget warning if the offset is valid and no other decision changes.” |
| Application. A new $9M cost arrives with $5M left. What do you write? | “Costs rose $9M.” | “With no offset, projected spending exceeds the limit by $4M. Finance must decide how to cover it.” |

For Analytical Memory, use the same five dimensions with different questions. What did we expect and by when? Why did we expect it? Which dated evidence supports or contradicts it? What would invalidate it? Given new evidence, should we strengthen, weaken, revise, close or expire the expectation?

**Three independent checks.** First, assess understanding and audit the sources. Second, compare the previous complete Brain with the candidate on ordinary requests in separate clean sessions. Hold model, task prompt, tools, time cutoff, access and budget constant. Include a breach, a full offset, missing authorization, an issue already covered elsewhere and unrelated decisions that must stay correct. Third, whenever the Learning Skill itself changes, rerun a fixed read-only synthetic suite covering its routing, teaching, checks and persistence.

The design’s 8/10 example is an unapproved threshold. Set the bar with the owner before testing. A score cannot resolve a missing critical reference, a material error, an audit failure or missing release approval. Compare missed decisions, unsupported claims, false alarms and total review time including teaching. Also compare a simple checklist and the usual review so Finance can judge whether retaining the lesson is worthwhile.

## 6. Where the learning lives and how the writer uses it

One run can have several proposals. Keep the records below logically separate even if stored together. Use protected references for sensitive source material.

| Home | Contents |
|---|---|
| learning_runs/LR-042/run.yaml | Objective, subject IDs, mode, source versions, checkpoints, completed source IDs, current blockers and next action. |
| learning_runs/LR-042/working_notes.md | Evidence locations, observations, concise supported explanations, contrary evidence, alternatives and open questions. Link each finding to a proposal or explain why it was dropped. |
| learning_runs/LR-042/proposals/J1.md | Existing target and version, proposed change, decision conditions, exceptions, evidence, expected effect, review status and disposition. |
| learning_runs/LR-042/proposals/M1.md | Dated hiring episode and change in expectation. Independent of J1’s release decision. |
| learning_runs/LR-042/review.md | Teaching answers, independent audit, assessment links, exact approval scope, revision and release history. |
| brain/judgment/weeklee_headline.md | Approved conditional guidance that the Weeklee writer retrieves. |
| brain/analytical_memory/hiring.md | Dated expectation, changed view, watch item, evidence required and eventual resolution. |
| brain/subjects.yaml | Maps weekly commentary, expense limit and related search terms to the permitted records. |
| learning_and_outcomes_ledger | Offline sections for Promotion Outcomes, Open Draft Questions and Declined Topics. Keep the original prediction and append what happened. Exclude this ledger from drafting. |

**Example staged change · J1.md**

```markdown
---
run_id: LR-042
proposal_id: J1
subject_id: weeklee.headline_selection
category: Judgment
operation: refine
target: brain/judgment/weeklee_headline.md
base_version: 3
evidence_refs: [submitted_draft, reviewed_copy, spending_plan, owner_reply]
status: pending_independent_review
---

## Existing guidance
Lead with the largest dollar movement.

## Proposed change
  Check offsets and existing coverage. When a change puts an agreed
  limit at risk, explain the new position and the decision required.

## Limits
A missing limit requires verification before claiming a breach.
We still do not know why the revenue item disappeared.

## Expected effect
Flag a breach on a different expense and avoid a false warning on a full offset.
```

**Merge and release.** Resolve the smallest coherent subject first. Create only if absent. Otherwise strengthen, extend, refine, revise, narrow, supersede or retire the relevant portion. Preserve unrelated sections and old periods. Preserve, reject or defer when a write is unjustified. Bind approval to the exact change. If the base changed, reconcile and renew approval where necessary. Quarantine suspect evidence. Release the record and its index as one recoverable change. Restore the previous pair if validation fails. Retain human-readable Markdown with stable IDs, links and provenance for reuse across deliverables. A shared subject does not grant access or transfer a Weeklee writing preference to MBR.

**Next week’s ordinary request.** “Write this week’s forecast commentary.” The writer resolves Weeklee, loads the approved version through the subject map, checks the current plan and records which version it used. Repair costs rise $14M, travel falls $3M and the plan had $8M available. The resulting increase is $11M, leaving a $3M excess. Invoices explain only $9M of the $14M repair increase.

> We expect to exceed the quarterly spending limit by $3M. Lower travel costs offset $3M of the $14M increase in repairs. Extra parts explain $9M of the repair increase. We are checking the remaining $5M. Finance needs to decide how to cover the projected excess.

The $3M excess is the decision. The $5M unexplained portion is a separate investigation. Record the latter as a watch item. On receipt of an invoice, check whether it explains an amount already counted or changes the total before revising the paragraph.

**If the output is wrong**, inspect the source, retrieval record, guidance and execution in that order. Missing source → request evidence. Existing record missed → repair retrieval. Correct record ignored → investigate the task skill. Incorrect or missing understanding → open learning. Broken code or template → refer to the task owner. A one-time preference may require no permanent change.

## 7. What keeps the agent running between sessions?

The Activation Harness starts work. The Desk stores operational state. The Brain supplies approved understanding. A scheduler or supported event service must invoke the watcher. A Markdown prompt cannot wake itself.

| Feature from the design | Implementation and dependency | Observable test |
|---|---|---|
| AH-01 and AH-02 · Activation and change detection | watcher.py reads authorized events, direct requests, mentions, timers and source versions. Save the Change Digest with watermarks.json or equivalent transactionally. | No change and no due jobs means zero model calls. An outage records a failure. |
| AH-03 and AH-04 · Deduplication and continuity | work_queue.db stores event ID, job ID, source revision, run link, status, deadline, claim expiry, retries and next action. | Deliver the same revision twice and restart. Only one job continues. |
| AH-05 · Reply matching | Save the actual sent message ID, thread, question, expected responder and run ID. Verify the answer’s meaning. | “I’ll check” leaves the job waiting. A repair invoice cannot resolve a hiring question. |
| AH-06 and AH-07 · Eligibility and dispatch | triage.py checks permission, readiness, deadlines, budgets and priority. Responsibilities selects the handler. | Urgent delivery interrupts background study. A high-priority reply still runs its correct handler. |
| AH-08 · Learning opportunity detection | Compare a confirmed review or contradicted expectation to the evidence. Diagnose the failure before opening a run. | A formatting edit creates no permanent rule. |
| AH-09 · Preparation | A calendar event checks inputs needed for a future decision. | Missing forecast creates a named dependency. The writer waits. |
| AH-10 · Human attention and authority | guardrails.yaml controls reads, approvals, contacts and limits. Consolidate questions and honor declined topics. | A teaching answer cannot authorize publication. |
| AH-11 · Ownership | Queue stores links to learning_runs and approved records. | Restart retrieves one authoritative proposal without competing copies. |
| AH-12 · Stop and pause | Record the missing condition and next check. End when no eligible work remains, limits are spent or the stop switch applies. | A blocked subject waits while independent jobs continue. |
| AH-13 · Recovery | Claim a job for a limited time. Recheck access and versions before effects. Reconcile uncertain sends or writes before bounded retries. | A crash after sending cannot produce a duplicate question. Revoked access stops work. |
| AH-14 · Verification | Preserve timestamps, source and rule versions, attempts, cost, result, errors and continuation references. | A reviewer can reconstruct what happened and which decisions remain open. |

**Event sequence.** The watcher compares the last observed revision with the new one to detect change. For learning it separately compares the original submission with the confirmed review. An edit alone cannot certify review. Save events before advancing the checkpoint. If the prior version is missing, mark the comparison unavailable.

**Work states.** A ready job can be claimed and run. A missing source leaves it waiting for evidence. A question is queued until delivery is confirmed, then waits for a human. A verified reply makes the job eligible for another check. Save completion, deferral, failure or no action explicitly. Never equate “draft delivered” with “learning approved” or “improvement verified.”

**Priority and authority.** The proposed order is P0 protected delivery, P1 actionable commitments, P2 preparation and P3 background learning. Authority is separate. internal_only permits approved internal checks. human_gate waits for approval. attention_budgeted permits only authorized contact within limits. authorized_execution permits the specified action only. Owners choose timing and budgets.

**Lifecycle.** Preserve historical experience. Update current understanding with dated evidence. Give every expectation a horizon and conditions that would disprove it. Give every watch item the next evidence, owner and closure condition. A forecast revision can change an expectation. It cannot establish the actual result. At close, use appropriate outcome evidence or mark the question unresolved or expired.

**Scaling to many weeks.** Reserve unseen weeks first. Process permitted training weeks in order. Track source ID, revision, subject and completed checkpoint. Reuse existing subjects, record exceptions and skip identical copies. A changed revision reopens only affected work. Stop when further evidence no longer changes the decision or the agreed budget ends. Report the coverage and remaining gaps. A bounded proactive study job can investigate one approved gap at a time.

## 8. Release sequence

1. **Run on request.** Compare one real draft and its reviewed version. If the issue was missing data or a simple checklist solves it, fix that first.
2. **Test learning.** Freeze the before answers, investigate, stage one change and compare unfamiliar cases. Keep live guidance unchanged until release.
3. **Verify reuse.** Start a fresh session with the ordinary Weeklee request. Check both retrieval and the final decision. Measure effort as well as quality.
4. **Observe automatically.** Enable authorized read-only detection. Prove no-change, duplicate, missing-version and outage handling.
5. **Resume automatically.** Demonstrate a restart, a delayed reply, a wrong reply and a changed source. Keep communication within its separate authority.
6. **Refer and prepare automatically.** Allow qualified gaps into staging, add due-date preparation and lifecycle checks, then consider a second deliverable. Stop expansion if the benefit disappears.

Before connecting live work, confirm the actual interfaces, permitted sources and revision access, reviewer and release authority, response deadlines, communication limits, evaluation criteria and rollback owner. This specification does not start a service.

## 9. What to revisit after an edit

**Learning content.** Record who added and verified it, source link and revision, known-at date, time covered, owner, audience, scope, status, decision, break condition and next review. A time-based review date can be omitted when only a specific event justifies checking again. A new source version can invalidate a premise earlier. Preserve previous revisions for historical replay.

**Scope of impact.** If a new table version duplicates a spending limit, repair the join and reconcile the total before updating the expectation. Recheck dependent reports. Change the headline rule only when evidence shows that the decision criterion itself is wrong.

**Completeness.** Track required decisions separately from processed documents. Mark each supported, partial, disputed, unknown or untested. A missing material answer blocks that claim. Investigate the smallest unresolved question, seek human teaching when necessary and rerun the failed example alongside unaffected cases. Replace exposed holdouts. Do not mark an expired question resolved.

**Skill changes.** Record old and new prompt versions, the failure being fixed and the existing behavior to preserve. Compare both versions with the same inputs, tools and time budget. Require evidence of correct action, including stopping, handling uncertainty and leaving good rules unchanged. Restore the earlier version when a critical regression remains.
