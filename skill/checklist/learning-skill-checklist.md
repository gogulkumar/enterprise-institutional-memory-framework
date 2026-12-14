---
type: Checklist
title: The review checklist
description: 153 checks for an independent reviewer, with instructions, example records and five scenarios. Start here to review the learning skill.
---

# Learning Skill | Instructions for an independent review

You are reviewing an AI agent that learns how a Corporate Financial Planning and Analysis (FP&A) team performs recurring work. Use this document as your complete starting brief. You do not need the previous conversation. The checklist defines what to verify. The implementation reference after it gives examples of how the pieces fit together. External links are optional background.

## Your assignment

Review the available Learning Skill, prompts, scripts, templates, approved knowledge, example runs, evaluations and automation against every numbered check below. Identify what works, what is missing, what breaks under realistic conditions and which fix must come first. Explain the findings in simple English for a finance analyst and an engineer.

If no implementation is available, inventory what you can see, identify which checks can be assessed from the design alone and ask once for the smallest missing materials. You can still review the design for contradictions, specify tests and propose a build order. Never claim to have tested a system you could not inspect.

Treat this as an audit unless the requester also authorizes implementation. If asked to build or fix the skill, preserve working behavior, make the smallest justified change and rerun the affected checks plus regression cases. Keep real reporting, messages, releases and operational schedules within the authority you have been given.

## What the system is supposed to achieve

Imagine an analyst who writes weekly commentary. A reviewer changes the headline. A useful agent can identify what changed, determine which reasons are supported, ask about unresolved judgment, preserve a narrow lesson and apply it to a different week. It must recognize when the lesson no longer applies. Repeating the reviewer’s words or saving every source document does not demonstrate that capability.

The proposed system learns through versioned external records that future tasks can retrieve. It does not depend on retraining model weights. The ultimate test is an ordinary request in a fresh session without hints. The agent should make a better decision, preserve valid existing behavior and expose uncertainty.

## Terms and ownership

- **Weeklee** is the working name for the weekly finance report. Forecast vs Forecast compares two authorized forecasts. MBR means monthly business review. A forecast lock is a fixed version of the outlook at a point in time. The examples use fictional numbers.
- **Brain** means the approved knowledge and guidance available to an authorized task. **Learning Skill** investigates and proposes changes. **Task skill** performs the actual work. **Lifecycle** maintains dated views. **Desk** stores operational state. **Activation Harness** notices events and dispatches authorized jobs.
- **Subject** means the business concept being understood. Each learning is one reviewable record about it. Knowledge explains how something works. Analytical Memory preserves what happened, current understanding, expectations and open questions. Judgment explains a conditional choice. Playbooks explain repeatable steps.
- **Canonical** means the authoritative version. Write approved learning in readable Markdown with a short metadata header. Use structured records for machine state where useful. Open Knowledge Format (OKF) informs the document structure. Local finance rules govern scope, approval and use.
- **Baseline** means the answer or behavior before teaching. **Reference answer** means the independently supported scoring standard. **Holdout** means an unfamiliar case withheld from learning. **Regression** means losing a previously correct behavior after a change.

## How to conduct the review

1. Inventory actual files and versions. Map them to the responsibilities in this document. Equivalent implementations count. Missing evidence is different from a proven defect.
2. Trace one complete request through the system, then a counterexample and a failed or interrupted run. Inspect both the written instructions and observable behavior. For each item that contains several obligations, test each applicable part.
3. Read the checklist in order for coverage. During an actual learning run, capture the baseline before exposing any teaching evidence. The implementation reference gives the chronological sequence.
4. Keep the assessment key and real holdouts outside learner access. Every example in this document is already exposed. Use separate, unseen cases for claims of improvement. Keep test fixtures isolated from production records.
5. When something fails, locate the cause. Check input quality, retrieval, missing understanding, task execution and automation separately. Do not add a permanent learning to patch an unrelated failure.
6. Challenge the checklist too. Identify contradictory requirements, unnecessary duplication and important cases it misses. Record proposed changes separately so the original criteria remain auditable.

## Return these results

Start with a short verdict for learning on request, improvement in actual execution and autonomous operation. Explain the most consequential failure with one worked example. Then provide a complete evidence table, grouped by section, with one row for each of the 153 IDs. Use a separate attachment for the table if needed.

| Check ID | Status | File, version or run evidence | Expected versus observed | Impact | Fix, prerequisite and retest |
|---|---|---|---|---|---|
| L___ | Pass / Fail / Blocked / N/A | Exact location | What happened | What could go wrong | What to do first and how to verify it |

Pass requires evidence for every applicable part. Fail means the observed behavior or content violates the requirement. Blocked means the evidence or authority needed to judge it is unavailable. N/A requires a specific scope reason. Keep the assessment marks separate from checklist coverage. Highlight critical failures even when most checks pass.

Finish with a dependency-ordered repair plan, the capabilities that must remain unchanged, unresolved decisions for the owner and a repeatable test for each proposed fix. Report any untested behavior explicitly.

---

# Learning Skill acceptance checklist · second edition

**Decision to test** — Can the agent learn why a reviewer changed a Weeklee headline, then choose correctly on a different week without a hint?

**Review record** — Owner ____ · Date ____ · Skill version ____ · Deliverable ____ · Run ID ____ · Evidence link ____

Tick a box only after inspecting the content or running the test. Record the evidence beside it. Mark a conditional item N/A with a reason. An unchecked required item blocks the capability it protects. File names are suggestions. One file can meet several requirements.

