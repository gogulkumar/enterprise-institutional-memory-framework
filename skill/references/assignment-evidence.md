---
type: Reference
title: Machine record contract
description: Machine record contract
---

# Machine record contract

The authoritative field definitions are in [code/workflow.json](../../code/workflow.json). The [engine](../../code/tools/assignment.py) validates sequential submissions and pins immutable record versions. CLI and Studio invoke the same functions.

Every submission names its actor and expected prior revision. Boolean fields require a positive evidence-backed verification. Text contains source locations and concise findings. Structured lists have stable IDs. Findings use the five review buckets. Candidates carry seven tags and verified finding links. Changes carry exact wording, disposition and all five stress tests. Owner decisions reference exact proposal fingerprints.

The engine creates a complete preview of the note store at Gate 15. Private flag records are omitted from role exports. The coordinator still has access to the complete local filesystem. A host must enforce the physical access boundary. Identity strings are claims that external orchestration must authenticate.

Interrupted writes leave a lock for inspection. Completed gate directories remain intact. Inspect effects and remove an abandoned writer.lock only after confirming no writer is active. Resume at the first missing gate. Never rewrite completed evidence to make a failed check pass.

Version 1 records are read-only history. There is no automatic migration and no live publication command.
