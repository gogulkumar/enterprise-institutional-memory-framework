import tempfile
from pathlib import Path
import shutil
import unittest
import bridge
class StudioTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.old=bridge.ROOT;self.addCleanup(setattr,bridge,'ROOT',self.old)
        bridge.ROOT=Path(self.tmp.name).resolve();shutil.copytree(self.old/'skill',bridge.ROOT/'skill')
    def test_create_and_shared_contract(self):
        s=bridge.main(dict(action='create',team='support',title='Update',practice=True))
        self.assertEqual(s['next_gate'],1);self.assertEqual(len(s['gates']),17)
        self.assertIn(s['run'],bridge.main(dict(action='list'))['runs'])
    def test_complete_practice_and_export(self):
        s=bridge.main(dict(action='demo'));self.assertEqual(len(s['records']),17)
        p=bridge.main(dict(action='packet',run=s['run'],role='learner'))
        self.assertNotIn('private_flags',str(p))
    def test_legacy_action_rejected(self):
        s=bridge.main(dict(action='create',team='support',title='Update'))
        with self.assertRaises(ValueError): bridge.main(dict(action='freeze',run=s['run']))