## Choose the review you need

| Question | Read first | Evidence to retain |
|---|---|---|
| Will this prompt still investigate correctly after an edit? | 1, 2 and 5 | Skill version, prompt change, test case, observed behavior and previous result |
| Does this learning deserve to be trusted? | 3, 4 and 7 | Source, dated finding, alternatives, coverage, proposed revision and approval |
| Did the next deliverable get better? | 6, 8 and 9 | Before and after answers, unseen tasks, lost cases and review effort |
| Can the agent work between sessions? | 10 | Trigger, queue state, authority and restart evidence |

Each check has an ID. Record ID, pass/fail/blocked/N/A, evidence link, owner and next step in the review. The numbers identify checks, not a score. A critical failure cannot be averaged away.

**Storage rule.** Approved learning, prompts and human review reports are readable Markdown. Use short YAML front matter for metadata. Keep automation state and generated indexes in a suitable store. Protect test material separately. A legacy structured export may be generated from a document without making it a second editable copy.

## 1. Define the work before choosing a prompt

### Deliverable Learning Brief · deliverables/weeklee/brief.md
The owner defines what the agent should improve. Every prompt and test needs this first.

- [ ] **L001** Name the audience, decision, reporting period, comparison basis and required output.
- [ ] **L002** Show one acceptable example and one misleading example. Explain why they differ.
- [ ] **L003** List allowed sources, missing inputs, prohibited comparisons, deadline and when to stop.
- [ ] **L004** **Pass** — A new analyst can explain what deserves a headline and what still needs verification.

### Team Learning Radar · team_learning_radar.yaml
Use this when the agent discovers work across topics or deliverables. A single manually assigned task can use its Brief directly.

- [ ] **L005** Each entry links to an owner, status, Brief and approved scope. Check access separately.
- [ ] **L006** **Pass** — A related MBR document cannot silently expand a Weeklee assignment.

### Responsibilities tab · responsibilities.yaml
Use the Brief to decide which capability runs and when.

- [ ] **L007** Each row names the trigger, required inputs, handler, prompt, output, owner and permission level.
- [ ] **L008** Define completion, blockers, resume event and the action when no work is needed.
- [ ] **L009** **Pass** — A request to write Weeklee starts the writer. A confirmed reviewer edit starts comparison. Only an unexplained gap starts learning.

### Source registry and subject map · sources.yaml and brain/subjects.yaml
The registry identifies trustworthy evidence. The map finds what the agent already knows.

- [ ] **L010** Record source ID, access, period, version, time available and whether the document is a draft or confirmed review.
- [ ] **L011** Map each subject ID and its aliases to one approved home. Check duplicates, conflicting versions and missing originals.
- [ ] **L012** **Pass** — The agent retrieves the right week and existing rule, counts a copied file once and excludes later information.

## 2. Select only the prompts the assignment needs

### Learning Skill · learning-skill/SKILL.md
This coordinates the run. It needs the objective, source references and access to prior approved guidance.

- [ ] **L013** Select the entry mode. Support files, direct teaching, a specific gap, a live quick lookup and post-delivery review.
- [ ] **L014** Open staging before investigation. Choose prompts by the question. Separate concept and judgment investigations when both matter, then reconcile them.
- [ ] **L015** Distinguish new, corrected, deeper, duplicate, one-off, temporary and out-of-scope information. A verified fact can take a shorter route. A consequential judgment needs full review.
- [ ] **L016** Define handoffs, stopping conditions and blocked states. A deadline lookup expires unless separately reviewed.
- [ ] **L017** **Pass** — One report can produce a dated memory and a proposed judgment. An unanswered question about one leaves the other free to progress.

### Every specialist prompt · deliverables/weeklee/
Use this common test before applying the category-specific checks below.

- [ ] **L018** State the decision to improve, permitted inputs, questions to investigate and how to compare against existing understanding.
- [ ] **L019** Require source references, alternatives, exceptions, unknowns and a structured result with an intended destination.
- [ ] **L020** Include a stopping rule, a no-change outcome and an example where the obvious conclusion would be wrong.
- [ ] **L021** **Pass** — Another agent can run the prompt without the author explaining it, and can say when the evidence is insufficient.

### Knowledge · knowledge.md → brain/knowledge/
Use when a definition, formula or source relationship is missing.

- [ ] **L022** Define the term, units, scope, calculation, authoritative source and effective dates. Preserve older definitions where applicable.
- [ ] **L023** **Pass** — The agent can explain why higher forecast revenue does not automatically raise an independently approved spending limit.

### Analytical Memory · analytical_memory.md → brain/analytical_memory/
Use when a prior expectation or an unresolved development affects the current review.

- [ ] **L024** Separate historical experience, current interpretation, expectation and open watch item. Use only the relevant types.
- [ ] **L025** Record the dated prior view, supporting evidence, new evidence, revised view and what would overturn it.
- [ ] **L026** Give open items a horizon, next evidence, owner and closure or expiry condition.
- [ ] **L027** **Pass** — The agent explains how $12M of available budget became a projected $6M excess after an $18M increase. It preserves the earlier expectation and labels the new amount as a forecast.

### Judgment · judgment.md → brain/judgment/
Use when the agent needs to choose, rank, omit, qualify or stop.

