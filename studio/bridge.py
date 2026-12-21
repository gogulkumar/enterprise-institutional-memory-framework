"""Local coordinator view. Never serve this workspace to a blinded analyst."""
import datetime
import shutil
import json
import re
import sys
import uuid
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code/tools"))
import assignment as a
import brain
import workflow


def write_doc(run, name, body):
    path = a.path_in(run, name)
    header = path.read_text().split("\n---\n", 1)[0]
    path.write_text(header + "\n---\n\n" + body.strip() + "\n")


def create(data):
    team = data["team"]
    a.need(brain.SLUG.fullmatch(team) and not team.startswith("studio-demo-"), "Use a lowercase team name with dashes.")
    today = datetime.date.today()
    base = ROOT / "brain" / team
    a.need(base.resolve() == base and (base / "learning-runs").resolve() == base / "learning-runs", "Use a local team.")
    if not base.exists():
        brain.start(ROOT, team, today)
    run = brain.learn(ROOT, "Guided assignment", today, team)
    a.init(ROOT, run)
    (run / "studio.json").write_text("[]")
    return team + "/" + run.name


def capture(run, team, spec, data, history):
    """Guided single-decision intake. The full file contract supports larger exercises."""
    step = len(history)
    a.need(step == data["step"] and step < 4, "Refresh to see the latest stage.")
    frozen = (run / "baseline-lock.json").exists()
    a.need(frozen == (step >= 2), "Check the frozen attempt before continuing.")
    a.need(data["version"] == a.digest(run / "assignment.yaml"), "Assignment changed. Refresh before saving.")
    f = data["form"]
    a.need(all(isinstance(v, str) and v.strip() for v in f.values()), "Complete all fields.")
    if step == 0:
        a.need(a.moment(f["known"]) <= a.moment(f["cutoff"]), "Evidence arrived after the cutoff.")
        source = ROOT / "examples" / team / (run.name + "-input.txt")
        a.need(source.resolve() == source, "Choose a local source folder.")
        source.parent.mkdir(exist_ok=True, parents=True)
        with source.open("x") as out:
            out.write(f["input"])
        spec.update(assignment_id=f["title"], cutoff=f["cutoff"], problem_ids=["P1"],
                    context={k: f[k] for k in a.CONTEXT},
                    sources=[dict(id="S1", role="permitted", origin="source", path=source.relative_to(ROOT).as_posix(),
                                  known_at=f["known"], revision=f["revision"], family=f["family"],
                                  outcome_basis=f["basis"], derived_from=[])])
        for name in ("responsibility", "learning-profile", "resources"):
            write_doc(run, name + ".md", f[name])
    elif step == 1:
        a.need(f.get("unexposed") == "on" and f["analyst"] != f["reviewer"], "Use separate sessions and withhold the answer.")
        spec["access"].update(analyst_session=f["analyst"], reviewer_session=f["reviewer"])
        spec["brain_lookup"] = dict(status=f["lookup"], receipt=f["receipt"])
        decision = {k: f[k] for k in ("observation", "question", "action", "result", "uncertainty", "next_check", "reason", "disposition")}
        spec["decisions"] = [dict(**decision, id="D1", problem_id="P1", depends_on=[],
                                  evidence=[dict(source_id="S1", locator=f["locator"], observation=f["observation"])])]
        write_doc(run, "before.md", f["draft"])
        write_doc(run, "trace.md", "D1 · S1 / " + f["locator"] + "\n\n" + "\n\n".join(decision.values()))
    elif step == 2:
        a.need(f["category"] != "unknown" or f["status"] == "unresolved", "Mark an unknown cause unresolved.")
        links = dict(source_ids=["S1"], decision_ids=["D1"])
        spec["audit"] = [dict(id="A1", **links, finding=f["finding"], difference=f["difference"],
                              recommended_action=f["recommendation"],
                              diagnoses=[dict(**links, category=f["category"], status=f["status"], reason=f["reason"])])]
    else:
        a.need(f["operation"] in ("no_change", "task_skill_fix", "resource_fix", "profile_fix", "retrieval_fix"),
               "Use specialist drafts for reusable notes.")
        spec["changes"] = [dict(id="decision", operation=f["operation"], audit_ids=["A1"], source_ids=["S1"],
                                support_kind="observation", reason=f["reason"])]
    original = (run / "assignment.yaml").read_bytes()
    try:
        (run / "assignment.yaml").write_text(yaml.safe_dump(spec, sort_keys=False))
        if step == 1:
            a.freeze(ROOT, run)
        elif step >= 2:
            a.validate(ROOT, run)
    except Exception:
        (run / "assignment.yaml").write_bytes(original)
        raise
    history.append(step)
    (run / "studio.json").write_text(json.dumps(history))




