"""Public, self-contained note store tests. No private fixture skips."""
import datetime as dt
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import yaml
REPO=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(REPO/'code/tools'))
import brain
NOW=dt.datetime(2030,3,4,tzinfo=dt.timezone.utc)
class BrainTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);shutil.copytree(REPO/'skill',self.root/'skill')
        brain.start(self.root,'support',NOW.date())
        text=brain.blank(self.root,'term');h,b=brain.split(text)
        h.update(title='Queue meaning',description='Queued means unassigned.',status='stable',sources=[dict(id='service',resource='no link: approved service definition',version='1')],generated=dict(by='author',at=NOW.isoformat()),verified=dict(by='human:owner',at=NOW.isoformat()),stale_after='2031-01-01')
        h['x-brain'].update(subject='request.queue',owner='support-owner',scope=dict(level='assignment',jobs=['support-update'],include_chat=False),drawer='knowledge',source=['service'],deliverable=['support-update'],assignment=['all'],learned_via='direct_teaching',connected_to=[])
        b='\n'.join('# '+section+'\n\nA supported definition with scoped limits.\n' for section in brain.ontology(self.root)['every_note']+brain.ontology(self.root)['kinds']['term']['sections'])
        self.path=brain.home(self.root,'support')/'knowledge/queue.md';self.path.write_text('---\n'+yaml.safe_dump(h,sort_keys=False)+'---\n'+b)
        # Test fixture seeds an already approved store. Product write shortcuts stay disabled.
        brain.record(self.root,'support',self.path,'human:owner',NOW,'fixture')
    def found(self,date=NOW.date(),task='support-update'):
        return list(brain.find(self.root,task=task,date=date,company='support'))
    def test_scoped_cutoff_lookup(self):
        self.assertEqual(len(self.found()),1)
        self.assertEqual(self.found(dt.date(2030,3,3)),[])
        self.assertEqual(self.found(task='other'),[])
        self.assertEqual(self.found(dt.date(2031,1,1)),[])
    def test_changed_approved_text_is_withheld(self):
        self.path.write_text(self.path.read_text()+'\nChanged\n');self.assertEqual(self.found(),[])
    def test_seven_tags_and_five_drawers(self):
        self.assertEqual(set(brain.KINDS),{'knowledge','expectations','memory','playbooks','judgment'})
        h,b=brain.read(self.path);del h['x-brain']['learned_via']
        self.assertTrue(brain.check_note(self.root,'knowledge','---\n'+yaml.safe_dump(h)+'---\n'+b,company='support'))
        self.assertEqual(brain.ontology(self.root)['kinds']['expectation']['folder'],'expectations')
    def test_disputed_note_is_withheld(self):
        brain.dispute(self.root,self.path,'reviewer','conflicting evidence',NOW,'support');self.assertEqual(self.found(),[])
    def test_live_write_commands_refuse(self):
        for name in ('approve','undo'):
            with self.assertRaises(brain.Refused):getattr(brain,name)(self.root,self.path,'human:owner',NOW,'support')
        with self.assertRaises(brain.Refused):brain.release(self.root,self.path.parent,NOW,'support')
    def test_missing_dependency_is_rejected(self):
        h,b=brain.read(self.path);h['x-brain']['connected_to']=[dict(note='/knowledge/missing.md',how='uses',why='Required definition')]
        self.assertTrue(brain.check_note(self.root,'knowledge','---\n'+yaml.safe_dump(h)+'---\n'+b,company='support'))
