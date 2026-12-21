# Observer Agent — From Completed Work to Reusable Learning

The Observer Agent coordinates a complete learning cycle around recurring assignments. It records what the assignment required, what the analyst could know at the time, what independent review established, and which changes could help the next analyst. Successful checks, justified restraint, unresolved questions and mistakes all belong in that cycle.

The goal is a small, useful store of guidance that improves later unfamiliar work. Completing a checklist, writing more notes or receiving approval does not by itself prove learning. That proof comes from later assignments where the right guidance reaches a decision and supports a sound result.

This README walks through the workflow in execution order. **Steps 01–17 correspond exactly to the seventeen gates in the engine. Step 00 is preparation before those gates. Step 18 describes later reuse assessment, outside the gate sequence.** Each step explains its purpose, dependencies and resulting record.

![The seventeen execution gates](images/assignment-workflow.svg)

## Start here

```bash
python3 -m pip install -r requirements.txt
npm install --prefix studio
npm start --prefix studio
```

Open http://127.0.0.1:4173. Choose the completed synthetic support case to inspect all seventeen gates, or create an assignment to work through them. Synthetic cases demonstrate the workflow and always earn zero learning credit.

The [CLI walkthrough](guides/8-assignment-learning.md) uses the same engine as the Studio. The [execution contract](skill/references/execution-contract.md) defines the full working rules, and the [machine catalog](code/workflow.json) defines the exact gate names, roles and required fields.

## How the stages depend on each other

| Stage | Steps | Needs | Produces |
|---|---|---|---|
| Define the work | 00 | A responsibility, owner and permitted evidence sources | A bounded assignment and the correct route |
| Prepare the assignment | 01–02 | Assignment definition and host access controls | A permitted cutoff packet and isolation evidence |
| Turn 1 — Perform the work | 03–05 | The permitted packet and applicable guidance | Frozen analysis, draft and supporting records |
| Turn 2 — Independently review | 06–08 | Frozen Turn 1 records and cutoff inputs | Independently checked calculations and reviewed findings |
| Turn 3 — Discover reusable learning | 09–13 | A verified pair and the permitted findings | Minimal, classified and independently reviewed proposals |
| Preview and decide | 14–17 | Reviewed proposals and the current note store | A validated private preview and exact owner decisions |
| Test later reuse | 18 | Later unfamiliar work and relevant approved guidance | Evidence of useful reuse, restraint, missed opportunities or harm |

Every numbered gate requires completion of the preceding gates. The dependencies below also identify the particular evidence that makes each step meaningful. A missing input remains missing; a blocked review cannot be replaced by an assumption.

## Step 00 — Define the responsibility and choose the route

**Depends on:** An identified owner, the purpose of the deliverable, the assignment boundary and permission to use the relevant evidence.

Describe the real job before evaluating an analyst. Identify who uses the result, which questions it must answer, which sources support those questions, what other work it depends on, and when the work repeats. Put company-specific reporting conventions, benchmarks and calendars in the team profile. The general workflow can serve financial reporting, support reviews and operational work.

Choose the appropriate route. A scoped lookup only retrieves existing guidance and creates no learning run. Undefined work starts with design. Software defects go to engineering. Direct teaching and source investigation use their own bounded evidence routes. A paired assignment uses Steps 01–17 below.

**Result:** A clear assignment profile and an appropriate route, with responsibilities and problem dependencies established before analysis begins.

## Step 01 — Prepare the cutoff packet

**Engine gate:** Prepared · **Responsible role:** Coordinator

**Depends on:** Step 00, owner authorization, a pinned team profile and an explicit cutoff with a timezone.

Record the assignment, charter, source contract, available inventory, cadence and permitted packet. Keep three things distinct: what sources the assignment requires, what was actually available at cutoff, and what evidence the analyst eventually uses. Record whether guidance lookup found a match, found no match, reached an empty store or was unavailable.

**Result:** A neutral, versioned starting point. Later review can judge the analyst against information that was actually permitted and available.

## Step 02 — Verify the analyst's access boundaries

**Engine gate:** Isolation verified · **Responsible role:** Coordinator

**Depends on:** Step 01 and a host capable of enforcing the required read, write, tool and context restrictions.

Capture host evidence that the analyst can read only permitted material, write only within the assigned boundary, and cannot receive excluded prior context or external hints. Record the external-tool and delegation restrictions. The local coordinator records this evidence; the host must enforce the actual restrictions.

