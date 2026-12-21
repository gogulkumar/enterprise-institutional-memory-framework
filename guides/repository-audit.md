# Repository alignment audit

Every tracked path was included in the inventory. Files were revised, removed or retained for a stated purpose. Private data and generated local runs were excluded from changes. The rewrite removes the competing legacy workflow instead of overlaying a second set of gates.

The authoritative executable contract lives in code/workflow.json and code/tools/assignment.py. The Studio invokes the same engine. Human-readable instructions define substantive evidence requirements that software cannot infer from submitted prose.

## Decisions and compatibility

The preview-only policy applies to all current routes. Legacy approve, release, trial and undo shortcuts are disabled. Existing private version 1 runs remain historical files. Legacy expectation notes in Memory and notes lacking classification metadata require reviewed migration before reuse. No private data is migrated automatically.

The host remains responsible for physical file/tool isolation and actor authentication. The repository does not claim to run isolated models. Real learning and effort savings remain empirical questions for later assignments.

| File | Disposition | Alignment decision |
|---|---|---|
| `.gitattributes` | Retained after review | Text normalization remains appropriate. |
| `.gitignore` | Retained after review | Private records, caches and dependencies remain untracked. |
| `README.md` | Revised | One coherent description of the current implementation and its limits. |
| `code/automation/calendar_sla.yaml` | Revised | Explicit configured events and calendar. Queue handoffs grant no new authority. |
| `code/automation/guardrails.yaml` | Revised | Explicit configured events and calendar. Queue handoffs grant no new authority. |
| `code/automation/responsibilities.yaml` | Revised | Explicit configured events and calendar. Queue handoffs grant no new authority. |
| `code/automation/sources.yaml` | Revised | Explicit configured events and calendar. Queue handoffs grant no new authority. |
| `code/automation/store.py` | Retained after review | Transactional queue persistence remains separate from learning evidence. |
| `code/automation/triage.py` | Revised | Explicit configured events and calendar. Queue handoffs grant no new authority. |
| `code/automation/watcher.py` | Retained after review | Configured source and deadline observation remains useful without authorizing learning or publication. |
| `code/tests/test_assignment.py` | Revised | Self-contained behavior and regression coverage for the current contract. |
| `code/tests/test_brain.py` | Revised | Self-contained behavior and regression coverage for the current contract. |
| `code/tests/test_candidate_preview.py` | Added | Self-contained behavior and regression coverage for the current contract. |
| `code/tests/test_fresh_start.py` | Revised | Self-contained behavior and regression coverage for the current contract. |
| `code/tests/test_harness.py` | Revised | Self-contained behavior and regression coverage for the current contract. |
| `code/tools/assignment.py` | Revised | Runtime, validation, preview or lookup behavior reconciled with the contract. |
| `code/tools/brain.py` | Revised | Runtime, validation, preview or lookup behavior reconciled with the contract. |
| `code/tools/draw_assignment_story.py` | Revised | Runtime, validation, preview or lookup behavior reconciled with the contract. |
| `code/tools/draw_images.py` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `code/tools/practice.py` | Added | Runtime, validation, preview or lookup behavior reconciled with the contract. |
| `code/workflow.json` | Added | One coherent description of the current implementation and its limits. |
| `guides/1-the-problem.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/2-how-it-learns.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/3-how-it-thinks.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/4-how-to-prove-it.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/5-how-to-start.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/6-scenarios.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/7-working-alone.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/8-assignment-learning.md` | Revised | One coherent description of the current implementation and its limits. |
| `guides/repository-audit.md` | Added | One coherent description of the current implementation and its limits. |
| `guides/words.md` | Revised | One coherent description of the current implementation and its limits. |
| `images/assignment-hero.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/assignment-learning-cycle.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/assignment-validation.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/assignment-workflow.svg` | Added | One coherent description of the current implementation and its limits. |
| `images/competence-attempt-guidance.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/hero.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/how-deep-it-learns.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/one-lesson-through-the-loop.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/the-ecosystem.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/the-learning-loop.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/the-problem.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/what-a-lesson-looks-like.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/what-it-can-learn.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `images/yours-and-ours.svg` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `report-agents/check-draft/SKILL.md` | Revised | Scoped execution, review and continuity without learning or publication shortcuts. |
| `report-agents/compare-review/SKILL.md` | Revised | Scoped execution, review and continuity without learning or publication shortcuts. |
| `report-agents/keep-memory-current/SKILL.md` | Revised | Scoped execution, review and continuity without learning or publication shortcuts. |
| `report-agents/write-report/SKILL.md` | Revised | Scoped execution, review and continuity without learning or publication shortcuts. |
| `requirements.txt` | Retained after review | Existing YAML dependency remains sufficient. |
| `skill/SKILL.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/checklist/edge-cases.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/checklist/how-it-fits-together.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/checklist/learning-skill-checklist.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/checklist/one-note.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/checklist/results-2026-12-13.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/checklist/start-here.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/last-skill-check.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/lifecycle/approve_and_promote.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/continuous_learning.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/define_responsibility.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/develop_learning_profile.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/establish_resource_requirements.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/learning_discovery.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/turn1_execution_and_audit.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/lifecycle/turn2_comparison_and_audit.md` | Revised | Stage duties and handoffs aligned to the 17-gate engine. |
| `skill/prompts/expectations.md` | Revised | Domain-specific acquisition duties use shared classification, evidence and review boundaries. |
| `skill/prompts/judgment.md` | Revised | Domain-specific acquisition duties use shared classification, evidence and review boundaries. |
| `skill/prompts/knowledge.md` | Revised | Domain-specific acquisition duties use shared classification, evidence and review boundaries. |
| `skill/prompts/memory.md` | Revised | Domain-specific acquisition duties use shared classification, evidence and review boundaries. |
| `skill/prompts/playbooks.md` | Revised | Domain-specific acquisition duties use shared classification, evidence and review boundaries. |
| `skill/prompts/tables.md` | Revised | Domain-specific acquisition duties use shared classification, evidence and review boundaries. |
| `skill/references/assignment-evidence.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/references/evidence-card.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/references/execution-contract.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/references/how-a-run-works.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/references/questions.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/references/types-of-learning.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/references/what-a-note-looks-like.md` | Revised | One coherent description of the current implementation and its limits. |
| `skill/templates/assignment/assignment.yaml` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/assignment/learning-profile.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/assignment/resources.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/assignment/responsibility.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/assignment/trace.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/run/after.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/before.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/coverage.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/decision.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/evidence.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/proposed.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/questions.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/run.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/run/sources.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/run/test-plan.md` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `skill/templates/team/brief.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/team/ledger.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/team/test-answers/cases.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `skill/templates/team/topics.md` | Revised | Design aid with no alternate transition or publication semantics. |
| `studio/app.css` | Retained after review | Responsive coordinator layout remains usable with the new stages. |
| `studio/app.jsx` | Revised | Coordinator UI and API use the shared version 2 engine. |
| `studio/bridge.py` | Revised | Coordinator UI and API use the shared version 2 engine. |
| `studio/gates.json` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `studio/intake.jsx` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `studio/package-lock.json` | Retained after review | Dependency versions are unchanged. |
| `studio/package.json` | Revised | Coordinator UI and API use the shared version 2 engine. |
| `studio/server.js` | Retained after review | Local-origin API checks, serial dispatch and React bundling remain applicable. |
| `studio/test_studio.py` | Revised | Self-contained behavior and regression coverage for the current contract. |
| `studio/test_workflow.py` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `studio/workflow.jsx` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
| `studio/workflow.py` | Removed | Obsolete alternate workflow, template or visual. History remains in Git. |
