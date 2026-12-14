---
type: Guide
title: "The checklists"
description: "What is in this folder, and where to start."
---

# The checklists

**Our last check:** [all 153 checks](results-2026-12-13.md), on our own sample. 64 pass, 53 fail, 27 are blocked and 9 do not apply.

| Checklist | Use it to | Size |
|---|---|---|
| [1. Learning skill checklist](learning-skill-checklist.md) | Review the whole learning skill. Give it to someone who did not build it | 153 checks |
| [2. One note](one-note.md) | Check a single note before you propose it | 1 note, a few minutes |
| [3. Edge cases](edge-cases.md) | Test unusual situations | 44 situations |

[How the parts fit together](how-it-fits-together.md) is background reading for the first one.

## Which part do I need?

| Your question | Go to |
|---|---|
| I changed a prompt. Does the skill still ask the right things? | Learning skill checklist, section 5 |
| Can I trust this note? | One note |
| Is this learning complete? | Learning skill checklist, section 5, "Coverage and relearning" |
| Did the next report get better? | Learning skill checklist, sections 6 to 9 |
| Can it run without me? | Learning skill checklist, section 10 |

## Names that differ

The review checklist uses example file names. It says that equal files count. Here is where to look:

| The checklist says | In this repo |
|---|---|
| `learning-skill/SKILL.md` | [skill/SKILL.md](../SKILL.md) |
| `deliverables/weeklee/judgment.md` and the other prompts | [skill/prompts/](../prompts/judgment.md) |
| `deliverables/weeklee/brief.md` | `brief.md` in the team's folder |
| `team_learning_radar.yaml` | `topics.md` in the team's folder |
| `responsibilities.yaml` | [code/automation/responsibilities.yaml](../../code/automation/responsibilities.yaml) |
| `brain/subjects.yaml` | The subject, other names and links at the top of each note, and the map |
| `brain/` and `learning-runs/` | `brain/`, one folder for each team. It stays on your own computer |
| `working_notes.md` | `evidence.md` and `coverage.md` in each run |
| `proposals/{id}.md` | `proposed.md` in each run |
| `review.md` | `decision.md` in each run |
| `task-skills/weeklee/SKILL.md` | [report-agents/write-report/SKILL.md](../../report-agents/write-report/SKILL.md) |
| `activation_harness/` | [guides/7-working-alone.md](../../guides/7-working-alone.md) |
| `private/reference.md` and `private/holdouts.md` | `test-answers/` in the team's folder |
| `x-fpa-...` fields | The fields under `x-brain` |

Lines marked 🔧 in the second and third lists are also checked by `python3 code/tools/brain.py check`. The tool can see that something is there. Only a person can see if it is good.
