# Institutional learning from verified work

This repository coordinates recurring work into reviewed reusable guidance. It follows the whole assignment, preserves sound decisions as well as misses, and tests whether later unfamiliar work benefits.

![The seventeen execution gates](images/assignment-workflow.svg)

Define the responsibility and problem dependencies. Prepare a cutoff packet and verify host isolation. Freeze analysis before drafting. Independently reproduce material math before releasing a human reference. Verify the pair, classify findings, search existing guidance, stress-test exact changes and independently review them. Build and review a complete private preview. Record each owner decision. Later work establishes whether guidance helped.

Knowledge, Expectations, Memory, Playbooks and Judgment have separate purposes and storage drawers. Read the [kind definitions](skill/references/types-of-learning.md). Company reporting conventions belong in team profiles. The general workflow also applies to support and operational work.

## Start locally

```bash
python3 -m pip install -r requirements.txt
npm install --prefix studio
npm start --prefix studio
```

Open http://127.0.0.1:4173. Inspect the completed synthetic support case or create an assignment. The Studio shows every gate and accepts the required evidence fields. The [CLI walkthrough](guides/8-assignment-learning.md) uses the same engine.

## One contract throughout

The [machine catalog](code/workflow.json) defines gates, roles and fields. The [engine](code/tools/assignment.py) owns transitions, frozen records, role exports, previews and transfer assessments. The [skill](skill/SKILL.md), [execution contract](skill/references/execution-contract.md), [reporting agents](report-agents/write-report/SKILL.md) and [audit checklist](skill/checklist/learning-skill-checklist.md) apply that contract.

Scoped lookup creates no run. Undefined work starts with design. Direct teaching and source investigation remain bounded evidence routes. Tool defects go to engineering. The complete gate sequence belongs to paired assignments.

## Actual capability and limits

The engine enforces ordered records, distinct review identities, verified discovery subsets, typed candidate fields, exact owner version binding and unchanged evidence. It builds the resulting store in an isolated preview. Role exports exclude raw private flag tallies. Synthetic examples always earn zero learning credit.

The host must enforce fresh model contexts, file and tool access, and authenticated identities. This local coordinator does not launch or isolate model sessions. Textual evidence still needs substantive human or independent review. Gate completion alone cannot establish improved judgment.

All live note publication shortcuts are disabled in this preview-only version. Existing approved notes remain readable. Version 1 runs remain historical and are never upgraded automatically. Private data under brain/ and examples/ stays untracked. Git ignore rules do not enforce access isolation.

## Verification

```bash
python3 -m unittest discover -s code/tests
npm --prefix studio test
python3 code/tools/brain.py check
```

Tests cover mechanical behavior with synthetic data. Real transfer and effort savings require measured future work. See the [repository audit](guides/repository-audit.md) for file-level decisions and the [skill review](skill/last-skill-check.md) for verification limits.