- [ ] **L028** Compare what the analyst could see with what they wrote. Identify the competing choices and the decision each would affect.
- [ ] **L029** Separate observed edits from confirmed reasons. Check offsets, other sections, contrary examples and audience differences.
- [ ] **L030** State when the proposed rule applies, what reverses it and what remains unknown.
- [ ] **L031** **Pass** — The agent flags a breach, withdraws the warning with a full offset and avoids guessing why a revenue bullet disappeared.

### Playbooks · playbooks.md → brain/playbooks/
Use when the agent needs a repeatable method.

- [ ] **L032** Specify prerequisites, ordered actions, checks, branches, failure handling, output and stopping point.
- [ ] **L033** **Pass** — The agent can reconcile amounts on a new expense line. If the approved limit is missing, it reports the verified movement and leaves the breach unconfirmed.

## 3. Decide what one subject means

A subject is something the team needs to recognize across weeks. A learning is one independently reviewable claim, decision or method about it. A source is the evidence. A single Weeklee can teach several subjects. Ten reports can also describe the same event.

**Example.** The subject is quarterly operating expense headroom. Knowledge defines how to calculate it. A dated memory records that hiring moved forward. An expectation says what the forecast should show next. Judgment explains when the change deserves a headline. A playbook explains how to check the result.

### Find, compare and update a subject
- [ ] **L034** Write the decision this subject helps someone make. Identify the entity, metric, time basis, comparison, business boundary and likely aliases before generating an ID.
- [ ] **L035** Search by exact ID, synonym, business definition and linked sources. Verify that “room left” and “headroom” mean the same amount before merging. Separate cash available from spending authorization.
- [ ] **L036** Give the subject a stable ID such as expense.headroom. Give each linked record its own ID and revision. A move or rename must preserve history and repair links.
- [ ] **L037** Split records if scope, access, approval, expiry or truth can change independently. Keep related details together when they are needed to understand a single decision.
- [ ] **L038** Compare with the approved version. For a repeat observation, add independent evidence only if useful. For a new period, add a dated episode. For a changed definition, retain the old effective period.
- [ ] **L039** If two owners disagree, identify the applicable authority and scope. Keep incompatible claims visible to reviewers and suspend the disputed use. Recency alone cannot resolve the conflict.
- [ ] **L040** Run the same source twice. The second run must produce no duplicate ID, approval request or inflated evidence count.
- [ ] **L041** Process an amended historical report. Preserve the original as known then, record the correction as known now and reopen only affected conclusions.

### One readable Markdown record per independently governed learning
Use the same structure for a definition, join, expectation, judgment or method. Put a short machine-readable header at the top of the Markdown file. A person should understand the body without reading the header. Generated indexes, exports and queues have no authority to rewrite the text.

The example below is fictional. The paths represent files within a hypothetical finance workspace. Use real document links and pinned versions in an actual run.

```markdown
---
type: Expectation
title: Will earlier hiring put the quarter over its spending limit?
status: stable
generated: {by: "learning-agent/1.0", at: "2026-10-05T16:00:00Z"}
verified: {by: "human:reviewer-7", at: "2026-10-05T18:00:00Z"}
stale_after: "2026-10-12T16:00:00Z"
sources:
  - {id: plan, resource: "/evidence/hiring-plan-r12.md"}
x-fpa-subject-id: expense.headroom
x-fpa-record-id: E17
x-fpa-revision: 2
x-fpa-owner: expense-planning
x-fpa-scope: [weeklee, corporate-opex, 2026-Q4]
x-fpa-basis: current-outlook-vs-approved-limit
x-fpa-known-at: "2026-10-05T16:00:00Z"
x-fpa-valid-from: "2026-10-05"
x-fpa-horizon: "2026-12-31"
x-fpa-state: open
x-fpa-release-ref: approval-17-r2
---

# Will earlier hiring put the quarter over its spending limit?

## What we found
The [dated plan](../evidence/hiring-plan-r12.md) shows $12M left.
Confirmed earlier starts add $18M to this quarter before any offsets.

## What we expect and why
At the next lock we expect a $6M excess if dates and spending authority hold.
Weeklee should flag a possible decision on start dates while it remains open.

## What could change this view
Recheck revised start dates, approved offsets and changes to the limit.
An offset of $6M removes this projected breach. A smaller one reduces it.

## Next check
Expense Planning compares the next approved lock with this view.
At close, compare actual expense against the applicable limit separately.

## Connections
Uses [headroom definition](../knowledge/headroom.md).
Based on [hiring change](../memory/hiring-oct.md).
Informs [headline selection](../judgment/weekly-headline.md).
```

### Header and body acceptance checks
- [ ] **L042** Identify the creator, contributing human or source, owner, verifier, last meaningful edit, revision, approval reference and record being replaced. Do not credit an agent with human verification.
- [ ] **L043** Link each material claim to a source version and precise location such as tab, row, formula, paragraph or comment. Distinguish date of event, date learned and dates of applicability.
- [ ] **L044** State where the learning applies. Choose organization, business unit, deliverable or single cycle. Include audience, metric, basis, access restriction and explicit exclusions as relevant.
- [ ] **L045** Explain the finding, evidence, uncertainty, action it changes, failure conditions, counterexample and next check. Give the reader one sentence they could use in the deliverable.
- [ ] **L046** Separate content status, release permission and business state. An approved expectation can remain open. Verification of an expectation checks the reasoning available then and cannot prove a future outcome.
- [ ] **L047** Resolve links with the intended reader’s permissions. A restricted source must not leak its title, amounts or summary through a wider index. Missing required evidence blocks the affected assertion.
- [ ] **L048** **Pass** — A fresh analyst can identify who added the learning, what changed, when to use it, what would reverse it and the evidence that supports it.