**Result:** An isolation record supporting a fair blind assignment. A checkbox or a session name alone cannot demonstrate isolation.

## Step 03 — Complete and freeze the analysis

**Engine gate:** Analysis frozen · **Responsible role:** Analyst

**Depends on:** Step 02, the cutoff packet and applicable permitted guidance. No executive draft should exist yet.

Investigate the live evidence, reproduce material calculations, reconcile totals and identify meaningful comparisons. Use exact calculation tools where appropriate. Preserve missing values, zeros, signs and unresolved differences accurately. Record observable checks, source locations, results and limitations. If the evidence does not support a business explanation, keep that explanation unresolved.

**Result:** Frozen analysis, calculations, an evidence manifest, limitations and an access audit. Drafting can now depend on completed findings.

## Step 04 — Draft from verified findings

**Engine gate:** Draft recorded · **Responsible role:** Analyst

**Depends on:** The frozen analysis from Step 03.

Write the deliverable using supported findings. Record concise editorial decisions about which findings lead, what belongs in the summary or detail, and what can be omitted. Verify each figure's metric, entity, period, comparison, basis, unit and sign. Check the whole package for contradictions, double counting and lost qualifications. An unchecked claim requires further verification before it enters the prose.

**Result:** A draft linked to its findings, editorial decisions, figure checks and a whole-package review.

## Step 05 — Freeze the complete first-turn package

**Engine gate:** Turn 1 frozen · **Responsible role:** Coordinator

**Depends on:** Steps 03–04, a completed access audit and a plain-language review.

Check that the draft, analysis, evidence manifest and decision record are complete and understandable. Review the available access evidence for contamination. Preserve the original package so later feedback cannot silently rewrite the work that was evaluated.

**Result:** A frozen Turn 1 package ready for independent review. Audit records describe observable actions and evidence; they must not request or store private model reasoning.

## Step 06 — Independently reproduce the material calculations

**Engine gate:** Independent math frozen · **Responsible role:** Reviewer

**Depends on:** Step 05, the original cutoff inputs and a reviewer distinct from the Turn 1 author. The human reference must remain unopened.

Reproduce material calculations, reconciliations and comparisons directly from the permitted inputs. Establish what the evidence supports before reading the human report. This gives the comparison an independent numerical basis and avoids treating either the analyst's draft or the human report as automatically correct.

**Result:** Frozen independent calculations and tie-outs, recorded before reference access.

## Step 07 — Release the matching human reference

**Engine gate:** Reference released · **Responsible role:** Coordinator

**Depends on:** Step 06 and a reference matched to the assignment's edition, audience and reporting basis.

Release the permitted human-reviewed material only after independent calculations freeze. Record the reference's edition, intended audience, basis and exclusions. Differences in reporting scope or historical layout must remain visible when the reviewer compares the two outputs.

**Result:** A documented reference release with clear comparison boundaries.

## Step 08 — Compare the work and freeze the reviewed findings

**Engine gate:** Turn 2 frozen · **Responsible role:** Reviewer

**Depends on:** The frozen Turn 1 package, independent calculations and the reference released in Step 07.

Compare financial or operational meaning, presentation, supported decision attribution and continuity. Classify findings as a confirmed catch, an additional finding pending human review, a confirmed false alarm, a missed understanding or an unsupported reference. Human omission alone does not establish a false alarm. Group downstream symptoms of one supported cause into one finding.

Record unresolved owner questions. Keep the raw business-driver flag tally, identities, counts and votes private to Turn 2. Later discovery receives reviewed findings without that raw tally.

**Result:** A frozen comparison, identified findings, continuity assessment and owner questions.

## Step 09 — Verify the pair and authorize the discovery subset

**Engine gate:** Pair verified · **Responsible role:** Coordinator

**Depends on:** The frozen records from both turns, their identities and versions, and the reviewed finding IDs from Step 08.

Check the pair's integrity, coverage and permitted evidence. Mark the pair verified, partial or blocked. Partial verification permits discovery only on the explicitly verified findings. A blocked pair cannot proceed into discovery.

**Result:** An explicit set of finding IDs that the learner may use. This boundary prevents unsupported parts of a run from becoming reusable guidance.

## Step 10 — Classify each learning candidate

**Engine gate:** Classified · **Responsible role:** Learner

**Depends on:** Step 09's verified subset, the assignment charter and the rules for the five guidance drawers.

Consider mistakes, sound decisions, justified restraint and open developments. Assess how far the evidence reaches through observation, comprehension, rationale, discrimination and generalization. A single observation does not automatically justify a permanent rule.

