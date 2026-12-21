"""Behavioral contract tests use synthetic work, never model performance claims."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
REPO=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(REPO/'code/tools'))
import assignment as a
import practice

class AssignmentTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name).resolve()
        # Machine validation uses the repository's public ontology.
        import shutil
        shutil.copytree(REPO/'skill',self.root/'skill')
        self.run=a.create(self.root,'support','Support update',True)
    def fields(self,n):
        d={}
        for k,t in a.GATES[n-1]['fields'].items():
            d[k]=True if t=='boolean' else [] if t=='json' else t[0] if isinstance(t,list) else '2030-03-01T12:00:00Z' if t=='timestamp' else 'Located synthetic evidence'
        return d
    def step(self,n,actor=None,**updates):
        data=self.fields(n);data.update(updates)
        return a.advance(self.root,self.run,actor or a.GATES[n-1]['role'],data,a.status(self.run)['revision'])
    def through(self,n):
        for i in range(1,n+1): self.step(i)
    def test_separate_analysis_and_drafting(self):
        self.through(2)
        with self.assertRaises(a.Refused): self.step(4)
        self.step(3)
        with self.assertRaises(a.Refused): self.step(4,actor='other-analyst')
        self.step(4);self.assertEqual(a.status(self.run)['next_gate'],5)
    def test_stale_submission_and_tampering(self):
        self.step(1)
        with self.assertRaises(a.Refused): a.advance(self.root,self.run,'coordinator',self.fields(2),None)
        (self.run/'gates/01/evidence.json').write_text('{}')
        with self.assertRaises(a.Refused): a.status(self.run)
    def test_metadata_cannot_be_promoted_from_practice(self):
        self.step(1);p=self.run/'run.json';d=json.loads(p.read_text());d['practice']=False;p.write_text(json.dumps(d))
        with self.assertRaises(a.Refused): a.status(self.run)
    def test_reference_waits_for_independent_math(self):
        self.through(5)
        with self.assertRaises(a.Refused): self.step(6,actor='analyst')
        with self.assertRaises(a.Refused): self.step(6,reference_unopened=False)
        with self.assertRaises(a.Refused): self.step(7)
        self.step(6);self.step(7)
    def test_private_flags_never_reach_discovery_export(self):
        self.through(7)
        self.step(8,findings=[dict(id='F1',bucket='confirmed_catch',evidence='S1',conclusion='Supported')],private_flags=[{'id':'SECRET-FLAG','votes':4}])
        self.step(9,status='verified',verified_finding_ids=['F1'])
        self.assertNotIn('SECRET-FLAG',json.dumps(a.packet(self.run,'learner')))
        self.assertNotIn('SECRET-FLAG',json.dumps(a.status(self.run)))
        self.assertIn('SECRET-FLAG',json.dumps(a.status(self.run,True)))
    def test_partial_coverage_and_lookup_failure(self):
        self.through(8)
        with self.assertRaises(a.Refused): self.step(9,status='blocked')
        with self.assertRaises(a.Refused): self.step(9,verified_finding_ids=['missing'])
        self.step(9,status='partial',verified_finding_ids=[])
        with self.assertRaises(a.Refused): self.step(10,candidates=[dict(id='C1',finding_ids=['missing'],tags={k:'x' for k in a.TAGS})])
        self.step(10)
        with self.assertRaises(a.Refused): self.step(11,lookup_status='unavailable')
    def test_completed_no_change_preview_does_not_write_live_notes(self):
        run=practice.demo(self.root);state=a.status(run)
        self.assertEqual(len(state['records']),17)
        self.assertEqual(list((run.parent.parent/'notes/knowledge').glob('*.md')),[])
        self.assertTrue((run/'gates/15/preview').is_dir())
        self.assertEqual(state['assurance'],'synthetic_practice')
        with self.assertRaises(a.Refused): a.advance(self.root,run,'owner',{},state['revision'])
    def test_missing_evidence_and_duplicate_transfer(self):
        run=practice.demo(self.root)
        data=dict(case_id='later',note_id='C1',kind='future',cutoff='2030-03-08T12:00:00Z',unseen=True,outcome='useful_reuse',retrieved=True,evidence='source',independent_review='review')
        with self.assertRaises(a.Refused): a.transfer(run,data)
        data.update(outcome='insufficient_evidence',opportunity=False,independent_review='')
        result=a.transfer(run,data);self.assertEqual(result['transfers'][0]['credit'],'none')
        with self.assertRaises(FileExistsError): a.transfer(run,data)
    def test_path_escape_and_symlinks(self):
        with self.assertRaises(a.Refused): a.path_in(self.run,'../outside')
        (self.run/'alias').symlink_to(self.run/'run.json')
        with self.assertRaises(a.Refused): a.path_in(self.run,'alias')
    def test_interrupted_writer_blocks_mutation(self):
        (self.run/'writer.lock').write_text('interrupted')
        with self.assertRaises(a.Refused): self.step(1)
        self.assertEqual(a.status(self.run)['records'],[])

    def test_last_gate_data_must_match_frozen_evidence(self):
        self.step(1)
        path=self.run/'gates/01/record.json'
        record=json.loads(path.read_text());record['data']['assignment']='Changed'
        path.write_text(json.dumps(record))
        with self.assertRaises(a.Refused): a.status(self.run)