def demo():
    team = "studio-demo-" + uuid.uuid4().hex[:8]
    today = datetime.date.today()
    brain.start(ROOT, team, today)
    run = brain.learn(ROOT, "Practice · Expense timing", today, team)
    spec = a.load(a.init(ROOT, run))
    source = ROOT / "examples" / team / "schedule.txt"
    source.write_text("Hosting forecast • March −18k • April +18k • Contract total unchanged.")
    spec.update(assignment_id="Weekly expense outlook", cutoff="2026-03-06T12:00:00Z",
                problem_ids=["P1"], context={k: "practice-v1" for k in a.CONTEXT},
                access=dict(analyst_session="example-analyst", reviewer_session="example-reviewer",
                            reference_exposed_before_freeze=False, isolation="unverified"),
                brain_lookup=dict(status="empty", receipt="Practice team starts without approved notes."))
    docs = {"responsibility": "Finance needs to decide whether the March underspend can fund new work.",
            "learning-profile": "P1 · Has the full commitment changed? Compare periods and contract total. Qualify the cause if delivery dates are unknown.",
            "resources": "S1 · Hosting forecast by month. It shows the plan. Actual delivery requires confirmation from Operations.",
            "before": "March hosting costs are down 18k. We can use the savings elsewhere.",
            "trace": "D1 · Checked the March variance and recommended reallocating it. No comparison with April was recorded."}
    for key, body in docs.items():
        write_doc(run, key + ".md", body)
    spec["sources"] = [dict(id="S1", path=source.relative_to(ROOT).as_posix(), revision="v1",
                            known_at="2026-03-06T09:00:00Z", family="hosting", role="permitted",
                            origin="source", derived_from=[], outcome_basis="forecast")]
    spec["decisions"] = [dict(id="D1", problem_id="P1", depends_on=[], observation="March fell by 18k.",
                              question="Can we spend the difference?", action="Read March forecast.",
                              result="Recommended reallocation.", uncertainty="Delivery date unknown.",
                              next_check="None recorded", disposition="stop", reason="March is below plan.",
                              evidence=[dict(source_id="S1", locator="Hosting / March", observation="−18k")])]
    spec["audit"] = [dict(id="A1", decision_ids=["D1"], source_ids=["S1"], finding="supported_error",
                          difference="April rises by 18k. The commitment is unchanged. The spending recommendation exceeds the evidence.",
                          recommended_action="Reconcile adjacent periods before recommending a release.",
                          diagnoses=[dict(category="investigation", status="supported", source_ids=["S1"],
                                          decision_ids=["D1"], reason="D1 stops at March although S1 covers both months.")])]
    spec["changes"] = [dict(id="check-total", audit_ids=["A1"], source_ids=["S1"], operation="task_skill_fix",
                            support_kind="observation", reason="Before freeing budget, compare the full commitment and look for offsets. If a cancellation reduces the total, quantify the real reduction. Ask Operations before claiming a delivery delay.")]
    (run / "assignment.yaml").write_text(yaml.safe_dump(spec, sort_keys=False))
    a.freeze(ROOT, run)
    a.preview(ROOT, run)
    return team + "/" + run.name


def read_text(run, name):
    path = a.path_in(run, name)
    return path.read_text() if path.is_file() else ""