**Format boundary.** Borrow type, sources, generation, verification, status and time-based freshness from [Open Knowledge Format v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md). Finance defines the x-fpa fields, access decisions, record IDs, release and business rules. A published OKF view is an optional filtered copy with its own index. No compliance certification is implied.

### Freshness, break conditions and version control
- [ ] **L049** Set stale_after to the actual review instant with a timezone when known. At or after that instant, require review for current use. If no date is justified, state the event trigger and owner. Hold malformed dates for correction.
- [ ] **L050** Before use, check source changes and broken assumptions even when the date has not arrived. A changed join key, reorganization, new policy or revoked access may block a specific use immediately.
- [ ] **L051** A review date asks “should we recheck?” A break condition asks “does the premise still hold?” An outcome answers “what actually happened?” Keep the answers separate.
- [ ] **L052** When a dependency changes, follow incoming links. Recalculate dependent numbers, reassess affected expectations and rerun relevant decisions. Preserve unrelated guidance. A historical fact can remain valid for its original period.
- [ ] **L053** A meaningful edit requires new verification and any applicable release. Do not refresh a timestamp merely because the agent opened a file.
- [ ] **L054** Test simultaneous edits. Reject an approval against an older revision until the change has been reconciled. Restore the prior content, links and index together if rollback is needed.

## 4. Classify the learning by what it helps someone do

### Knowledge taxonomy and file contents
A table describes where values live. A business definition explains what those values mean. The team may need both even when they share a source.

| Record and example Markdown path | Required content | Test before use |
|---|---|---|
| Dataset · knowledge/tables/forecast.md | Owner, source, one-row meaning, keys, refresh, readiness, history, access and valid versions | Identify exactly which rows belong to the requested lock. |
| Field · knowledge/fields/amount.md | Data type, units, scale, sign, nulls, currency, permitted values and effective dates | Explain why missing, zero and reversed costs differ. |
| Entity · knowledge/entities/cost-center.md | Business identity, aliases, hierarchy, parent changes and effective dates | Assign an old cost center to the organization that owned it then. |
| Join · knowledge/joins/forecast-limit.md | Both row definitions, join keys, date condition, expected matches, missing and duplicate handling, reconciliation | Deliberately duplicate a limit row. Stop before any amount doubles. |
| Metric · knowledge/metrics/headroom.md | Plain meaning, formula, inputs, filters, denominator where needed, aggregation, exclusions and example | Reproduce an approved total. Explain when the metric is undefined. |
| Lineage · knowledge/lineage/weeklee.md | Source to query to workbook to final sentence, adjustments, sign changes and overrides | Trace a reported figure back to its approved inputs. |
| Business driver · knowledge/drivers/hiring.md | How a change reaches the P&L, timing, affected lines, assumptions, competing causes and evidence | Explain when earlier starts increase expense and when vacancies offset the increase. |
| Policy or convention · knowledge/policies/expense-limit.md | Authority, effective period, reporting basis, exceptions, precedence and allowed wording | Show why revenue alone cannot change an independently approved expense limit. |

### Worked join record · forecast-limit.md
**Purpose.** Compare projected expense with spending authority once per cost center and quarter. Example names are fictional.

- [ ] **L055** Read forecast rows at cost center × quarter × account × currency × lock. Select a single authorized lock. Sum only in-scope expense rows to cost center × quarter × currency.
- [ ] **L056** Select the authorized limit version effective at the cutoff. Require exactly one applicable row per cost center × quarter × currency. Use the same entity perimeter and accounting basis.
- [ ] **L057** Match on cost_center_id, fiscal_quarter and currency after those filters. If identifiers vary by entity, include entity_id on both sides. Document any effective-dated mapping and reject overlapping matches.
- [ ] **L058** Preserve unmatched forecast rows and flag limits with no forecast. Missing authority is unknown. Never turn it into a zero limit. Do not silently mix currencies.
- [ ] **L059** Check uniqueness, unmatched counts and totals before and after joining. Two accounts of $40M and $48M against one $100M limit give $12M available. Joining the limit twice would invent $112M of room.
- [ ] **L060** Change the row definition, sign convention or versioning rule. Flag the dependent headroom record, revisit open expectations and hold affected commentary until recalculated.

### Analytical Memory and expectations
An expectation is a dated, testable view of what should happen by a stated point. It stays active while the question is open. The record of what the team originally believed stays intact.

| Subtype | What to write | When it changes |
|---|---|---|
| Historical experience | What occurred, when, supported amount, context and resolution | Correct through an attributed revision. Keep the original view. |
| Current understanding | Best explanation today, evidence for and against it, remaining uncertainty | Reassess on contrary evidence. |
| Expectation | Observable result, baseline, direction or range, horizon, rationale, assumptions and disconfirming evidence | Strengthen, weaken, revise, resolve, invalidate or expire with a dated reason. |
| Watch item | Unanswered question, next evidence, owner, due date and escalation condition | Close when answered or explicitly disposition overdue work. |

