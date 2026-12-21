"""Synthetic completed run to demonstrate the workflow without learning credit."""
import uuid
import assignment as a

def demo(root):
    run=a.create(root,'practice-'+uuid.uuid4().hex[:8],'Support queue qualification',True)
    revision=None
    for g in a.GATES:
        n=g['number'];data={}
        for field,kind in g['fields'].items():
            data[field]= True if kind=='boolean' else [] if kind=='json' else kind[0] if isinstance(kind,list) else '2030-03-01T12:00:00Z' if kind=='timestamp' else 'Synthetic example evidence. A queued request has not yet been assigned.'
        if n==1: data.update(assignment='Support update',profile_version='practice-v2',lookup_status='empty',
            charter='Explain request state accurately without inventing delivery promises.',
            source_contract='Analyst may read the service definition and current status. Reviewer reference is withheld until Gate 7.',
            inventory='Service definition revision 1 and status snapshot at the stated cutoff are available.',
            authorization='Synthetic local demonstration only. No customer communication or live publication.',
            cadence='One synthetic status update. No real reporting calendar is implied.',
            packet='Definition: queued means awaiting assignment. Current request state: queued.')
        if n==2: data.update(host_receipt='Synthetic fixture only. No actual isolated model session ran.',read_boundary='Simulated packet and own work only.',write_boundary='Simulated analyst output only.')
        if n==3: data.update(analysis='The request is queued, so assignment is still pending. Completion time is unknown.',calculations='No arithmetic is required for this categorical status.',evidence_manifest='Service definition revision 1, Queue paragraph; current status snapshot.',limits='The packet contains no assignment time or delivery estimate.',access_audit='Synthetic fixture. No real host access audit.')
        if n==4: data.update(draft='Your request is queued and awaiting assignment. A completion time is not available yet.',editorial_decisions='Lead with current state. Retain the absence of a completion estimate.',figure_checks='No numeric figures. Request identity and status match the packet.',package_check='Both sentences follow the same source definition and preserve uncertainty.')
        if n==5: data.update(access_audit='Synthetic fixture; actual isolation is untested.',plain_language_review='The draft states the status and limit in two direct sentences.')
        if n==6: data.update(independent_math='The definition independently supports awaiting assignment.',tie_outs='Status snapshot and draft both identify the same request state.')
        if n==7: data.update(reference='The human reference states that the request is awaiting assignment.',edition='Synthetic edition 1',audience='Request owner',basis='Status at cutoff',exclusions='No later status, private contact information or delivery promises.')
        if n==8: data.update(comparison='The original draft and reference agree on state and uncertainty.',continuity='No earlier commitment exists in this fictional case.',owner_questions='No unresolved owner question.')
        if n==9: data['pair_check']='The synthetic attempt and review concern the same source version and request state.'
        if n==11: data.update(lookup_results='The practice Brain contains no approved notes.',reverse_dependencies='No existing note would be changed or retired.')
        if n==12: data['outcome']='Preserve the correct qualification. No new durable rule is needed for this example.'
        if n==13: data['review']='The no-change disposition follows the verified finding and preserves the known limit.'
        if n==14: data['validation']='There are no note edits to validate. The current empty store is structurally valid.'
        if n==15: data['preview_request']='Build the unchanged practice store as an isolated preview.'
        if n==16: data.update(retrieval_check='No notes are expected.',exclusions_check='No private tally enters the preview.',dependencies_check='No dependent notes exist.',unrelated_notes_check='The live store and preview contain no notes.')
        if n==17: data.update(outcome='The analyst preserved the source qualification, and review supported the draft. Keep the Brain unchanged.',unproved='No actual model performance, future transfer or effort savings were measured.')
        if n==8: data['findings']=[dict(id='F1',bucket='confirmed_catch',evidence='Packet definition of queued',conclusion='The draft preserves the qualification.')]
        if n==9: data.update(status='verified',verified_finding_ids=['F1'])
        if n==10: data['candidates']=[dict(id='C1',finding_ids=['F1'],evidence_depth='observation',tags=dict(drawer='knowledge',scope=dict(level='assignment',jobs=['support-update'],include_chat=False),subject='request.queue',source=['service-definition'],deliverable=['support-update'],assignment=['support-update'],learned_via='paired_learning'))]
        if n==12: data['changes']=[dict(id='C1',disposition='no_change',reason='The packet already defines the term. No additional durable guidance is justified.',stress_tests={k:'Checked in this fictional example. No new rule proposed.' for k in a.STRESS})]
        if n==17:
            state=a.status(run);data['decisions']=[dict(id='C1',decision='acknowledge_no_change',proposal_fingerprint=a.fingerprint(a.changes(state)['C1']))]
        state=a.advance(root,run,'practice-'+g['role'],data,revision);revision=state['revision']
    return run