Give each candidate seven tags before searching the store: drawer, scope, subject, source, deliverable, assignment and learned-via. Choose one primary drawer.

| Drawer | What belongs here | What the entry depends on |
|---|---|---|
| Knowledge | Stable definitions, conventions and domain facts | An authoritative definition or supported invariant |
| Expectations | Active commitments and explicit analyst inferences | An owner, settlement criteria, break conditions and expiry |
| Memory | Resolved historical patterns and precedents | A resolved period, preserving what was known then beside what is known now |
| Playbooks | Repeatable checks and conditional investigation procedures | Defined inputs, methods, stopping conditions and escalation rules |
| Judgment | Conditional framing, prioritization, omission and flag decisions | Observable triggers, exceptions and facts that would reverse the action |

**Result:** Classified candidates with evidence depth and retrieval scope. See the [kind definitions](skill/references/types-of-learning.md) for the detailed storage rules.

## Step 11 — Search existing guidance and inspect dependencies

**Engine gate:** Lookup recorded · **Responsible role:** Learner

**Depends on:** Step 10's candidate tags and access to the relevant current guidance.

Search meaning, triggers, audience and exceptions as well as matching tags. Inspect reverse dependencies before changing or retiring a note. Distinguish an empty store or no matching guidance from a failed lookup. If existing guidance already handles the decision, retain it. If a sound note failed to reach the analyst, repair retrieval or handoff rather than creating a duplicate.

**Result:** A recorded lookup, the relevant current text and its dependencies, establishing the baseline for any proposed change.

## Step 12 — Propose the smallest supported change and stress-test it

**Engine gate:** Discovery recorded · **Responsible role:** Learner

**Depends on:** Verified findings, classified candidates and the current guidance inspected in Step 11.

Compare exact current and proposed text. Consider additions, refinements, narrowing, merging, superseding, retirement, profile revision, owner questions and no change. Preserve conditions and exceptions. Keep confidential period values and restricted source text out of durable guidance.

Every candidate receives five stress checks.

1. **Baseline comparison:** What precisely changes from the current guidance?
2. **Event deduplication:** Are repeated weekly observations actually one underlying event?
3. **Reversal:** Which fact visible at decision time would reverse a conditional action?
4. **Three regimes:** Does the wording hold in a quiet or absent case, a reversed case, and an extreme or competing-forces case?
5. **Adjacent and combined use:** Does the guidance still work on a related problem and alongside other retrieved notes?

**Result:** An explicit disposition and supporting evidence for each candidate. No change is a valid learning outcome when the existing store already serves the task.

## Step 13 — Independently review the proposed learning

**Engine gate:** Independent review · **Responsible role:** Discovery reviewer

**Depends on:** Step 12's exact proposed text, verified evidence and the charter.

Have a separate reviewer assess whether a fresh analyst can understand the proposed note on its own. Check its action, purpose, conditions, exceptions and evidential support. Return unclear or unsupported proposals for repair before they advance.

**Result:** An independent review of the discovery proposals, ready for mechanical validation.

## Step 14 — Validate the proposed changes

**Engine gate:** Validated · **Responsible role:** Coordinator

**Depends on:** Step 13 and structurally complete proposals linked to verified findings.

Validate note structure, required drawer fields, controlled tags, candidate-to-note consistency and references. Review the relevant privacy and dependency requirements. Mechanical validation catches structural errors; substantive review still determines whether the guidance is sound.

**Result:** A validated set of candidate changes eligible for preview construction.

## Step 15 — Build the complete private preview

**Engine gate:** Preview · **Responsible role:** Coordinator

**Depends on:** Step 14, the current note store and the exact reviewed changes.

Build an isolated copy of the resulting store with the proposed changes applied. Include the surrounding notes and rebuilt retrieval structures so reviewers can inspect the effect on the whole store. Keep live notes, original run records and backups unchanged.

**Result:** A concrete private preview of what the proposed store would contain.

## Step 16 — Review retrieval and behavior in the preview

**Engine gate:** Preview reviewed · **Responsible role:** Preview reviewer

**Depends on:** The actual preview from Step 15 and a reviewer independent of the proposal author.

Inspect how the changed guidance retrieves, whether audience exclusions hold, whether dependencies and reverse links remain sound, and whether unrelated notes changed unexpectedly. Review the resulting store itself, including the interaction between changed and existing guidance.