def verify(run, preview, spec, data):
    """Keep later assessments separate so the preview continues to pin the original spec."""
    manifest = json.loads(read_text(preview, "manifest.json"))
    a.need(manifest["spec_sha256"] == a.digest(run / "assignment.yaml") and
           manifest["baseline_lock_sha256"] == a.digest(run / "baseline-lock.json"),
           "The assignment has changed since preview. Review the original version.")
    for record in manifest["records"]:
        a.need(a.digest(a.path_in(preview, record["file"])) == record["sha256"], "Draft changed since preview.")
    key = a.digest(preview / "manifest.json")
    checks = sorted(run.glob("verification-*/record.json"))
    extra = []
    for path in checks:
        item = json.loads(read_text(run, str(path.relative_to(run))))
        a.need(item["preview"] == key, "Verification belongs to another preview.")
        for name, digest in item["artifacts"].items():
            a.need(a.digest(a.path_in(run, name)) == digest, "Verification evidence changed.")
        extra.append(item["evaluation"])
    a.validate(ROOT, run, extra)
    if data["action"] == "verify":
        a.need(data["revision"] == key, "Refresh the preview before verifying.")
        fields = data["form"]
        stage = fields["stage"]
        opportunity = fields["opportunity"]
        result = fields["result"]
        a.need(fields["case"].strip() and fields["assessment"].strip(), "Name the case and explain your assessment.")
        a.need(opportunity != "none" or result == "untested", "No opportunity means untested.")
        a.need(stage != "correction" or fields["exposure"] == "exposed", "A replay is exposed.")
        change = next((c for c in spec["changes"] if c["id"] == fields["change"]), None)
        a.need(change and change["operation"] != "no_change", "Choose a proposed change.")
        folder = run / ("verification-" + uuid.uuid4().hex)
        folder.mkdir()
        try:
            entry = dict(id=folder.name, case_id=fields["case"], stage=stage, change_ids=[change["id"]],
                         result=result, opportunity=opportunity, case_exposure=fields["exposure"],
                         credit="none", control_context=fields["control"], candidate_context=fields["candidate"],
                         control_session=fields["left"], candidate_session=fields["right"],
                         reviewer_session=fields["reviewer"], references_withheld=fields["withheld"])
            artifacts = {}
            for field in ("control_result", "candidate_result", "assessment"):
                if field != "assessment" and result == "untested":
                    continue
                path = folder / (field + ".txt")
                path.write_text(fields[field].strip())
                entry[field] = str(path.relative_to(run))
                artifacts[entry[field]] = a.digest(path)
            a.validate(ROOT, run, [*extra, entry])
            (folder / "record.json").write_text(json.dumps(dict(preview=key, evaluation=entry, artifacts=artifacts)))
            extra.append(entry)
        except Exception:
            shutil.rmtree(folder)
            raise
    return key, extra, manifest


def main(data):
    action = data["action"]
    if action == "list":
        return {"runs": sorted(f"{p.parents[2].name}/{p.parent.name}" for p in
                               (ROOT / "brain").glob("*/learning-runs/LR-*/assignment.yaml"))}
    selected = demo() if action == "demo" else create(data) if action == "create" else data["run"]
    team, number = selected.split("/")
    a.need(brain.SLUG.fullmatch(team) and re.fullmatch(r"LR-\d+", number), "Invalid run.")
    run = ROOT / "brain" / team / "learning-runs" / number
    preview = ROOT / "brain" / team / "private-previews" / number
    a.need(run.resolve() == run and preview.resolve() == preview, "Use local run directories.")
    a.run_home(ROOT, run)
    if action == "gates":
        return workflow.read(run)
    if action == "gate_record":
        return workflow.record(run, data["form"], data.get("revision"))
    spec = a.load(a.path_in(run, "assignment.yaml"))
    guided = (run / "studio.json").exists()
    history = json.loads(read_text(run, "studio.json")) if guided else []
    if action == "capture":
        a.need(guided and not preview.exists(), "Only guided runs can use intake forms.")
        capture(run, team, spec, data, history)
    if action == "freeze":
        a.need(not guided, "Use the guided attempt form.")
        a.freeze(ROOT, run)
    if action == "preview":
        a.need(spec["changes"], "Record a decision, including explicit no change, before preview.")
        a.preview(ROOT, run)
    locked = (run / "baseline-lock.json").exists()
    status = {}
    if locked:
        try:
            status = a.validate(ROOT, run)
        except Exception as error:
            status = {"issue": str(error)}
    records = {}
    if preview.exists():
        key, extra, manifest = verify(run, preview, spec, data)
        spec["evaluations"].extend(extra)
        records = dict(revision=key, drafts={r["change_id"]: read_text(preview, r["file"]) for r in manifest["records"]})
    else:
        a.need(action != "verify", "Preview first.")
    for item in spec["evaluations"]:
        item["outputs"] = {k: read_text(run, item[k]) for k in ("control_result", "candidate_result", "assessment") if item.get(k)}
    docs = {name: brain.split(read_text(run, name))[1] if name.endswith(".md") else read_text(run, name) for name in spec["profile_files"] + spec["baseline_files"]}
    return dict(run=selected, intake=len(history) if guided else None, version=a.digest(run / "assignment.yaml"), locked=locked, spec=spec, status=status, docs=docs, **records)


if __name__ == "__main__":
    try:
        print(json.dumps(main(json.load(sys.stdin)), default=str))
    except Exception as error:
        print(json.dumps({"error": str(error)}))