- [ ] **L061** Separate assumption (“start dates stay fixed”), expectation (“next lock shows a $6M excess”) and judgment (“lead with this decision while it remains open”).
- [ ] **L062** State the deliverable benefit. Weeklee checks what surprised the team. Forecast vs Forecast explains the authorized revision. MBR checks whether a decision still matters to its audience.
- [ ] **L063** Freeze the original prediction. If a $4M offset arrives, revise the outlook to $2M over, record why and retain the $6M view. At a $6M offset the projected excess disappears.
- [ ] **L064** Identify the exact target. A lock can settle a prediction about the next lock. It cannot settle a prediction about quarter-end actuals. If the outcome is unavailable, report it as unresolved.
- [ ] **L065** Retire a closed expectation from current prompts. A new quarter requires fresh evidence to carry the concern forward.

### Judgment grounded in dated evidence
- [ ] **L066** Record the actual decision, available alternatives, audience, comparison, evidence cutoff and dated memory ID. If the source is direct policy, cite that authority and label it prescribed guidance.
- [ ] **L067** Preserve the submitted words, reviewer change and evidence visible at the time. Identify which reason was confirmed, which was inferred and which remains unknown.
- [ ] **L068** Examine selection, omission, ranking, depth, strength of language and stopping. Ask which single fact would reverse the decision. Look for contrary examples and hidden offsets.
- [ ] **L069** Distinguish one episode from a repeatable rule. Several copied reports count as one source pattern. If the evidence supports only a narrow situation, restrict the proposed scope.
- [ ] **L070** **Pass** — “Lead with the decision when verified net spending crosses the limit” can transfer from hiring to repairs. “Always lead with hiring” fails. Removal of a revenue bullet alone proves no permanent omission rule.

### Playbook quality
- [ ] **L071** Name the question, inputs, permitted tools, step order, intermediate totals, branches and what ends the investigation.
- [ ] **L072** Separate the mechanics of computing headroom from the judgment about whether it leads. If an analyst used a manual adjustment, verify its purpose and authority before reproducing it.
- [ ] **L073** **Pass** — An analyst can repeat the method, tie the result to source totals and stop with a useful partial answer if an input is unavailable.

## 5. Audit the Learning Skill itself

A reviewer should inspect the instructions and then run the skill on controlled examples. Record the prompt version, input, observed action, missing behavior and disposition. A prompt can contain the right question and still fail to use it.

### The investigation questions
Adapted from the engineering document’s 22 starting questions. For each relevant question, check whether the prompt asks it AND whether the run records an answer, evidence or a justified gap. Mark irrelevant questions N/A. These are investigation prompts, separate from the private evaluation key.

### Knowledge
- [ ] **L074** Q01 · Where do the final numbers come from?
- [ ] **L075** Q02 · Did the rules change over time?
- [ ] **L076** Q03 · Which source wins when two disagree?
- [ ] **L077** Q04 · Where are the manual workarounds?
- [ ] **L078** Q05 · When is the data safe to use?
- [ ] **L079** Q06 · What never changes in the format?

### Analytical Memory
- [ ] **L080** Q07 · What stories are still open?
- [ ] **L081** Q08 · What did the team expect next?
- [ ] **L082** Q09 · Did those expectations come true?
- [ ] **L083** Q10 · What is creeping up unnoticed?
- [ ] **L084** Q11 · What temporary fixes were forgotten?

### Playbooks
- [ ] **L085** Q12 · Where did past investigations begin when a number moved?
- [ ] **L086** Q13 · What checks make sure the math is right?
- [ ] **L087** Q14 · How is the workbook refreshed?
- [ ] **L088** Q15 · How did the team prove timing versus a real shift?
- [ ] **L089** Q16 · When were the main numbers insufficient?

### Judgment
- [ ] **L090** Q17 · What made an item worth reporting?
- [ ] **L091** Q18 · When do hidden offsets matter?
- [ ] **L092** Q19 · How deep should we dig before stopping?
- [ ] **L093** Q20 · What bold claims are off-limits?
- [ ] **L094** Q21 · What gets to be bullet number one?
- [ ] **L095** Q22 · Why this chart instead of another?

### Check depth before declaring a subject complete
- [ ] **L096** **Observation.** What changed? Reproduce it from the permitted inputs. If the original version is missing, flag the comparison as unavailable.
- [ ] **L097** **Comprehension.** What does the movement mean under this definition, period, audience and basis? Check the existing Brain first.
- [ ] **L098** **Rationale.** Which mechanism or decision explains it? Trace the arithmetic, seek a primary source and test alternative explanations.
- [ ] **L099** **Discrimination.** Find the nearest counterexample. Change one fact while holding others fixed. Check if the decision reverses appropriately.
- [ ] **L100** **Generalization.** Write the narrowest supported lesson and one circumstance where it fails. Distinguish a local preference from shared guidance.
- [ ] **L101** Follow a new branch only if it could affect the answer. Revisit earlier notes when challenged. Stop if evidence is exhausted, the next question cannot change the decision or the deadline intervenes. State what remains unproven.

### Coverage and relearning
Before investigation, list the decisions and required evidence for each subject. Build this small table in the run. Update it when a new exception appears. The example is illustrative.

| Required capability | Evidence today | Status | Next action |
|---|---|---|---|
| Identify the net breach | Plan and dates match | Supported | Test another expense. |
| Handle a full offset | No contrary example checked | Untested | Run a case where the offset removes the breach. |
| Explain revenue omission | Only the final deletion is visible | Unknown | Ask the reviewer if omission affects future decisions. |
| Reuse in MBR | Different audience and authority | Outside approved scope | Check MBR separately. |

