#!/usr/bin/env python3
"""Record and check a private assignment exercise. Never release a live Brain note.

Commands: init RUN, freeze RUN, check RUN, preview RUN.
A snapshot checks file integrity. Only the host can enforce fresh sessions/access.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

import yaml
import brain

ROOT = Path(__file__).resolve().parents[2]
CONTEXT = {"model", "task_skill", "profile", "tools", "evidence_packet", "brain"}
CAUSES = {"resource", "knowledge", "investigation", "judgment", "writing", "retrieval",
          "activation", "execution", "profile", "changed_world", "unknown", "no_error"}
SUPPORT = {
    "source": {"observation", "reported_claim"},
    "teaching": {"attributed_teaching", "decision_guidance"},
    "generated": {"output_description"},
    "human_review": {"review_acceptance"},
    "business_outcome": {"business_outcome", "observation"},
    "evaluation": {"behavioral_result"},
}


class Refused(ValueError):
    pass


class UniqueLoader(yaml.SafeLoader):
    pass


def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        need(key not in result, f"duplicate YAML key: {key}")
        result[key] = loader.construct_object(value_node, deep=deep)
    return result


UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)


def need(condition, message):
    if not condition:
        raise Refused(message)


def load(path):
    data = yaml.load(path.read_text(encoding="utf-8"), Loader=UniqueLoader)
    need(isinstance(data, dict), f"{path.name} must be a mapping")
    return data


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def path_in(root, value):
    need(isinstance(value, str) and value and not Path(value).is_absolute()
         and ".." not in Path(value).parts and "\\" not in value, "use a relative path without parent traversal")
    target = (root / value).resolve()
    need(target.is_relative_to(root.resolve()), "path leaves its permitted folder")
    return target


def moment(value):
    try:
        result = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError as error:
        raise Refused("timestamps need an ISO date, time and timezone") from error
    need(result.tzinfo is not None, "timestamps need a timezone")
    return result


def rows(items, label):
    need(isinstance(items, list), f"{label} must be a list")
    result = {}
    for item in items:
        need(isinstance(item, dict) and item.get("id") and item["id"] not in result,
             f"{label}: missing or duplicate id")
        result[item["id"]] = item
    return result


def run_home(root, run):
    root, run = root.resolve(), run.resolve()
    relative = run.relative_to(root / "brain") if run.is_relative_to(root / "brain") else None
    need(relative is not None and len(relative.parts) == 3 and relative.parts[1] == "learning-runs"
         and relative.parts[2].startswith("LR-"), "choose this team's learning-runs/LR-* folder")
    need((run / "run.md").is_file(), "start a learning run with brain.py learn first")
    return relative.parts[0]


def init(root, run):
    run_home(root, run)
    files = sorted((root / "skill/templates/assignment").iterdir())
    need(not any((run / p.name).exists() for p in files), "assignment files already exist; nothing overwritten")
    for p in files:
        shutil.copyfile(p, run / p.name)
    return run / "assignment.yaml"


def setup(root, run):
    company = run_home(root, run)
    spec = load(run / "assignment.yaml")
    need(spec.get("schema_version") == 1 and spec.get("mode") == "private_preview", "unsupported assignment format/mode")
    need(spec.get("assignment_id") and spec.get("problem_ids")
         and len(spec["problem_ids"]) == len(set(spec["problem_ids"])), "name the assignment and its current problem IDs")
    cutoff = moment(spec.get("cutoff"))
    context = spec.get("context", {})
    need(set(context) == CONTEXT and all(isinstance(v, str) and v.strip() for v in context.values()),
         "pin model, task skill, profile, tools, evidence packet and Brain versions")
    access = spec.get("access", {})
    need(access.get("analyst_session") and access.get("reviewer_session")
         and access["analyst_session"] != access["reviewer_session"], "analyst and reviewer need distinct fresh session IDs")
    need(access.get("reference_exposed_before_freeze") is False, "reference answer exposure invalidates an independent attempt")
    need(access.get("isolation") in {"unverified", "host_attested"}, "declare the host isolation status")
    if access["isolation"] == "host_attested":
        need(access.get("receipt_ref"), "host attestation needs a receipt reference")
    profile = spec.get("profile_files", [])
    need(isinstance(profile, list) and profile, "pin the responsibility, competence and resource documents")
    lookup = spec.get("brain_lookup", {})
    need(lookup.get("status") in {"empty", "no_match", "found", "unavailable"}
         and lookup.get("receipt"), "distinguish an empty Brain, no match, found guidance and a failed lookup")
    baseline = spec.get("baseline_files", [])
    need(isinstance(baseline, list) and baseline and len(set(baseline)) == len(baseline), "name the baseline artifacts")
    need(set(profile).isdisjoint(baseline), "profile and baseline artifacts must have separate identities")
    hashes = {}
    for name in profile + baseline:
        need(name not in {"assignment.yaml", "baseline-lock.json"}, "setup/lock cannot be a baseline artifact")
        p = path_in(run, name)
        need(p.is_file() and p.stat().st_size, f"missing/empty baseline or profile artifact: {name}")
        hashes[name] = digest(p)
    sources = rows(spec.get("sources"), "sources")
    need(any(s.get("role") == "permitted" for s in sources.values()), "no permitted evidence is registered")
    for s in sources.values():
        need(s.get("role") in {"permitted", "review_only", "withheld"}, "invalid source role")
        need(s.get("origin") in SUPPORT and s.get("revision") and s.get("family"), "source needs revision, origin and provenance family")
        need(s.get("outcome_basis") in {"actual", "forecast", "unknown", "not_applicable"}, "invalid actual/forecast basis")
        need(isinstance(s.get("derived_from"), list) and set(s["derived_from"]) <= sources.keys(), "source derivation has unknown parents")
        known = moment(s.get("known_at"))
        if s["role"] == "permitted":
            need(known <= cutoff, "permitted evidence is later than the reporting cutoff")
        p = path_in(root, s.get("path"))
        need(p.is_file(), f"missing source file: {s['id']}")
        # A purported input may not be a baseline artifact, lock or proposed output.
        need(not p.is_relative_to(run), "source inputs must be outside the assignment run")
        if s["origin"] in {"business_outcome", "evaluation"}:
            need(s["outcome_basis"] == "actual", "forecast or approval cannot establish actual outcome/evaluation")
    cache, ancestors = {}, {}
    def roots(sid, seen=None):
        if sid in cache:
            return cache[sid]
        seen = set() if seen is None else seen
        need(sid not in seen, "circular source derivation")
        parents = sources[sid]["derived_from"]
        result = set().union(*(roots(p, seen | {sid}) for p in parents)) if parents else {sid}
        cache[sid] = result
        ancestors[sid] = {sid}.union(*(ancestors[p] for p in parents))
        return result
    for sid, source in sources.items():
        parents = roots(sid)
        if source["role"] == "permitted":
            need(all(sources[p]["role"] == "permitted" for p in ancestors[sid]), "permitted source derives from withheld/review-only evidence")
            need(all(moment(sources[p]["known_at"]) <= cutoff for p in parents), "input derives from future evidence")
    decisions = rows(spec.get("decisions"), "decisions")
    need(decisions, "record at least one consequential observable decision")
    earlier = set()
    for d in decisions.values():
        need(d.get("problem_id") in spec["problem_ids"], "decision has an unknown profile problem")
        need(isinstance(d.get("depends_on"), list) and set(d["depends_on"]) <= earlier, "decision dependency is missing, cyclic or out of order")
        need(d.get("disposition") in {"continue", "stop", "escalate"}, "decision needs continue, stop or escalate")
        for key in ("observation", "question", "action", "result", "uncertainty", "next_check", "reason"):
            need(isinstance(d.get(key), str) and d[key].strip(), f"decision needs observable {key}")
        refs = d.get("evidence", [])
        need(refs, "decision needs located source evidence")
        for e in refs:
            need(e.get("source_id") in sources and e.get("locator") and e.get("observation"), "decision evidence is unlocated")
            need(sources[e["source_id"]]["role"] == "permitted", "baseline decision used withheld/review-only evidence")
        earlier.add(d["id"])
    payload = {k: spec[k] for k in ("schema_version", "mode", "assignment_id", "problem_ids", "cutoff", "context", "access", "profile_files", "baseline_files", "brain_lookup", "decisions")}
    payload["files"] = hashes
    payload["sources"] = [{**s, "sha256": digest(path_in(root, s["path"]))}
                          for s in sources.values() if s["role"] == "permitted"]
    payload = json.loads(json.dumps(payload, default=str))
    return company, spec, sources, decisions, roots, payload


def freeze(root, run):
    *_, payload = setup(root, run)
    lock = run / "baseline-lock.json"
    # Exclusive creation: a second freeze never silently blesses a changed attempt.
    with lock.open("x", encoding="utf-8") as f:
        json.dump(payload, f, sort_keys=True, indent=2, default=str)
        f.write("\n")
    return lock


def validate(root, run, extra_evaluations=()):
    company, spec, sources, decisions, roots, payload = setup(root, run)
    lock = run / "baseline-lock.json"
    need(lock.is_file() and json.loads(lock.read_text()) == payload, "baseline, setup or permitted evidence changed after freeze")
    audits = rows(spec.get("audit"), "audit")
    covered = set()
    for a in audits.values():
        need(a.get("decision_ids") and set(a["decision_ids"]) <= decisions.keys(), "audit needs existing decisions")
        covered.update(a["decision_ids"])
        need(a.get("finding") in {"supported_error", "supported_success", "later_information", "unresolved", "no_error"}, "invalid audit finding")
        need(a.get("source_ids") and set(a["source_ids"]) <= sources.keys(), "audit evidence is missing")
        need(a.get("difference") and a.get("recommended_action"), "audit needs the observed difference and a scoped next action")
        if any(moment(sources[s]["known_at"]) > moment(spec["cutoff"]) for s in a["source_ids"]):
            need(a["finding"] in {"later_information", "unresolved"}, "later information cannot establish an analytical failure or success at the cutoff")
        need(a.get("diagnoses"), "audit needs a supported diagnosis or explicit uncertainty")
        for c in a["diagnoses"]:
            need(c.get("category") in CAUSES and c.get("status") in {"supported", "hypothesis", "unresolved"}, "invalid diagnosis")
            need(c.get("reason") and isinstance(c.get("source_ids"), list) and isinstance(c.get("decision_ids"), list), "diagnosis needs observable grounds")
            need(set(c["source_ids"]) <= set(a["source_ids"]) and set(c["decision_ids"]) <= set(a["decision_ids"]), "diagnosis uses unrelated evidence")
            if c["status"] == "supported":
                need(c["source_ids"] or c["decision_ids"], "supported diagnosis has no observable evidence")
            if c["category"] == "unknown":
                need(c["status"] == "unresolved", "an unknown cause cannot be marked established")
    need(covered == decisions.keys(), "consequential decisions are not accounted for in the audit")
    changes = rows(spec.get("changes"), "changes")
    producer_kinds = {}
    for c in changes.values():
        need(c.get("operation") in {"create", "update", "retire", "no_change", "resource_fix", "retrieval_fix", "task_skill_fix", "profile_fix"}, "unknown change operation")
        need(c.get("audit_ids") and set(c["audit_ids"]) <= audits.keys() and c.get("reason"), "change lacks an audit basis")
        need(c.get("source_ids") and set(c["source_ids"]) <= sources.keys(), "change lacks registered source support")
        reviewed_sources = set().union(*(set(audits[a]["source_ids"]) for a in c["audit_ids"]))
        need(set(c["source_ids"]) <= reviewed_sources, "change uses evidence not reviewed by its audit")
        kind = c.get("support_kind")
        need(kind in set().union(*SUPPORT.values()), "unknown claim support kind")
        for sid in c["source_ids"]:
            need(kind in SUPPORT[sources[sid]["origin"]]
                 and any(kind in SUPPORT[sources[r]["origin"]] for r in roots(sid)), "generated/copied output or scoped approval cannot support this claim")
        if c["operation"] in {"create", "update", "retire"}:
            need(kind != "review_acceptance", "approval alone cannot establish reusable intelligence")
            target = path_in(root, c.get("target"))
            note_root = brain.home(root, company).resolve()
            need(target.parent.parent == note_root and target.parent.name in brain.KINDS and target.suffix == ".md", "record target must use the existing team note layout")
            if c["operation"] == "create":
                need(not target.exists() and c.get("base_fingerprint") == "new", "create target already exists or has an invalid base")
            else:
                need(target.is_file() and digest(target) == c.get("base_fingerprint"), "accepted record base changed or is unavailable")
            proposal = path_in(run, c.get("proposal"))
            need(proposal.is_file() and proposal not in [path_in(run, p) for p in spec["profile_files"] + spec["baseline_files"]]
                 and proposal.name not in {"assignment.yaml", "baseline-lock.json"}, "proposal must be a separate staged note")
            header, _ = brain.read(proposal)
            need(header.get("status") == "draft", "private preview proposals must remain draft")
            producer = c.get("producer", {})
            session = producer.get("session_id")
            kind = header.get("x-brain", {}).get("kind")
            need(session and session not in {spec["access"]["analyst_session"], spec["access"]["reviewer_session"]}
                 and producer.get("assigned_kind") == kind, "record proposal needs its own type-specific specialist")
            need(producer.get("isolation") == "host_attested" and producer.get("receipt_ref"),
                 "reusable acquisition needs declared host-isolated specialist provenance")
            need(producer_kinds.setdefault(session, kind) == kind, "one specialist session cannot acquire different learning kinds")
            need(header.get("generated", {}).get("by") == session, "proposal author does not match its specialist producer")
            expected = 1 if c["operation"] == "create" else brain.read(target)[0]["x-brain"]["version"] + 1
            need(header.get("x-brain", {}).get("version") == expected, "proposal must preserve version preconditions")
            if c["operation"] != "create":
                need(header["x-brain"]["subject"] == brain.read(target)[0]["x-brain"]["subject"], "record update must preserve the stable subject")
            problems = brain.check_note(root, target.parent.name, proposal.read_text(), company=company)
            need(not problems, "; ".join(problems))
    evaluations = rows(spec.get("evaluations"), "evaluations")
    if extra_evaluations:
        evaluations = rows([*evaluations.values(), *extra_evaluations], "evaluations")
    for e in evaluations.values():
        need(e.get("case_id"), "evaluation needs a case identity")
        need(e.get("stage") in {"understanding", "correction", "generalization"}, "unknown evaluation stage")
        need(e.get("result") in {"pass", "fail", "mixed", "untested"} and e.get("opportunity") in {"applicable", "inapplicable", "none"}, "invalid evaluation result/opportunity")
        need(e.get("change_ids") and set(e["change_ids"]) <= changes.keys(), "evaluation has unknown changes")
        need(e.get("credit") in {"none", "retained_guidance", "combined_changes"}, "declare attribution of the result")
        need(e.get("case_exposure") in {"exposed", "held_out", "unknown"}, "declare case exposure")
        if e["opportunity"] == "none":
            need(e["result"] == "untested" and e["credit"] == "none", "no opportunity is untested, not a pass")
        if e["result"] != "untested":
            sessions = [e.get("control_session"), e.get("candidate_session")]
            need(all(sessions) and len(set(sessions)) == 2 and not set(sessions) & {spec["access"]["analyst_session"], spec["access"]["reviewer_session"]}, "evaluation needs two distinct fresh analyst sessions")
            need(e.get("references_withheld") is True, "evaluation exposed its answer or correction list")
            need(e.get("reviewer_session") and e["reviewer_session"] not in sessions,
                 "evaluation needs a reviewer separate from its two task agents")
            reserved = {path_in(run, name) for name in spec["profile_files"] + spec["baseline_files"]}
            reserved.update({run / "assignment.yaml", run / "baseline-lock.json"})
            reserved.update(path_in(run, c["proposal"]) for c in changes.values() if c.get("proposal"))
            result_paths = []
            for name in ("control_result", "candidate_result", "assessment"):
                p = path_in(run, e.get(name))
                need(p.is_file() and p.stat().st_size, "observed evaluation needs actual control and candidate results and a separate assessment")
                need(p not in reserved, "baseline/setup/proposals cannot substitute for fresh evaluation results")
                result_paths.append(p)
            need(len(set(result_paths)) == 3, "control, candidate and assessment need separate result artifacts")
        control, candidate = e.get("control_context", {}), e.get("candidate_context", {})
        need(set(control) == CONTEXT and set(candidate) == CONTEXT
             and all(isinstance(v, str) and v.strip() for v in [*control.values(), *candidate.values()]), "evaluation context versions are incomplete")
        differing = {k for k in CONTEXT if control[k] != candidate[k]}
        if e["stage"] == "generalization" and e["result"] != "untested":
            need(e["case_exposure"] == "held_out", "a taught/design case cannot establish generalization")
        if e["credit"] == "retained_guidance":
            need(all(changes[c]["operation"] in {"create", "update", "retire"} for c in e["change_ids"]),
                 "a non-Brain remedy cannot receive retained-guidance credit")
            need(e["stage"] != "understanding" and e["result"] != "untested"
                 and differing == {"brain"}, "isolated learning credit requires a matched comparison changing only retained guidance")
            need(e.get("host_receipt_ref"), "evaluation learning credit needs its own host isolation receipt")
            need(spec["access"]["isolation"] == "host_attested", "unverified host isolation cannot establish independent learning credit")
    return {"mode": "private_preview", "decisions": len(decisions), "audits": len(audits),
            "changes": len(changes), "evaluations": len(evaluations),
            "isolation": "declared_host_attestation" if spec["access"]["isolation"] == "host_attested" else "unverified",
            "limitations": ["Source truth and reviewer identity are not verified.",
                            "The host must enforce context/tool isolation; a receipt string is not proof.",
                            "Structural checks do not measure analytical improvement."]}


def preview(root, run):
    result = validate(root, run)
    company = run_home(root, run)
    spec = load(run / "assignment.yaml")
    parent = root / "brain" / company / "private-previews"
    parent.mkdir(parents=True, exist_ok=True)
    destination = parent / run.name
    need(not destination.exists(), "preview already exists; review it rather than overwriting it")
    staged = Path(tempfile.mkdtemp(prefix=".preview-", dir=parent))
    try:
        records = []
        for c in spec["changes"]:
            if c["operation"] not in {"create", "update", "retire"}:
                continue
            name = c["id"] + ".md"
            need(brain.SLUG.fullmatch(c["id"]) is not None, "record change IDs need small letters, numbers and dashes")
            shutil.copyfile(path_in(run, c["proposal"]), staged / name)
            records.append({"change_id": c["id"], "operation": c["operation"], "target": c["target"],
                            "base_fingerprint": c["base_fingerprint"], "file": name, "sha256": digest(staged / name)})
        manifest = {**result, "assignment_id": spec["assignment_id"], "status": "awaiting_independent_review_and_owner_decision",
                    "spec_sha256": digest(run / "assignment.yaml"), "baseline_lock_sha256": digest(run / "baseline-lock.json"), "records": records}
        (staged / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        os.rename(staged, destination)
    finally:
        if staged.exists():
            shutil.rmtree(staged)
    return destination


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["init", "freeze", "check", "preview"])
    parser.add_argument("run", type=Path)
    args = parser.parse_args(argv)
    try:
        run = args.run.resolve()
        if args.command == "init":
            print(init(ROOT, run))
        elif args.command == "freeze":
            print(freeze(ROOT, run))
        elif args.command == "preview":
            print(preview(ROOT, run))
        else:
            print(json.dumps(validate(ROOT, run), indent=2))
    except (Refused, brain.Refused, OSError, ValueError, TypeError, KeyError, yaml.YAMLError) as error:
        print(f"Not ready: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
