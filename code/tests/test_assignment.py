"""Synthetic assignment-contract tests. No model or real analyst performance is measured."""
import copy
import datetime as dt
import json
from pathlib import Path
import shutil
import sys
import subprocess
import tempfile
import unittest

import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "code/tools"))
import assignment as exercise
import brain


class AssignmentTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "repo"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(
            "node_modules", ".git", "brain", "examples", "private-names.txt", "__pycache__", "*.db*", "handoffs", ".venv"))
        brain.start(self.root, "support-team", dt.date(2030, 3, 1))
        self.run = brain.learn(self.root, "An independent support assignment", dt.date(2030, 3, 1), "support-team")
        exercise.init(self.root, self.run)
        source = self.root / "examples/support-team/source.md"
        source.write_text("The approved service note defines a queued request as not yet assigned.\n")
        (self.run / "before.md").write_text("The initial draft omitted the supported queue qualification.\n")
        (self.run / "trace.md").write_text("D1 read S1 section Queue and omitted its qualification during writing.\n")
        self.spec = exercise.load(self.run / "assignment.yaml")
        self.spec.update(assignment_id="support-reply", cutoff="2030-03-01T12:00:00Z", problem_ids=["P1"],
                         context={k: "v1" for k in exercise.CONTEXT},
                         access={"analyst_session": "agent:first", "reviewer_session": "agent:reviewer",
                                 "reference_exposed_before_freeze": False, "isolation": "host_attested",
                                 "receipt_ref": "synthetic-fixture-not-a-host-attestation"},
                         brain_lookup={"status": "empty", "receipt": "Synthetic fixture has no approved notes."})
        self.spec["sources"] = [{"id": "S1", "path": source.relative_to(self.root).as_posix(),
                                 "revision": "r1", "known_at": "2030-03-01T10:00:00Z", "family": "original-source",
                                 "role": "permitted", "origin": "source", "derived_from": [], "outcome_basis": "not_applicable"}]
        self.spec["decisions"] = [{"id": "D1", "problem_id": "P1", "depends_on": [],
                                    "observation": "Queue meaning is explicit in the permitted service note.",
                                    "question": "What is the supported current request state?",
                                    "evidence": [{"source_id": "S1", "locator": "Queue", "observation": "Queued means not yet assigned."}],
                                    "action": "Read the source and write the reply.", "result": "The qualifier was omitted.",
                                    "uncertainty": "No independent cause of the writing omission is established.",
                                    "next_check": "Compare the source and final sentence.", "disposition": "stop",
                                    "reason": "Available evidence establishes a scoped observation."}]
        self.spec["audit"] = [{"id": "A1", "decision_ids": ["D1"], "source_ids": ["S1"],
                               "difference": "Source qualification did not reach the final sentence.",
                               "finding": "supported_error", "recommended_action": "Inspect the writing handoff before adding knowledge.",
                               "diagnoses": [{"category": "writing", "status": "hypothesis", "source_ids": ["S1"],
                                              "decision_ids": ["D1"], "reason": "Observed omission; internal cause remains uncertain."}]}]
        self.spec["changes"] = [{"id": "check-handoff", "operation": "task_skill_fix", "audit_ids": ["A1"],
                                  "source_ids": ["S1"], "support_kind": "observation",
                                  "reason": "Preserve located qualifications through the writing handoff."}]
        self.save()

    def save(self):
        (self.run / "assignment.yaml").write_text(yaml.safe_dump(self.spec, sort_keys=False))

    def freeze(self):
        self.save()
        exercise.freeze(self.root, self.run)

    def validate(self):
        self.save()
        return exercise.validate(self.root, self.run)

    def invalid(self, phrase):
        with self.assertRaisesRegex(exercise.Refused, phrase):
            self.validate()

    def add_evaluation(self):
        (self.run / "control.md").write_text("Synthetic observed control output.\n")
        (self.run / "candidate.md").write_text("Synthetic observed candidate output.\n")
        (self.run / "assessment.md").write_text("Synthetic independent review of both outputs and regressions.\n")
        self.add_proposal()
        control = dict(self.spec["context"])
        candidate = dict(control, brain="v2")
        self.spec["evaluations"] = [{"id": "E1", "case_id": "unfamiliar-support-case", "stage": "generalization",
                                     "change_ids": ["queued-meaning"], "result": "pass", "opportunity": "applicable",
                                     "case_exposure": "held_out", "credit": "retained_guidance",
                                     "control_context": control, "candidate_context": candidate,
                                     "control_result": "control.md", "candidate_result": "candidate.md",
                                     "assessment": "assessment.md", "reviewer_session": "agent:evaluation-reviewer",
                                     "control_session": "agent:control", "candidate_session": "agent:candidate",
                                     "references_withheld": True, "host_receipt_ref": "synthetic-evaluation-receipt-not-real"}]
        return self.spec["evaluations"][0]

    def add_proposal(self, kind="term", change_id="queued-meaning", producer="agent:term-specialist"):
        rule = brain.ontology(self.root)["kinds"][kind]
        header, _ = brain.split(brain.blank(self.root, kind))
        header.update(title="Meaning of queued", description="A scoped source-supported definition.",
                      sources=[{"id": "S1", "resource": "no link: synthetic fixture source", "version": "r1"}],
                      generated={"by": producer, "at": "2030-03-01T12:00:00Z"}, stale_after="2030-12-31")
        header["x-brain"].update(subject="support." + change_id, also_called=[], owner="support-owner",
                                  scope={"level": "job", "jobs": ["support-replies"]}, connected_to=[])
        body = "".join("\n# " + name + "\n\nScoped definition supported by the synthetic source.\n"
                       for name in ["In short", *rule["sections"], *brain.ontology(self.root)["every_note"][1:]])
        proposal = self.run / (change_id + ".md")
        proposal.write_text("---\n" + yaml.safe_dump(header, sort_keys=False) + "---\n" + body)
        change = {"id": change_id, "operation": "create", "audit_ids": ["A1"], "source_ids": ["S1"],
                  "support_kind": "observation", "reason": "Retain a source-supported scoped definition.",
                  "target": "brain/support-team/notes/" + rule["folder"] + "/" + change_id + ".md",
                  "proposal": proposal.name, "base_fingerprint": "new",
                  "producer": {"session_id": producer, "assigned_kind": kind, "isolation": "host_attested",
                               "receipt_ref": "synthetic-specialist-receipt-not-real"}}
        self.spec["changes"].append(change)
        return change, proposal

    def test_init_does_not_overwrite_an_existing_assignment(self):
        before = (self.run / "assignment.yaml").read_bytes()
        with self.assertRaisesRegex(exercise.Refused, "already exist"):
            exercise.init(self.root, self.run)
        self.assertEqual((self.run / "assignment.yaml").read_bytes(), before)

    def test_freeze_and_review_preserve_ambiguous_diagnosis(self):
        self.freeze()
        result = self.validate()
        self.assertEqual((result["decisions"], result["audits"]), (1, 1))
        self.assertEqual(self.spec["audit"][0]["diagnoses"][0]["status"], "hypothesis")

    def test_second_freeze_cannot_bless_a_changed_attempt(self):
        self.freeze()
        (self.run / "before.md").write_text("Improved after seeing the answer.")
        with self.assertRaises(FileExistsError):
            exercise.freeze(self.root, self.run)
        self.invalid("changed after freeze")

    def test_profile_revision_invalidates_original_baseline(self):
        self.freeze()
        with (self.run / "learning-profile.md").open("a") as f:
            f.write("A later new required distinction.\n")
        self.invalid("changed after freeze")

    def test_changed_input_is_detected(self):
        self.freeze()
        (self.root / self.spec["sources"][0]["path"]).write_text("Changed source.")
        self.invalid("changed after freeze")

    def test_changed_model_is_not_hidden_in_same_attempt(self):
        self.freeze()
        self.spec["context"]["model"] = "different-model"
        self.invalid("changed after freeze")

    def test_reference_exposure_invalidates_independent_attempt(self):
        self.spec["access"]["reference_exposed_before_freeze"] = True
        with self.assertRaisesRegex(exercise.Refused, "exposure"):
            self.freeze()

    def test_cutoff_rejects_future_permitted_input(self):
        self.spec["sources"][0]["known_at"] = "2030-03-02T10:00:00Z"
        with self.assertRaisesRegex(exercise.Refused, "later than"):
            self.freeze()

    def test_unquoted_yaml_timestamps_are_normalized(self):
        self.spec["cutoff"] = dt.datetime(2030, 3, 1, 12, tzinfo=dt.timezone.utc)
        self.freeze()
        self.assertEqual(self.validate()["decisions"], 1)

    def test_baseline_cannot_use_review_only_evidence(self):
        self.spec["sources"].append(dict(self.spec["sources"][0], id="S2", role="review_only"))
        self.spec["decisions"][0]["evidence"][0]["source_id"] = "S2"
        with self.assertRaisesRegex(exercise.Refused, "withheld/review-only"):
            self.freeze()

    def test_derivation_cycle_is_rejected(self):
        self.spec["sources"][0]["derived_from"] = ["S1"]
        with self.assertRaisesRegex(exercise.Refused, "circular"):
            self.freeze()

    def test_hidden_intermediate_source_cannot_be_laundered(self):
        original = self.spec["sources"][0]
        self.spec["sources"].append(dict(original, id="S2", role="withheld", derived_from=["S1"]))
        self.spec["sources"].append(dict(original, id="S3", derived_from=["S2"]))
        with self.assertRaisesRegex(exercise.Refused, "derives from"):
            self.freeze()

    def test_baseline_decision_dependencies_must_be_observed_in_order(self):
        self.spec["decisions"][0]["depends_on"] = ["D2"]
        with self.assertRaisesRegex(exercise.Refused, "out of order"):
            self.freeze()

    def test_empty_and_failed_lookup_have_explicit_distinct_status(self):
        self.spec["brain_lookup"]["status"] = "unavailable"
        self.spec["access"].update(isolation="unverified", receipt_ref=None)
        self.freeze()
        self.assertEqual(self.validate()["isolation"], "unverified")

    def test_source_path_cannot_leave_repository(self):
        self.spec["sources"][0]["path"] = "../outside.md"
        with self.assertRaisesRegex(exercise.Refused, "relative path"):
            self.freeze()

    def test_symlink_to_external_source_is_rejected(self):
        outside = Path(self.temp.name) / "outside.md"
        outside.write_text("Outside evidence.")
        p = self.root / "examples/support-team/link.md"
        p.symlink_to(outside)
        self.spec["sources"][0]["path"] = p.relative_to(self.root).as_posix()
        with self.assertRaisesRegex(exercise.Refused, "leaves"):
            self.freeze()

    def test_unaccounted_decision_rejects_false_complete_review(self):
        self.freeze()
        self.spec["audit"] = []
        self.invalid("not accounted")

    def test_supported_cause_needs_observable_grounds(self):
        self.freeze()
        self.spec["audit"][0]["diagnoses"][0].update(status="supported", source_ids=[], decision_ids=[])
        self.invalid("no observable evidence")

    def test_multiple_contributors_can_remain_hypotheses(self):
        self.freeze()
        self.spec["audit"][0]["diagnoses"].append(dict(self.spec["audit"][0]["diagnoses"][0], category="activation"))
        self.assertEqual(self.validate()["audits"], 1)

    def test_later_partner_fact_cannot_be_scored_as_original_error(self):
        self.freeze()
        self.spec["sources"].append(dict(self.spec["sources"][0], id="S2", role="review_only", known_at="2030-03-02T10:00:00Z"))
        self.spec["audit"][0]["source_ids"].append("S2")
        self.invalid("later information")
        self.spec["audit"][0]["finding"] = "later_information"
        self.assertEqual(self.validate()["audits"], 1)

    def test_generated_source_cannot_support_its_own_business_claim(self):
        self.spec["sources"][0]["origin"] = "generated"
        self.freeze()
        self.invalid("cannot support")

    def test_paraphrased_output_cannot_gain_teaching_authority(self):
        self.spec["sources"][0]["origin"] = "generated"
        self.freeze()
        self.spec["sources"].append(dict(self.spec["sources"][0], id="S2", role="review_only", origin="teaching", derived_from=["S1"]))
        self.spec["audit"][0]["source_ids"].append("S2")
        self.spec["changes"][0].update(source_ids=["S2"], support_kind="decision_guidance")
        self.invalid("cannot support")

    def test_forecast_does_not_establish_actual_outcome(self):
        self.spec["sources"][0].update(origin="business_outcome", outcome_basis="forecast")
        with self.assertRaisesRegex(exercise.Refused, "actual outcome"):
            self.freeze()

    def test_actual_evaluation_artifacts_and_matched_versions_are_accepted(self):
        self.freeze()
        self.add_evaluation()
        self.assertEqual(self.validate()["evaluations"], 1)

    def test_changed_profile_cannot_be_credited_only_to_brain(self):
        self.freeze()
        e = self.add_evaluation()
        e["candidate_context"]["profile"] = "v2"
        self.invalid("changing only")
        e["credit"] = "combined_changes"
        self.assertEqual(self.validate()["evaluations"], 1)

    def test_untested_opportunity_cannot_pass(self):
        self.freeze()
        e = self.add_evaluation()
        e["opportunity"] = "none"
        self.invalid("no opportunity")
        e.update(result="untested", credit="none")
        self.assertEqual(self.validate()["evaluations"], 1)

    def test_appropriate_non_application_can_pass(self):
        self.freeze()
        self.add_evaluation()["opportunity"] = "inapplicable"
        self.assertEqual(self.validate()["evaluations"], 1)

    def test_exposed_design_example_is_not_generalization(self):
        self.freeze()
        e = self.add_evaluation()
        e["case_exposure"] = "exposed"
        self.invalid("cannot establish generalization")
        e["stage"] = "correction"
        self.assertEqual(self.validate()["evaluations"], 1)

    def test_resource_or_task_skill_fix_is_not_brain_learning(self):
        self.freeze()
        e = self.add_evaluation()
        e["change_ids"] = ["check-handoff"]
        self.invalid("non-Brain remedy")

    def test_original_baseline_is_not_a_fresh_control_result(self):
        self.freeze()
        e = self.add_evaluation()
        e["control_result"] = "before.md"
        self.invalid("cannot substitute")

    def test_evaluation_needs_a_separate_independent_assessment(self):
        self.freeze()
        e = self.add_evaluation()
        e["assessment"] = e["candidate_result"]
        self.invalid("separate result artifacts")

    def test_missing_observed_outputs_cannot_pass(self):
        self.freeze()
        self.add_evaluation()
        (self.run / "candidate.md").unlink()
        self.invalid("actual control and candidate")

    def test_reusing_analyst_context_is_not_a_fresh_comparison(self):
        self.freeze()
        e = self.add_evaluation()
        e["control_session"] = self.spec["access"]["analyst_session"]
        self.invalid("two distinct fresh")

    def test_unverified_host_cannot_receive_independent_learning_credit(self):
        self.spec["access"].update(isolation="unverified", receipt_ref=None)
        self.freeze()
        self.add_evaluation()
        self.invalid("unverified host")

    def test_private_preview_never_changes_accepted_notes(self):
        self.freeze()
        self.add_proposal()
        self.save()
        before = {p.relative_to(self.root): p.read_bytes() for p in (self.root / "brain/support-team/notes").rglob("*") if p.is_file()}
        output = exercise.preview(self.root, self.run)
        manifest = json.loads((output / "manifest.json").read_text())
        self.assertEqual(manifest["status"], "awaiting_independent_review_and_owner_decision")
        self.assertEqual(len(manifest["records"]), 1)
        after = {p.relative_to(self.root): p.read_bytes() for p in (self.root / "brain/support-team/notes").rglob("*") if p.is_file()}
        self.assertEqual(before, after)
        with self.assertRaisesRegex(exercise.Refused, "already exists"):
            exercise.preview(self.root, self.run)

    def test_all_candidates_are_checked_before_any_preview_is_written(self):
        self.freeze()
        self.add_proposal()
        change, proposal = self.add_proposal(change_id="second-definition")
        proposal.write_text(proposal.read_text().replace("status: draft", "status: stable"))
        self.save()
        with self.assertRaisesRegex(exercise.Refused, "remain draft"):
            exercise.preview(self.root, self.run)
        self.assertFalse((self.root / "brain/support-team/private-previews" / self.run.name).exists())

    def test_no_change_preview_has_no_record_candidates(self):
        self.freeze()
        self.spec["changes"][0]["operation"] = "no_change"
        self.save()
        output = exercise.preview(self.root, self.run)
        self.assertEqual(json.loads((output / "manifest.json").read_text())["records"], [])

    def test_existing_record_is_not_overwritten_as_create(self):
        self.freeze()
        change, proposal = self.add_proposal()
        target = self.root / change["target"]
        target.write_text(proposal.read_text())
        self.invalid("create target already exists")

    def test_update_requires_exact_base_and_next_version(self):
        self.freeze()
        change, proposal = self.add_proposal()
        target = self.root / change["target"]
        target.write_text(proposal.read_text())
        change.update(operation="update", base_fingerprint=exercise.digest(target))
        text = proposal.read_text().replace("version: 1", "version: 2")
        proposal.write_text(text)
        self.assertEqual(self.validate()["changes"], 2)
        target.write_text(target.read_text() + "Changed accepted note.\n")
        self.invalid("base changed")

    def test_specialist_kind_and_author_must_match(self):
        self.freeze()
        change, _ = self.add_proposal()
        change["producer"]["assigned_kind"] = "choice"
        self.invalid("type-specific specialist")

    def test_specialist_isolation_cannot_be_role_play(self):
        self.freeze()
        change, _ = self.add_proposal()
        change["producer"].update(isolation="unavailable", receipt_ref=None)
        self.invalid("host-isolated")

    def test_one_specialist_session_cannot_acquire_two_kinds(self):
        self.freeze()
        self.add_proposal()
        self.add_proposal(kind="metric", change_id="request-count")
        self.invalid("different learning kinds")

    def test_assignment_route_cannot_use_legacy_live_release(self):
        with self.assertRaisesRegex(brain.Refused, "private preview"):
            brain.release(self.root, self.run, dt.datetime(2030, 3, 1, tzinfo=dt.timezone.utc), "support-team")

    def test_optional_playbook_role_retains_existing_format(self):
        rule = brain.ontology(self.root)["kinds"]["steps"]
        change, proposal = self.add_proposal(kind="steps", change_id="check-request", producer="agent:method-specialist")
        header, body = brain.read(proposal)
        header["x-brain"]["playbook_role"] = "investigation"
        text = "---\n" + yaml.safe_dump(header) + "---\n" + body
        self.assertEqual(brain.check_note(self.root, rule["folder"], text, company="support-team"), [])
        header["x-brain"]["playbook_role"] = "unknown"
        text = "---\n" + yaml.safe_dump(header) + "---\n" + body
        self.assertIn("playbook_role", " ".join(brain.check_note(self.root, rule["folder"], text, company="support-team")))

    def test_cli_checks_and_builds_the_same_private_preview(self):
        self.freeze()
        script = self.root / "code/tools/assignment.py"
        result = subprocess.run([sys.executable, str(script), "check", str(self.run)],
                                cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["audits"], 1)
        preview = subprocess.run([sys.executable, str(script), "preview", str(self.run)],
                                 cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(preview.returncode, 0, preview.stderr)
        self.assertTrue((Path(preview.stdout.strip()) / "manifest.json").is_file())

    def test_cli_returns_failure_when_the_baseline_was_changed(self):
        self.freeze()
        (self.run / "before.md").write_text("A changed draft.\n")
        result = subprocess.run([sys.executable, str(self.root / "code/tools/assignment.py"), "check", str(self.run)],
                                cwd=self.root.parent, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("changed after freeze", result.stderr)

    def test_duplicate_yaml_keys_are_rejected(self):
        p = self.run / "assignment.yaml"
        p.write_text(p.read_text() + "\nmode: live\n")
        with self.assertRaisesRegex(exercise.Refused, "duplicate YAML key"):
            exercise.load(p)


if __name__ == "__main__":
    unittest.main()