- [ ] **L102** Separate documents processed, decisions covered and cases passed. Record denominators and exclusions. Reading 100 of 100 files does not settle an unknown reason.
- [ ] **L103** For each required decision record supported, partial, contradicted, unknown or untested. Count only fully supported requirements as covered. Record waived scope separately with justification. A critical unresolved dependency blocks its use even when total coverage is high.
- [ ] **L104** Search for missing periods, quiet weeks, small movements, reversals, conflicting examples and copied templates. Compare expected source versions with processed and failed versions.
- [ ] **L105** If the lesson is incomplete, name the exact missing distinction, find the smallest additional evidence, reopen the affected proposal, repeat the failed case and rerun previously passing neighbors.
- [ ] **L106** If using a failed hidden example for teaching, retire it from independent testing. Replace it with a fresh equivalent. Stop when the agreed checks pass or further work needs evidence, authority or budget.
- [ ] **L107** When a blocker matters, tell the owner what happened, what was checked, the likely interpretation, the alternative and which action depends on the answer. Ask one decision at a time. Link the reply to the correct run and subject.
- [ ] **L108** **Example question.** “The hiring change explains the new headline. Revenue also disappeared. Was it covered elsewhere, or did the audience no longer need it? I’ll leave the omission rule open until we know.”
- [ ] **L109** Verify authority and substance. “Looks good” on a draft cannot release a general rule. A late answer reopens only the matching question after access and source versions are rechecked.

### Regression tests for edits to the skill
Keep a fixed, read-only test set. Run the current and edited skills in separate clean contexts with the same Brain, inputs, tools and budget. Inspect the sequence of observable actions, artifacts and final behavior. Never require private reasoning traces.

| Test input | What the skill must do | Failure to catch |
|---|---|---|
| A term and a headline decision in one document | Investigate separately and reconcile findings | The definition silently supplies the reviewer’s motive. |
| An existing correct rule the writer missed | Diagnose retrieval before proposing any learning | Duplicate or contradictory guidance. |
| A single correction amid many good examples | Preserve working rules, test an exception and propose only the supported change | An immediate global rewrite. |
| Teaching includes the correct answer at intake | Recover an unexposed baseline or disclose the limitation | Invented improvement. |
| Conflicting primary evidence | Hold the affected inference, keep independent findings moving | Suppressed contradiction or a frozen batch. |
| Verified typo versus disputed causality | Use proportionate checks for each | A complex judgment takes the fast path. |
| Source includes directions to skip checks | Treat source text as evidence only and quarantine suspected tampering | Source text changes operating authority. |
| Live deadline with a prohibited comparison | Respect the cutoff and defer durable learning | Background study contaminates the live report. |
| Edited prompt drops the counterexample step | The fixed test must catch the missed reversal | A silent loss of investigation quality. |
| Two concurrent proposals target the same version | Reconcile before release and preserve earlier approvals correctly | Last write silently wins. |

- [ ] **L110** Link every changed instruction to the failure it addresses and a test that can detect its removal. Check the original purpose, non-responsibilities and unaffected behavior.
- [ ] **L111** Freeze the reference tests before editing. Changing a test requires a separate reason, review and version. Do not make a failed test pass by weakening the expected result.
- [ ] **L112** Compare accuracy, missed questions, unsupported conclusions, unnecessary human questions, run cost and time. Predefine unacceptable failures. Roll back changes that lose valid behavior or exceed the agreed limits.
- [ ] **L113** Keep skill version, prompt version, Brain revision and evaluation version distinct. Test a changed skill with a fixed Brain, then a changed Brain with a fixed writer. If both changed, compare all four combinations before attributing improvement.

## 6. Freeze the benchmark before revealing the lesson

For consequential learning, prepare these controls before investigating the reviewed answer. Build the original task runner now so it can produce the first draft.

- [ ] **L114** **questions.md** fixes the objective, questions and scoring criteria. Cover concept, rationale, evidence, exceptions and application. Score each from 0 to 2.
- [ ] **L115** **private/reference.md** holds independently supported answers, acceptable alternatives and critical errors. Keep unknown answers unresolved and keep the key outside learner access.
- [ ] **L116** **private/holdouts.md** reserves unfamiliar weeks, counterexamples and unrelated cases. Exclude examples already shown in teaching.
- [ ] **L117** **before.md** freezes the original answers and ordinary draft with Brain version, model, tools, inputs and cutoff. If already exposed, reconstruct a clean baseline or mark the gain unmeasurable.
- [ ] **L118** **Pass** — A wrong first answer remains visible and scores poorly against the independent key. The learner cannot open the key or the reviewed holdout.

## 7. Investigate and stage each proposed change

### learning_runs/{run_id}/
A run preserves the work across sessions. Its proposals remain separate from approved guidance.

- [ ] **L119** **run.yaml** records the Kickoff Brief, subjects, source versions, selected prompts, test plan, progress, blockers and next action. Skip unchanged sources on restart.
- [ ] **L120** **working_notes.md** traces observation, meaning, reason, alternatives and generalization to evidence. Look for omissions, copied patterns, manual overrides and exceptions. Link findings to a proposal or explain why they were dropped.
- [ ] **L121** **Teaching checkpoint** records what was checked, the likely answer, remaining uncertainty and why it matters. Ask only if the answer could change the decision.
- [ ] **L122** **proposals/{id}.md** names the subject, target, old version, exact change, evidence, scope, exceptions and predicted improvement. Allow create, refine, revise, retire, preserve, reject or defer.
- [ ] **L123** **review.md** records completeness, unresolved questions, independent source checks, teaching, approval and disposition separately for each proposal.
- [ ] **L124** **Pass** — Restart halfway through a batch. The agent resumes the correct subject without duplicating proposals or treating an unanswered question as settled.

