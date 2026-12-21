import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import bridge


class StudioTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name).resolve()
        shutil.copytree(bridge.ROOT / "skill", root / "skill")
        shutil.copytree(bridge.ROOT / "code", root / "code")
        override = patch.object(bridge, "ROOT", root)
        override.start()
        self.addCleanup(override.stop)
        self.data = bridge.main({"action": "demo"})
        self.run = root / "brain" / self.data["run"].split("/")[0] / "learning-runs/LR-001"
        context = self.data["spec"]["context"]
        self.form = dict(stage="generalization", opportunity="applicable", result="pass",
                         case="new case", assessment="Preserved qualification", exposure="held_out",
                         change="check-total", left="a", right="b", reviewer="c", withheld=True,
                         control=context, candidate=dict(context, task_skill="v2"),
                         control_result="Release funds", candidate_result="Check offsets first")

    def save(self):
        return bridge.main(dict(action="verify", run=self.data["run"], revision=self.data["revision"], form=self.form))

    def test_preview_unchanged_and_output_tampering_detected(self):
        original = (self.run / "assignment.yaml").read_bytes()
        entry = self.save()["spec"]["evaluations"][0]
        self.assertEqual(original, (self.run / "assignment.yaml").read_bytes())
        self.assertEqual(entry["credit"], "none")
        (self.run / entry["assessment"]).write_text("changed")
        with self.assertRaisesRegex(ValueError, "evidence changed"):
            bridge.main(dict(action="read", run=self.data["run"]))

    def test_reject_exposed_transfer_without_partial_record(self):
        self.form["exposure"] = "exposed"
        with self.assertRaisesRegex(ValueError, "generalization"):
            self.save()
        self.assertFalse(list(self.run.glob("verification-*")))

    def test_no_opportunity(self):
        self.form.update(opportunity="none", result="untested")
        self.assertEqual(self.save()["spec"]["evaluations"][0]["result"], "untested")
