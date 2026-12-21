![The Institutional Learning Loop: learn from work so the next agent can handle the next assignment better](images/assignment-hero.svg)

**Can a fresh agent perform the next assignment better without asking the team to teach the same lesson again?**

The Institutional Learning Loop gives an agent a way to discover what good work requires, attempt an assignment independently and investigate its decisions. It then proposes what should influence future work. A later agent must demonstrate whether that learning helps.

[The problem](#the-problem) · [The approach](#the-answer) · [A worked example](#find-the-cause-before-writing-a-lesson) · [What carries forward](#what-should-carry-forward) · [Evidence of improvement](#how-we-find-out-whether-learning-helped) · [Open the Studio](#try-learning-studio) · [Full assignment](#start-with-one-private-assignment)

## Try Learning Studio

From the repository root with Node.js 22 or newer, npm and Python 3.10+ in an active virtual environment, run

```bash
python3 -m pip install -r requirements.txt
npm ci --prefix studio
npm start --prefix studio
```

Open [Learning Studio](http://127.0.0.1:4173) and choose **New practice run**. [Follow the expense example](guides/2-how-it-learns.md) from the original recommendation to its evidence, the proposed repair and a later test.

Choose **New assignment** to capture a single decision with one original text source and a repair or no change. For linked decisions, multiple sources or specialist drafts, [prepare the full records](#start-with-one-private-assignment) and refresh the run list. The Studio reads the same local files and can freeze an attempt, check a preview and save comparisons.

This is a local coordinator and reviewer workspace. Keep it outside the independent analyst’s access. Separate agents perform the work in their own sessions. The UI records their outputs and the reviewer’s assessment. It cannot launch isolated agents or publish guidance.

## The problem

When an analyst asks an AI to investigate a timing adjustment, much of the analytical direction has already been supplied. The analyst noticed the issue, remembered its history and chose the question.

Delegating weekly commentary asks the agent to supply that direction. It must notice important developments, choose useful questions and recognize what the evidence cannot settle. Across later updates, it must revisit open expectations and let go of explanations that no longer hold.

A finished report shows what someone communicated. It rarely shows every check, why another finding was omitted or what information arrived too late. Copying it can carry yesterday's conclusion into a different situation. A successful attempt alone does not establish what helped or whether the approach will transfer.

The aim is to turn experience into useful future decisions, with its evidence and limits intact. The learning process must demonstrate what it adds to strong task instructions and retrieval.

## The answer

**Start with the responsibility, observe the work and learn only what the evidence supports.**

The agent defines the assignment, identifies the questions it must resolve and works with the permitted inputs. A separate review examines its successes, mistakes and limitations before proposing a reusable change.

This keeps three things distinct:

![Required competence describes the job; an observed attempt records this occasion; reusable guidance helps future work](images/competence-attempt-guidance.svg)

The **Learning Profile** describes the competence required. The **attempt** shows what happened on one occasion. The **Brain** holds approved, reusable understanding and guidance. A good profile is not proof of a good attempt, and approving a lesson does not prove that it improves later work.

## Discover what competent work requires

Learning begins before the first attempt. The coordinator uses the team's brief, permitted examples, demonstrations and corrections to propose what the job requires. The owner settles important boundaries the evidence cannot resolve; they should not have to describe every step.

| Establish | Question to answer | Result |
|---|---|---|
| **Responsibility** | Who relies on this work, what decision does it support and how could an apparently complete answer still fail them? | Scope, accountable duties, output requirements and human decision points |
| **Learning Profile** | What must competent work recognize, resolve, qualify or leave open? | Current known problems, dependencies, required capabilities and stopping criteria |
| **Resource requirements** | What evidence would settle each important question, and what is actually available? | Permitted sources, versions, availability cutoff, missing inputs and affected conclusions |

The **Order of Problems** maps the questions the assignment must address. The agent chooses its investigation path from current evidence. Stopping criteria say when it can conclude or must qualify an answer. These serve different purposes; they do not prescribe one fixed sequence.

The profile stays open to new problems. It describes the required standard, independently of the agent's current ability or available notes. An empty Brain does not lower that standard; a missing input does not establish a lack of skill.

## Attempt, review and discover learning

The full assignment exercise follows three stages, with setup before it and evaluation afterward:

![Define the responsibility, profile and resources; perform and freeze an independent attempt; review decisions; propose warranted learning; prepare a private preview; evaluate future performance](images/assignment-learning-cycle.svg)

| Stage | What happens | Evidence retained |
|---|---|---|
| **Turn 1: independent attempt** | A fresh task agent uses permitted evidence and applicable approved guidance, without the reviewed answer. It investigates, produces the result and records important actions. | Original output, located observations, checks, findings, qualifications and concise decision summaries |
| **Turn 2: comparison and attribution** | A separate reviewer checks the evidence before comparing the confirmed human report. It traces what worked or failed through inputs, investigation, analysis and communication. | Supported findings, competing diagnoses, missing evidence and the limits of the comparison |
| **Turn 3: learning discovery** | The coordinator compares with existing guidance and selects the smallest warranted change. Type-specific specialists develop substantive learning in separate contexts. | Proposed record changes or owner-directed repairs, their evidence, boundaries and expected effect |

Freeze the attempt and setup before exposing the reference answer. Preserve observable work and concise reasons; never rewrite the original or invent a past rationale after seeing the answer. The trace does not request private internal thoughts.

The human report is evidence of what was communicated, not an automatic answer key. Different wording or a supported extra finding can be correct. Later information cannot establish that the agent should have guessed it before the cutoff.

Not every request needs all three turns. A lookup can end with an answer. Direct teaching can establish a scoped fact or convention. Source and process study can develop understanding without recreating an entire report. The coordinator chooses the route proportionate to the question and evidence.

## Find the cause before writing a lesson

Consider an **illustrative** weekly finance assignment. The agent describes a lower expense outlook as permanent savings. The human report describes expenses moving into a later period.

That difference starts an investigation. It does not establish which lesson to teach.

| What the evidence establishes | Appropriate response |
|---|---|
| A required supporting schedule was unavailable | Resolve the resource limitation and qualify the affected conclusion |
| The schedule was available, but the relevant check was not performed | Investigate question selection, retrieval, activation or execution before choosing the remedy |
| Located work shows that expense timing was misunderstood | Develop the missing knowledge and test its application |
| The analysis established timing, but the writer dropped its qualification | Repair the writing decision or handoff |
| Correct approved guidance existed but was not retrieved | Repair retrieval; another copy of the lesson does not solve the problem |
| The explanation became available only after the cutoff | Preserve the evidence limitation; that later fact does not establish an analytical failure at the time |
| The available trace cannot distinguish the causes | Keep competing diagnoses open and identify the smallest check that could distinguish them |

A result can have several contributors, and several errors can share one cause. Trace the evidence backward through the work and forward through its consequences. A model's retrospective explanation alone cannot establish its earlier internal cause.

Suppose the evidence supports a useful method for distinguishing timing from a lasting change. The proposal should explain what to check, when that check matters, what would reverse the interpretation and when to stop. It should help a later agent handle a different expense movement without assuming that every decrease is timing.

This example describes the intended process. It is not a completed financial exercise or a measured improvement result.

## What should carry forward?

Learning discovery reviews the whole verified assignment. A mistake can expose missing understanding; a successful choice can reveal useful judgment; correct work can establish a business development worth following. A new note is only one possible result. Resource repairs, retrieval repairs, task-skill changes, profile revisions and **no change** are also useful outcomes.

The Brain has five logical responsibilities:

| Responsibility | What future work can use | Boundary |
|---|---|---|
| **Knowledge** | Definitions, data meaning, established relationships and prescribed conventions | A definition does not establish the cause of today's movement |
| **Playbook** | Ways to develop questions, select evidence, investigate, execute and stop | Investigation reasoning and execution mechanics retain distinct roles |
| **Judgment** | Criteria for significance, selection, communication, qualification and escalation | A choice depends on the situation; one accepted output is not a universal rule |
| **Expectation** | An attributed anticipation or unresolved watch, with a horizon and evidence for review | A forecast is not an actual outcome; silence is not proof of resolution |
| **Memory** | Dated events, current interpretations and useful experience | A previous pattern does not establish that it is recurring today |

An assignment need not produce a record in every category. Reuse shared understanding across relevant work; keep local guidance together when it shares scope and lifecycle. Separate records when access, ownership or change conditions require it.

The current file format stores expectations and open watches within Memory; it keeps the existing four storage folders and fourteen note kinds. Playbooks can identify investigation, execution or mixed roles. [The type reference](skill/references/types-of-learning.md) and [compatibility mapping](skill/references/assignment-evidence.md#five-responsibilities-and-existing-records) explain the details.

A proposal explains what someone should do differently, its evidence, applicability and limits. Compare with the accepted record before proposing a change. Copies do not add independent confirmation, and generated output cannot establish its own correctness.

## A preview makes the change reviewable

A **private preview** contains the exact proposed text, targets and current record versions. An independent reviewer checks it before the owner decides whether reuse is allowed.

Agreement on the assignment, acceptance of report wording, approval of a lasting lesson and evidence of improved performance are separate decisions.

This route currently stops at preview. It does not publish the report or write accepted Brain notes, and the legacy release command refuses assignment-marked runs. Existing review runs retain their separate approval and release contract. [The evidence contract](skill/references/assignment-evidence.md) describes both paths and their limits.

## How we find out whether learning helped

The central test is future performance, with three achievements kept separate:

![Understanding explains a lesson; correction improves an exposed original case; generalization makes appropriate choices on unfamiliar relevant and irrelevant cases](images/assignment-validation.svg)

**Understanding** means the agent can explain the lesson, its evidence, rationale and limits. **Correction** means screened reusable guidance helps a fresh agent handle the original case. **Generalization** means an agent makes appropriate decisions on unfamiliar relevant cases and avoids applying the lesson when it would be wrong.

A replay remains an exposed case. A case used to design the Learning Profile is also exposed. Starting a new session cannot turn either into a holdout. A task without a meaningful opportunity to use a lesson remains untested; appropriate non-application on an irrelevant case can be success.

Compare fresh control and candidate agents with the same model, task skill, Learning Profile, tools and permitted evidence packet when testing retained guidance. Preserve their outputs and a separate reviewer assessment. If resources, the profile or the model also change, report the combined result rather than assigning the improvement solely to the Brain.

Measure missed important developments, unsupported conclusions, unnecessary investigations, repeated teaching, substantive corrections and the human effort of review and upkeep. Check whether an improvement damages previously correct behavior. Define the criteria before examining results.

## Where raw files, RAG and playbooks fit

Raw files remain evidence. Retrieval brings relevant sources and guidance into the task. Task skills define responsibilities; playbooks provide investigation and execution methods.

Learning changes the versioned guidance available to future agents. The hypothesis is that this improves recognition, continuity and decisions. A living playbook with validated updates can implement the idea; separate categories must justify their retrieval, scope or lifecycle needs.

Compare strong task instructions and raw retrieval, comprehensive playbooks, retained intelligence and continuing lifecycle development. Track breadth across unfamiliar subjects and assignments separately from depth within recurring work. If a simpler setup performs as well with less effort, use it.

## Start with one private assignment

From a checkout with Python 3.10 or newer:

```bash
python3 -m pip install -r requirements.txt
python3 code/tools/brain.py start my-team
python3 code/tools/brain.py --team my-team learn "First independent assignment"
python3 code/tools/assignment.py init brain/my-team/learning-runs/LR-001
```

Put authorized inputs in `examples/my-team/` and complete the team brief. Let the coordinator propose the responsibility, Learning Profile and required evidence. Resolve important scope questions; keep reference answers outside the task agent's access.

Ask your agent to follow [skill/SKILL.md](skill/SKILL.md) using the private assignment route. Its host must provide separate learner, reviewer and specialist contexts with appropriate access. The Python helper prepares and checks records; it does not launch or isolate agents.

After saving the independent output and trace, before exposing the reviewed answer:

```bash
python3 code/tools/assignment.py freeze brain/my-team/learning-runs/LR-001
```

After the evidence review and learning discovery have populated the audit and warranted change proposals:

```bash
python3 code/tools/assignment.py check brain/my-team/learning-runs/LR-001
python3 code/tools/assignment.py preview brain/my-team/learning-runs/LR-001
```

A successful preview is written under `brain/my-team/private-previews/LR-001/`. It awaits independent review and owner decision; it is not an accepted release or proof of improvement. [The assignment walkthrough](guides/8-assignment-learning.md) explains the sequence. [The shorter review workflow](guides/5-how-to-start.md) remains available when a full assignment exercise is unnecessary.

Working evidence, runs and previews belong in the git-ignored `examples/` and `brain/` directories. Those ignore rules do not restrict what an agent or its tools can access.

## Current implementation and evidence

| Area | What is available | What remains to establish |
|---|---|---|
| Learning method | Coordinator, lifecycle prompts, specialist guides, templates and compatibility mapping | Whether agents consistently follow them on real assignments |
| Evidence integrity | Source and cutoff declarations, frozen artifact checks, decision/audit references and candidate preconditions | Source truth, complete provenance and sound substantive attribution |
| Evaluation records | Checks for fresh-session declarations, exposed cases, matched contexts, separate results and reviewer assessment | Actual independent performance and useful transfer |
| Private previews | Checked draft candidates and exact manifests; assignment runs cannot use legacy live release | A separately authorized accepted-write path for this route |
| Host execution | Instructions for separate contexts and access receipts | Real agent launching, tool/file isolation and authenticated receipts |

The latest public verification ran **107 tests: 72 passed and 35 were skipped** because the private fixtures were unavailable. Package, skill and whitespace checks passed. These are structural checks on synthetic/public fixtures. They do not demonstrate improved analyst judgment, a live isolated-agent assignment or autonomous operation. [The review record](skill/last-skill-check.md) states the evidence and limits.

## Find your way

| Location | Purpose |
|---|---|
| [Assignment walkthrough](guides/8-assignment-learning.md) | Follow the work from responsibility definition to a private preview and later evaluation |
| [Learning coordinator](skill/SKILL.md) | Select an appropriate route and commission the required work |
| [Lifecycle prompts](skill/lifecycle/define_responsibility.md) | Define competence, attempt, review, discover learning and evaluate subsequent performance |
| [Assignment evidence contract](skill/references/assignment-evidence.md) | Read the record format, compatibility mapping and enforcement limits |
| [Reporting agents](report-agents/write-report/SKILL.md) | Apply relevant approved guidance while performing an assignment |
| [Assignment helper](code/tools/assignment.py) and [Brain helper](code/tools/brain.py) | Prepare/check private exercises and maintain existing approved-note workflows |
| [Evaluation guide](guides/4-how-to-prove-it.md) | Compare alternatives, measure effort and accept simpler solutions when they suffice |


## Paired assignment execution gates

The [execution contract](skill/references/execution-contract.md) defines all 17 checkpoints from preparation through owner review, plus the criteria for later reuse. The Studio now shows the ordered gates for every run and records evidence attestations separately from the existing practice forms.

Supply existing evidence files relative to the selected run, a responsible session identity and a concise verified finding. The ledger pins file hashes and checks them again before advancing. Changed evidence, skipped gates, stale submissions and reused author identities at independent review checkpoints are rejected. Preserve the original run if pinned evidence changes.

This is a coordinator evidence ledger. It does not launch isolated analyst sessions or certify their access restrictions. Existing practice forms remain a simplified exercise and do not automatically satisfy the gates. The Studio offers no live Brain publication action. Owner review and later performance evidence remain separate.