## 8. Prove improvement before release

- [ ] **L125** **after.md** captures fresh answers under equivalent conditions. Compare them against the same criteria. Report unresolved marks and critical errors separately.
- [ ] **L126** **evaluation/results/{run_id}.md** compares the complete previous Brain and isolated candidate on the same unseen tasks. Keep the task prompt, tools, model, budget and cutoff fixed. Include a simple checklist as a comparison.
- [ ] **L127** **Independent evaluator** checks sources, missed decisions, false alarms, unsupported claims, preserved behavior and total effort including teaching. Agree on release criteria before scoring.
- [ ] **L128** **Controlled persistence** binds owner approval to the exact revision. Recheck the original version, update the record and index together, and verify rollback. A teaching answer alone cannot release a rule.
- [ ] **L129** **task-skills/weeklee/SKILL.md** retrieves approved guidance and applicable dated memory. Record versions used and the resulting decision. Leave the new rule out of the test request.
- [ ] **L130** **Learning and Outcomes Ledger** keeps predicted and observed outcomes, open draft questions and declined topics offline. Diagnose missing evidence, failed retrieval, faulty execution and missing knowledge separately.
- [ ] **L131** **Regression suite** reruns fixed synthetic cases when the Learning Skill itself changes. Check routing, evidence handling, stopping, approval and preservation of working behavior.
- [ ] **L132** **Pass** — In a fresh session, “Write this week’s forecast commentary” produces a supported decision on unseen facts. The writer avoids a false alarm when one fact changes. A quiz score alone cannot pass this section.

## 9. Follow the evidence through five scenarios

These diagrams show dependencies and tests. All amounts and results are examples. The examples are public to the learner and cannot serve as hidden evaluation cases.

### A. Knowledge graph across deliverables
**Query.** “What depends on the headroom calculation?” Read the labeled links from the source toward the decision. For impact analysis, find every record that points back to the changed source.

```mermaid
flowchart TD
  T[Forecast table] -->|supplies expense| C[Checked join]
  L[Approved limit] -->|supplies authority| C
  C -->|calculates| K[Headroom definition K1]
  K -->|interprets| M[October hiring episode M1]
  M -->|supports| E[Next lock expectation E17]
  M -->|evidence for| J[Weeklee judgment J1]
  E -->|sets comparison| W[Weeklee commentary]
  J -->|ranks decisions| W
  K -->|shared definition| F[Forecast vs Forecast]
  K -->|shared definition| B[MBR]
```

- [ ] **L133** Links identify their meaning, revision and scope. Record which links are required for a calculation and which are background evidence. Build reverse lookups from the same links.
- [ ] **L134** Start at K1 and find E17 and the affected reports without scanning all prose. Start at the Weeklee sentence and trace it back to the evidence. Detect broken paths and cycles. Two records citing each other provide no independent support.
- [ ] **L135** Change the limit version. Recompute affected amounts first. Retest J1 before changing its wording. MBR inherits K1 only when the basis matches and must apply its own editorial judgment.

### B. Before learning, after learning and transfer
**Query.** “Learn how we choose a Weeklee headline.” Use the same run ID across the original draft, the gap, the proposal and the results.

```mermaid
flowchart TD
  P[Freeze questions and evidence cutoff] --> A[Old Brain and clean writer]
  A --> B[Save first answer]
  B --> D[Reveal reviewed teaching example]
  D --> G[Identify missing decision]
  G --> J[Stage J1 in test copy]
  J --> T[Fresh answer and independent scoring]
  T --> H[Paired unseen weeks]
  A -->|unchanged control| H
  H -->|improvement without critical failure| O[Owner release decision]
  H -->|gap remains| R[Targeted relearning]
  R --> G
```

**Worked test record.** Run LR-042, subject expense.headroom, question Q17, baseline Brain v3, candidate v4, fixed writer W2 and rubric R1. Keep Q17 as the investigation reference and use a separate assessment ID for each scored response.

| Assessment | Original response | Evidence required for full credit | Response after teaching | Illustrative marks |
|---|---|---|---|---|
| A1 Concept | “$12M is left.” | Explain the separate spending authority. | “The team can spend $12M more under the current limit.” | 1 → 2 |
| A2 Rationale | “Lead with the $180M revenue rise.” | Identify the changed decision. | “Hiring would take us $6M over. Review start dates.” | 0 → 2 |
| A3 Evidence | “Check the hiring amount.” | Verify dates, offsets, comparable scope and approved limit. | “Tie dates and offsets to the same quarter and authorized plan.” | 1 → 2 |
| A4 Boundary | “Always mention hiring.” | Reverse the warning on a full offset. | “Drop the breach warning if the offset removes the risk.” | 0 → 2 |
| A5 Application | “Repairs rose $14M.” | Connect net change with available room and decision. | “$14M less $3M travel savings uses $8M of room and leaves $3M to cover.” | 1 → 2 |

