import datetime as dt
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "agent/tools"))
import brain  # noqa: E402

NOW = dt.datetime(2026, 12, 14, 9, 0, tzinfo=dt.timezone.utc)
TODAY = NOW.date()
TARGET = "agent/brain/judgment/choosing-the-headline.md"


class BrainTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name).resolve()
        self.root = self.out / "repo"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.db*", ".venv"))
        self.run = self.root / "agent/learning_runs/LR-042"

    def names(self, **changes):
        options = {"task": "weekly-commentary", "date": TODAY, "comparison": "latest_only", **changes}
        return {path.stem for path, _, _ in brain.find(self.root, **options)}

    def approve(self, **changes):
        path = self.run / "decision.yaml"
        decision = yaml.safe_load(path.read_text())
        mark = brain.fingerprint(self.run / "proposed.md")
        decision["test"].update(result="pass", by="human:tester", proposed_fingerprint=mark)
        decision["approval"].update(decision="approved", by="human:finance-lead", proposed_fingerprint=mark)
        for key, value in changes.items():
            part, field = key.split("__")
            decision[part][field] = value
        path.write_text(yaml.safe_dump(decision))

    def refuses(self, words):
        before = {p: p.read_bytes() for p in (self.root / "agent/brain").rglob("*.md")}
        with self.assertRaisesRegex(brain.Refused, words):
            brain.release(self.root, self.run, NOW)
        self.assertEqual(before, {p: p.read_bytes() for p in (self.root / "agent/brain").rglob("*.md")})

    def test_the_repo_is_clean(self):
        self.assertEqual(brain.check(self.root, TODAY), ([], []))

    def test_check_finds_a_broken_link_and_an_old_index(self):
        note = self.root / TARGET
        original = note.read_text()
        note.write_text(original + "\n[gone](nowhere.md)\n")
        self.assertIn("broken link", brain.check(self.root, TODAY)[0][0])
        note.write_text(original.replace("title: Choosing the headline", "title: New name"))
        self.assertIn("out of date", brain.check(self.root, TODAY)[0][0])

    def test_find_respects_task_date_and_comparison(self):
        self.assertIn("hiring-dates-moved-2026-q4", self.names())
        self.assertNotIn("hiring-dates-moved-2026-q4", self.names(date=dt.date(2027, 2, 8)))
        self.assertNotIn("calling-it-a-saving", self.names())
        self.assertIn("calling-it-a-saving", self.names(comparison="forecast_vs_forecast"))
        self.assertNotIn("choosing-the-headline", self.names(task="draft-challenge"))

    def test_find_skips_drafts(self):
        note = self.root / TARGET
        note.write_text(note.read_text().replace("status: stable", "status: draft"))
        self.assertNotIn("choosing-the-headline", self.names())

    def test_release_puts_the_change_live_and_keeps_the_old_one(self):
        self.approve()
        brain.release(self.root, self.run, NOW)
        header, body = brain.read(self.root / TARGET)
        self.assertEqual((header["x-brain-revision"], header["status"]), (4, "stable"))
        self.assertEqual(header["verified"]["by"], "human:finance-lead")
        self.assertIn("check the limits", body)
        old, _ = brain.read(self.root / "agent/brain/history/choosing-the-headline.r3.md")
        self.assertEqual((old["x-brain-revision"], old["status"]), (3, "deprecated"))
        self.assertEqual(brain.check(self.root, TODAY)[0], [])

    def test_release_refuses_when_anything_is_missing(self):
        self.refuses("test result")
        for change, words in [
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
        path = self.run / "decision.yaml"
        path.write_text(path.read_text().replace(TARGET, "README.md"))
        self.refuses("four brain folders")

    def test_trial_copies_differ_only_in_the_note_and_hide_the_answers(self):
        brain.trial(self.root, self.run, self.out / "trial", NOW)
        a, b = self.out / "trial/a", self.out / "trial/b"
        files = {p.relative_to(a): p.read_bytes() for p in a.rglob("*") if p.is_file()}
        others = {p.relative_to(b): p.read_bytes() for p in b.rglob("*") if p.is_file()}
        self.assertEqual(files.keys(), others.keys())
        self.assertEqual([str(p) for p in files if files[p] != others[p]], [TARGET])
        self.assertFalse([p for p in files if any(w in str(p) for w in ("answer", "learning_runs", "ledger", "LR-042"))])
        for copy, revision in ((a, 3), (b, 4)):
            found = {p.stem: h["x-brain-revision"] for p, h, _ in
                     brain.find(copy, "weekly-commentary", dt.date(2027, 2, 8), "latest_only")}
            self.assertEqual(found["choosing-the-headline"], revision)

    def test_trial_stays_outside_the_repo(self):
        with self.assertRaises(brain.Refused):
            brain.trial(self.root, self.run, self.root / "trial", NOW)


if __name__ == "__main__":
    unittest.main()
