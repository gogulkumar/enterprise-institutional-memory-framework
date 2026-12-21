import csv
import datetime as dt
import re
import shutil
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "code/tools"))
import brain  # noqa: E402

NOW = dt.datetime(2026, 12, 14, 9, 0, tzinfo=dt.timezone.utc)
TODAY = NOW.date()
TARGET = "brain/sample-company/notes/judgment/choosing-the-headline.md"


@unittest.skipUnless((REPO / "brain/sample-company").is_dir(), "needs the local folders brain/ and examples/")
class BrainTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name).resolve()
        self.root = self.out / "repo"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns("node_modules", ".git", "__pycache__", "*.db*", ".venv"))
        self.run = self.root / "brain/sample-company/learning-runs/LR-042"

    def names(self, **changes):
        options = {"task": "weekly-commentary", "date": TODAY, "comparison": "latest_only", **changes}
        return {path.stem for path, _, _ in brain.find(self.root, **options)}

    def approve(self, **changes):
        decision, body = brain.read(REPO / "brain/sample-company/learning-runs/LR-042/decision.md")  # start fresh
        mark = brain.fingerprint(self.run / "proposed.md")
        decision["review"].update(result="pass", by="human:reviewer", opened_the_proof=True,
                                  proposed_fingerprint=mark)
        decision["test"].update(result="pass", by="human:tester", proposed_fingerprint=mark)
        decision["approval"].update(decision="approved", by="human:finance-lead", proposed_fingerprint=mark)
        for key, value in changes.items():
            part, field = key.split("__")
            decision[part][field] = value
        (self.run / "decision.md").write_text(f"---\n{yaml.safe_dump(decision)}---\n{body}")

    def refuses(self, words):
        before = {p: p.read_bytes() for p in (self.root / "brain/sample-company/notes").rglob("*.md")}
        with self.assertRaisesRegex(brain.Refused, words):
            brain.release(self.root, self.run, NOW)
        self.assertEqual(before, {p: p.read_bytes() for p in (self.root / "brain/sample-company/notes").rglob("*.md")})

    def test_the_repo_is_clean(self):
        self.assertEqual(brain.check(self.root, TODAY), ([], []))

    def test_check_finds_a_broken_link_and_an_old_index(self):
        note = self.root / TARGET
        original = note.read_text()
        note.write_text(original + "\n[gone](nowhere.md)\n")
        self.assertIn("broken link", brain.check(self.root, TODAY)[0][0])
        note.write_text(original.replace("title: Choosing the headline", "title: New name"))
        self.assertIn("changed after it was approved", brain.check(self.root, TODAY)[0][0])
        note.write_text(original)
        with (self.root / "brain/sample-company/notes/index.md").open("a") as file:
            file.write("extra\n")
        self.assertIn("out of date", brain.check(self.root, TODAY)[0][0])

    def test_private_names_are_found_in_text_file_names_and_pictures(self):
        name_to_block = "Ac" + "me Rockets"  # in two parts, so this file does not hold the name
        (self.root / brain.NAMES).write_text(f"# a comment\n{name_to_block}\n")
        self.assertEqual(brain.check(self.root, TODAY)[0], [])
        for name in ("guides/words.md", "images/hero.svg"):
            with (self.root / name).open("a") as file:
                file.write(f"\n<!-- {name_to_block.lower()} -->\n")
        (self.root / f"images/{name_to_block.lower().replace(' ', '_')}.txt").write_text("nothing")
        found = " ".join(brain.check(self.root, TODAY)[0])
        for name in ("words.md", "hero.svg", "rockets.txt"):
            self.assertIn(name, found)

    def test_public_pages_must_not_link_to_private_folders(self):
        page = self.root / "guides/words.md"
        page.write_text(page.read_text() + "\n[a note](../brain/sample-company/about.md)\n")
        self.assertIn("private and missing in the public repo", " ".join(brain.check(self.root, TODAY)[0]))

    def test_find_respects_task_date_and_comparison(self):
        self.assertIn("hiring-dates-moved-2026-q4", self.names())
        self.assertNotIn("hiring-dates-moved-2026-q4", self.names(date=dt.date(2027, 2, 8)))
        self.assertNotIn("calling-it-a-saving", self.names())
        self.assertIn("calling-it-a-saving", self.names(comparison="forecast_vs_forecast"))
        self.assertNotIn("choosing-the-headline", self.names(task="draft-challenge"))

    def test_find_understands_everyday_names(self):
        found = self.names(subject="Headcount")
        self.assertEqual(found, {"hiring-dates-moved-2026-q4", "spending-limit", "start-dates-move-cost"})
        self.assertEqual(self.names(subject="weather"), set())

    def problems_after(self, name, old, new):
        path = self.root / name
        original = path.read_text()
        self.assertIn(old, original)
        path.write_text(original.replace(old, new, 1))
        found = " ".join(brain.check(self.root, TODAY)[0])
        path.write_text(original)
        return found

    def test_check_finds_a_second_note_about_the_same_subject(self):
        self.assertIn("more than one live note", self.problems_after(
            TARGET, "subject: commentary.headline", "subject: spending.limit"))

    def test_check_finds_one_name_used_for_two_subjects(self):
        self.assertIn("used for both", self.problems_after(
            "brain/sample-company/notes/knowledge/gross-profit.md", "also_called: [gross profit, margin]", "also_called: [hiring]"))

    def test_check_finds_a_job_without_instructions(self):
        self.assertIn("missing 'finished_when'", self.problems_after(
            "code/automation/responsibilities.yaml", "finished_when:", "other:"))
        self.assertIn("not in responsibilities.yaml", self.problems_after(
            "code/automation/sources.yaml", "sources: []", "sources: [{id: x, path: y, job: make-tea}]"))

    def test_check_finds_changed_proof_and_missing_run_files(self):
        self.assertIn("changed after it was used as proof", self.problems_after(
            "examples/sample-company/weekly-commentary/spending.csv", "Hiring,140,158", "Hiring,140,150"))
        (self.root / "brain/sample-company/learning-runs/LR-099").mkdir()
        self.assertIn("LR-099: before.md is missing", " ".join(brain.check(self.root, TODAY)[0]))

    def test_every_kind_has_an_example_and_is_explained(self):
        rules = brain.ontology(self.root)
        used = {header["x-brain"]["kind"] for company in brain.companies(self.root)
                for _, _, header in brain.notes(self.root, company)}
        self.assertEqual(used, set(rules["kinds"]))
        text = (self.root / "skill/references/types-of-learning.md").read_text().split("## Rules the tool checks")[0]
        for word in [*rules["kinds"], *(f"`{link}`" for link in rules["links"])]:
            self.assertIn(word, text)

    def test_check_finds_missing_facts_in_a_note(self):
        knowledge, memory = "brain/sample-company/notes/knowledge/", "brain/sample-company/notes/memory/"
        for name, old, new, words in [
            (TARGET, "policy: Weekly", "other: Weekly", "needs a 'learned_from' link"),
            (TARGET, 'version: "2026 edition"', 'version: ""', "has no version"),
            (TARGET, 'resource: "no link: ', 'resource: "lost ', "needs a link"),
            (TARGET, 'stale_after: "2027-10-05"', 'stale_after: "soon"', "not a date"),
            (TARGET, "# When not to use it", "# Other", "'When not to use it' is missing"),
            (TARGET, "jobs: [weekly-commentary]", "jobs: []", "scope needs"),
            (TARGET, 'verified: {by: "human:finance-lead"', 'verified: {by: "an-agent/1"', "verified by a person"),
            (TARGET, "kind: choice", "kind: opinion", "not one of the kinds"),
            (TARGET, "how: uses", "how: joins", "cannot use 'joins'"),
            (TARGET, "/knowledge/forecast-words.md, how", "/knowledge/gone.md, how", "not a live note"),
            (memory + "shop-customers-expected-back.md", "expected_by:", "other:", "needs 'expected_by'"),
            (memory + "shop-customers-expected-back.md", "state: open", "state: maybe", "needs a state"),
            (memory + "hiring-dates-moved-2026-q4.md", "valid:", "other:", "first and last day"),
            (knowledge + "spending-to-team-owner.md", "/knowledge/team-list.md, how: joins",
             "/knowledge/team-list.md, how: uses", "both tables"),
        ]:
            with self.subTest(words):
                self.assertIn(words, self.problems_after(name, old, new))

    def test_check_reminds_about_old_dates_and_a_changed_skill(self):
        later = " ".join(brain.check(self.root, dt.date(2027, 2, 1))[1])
        self.assertIn("expected date has passed", later)
        self.assertIn("past its check date", later)
        with (self.root / "skill/prompts/memory.md").open("a") as file:
            file.write("One more line.\n")
        self.assertIn("learning skill changed", " ".join(brain.check(self.root, TODAY)[1]))

    def test_check_finds_a_guide_that_lost_a_section(self):
        self.assertIn("'What you may have missed' is missing", self.problems_after(
            "skill/prompts/judgment.md", "## What you may have missed", "## Other"))

    def test_map_shows_what_depends_on_a_note(self):
        text = brain.build_graph(self.root)
        self.assertIn("| [Spending limit and cushion](knowledge/spending-limit.md) | "
                      "[Check dates and offsets](playbooks/check-dates-and-offsets.md) |", text)

    def test_an_empty_note_has_every_section(self):
        rules = brain.ontology(self.root)
        for kind, rule in rules["kinds"].items():
            header, body = brain.split(brain.blank(self.root, kind))
            self.assertEqual(set(brain.sections(body)), {*rules["every_note"], *rule["sections"]})
            self.assertEqual(header["x-brain"]["kind"], kind)

    def test_the_join_in_the_note_gives_the_right_total(self):
        db = sqlite3.connect(":memory:")
        for table in ("spending_by_team", "teams"):
            with (self.root / f"examples/sample-company/tables/{table}.csv").open() as file:
                head, *rows = csv.reader(file)
            db.execute(f"CREATE TABLE {table} ({', '.join(head)})")
            db.executemany(f"INSERT INTO {table} VALUES ({', '.join('?' * len(head))})",
                           [[cell or None for cell in row] for row in rows])
        note = (self.root / "brain/sample-company/notes/knowledge/spending-to-team-owner.md").read_text()
        query = note.split("```sql\n")[1].split("```")[0]
        rows = db.execute(query).fetchall()
        self.assertEqual(sum(float(row[3]) for row in rows), 406)
        self.assertIn(("T3", "Operations", "New operations lead", "106"), rows)
        wrong = db.execute("SELECT SUM(amount_musd) FROM spending_by_team JOIN teams USING (team_id) "
                           "WHERE version = 'v7'").fetchone()[0]
        self.assertEqual(wrong, 512)

    def test_find_skips_drafts(self):
        note = self.root / TARGET
        note.write_text(note.read_text().replace("status: stable", "status: draft"))
        self.assertNotIn("choosing-the-headline", self.names())

    def test_release_puts_the_change_live_and_keeps_the_old_one(self):
        self.approve()
        brain.release(self.root, self.run, NOW)
        header, body = brain.read(self.root / TARGET)
        self.assertEqual((header["x-brain"]["version"], header["status"]), (4, "stable"))
        self.assertEqual(header["verified"]["by"], "human:finance-lead")
        self.assertIn("check the limits", body)
        old, _ = brain.read(self.root / "brain/sample-company/notes/history/choosing-the-headline.v3.md")
        self.assertEqual((old["x-brain"]["version"], old["status"]), (3, "deprecated"))
        self.assertEqual(brain.check(self.root, TODAY)[0], [])

    def test_release_refuses_when_anything_is_missing(self):
        self.refuses("review result")
        for change, words in [
            ({"review__result": "fail"}, "review result"),
            ({"review__result": "not needed", "review__notes": "simple"}, "review result"),
            ({"review__opened_the_proof": False}, "opened the proof"),
            ({"review__still_open": ["one source is missing"]}, "still open"),
            ({"review__by": "learning-skill/1"}, "author cannot"),
            ({"review__proposed_fingerprint": "other"}, "not the text"),
            ({"test__result": "fail"}, "test result"),
            ({"approval__decision": "waiting"}, "owner's decision"),
            ({"approval__by": "learning-skill/1"}, "a person must approve"),
            ({"test__by": "learning-skill/1"}, "author cannot"),
            ({"test__by": ""}, "author cannot"),
            ({"approval__proposed_fingerprint": "other"}, "not the text"),
            ({"test__proposed_fingerprint": "other"}, "not the text"),
        ]:
            with self.subTest(change):
                self.approve(**change)
                self.refuses(words)

    def test_release_refuses_when_text_changed_after_approval(self):
        self.approve()
        with (self.run / "proposed.md").open("a") as file:
            file.write("One more rule.\n")
        self.refuses("not the text")

    def test_release_refuses_when_the_live_note_moved_on(self):
        self.approve()
        with (self.root / TARGET).open("a") as file:
            file.write("Someone else's change.\n")
        self.refuses("live note changed")

    def test_release_refuses_a_target_outside_the_brain(self):
        self.approve()
        path = self.run / "decision.md"
        path.write_text(path.read_text().replace(TARGET, "README.md"))
        self.refuses("four folders of this team")

    def test_trial_copies_differ_only_in_the_note_and_hide_the_answers(self):
        brain.trial(self.root, self.run, self.out / "trial", NOW)
        a, b = self.out / "trial/a", self.out / "trial/b"
        files = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
        others = {p.relative_to(b): p.read_bytes() for p in b.rglob("*") if p.is_file()}
        self.assertEqual(files.keys(), others.keys())
        self.assertEqual([str(p) for p in files if files[p] != others[p]], [TARGET])
        self.assertFalse([p for p in files if any(w in str(p) for w in ("answer", "learning-runs", "ledger", "LR-042", "evaluation", "public-company"))])
        for copy, revision in ((a, 3), (b, 4)):
            found = {p.stem: h["x-brain"]["version"] for p, h, _ in
                     brain.find(copy, "weekly-commentary", dt.date(2027, 2, 8), "latest_only")}
            self.assertEqual(found["choosing-the-headline"], revision)

    def test_a_note_changed_by_hand_is_reported_and_not_used(self):
        self.assertIn("spending-limit", self.names())
        note = self.root / "brain/sample-company/notes/knowledge/spending-limit.md"
        note.write_text(note.read_text().replace("the most a team has agreed to spend", "only a suggestion"))
        self.assertIn("changed after it was approved", " ".join(brain.check(self.root, TODAY)[0]))
        self.assertNotIn("spending-limit", self.names())

    def test_undo_brings_back_the_exact_text(self):
        note = self.root / TARGET
        before = note.read_bytes()
        with self.assertRaisesRegex(brain.Refused, "no version before"):
            brain.undo(self.root, note, "human:finance-lead", NOW)
        self.approve()
        brain.release(self.root, self.run, NOW)
        self.assertNotEqual(before, note.read_bytes())
        with self.assertRaisesRegex(brain.Refused, "only a person"):
            brain.undo(self.root, note, "an-agent/1", NOW)
        brain.undo(self.root, note, "human:finance-lead", NOW)
        self.assertEqual(before, note.read_bytes())
        self.assertEqual(brain.check(self.root, TODAY)[0], [])
        self.assertIn("choosing-the-headline", self.names())

    def test_undo_refuses_a_history_file_that_was_changed(self):
        self.approve()
        brain.release(self.root, self.run, NOW)
        with (self.root / "brain/sample-company/notes/history/choosing-the-headline.v3.md").open("a") as file:
            file.write("One more rule.\n")
        with self.assertRaisesRegex(brain.Refused, "not the text that was approved"):
            brain.undo(self.root, self.root / TARGET, "human:finance-lead", NOW)

    def test_a_disputed_note_is_hidden_until_a_person_settles_it(self):
        note = self.root / TARGET
        brain.dispute(self.root, note, "learning-skill/2", "two owners disagree", NOW)
        self.assertNotIn("choosing-the-headline", self.names())
        self.assertEqual(brain.check(self.root, TODAY)[0], [])
        with self.assertRaises(brain.Refused):
            brain.settle(self.root, note, "learning-skill/2")
        brain.settle(self.root, note, "human:finance-lead")
        self.assertIn("choosing-the-headline", self.names())

    def test_approve_needs_a_person_and_approved_notes_first(self):
        notes = self.root / "brain/public-company/notes"
        with self.assertRaisesRegex(brain.Refused, "only a person"):
            brain.approve(self.root, notes / "knowledge/traffic-costs.md", "learning-skill/2", NOW, "public-company")
        with self.assertRaisesRegex(brain.Refused, "not live"):
            brain.approve(self.root, notes / "knowledge/operating-margin.md", "human:someone", NOW, "public-company")
        brain.approve(self.root, notes / "knowledge/traffic-costs.md", "human:someone", NOW, "public-company")
        self.assertEqual(brain.check(self.root, TODAY)[0], [])
        found = brain.find(self.root, "quarterly-review", TODAY, "latest_only", company="public-company")
        self.assertEqual([path.stem for path, _, _ in found], ["traffic-costs"])

    def test_ended_expectations_are_hidden_unless_asked_for(self):
        options = {"task": "quarterly-review", "date": TODAY, "comparison": "latest_only", "company": "public-company", "drafts": True}
        ended = {"equipment-spending-2025", "video-after-elections"}
        self.assertFalse(ended & {path.stem for path, _, _ in brain.find(self.root, **options)})
        self.assertLessEqual(ended, {path.stem for path, _, _ in brain.find(self.root, **options, ended=True)})

    def test_drafts_are_hidden_unless_asked_for(self):
        options = {"task": "quarterly-review", "date": TODAY, "comparison": "latest_only", "company": "public-company"}
        self.assertEqual(list(brain.find(self.root, **options)), [])
        found = {path.stem for path, _, _ in brain.find(self.root, **options, drafts=True)}
        self.assertIn("equipment-spending-2026", found)

    def test_an_idea_that_failed_its_test_cannot_be_released(self):
        run = self.root / "brain/public-company/learning-runs/LR-101"
        with self.assertRaises(brain.Refused):
            brain.release(self.root, run, NOW, "public-company")

    def test_the_sealed_prediction_has_not_changed(self):
        run = self.root / "brain/public-company/learning-runs/LR-101"
        self.assertIn(brain.fingerprint(run / "prediction.md"), (run / "test-plan.md").read_text())

    def test_the_review_checklist_has_every_check(self):
        text = (self.root / "skill/checklist/learning-skill-checklist.md").read_text()
        self.assertEqual(re.findall(r"^- \[ \] \*\*(L\d+)\*\*", text, re.M), [f"L{i:03d}" for i in range(1, 154)])

    def test_trial_stays_outside_the_repo(self):
        with self.assertRaises(brain.Refused):
            brain.trial(self.root, self.run, self.root / "trial", NOW)


if __name__ == "__main__":
    unittest.main()