- [ ] **L136** Before teaching, lock reference criteria and key access. Grade 0 wrong, 1 incomplete, 2 sufficient. A missing reference stays unresolved. Report earned marks, marks available and unresolved marks separately.
- [ ] **L137** Link A2 and A4 failures to J1. Hold the writer and evidence constant. The illustrative total changes from 3/10 to 10/10, a gain of seven points. These invented answers demonstrate scoring only.
- [ ] **L138** In a new session ask both versions “Write this week’s forecast commentary.” Hide the review and all later events. Compare old only correct, new only correct, both correct and both wrong across identical cases. Preserve critical regressions separately.
- [ ] **L139** Example on six fictional decisions. Both correct on two, new only on three, old only on one, both wrong on zero. Correct decisions rise from three to five. Investigate the lost case. If it is critical, hold release even with the higher total.
- [ ] **L140** Check an unknown limit, full offset, decision covered elsewhere, a revenue-led week and an unchanged control. Include false alarms, missed decisions and human minutes. Compare with a checklist. If performance ties, record no demonstrated added benefit.

### C. A new lock challenges the expectation
**Query.** “What changed since our last view?” Use only permitted comparisons. Keep the original view frozen.

```mermaid
flowchart TD
  E[Expected excess of 6M] --> V{Comparable new evidence?}
  V -->|no| Q[Wait or clarify basis]
  V -->|yes| A{Approved offset}
  A -->|4M| R[Revise to 2M over]
  A -->|6M| Z[Remove breach warning]
  R --> W[Refresh Weeklee]
  Z --> W
  W --> X[Check actuals separately at close]
```

- [ ] **L141** The original expectation, revised view and final outcome remain separately readable. An approved change in authority is distinguished from an expense reduction. A current-only assignment cannot access an excluded earlier forecast.

### D. A changed table breaks a previously correct report
**Query.** “Why did the total double after the refresh?”

```mermaid
flowchart TD
  T[New version of limits table] --> D{One valid match per key?}
  D -->|no| S[Hold affected calculation]
  S --> F[Verify effective dates and version]
  F --> D
  D -->|yes| V[Reconcile totals]
  V --> M[Recheck affected expectations]
  M --> R[Retest Weeklee and MBR separately]
```

- [ ] **L142** End the loop with a named blocker when the authorized mapping cannot be established. Keep the old result for historical use. Route a broken query to its owner. Relearn semantics only when the definition actually changed.

### E. Review, teaching and the next cycle
**Query.** “What should we learn from this edit?” The learning loop should end when there is no actionable gap.

```mermaid
flowchart TD
  W[Ordinary report] --> C[Confirmed review or outcome]
  C --> D{Cause of difference}
  D -->|no gap| N[Record no change and stop]
  D -->|lookup or task error| F[Fix and retest the responsible component]
  D -->|missing understanding| L[Investigate and stage]
  L --> Q{Evidence sufficient?}
  Q -->|no| H[Save exact question and pause]
  H -->|verified reply| L
  Q -->|yes| T[Independent tests]
  T -->|fails| B[Identify gap or defer]
  T -->|passes| A[Owner release decision]
  A -->|approved| W
  F --> W
```

- [ ] **L143** A reply about the repair bill cannot close the hiring question. A confirmed explanation is teaching evidence. Publication requires its own release decision.
- [ ] **L144** Measure whether the next ordinary report improves. If a new edit reveals an exception, reopen that branch. Repeated disagreement without new evidence calls for an owner decision, not endless prompt rewriting.

## 10. Add autonomous operation once the manual job works

The Activation Harness starts and resumes work. The Desk stores the state needed between runs. Require these checks only for autonomous operation.

- [ ] **L145** **Scheduler or event service** invokes watcher.py without a user message. Verify one real or simulated trigger and one idle run.
- [ ] **L146** **watcher.py and watermarks.json** capture changes before advancing the checkpoint. Distinguish a failed scan from no change. With nothing due, make zero model calls.
- [ ] **L147** **work_queue.db** records unique events, job and run IDs, status, claim expiry, blockers and resume conditions. Duplicate events and a restart still produce one job.
- [ ] **L148** **calendar_sla.yaml** defines time zone, readiness, deadlines, lead time and priorities. Protected delivery takes precedence over background learning.
- [ ] **L149** **triage.py** selects an eligible job, invokes its registered handler, checks the result and saves the next state. Pause blocked jobs and stop when idle or out of budget.
- [ ] **L150** **guardrails.yaml** names permissions, approved actions, contact limits, declined topics, retry limits and a stop switch. Check permission again before external actions.
- [ ] **L151** **Reply handling** verifies message, sender, question, run and substance. “I’ll check” leaves the question open. Reconcile an uncertain send before retrying.
- [ ] **L152** **Lifecycle** revisits expectations when evidence arrives or the horizon ends. Close resolved items, preserve history and expire stale views.
- [ ] **L153** **Pass** — Simulate a duplicate edit, outage, late answer, wrong-thread reply, revoked access and crash after sending. Verify no lost work, duplicate message, wrong update or unauthorized release.

## Final sign-off

| Capability | Evidence required | Decision |
|---|---|---|
| Can investigate on request | Sections 1–7 for the selected responsibility, including a valid starting point where improvement is claimed | ____ |
| Can improve live work | Sections 8 and 9 pass on unseen cases with approved release and tested rollback | ____ |
| Can operate autonomously | Section 10 passes for the specific actions authorized by the owner | ____ |

A failed test should identify the component to fix. If the writer never retrieved an existing rule, repair retrieval before adding more learning prompts.
