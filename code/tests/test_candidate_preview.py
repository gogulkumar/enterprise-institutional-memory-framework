"""A real staged note must survive validation, preview and version-bound owner review."""
import json
from pathlib import Path
import sys
import yaml
import unittest
import test_assignment as base
REPO=base.REPO
sys.path.insert(0,str(REPO/'code/tools'))
import assignment as a
import brain

class CandidatePreviewTests(unittest.TestCase):
    setUp=base.AssignmentTests.setUp
    fields=base.AssignmentTests.fields
    step=base.AssignmentTests.step
    through=base.AssignmentTests.through
    def prepare_candidate(self, invalid=False):
        self.through(7)
        self.step(8, findings=[dict(id='F1',bucket='missed_understanding',evidence='Definition section',conclusion='Queued means unassigned.')])
        self.step(9,status='verified',verified_finding_ids=['F1'])
        tags=dict(drawer='knowledge',scope=dict(level='assignment',jobs=['support-update'],include_chat=False),subject='request.queue',source=['service'],deliverable=['support-update'],assignment=['support-update'],learned_via='paired_learning')
        self.step(10,candidates=[dict(id='C1',tags=tags,finding_ids=['F1'],evidence_depth='comprehension')])
        self.step(11)
        h,b=brain.split(brain.blank(self.root,'term'))
        h.update(title='Queue meaning',description='Queued means unassigned.',sources=[dict(id='service',resource='no link: source packet definition',version='1')],generated=dict(by='learner',at='2030-03-01T12:00:00Z'),stale_after='2031-01-01')
        h['x-brain'].update(subject='request.queue',owner='support-owner',scope=dict(level='assignment',jobs=['support-update'],include_chat=False),source=['service'],deliverable=['support-update'],assignment=['support-update'],learned_via='paired_learning',connected_to=[])
        if invalid: h['x-brain'].pop('learned_via')
        sections=brain.ontology(self.root)['every_note']+brain.ontology(self.root)['kinds']['term']['sections']
        body='\n'.join('# '+x+'\n\nQueued means awaiting assignment under the service definition.\n' for x in sections)
        self.change=dict(id='C1',disposition='add',reason='Preserve the scoped definition.',target='knowledge/queue.md',current='',proposed='---\n'+yaml.safe_dump(h,sort_keys=False)+'---\n'+body,supporting_evidence='Definition section',contrary_evidence='None found in the inspected packet.',stress_tests={k:'Checked; fixed definition within stated scope.' for k in a.STRESS})
        self.step(12,changes=[self.change]);self.step(13)
    def test_full_note_preview_and_owner_binding(self):
        self.prepare_candidate();self.step(14);self.step(15);self.step(16)
        preview=self.run/'gates/15/preview/knowledge/queue.md'
        self.assertEqual(preview.read_text(),self.change['proposed'])
        self.assertFalse((self.run.parent.parent/'notes/knowledge/queue.md').exists())
        decision=dict(id='C1',decision='approve',proposal_fingerprint='stale')
        with self.assertRaises(a.Refused): self.step(17,decisions=[decision])
        decision['proposal_fingerprint']=a.fingerprint(self.change);self.step(17,decisions=[decision])
        data=dict(case_id='next',note_id='C1',kind='future',cutoff='2030-03-08T12:00:00Z',unseen=True,outcome='useful_reuse',retrieved=True,opportunity=True,independent_review='Separate reviewer checked output against definition.',evidence='Later output and retrieval record')
        state=a.transfer(self.run,data);self.assertEqual(state['transfers'][0]['credit'],'none')
    def test_invalid_note_blocks_validation(self):
        self.prepare_candidate(True)
        with self.assertRaises(a.Refused): self.step(14)
        self.assertEqual(a.status(self.run)['next_gate'],14)
    def test_base_drift_prevents_preview(self):
        self.prepare_candidate();self.step(14)
        (self.run.parent.parent/'notes/knowledge/queue.md').write_text('Another author changed the base.')
        with self.assertRaises(a.Refused): self.step(15)
        self.assertFalse((self.run/'gates/15').exists())
