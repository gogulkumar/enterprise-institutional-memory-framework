# Run a paired assignment

Create a private run with the Studio or the CLI.

```bash
python3 code/tools/assignment.py create my-team --title "Recurring assignment"
python3 code/tools/assignment.py status brain/my-team/learning-runs/LR-001
```

The status includes the required fields for every gate. Write the next gate data as JSON, then submit it with an actor identity. For the first gate omit --revision. For later gates supply the revision returned by status.

```bash
python3 code/tools/assignment.py advance brain/my-team/learning-runs/LR-001 --actor coordinator --record /absolute/path/to/gate.json
```

Gate 3 freezes analysis before Gate 4 accepts a draft. Gate 6 freezes independent math before Gate 7 accepts a reference. Gate 9 restricts discovery to verified finding IDs. Gates 10–13 classify, look up, stress-test and independently review. Gates 14–17 validate, preview, review the preview and record owner decisions.

Use packet RUN --role learner to export reviewed discovery material. Raw flag tallies are excluded. A host must enforce actual role access. Use transfer RUN --record FILE for later assessments. The synthetic practice case demonstrates the complete sequence and always earns zero learning credit.

Read the [execution contract](../skill/references/execution-contract.md).


Structured fields include editable examples in the Studio and machine catalog. For a note addition or refinement, each change also needs target, exact current text, proposed Markdown, supporting_evidence and contrary_evidence. Targets use drawer/filename.md. Candidate tags and the proposed note metadata must match. The proposed note stays draft. Owner forms prefill the exact proposal fingerprints and default each decision to defer.