**Result:** An independent assessment of the preview, with required corrections resolved before owner review.

## Step 17 — Record the owner's decision on each exact proposal

**Engine gate:** Owner review · **Responsible role:** Owner

**Depends on:** Step 16 and the exact reviewed version of every decision item.

Present each item's current and proposed text, intended audience, triggers, supporting and contrary evidence, dependencies, risks and recommendation. Record approve, edit, defer or reject separately for each item. Bind decisions to the exact proposal fingerprints. Changed wording requires renewed validation and review. Silence and acceptance of an assignment draft do not approve a durable note.

Close with what was learned, what is proposed to change for future work and what remains unproved. **This version ends at private preview. Recording approval does not publish notes to the live store.**

**Result:** Explicit owner decisions and a bounded learning outcome, with no unsupported claim of future improvement.

## Step 18 — Test reuse on later unfamiliar work

**Assessment after the gates; this is not an eighteenth engine gate.**

**Depends on:** Relevant approved guidance, later unfamiliar assignments, ordinary scoped lookup and independent evidence of what reached each decision. Any future publication requires a separately authorized capability; the current private-preview workflow does not provide it.

Evaluate later work in calendar order without reminders of past lessons. Record one of five outcomes for each relevant note.

| Outcome | Evidence needed |
|---|---|
| Useful reuse | The condition arose, the note was retrieved, and its application supported a sound decision |
| Justified non-use | The note was evaluated and correctly left unused because the facts or conditions differed |
| Missed opportunity | The note fit the situation, but retrieval, handoff or application failed |
| Harmful application | Applying the note caused an error, requiring review for narrowing or retirement |
| Insufficient evidence | The opportunity did not arise or the necessary independent review was unavailable |

A good decision made without retrieving the note earns no credit for the guidance store. An optional, separately authorized correction replay can test a repair on the original assignment, but it preserves the original run and earns no new event or transfer credit.

Measure actual effort alongside quality and coverage. Keep model and stage usage, input/cache/output tokens, review time, elapsed time and reused calculations distinct. Missing measurements remain unknown. Easier work, reduced coverage or a model change cannot establish savings. Cross-assignment reuse requires both owners to confirm definitions, evidence rights and audiences.

**Result:** Evidence about whether the guidance helped, where it failed and which specific layer needs repair.

## Where the workflow lives

| File or directory | Responsibility | Relationship to the workflow |
|---|---|---|
| [code/workflow.json](code/workflow.json) | Gate catalog, roles and required fields | Shared definition consumed by the engine and Studio |
| [code/tools/assignment.py](code/tools/assignment.py) | Ordered transitions, frozen records, role exports, previews and transfer assessments | Executes the assignment lifecycle |
| [skill/SKILL.md](skill/SKILL.md) | Agent-facing instructions and route selection | Directs use of the execution contract |
| [skill/references/execution-contract.md](skill/references/execution-contract.md) | Evidence, review, discovery and reuse rules | Explains what valid completion means |
| [studio/](studio/) | Local interface and bridge | Presents the same gates and accepts their evidence fields |
| [report-agents/write-report/SKILL.md](report-agents/write-report/SKILL.md) | Reporting-agent instructions | Defines how permitted guidance informs reporting |
| [skill/checklist/learning-skill-checklist.md](skill/checklist/learning-skill-checklist.md) | Review checklist | Checks alignment with the shared contract |
| [guides/repository-audit.md](guides/repository-audit.md) | File-level repository review | Records the scope of the repository alignment work |

## What the software enforces and what the host must supply

The engine enforces ordered records, distinct review identities, verified discovery subsets, typed candidate fields, exact owner version binding and unchanged evidence. It builds the resulting store in an isolated preview. Role exports omit raw private flag tallies.

The host must enforce fresh model contexts, file and tool access, and authenticated identities. This local coordinator does not launch or isolate model sessions. Textual evidence needs substantive human or independent review; entering a review statement does not certify its truth.

All live note publication shortcuts are disabled in this preview-only version. Existing approved notes remain readable. Version 1 runs remain historical and are never upgraded automatically. Private data under `brain/` and `examples/` stays untracked. Git ignore rules do not enforce access isolation.

## Verify the implementation

```bash
python3 -m unittest discover -s code/tests
npm --prefix studio test
python3 code/tools/brain.py check
```

Tests cover mechanical behavior with synthetic data. Real transfer and effort savings require measured future work. The [skill review](skill/last-skill-check.md) records verification limits.
