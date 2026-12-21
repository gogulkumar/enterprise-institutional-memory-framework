---
type: Reference
title: Durable note contract
description: Durable note contract
---

# Durable note contract

Notes use Markdown with a YAML header. The body states the supported claim, applicability, evidence, reversal or exception, uncertainty and relevant next check. It must be usable by a fresh reader without the original conversation.

Required metadata includes type, title, description, status, sources, author, freshness and x-brain fields. The seven classification fields are drawer, scope, subject, source, deliverable, assignment and learned_via. Additional kind fields define open state, expiry, settlement or historical validity. Use brain.py new KIND to inspect the structural template.

Keep authoritative source types in provenance. Names and email addresses are not source categories. Scope determines allowed audiences and assignments. Shared craft and local layout conventions have different scope. A source's access restrictions also apply to derived notes.

New candidates stay draft in the isolated preview. Current and proposed text remain visible together. Private values, licensed text and guessed business causes stay outside durable guidance. Use the [kind rules](types-of-learning.md) to validate structure.


Scope levels are org, shared, deliverables and assignment. Each declares jobs and include_chat. Deliverable and assignment scopes cannot enter general chat. Expectations require settlement and break_condition, with commitment_type distinguishing owner_commitment from analyst_inference. Resolved Memory requires resolved_at, known_then and known_now. This metadata makes lifecycle and audience boundaries inspectable.
