---
type: Learning lifecycle
title: Private assignment evidence contract
description: The optional exercise format and its integrity checks alongside existing learning runs.
---

# A private assignment exercise

The assignment route adds an optional assignment.yaml marker to an ordinary learning run. It does not replace older run files or accepted Markdown notes. Existing runs without the marker retain their prior checks and release behavior. An assignment-marked run can create a checked private preview; it cannot use the legacy release command.

Start a normal team and learning run with brain.py, then run:

```bash
python3 code/tools/assignment.py init brain/my-team/learning-runs/LR-001
```

The helper copies empty responsibility.md, learning-profile.md, resources.md, trace.md and assignment.yaml templates into that run. It refuses to overwrite existing files. Fill the declarations from actual permitted work; do not treat empty templates as established competence. The source contract is in [the assignment template](../templates/assignment/assignment.yaml).

## Before the reference is exposed

Pin the assignment, currently known problem IDs, cutoff, model/task/profile/tools/evidence/Brain versions, source roles, located decisions and actual output. Keep an external host record of separate learner/reviewer contexts and permitted tool/file access. Record unverified when the host cannot attest it. Empty Brain, a search with no matches and a failed lookup have different meanings.

```bash
python3 code/tools/assignment.py freeze brain/my-team/learning-runs/LR-001
```

Freeze creates baseline-lock.json exclusively. Later checks compare profile and output bytes, permitted source metadata/bytes, context, cutoff, access declarations and decision summaries against it. Never re-create the lock to bless a revised baseline. Read-only reviewer evidence may be added afterward; permitted evidence and the baseline cannot be changed. Sources live outside the run and have exact revisions, known-at timestamps, provenance families and derivation parents. A permitted summary cannot derive from hidden or future evidence.

## After the attempt

Fill the audit with consequential decision references, located evidence, scoped findings and diagnoses. Diagnoses may have several contributors and supported/hypothesis/unresolved status. Later facts stay separate from cutoff-valid failure evidence. Record no-change or owner-directed resource/retrieval/task-skill/profile remedies before considering a record change.

Each proposed record change names its audit, sources and support kind; exact existing-format target, base fingerprint, run-relative draft; and a type-specific fresh specialist producer matching the draft author. One producer session cannot acquire different kinds. Creates check absence/version 1; updates and retirement proposals check the current bytes, next version and stable subject. Multiple proposed records are checked before any preview is made. Output-description records must identify an unverified statement as such, not present its contents as business truth.

Source, teaching, generated output, human review, actual business outcome and actual evaluation permit different claim support. A copied generated claim cannot acquire new authority through a relabeled summary. Human acceptance alone cannot establish reusable guidance. Exact source semantics, hidden copying and causal explanations still require substantive review; the checker validates declarations, not truth.

```bash
python3 code/tools/assignment.py check brain/my-team/learning-runs/LR-001
python3 code/tools/assignment.py preview brain/my-team/learning-runs/LR-001
```

The output is brain/my-team/private-previews/LR-001, with draft candidates and manifest.json. The manifest pins the exact specification, baseline lock, candidate text and target base. It is awaiting independent review and owner decision. It is not an accepted write, approval or performance result. Existing previews are not overwritten. A separate later exercise/run can prepare a revised preview against the latest accepted generation.

## Evaluation records

Record understanding, correction and generalization separately. An actual comparison needs distinct fresh control/candidate sessions, withheld reference answers, separate fresh result artifacts and a separate reviewer assessment. An unfamiliar-case result requires a held-out case that did not shape the design. No opportunity means untested. Only comparisons of actual proposed Brain changes that change retained guidance while keeping other versioned factors fixed may claim retained-guidance credit; changed resources/profile/model/task skill are combined-change conditions. Such credit also requires a declared host receipt for that evaluation and is still subject to independent review.

## Five responsibilities and existing records

| Logical responsibility | Existing authoritative storage | Distinction to preserve |
|---|---|---|
| Knowledge | knowledge, existing knowledge kinds | Definition, semantics and established relationship versus current explanation |
| Playbooks | playbooks, kind steps | Investigation/question selection versus execution mechanics |
| Judgment | judgment, kind choice | Conditional significance and communication choices versus fixed conventions |
| Expectations | memory, kinds expectation/watch | Attributed anticipation versus open question and actual outcome |
| Memory | memory, kinds event/understanding | Dated experience versus current interpretation |

Optional x-brain.playbook_role is investigation, execution or mixed on steps notes. Existing notes need no migration; their statuses, versions, links and approval history stay authoritative. This is a logical five-responsibility view over the current four-folder format, not an assertion that a different package's YAML transaction schema is compatible.

## Limits of enforcement

The local helper does not launch agents, restrict their tools, hide files from the operating system, authenticate a person/receipt, assess every claim's meaning, recalibrate models or publish shared notes. Hashes detect changes relative to a retained lock, not an adversary rewriting both files and lock. A host must enforce access and retain trusted receipts outside learner control. File existence and declared session IDs do not prove isolation or analytical competence. The public tests exercise synthetic structural cases, not held-out team assignments.
