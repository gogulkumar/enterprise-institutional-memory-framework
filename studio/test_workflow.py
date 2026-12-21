import tempfile
import unittest
from pathlib import Path
import workflow

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.run = Path(self.temp.name).resolve()
        (self.run / 'evidence.txt').write_text('Verified evidence')
    def add(self, number, revision=None, actor='coordinator'):
        return workflow.record(self.run, dict(number=number, actor=actor, summary='Checked', files=['evidence.txt']), revision)
    def test_order_and_stale_version(self):
        with self.assertRaises(ValueError): self.add(2)
        state=self.add(1)
        with self.assertRaises(ValueError): self.add(2)
        self.assertEqual(len(self.add(2,state['revision'])['records']),2)
    def test_changed_evidence_blocks_resume(self):
        self.add(1)
        (self.run/'evidence.txt').write_text('Changed')
        with self.assertRaises(ValueError): workflow.read(self.run)
    def test_independent_review(self):
        revision=None
        for i in range(1,6): revision=self.add(i,revision)['revision']
        with self.assertRaises(ValueError): self.add(6,revision)
        self.assertEqual(len(self.add(6,revision,'reviewer')['records']),6)
    def test_escaped_and_linked_evidence(self):
        with self.assertRaises(ValueError): workflow.evidence_path(self.run,'../outside')
        (self.run/'link').symlink_to(self.run/'evidence.txt')
        with self.assertRaises(ValueError): workflow.evidence_path(self.run,'link')
    def test_all_gates_and_no_extra_gate(self):
        revision=None
        for i in range(1,18): revision=self.add(i,revision,f'actor-{i}')['revision']
        with self.assertRaises(ValueError): self.add(18,revision)
        self.assertEqual(len(workflow.read(self.run)['records']),17)
