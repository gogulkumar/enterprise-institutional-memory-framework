# Learning from an independent assignment

The question is whether a fresh agent can perform the next assignment better without repeated teaching. The assignment definition, required competence, one observed attempt and reusable guidance have different roles.

## Begin with the responsibility

The coordinator proposes what the assignment owes its readers, using permitted examples and corrections. The owner settles important unresolved boundaries. The Learning Profile names the current known problems, their dependencies and the evidence sufficient to answer or qualify them. It stays open to unfamiliar problems; it does not prove the agent already has the required capability or prescribe one investigation order.

Resource requirements then identify what would settle each problem, what is available and which conclusions must remain open. A missing input is not automatically a skill failure.

## Three stages of observed work

1. **Attempt.** A fresh task agent uses permitted evidence and applicable approved guidance. It produces the output and observable evidence/action summaries before seeing the reviewed answer. The coordinator freezes these records.
2. **Review.** A separate reviewer checks the evidence before comparing the confirmed human report. It traces the communicated result through writing, analysis, chosen checks and source availability. Causes can remain hypotheses; a final answer or retrospective explanation does not reveal private internal reasoning.
3. **Discover learning.** Choose the smallest supported remedy. It may be a resource, retrieval, task-skill or profile fix, a reusable note proposal, or no change. Type-specific specialists acquire substantive learning in separate contexts. The coordinator validates and integrates their proposals.

Direct teaching, simple retrieval and source/process study can use shorter routes. They do not need an artificial reporting exercise.

## An illustrative Weeklee decision

An agent calls a lower expense outlook permanent savings. A later human report describes movement into a subsequent period. That difference is an investigation starting point, not the lesson itself.

- If a supporting schedule was unavailable at the cutoff, identify the resource limitation.
- If an available schedule was not checked, investigate question selection or execution.
- If timing was misunderstood, investigate the missing knowledge.
- If the analysis identified timing but writing lost the qualification, inspect the handoff.
- If sound guidance existed but was never retrieved, repair retrieval.
- If the explanation arrived after the cutoff, do not say the agent should have guessed it.

Only evidence can distinguish these possibilities. Preserve competing causes when it cannot. A scoped lesson might improve how the agent tests timing; it must not label every later expense decrease as timing. Future actual outcomes can develop the same business episode or expectation without turning a forecast into proof of recovery.

This is a designed example. It is not an executed financial assignment or measured judgment improvement.

## Use the private exercise records

For the full file workflow, create the team once and use the run number printed by the second command. Use the [Studio](../README.md#try-learning-studio) to inspect the work at each handoff.

```bash
python3 code/tools/brain.py start my-team
python3 code/tools/brain.py --team my-team learn "Independent assignment"
python3 code/tools/assignment.py init brain/my-team/learning-runs/LR-001
```

Fill the copied responsibility, Learning Profile and resource documents. Record source access, time cutoff, known-at dates, provenance and observable decisions in assignment.yaml. Prepare distinct learner/reviewer contexts with real host controls. A declared receipt is not itself access enforcement.

After saving the independent output and trace, before exposing the reviewed answer:

```bash
python3 code/tools/assignment.py freeze brain/my-team/learning-runs/LR-001
```

Fill the audit, proposed changes and any observed evaluation records. Register review-only evidence separately. Keep the original output and setup unchanged. Validate and prepare the private preview:

```bash
python3 code/tools/assignment.py check brain/my-team/learning-runs/LR-001
python3 code/tools/assignment.py preview brain/my-team/learning-runs/LR-001
```

The preview contains draft candidates and an exact manifest awaiting independent review and owner decision. The legacy live-release command refuses assignment-marked runs. Other legacy learning runs retain their existing release contract. See [the full evidence contract](../skill/references/assignment-evidence.md).

## Establish improvement separately

Understanding, original-case correction and unfamiliar-case generalization are separate outcomes. A later test needs fresh control/candidate sessions, withheld answers, separate outputs and reviewer assessment. When no meaningful opportunity to test a lesson arises, its result remains untested; appropriate non-application on an inapplicable case can be success.

Hold the model, task skill, Learning Profile, tools and permitted evidence constant when claiming a retained-guidance contribution. Resource or profile repairs can be useful, but their gains belong to those changes or the combined condition. Cases used in profile design are already exposed. Clearing a session does not make them holdouts.

The helper checks declarations, file integrity, reference structure and selected evaluation conditions. It does not evaluate the financial meaning, authenticate reviewers, enforce host isolation or demonstrate improved judgment. The public tests use synthetic fixtures. Compare actual task performance and human effort against strong instructions, raw retrieval and living playbooks before expanding the system.

## Save a comparison after preview

Select the run in Studio, open Verification and choose Record comparison. Choose the change, exposure and opportunity. Replace the suggested context versions with the actual conditions for each analyst. Enter both outputs and the independent assessment. Record any new critical error even if the original mistake disappeared.

Studio saves a separate verification folder under the run, including the preview fingerprint, output files and assessment. It rechecks them on load. The original assignment.yaml and manifest stay fixed. The CLI checks the original file, while Studio also validates the later records. Studio assigns no automatic credit to the Brain. A changed model or task can contribute to the result.
