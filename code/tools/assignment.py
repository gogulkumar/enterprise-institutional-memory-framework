#!/usr/bin/env python3
"""Private paired assignments. One ordered engine serves the CLI and Studio.

Commands accept JSON records. No live note write or agent launch is provided.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
CATALOG = json.loads((ROOT / 'code/workflow.json').read_text())
GATES = CATALOG['gates']
DRAWERS = {'knowledge','expectations','memory','playbooks','judgment'}
TAGS = {'drawer','scope','subject','source','deliverable','assignment','learned_via'}
OUTCOMES = {'useful_reuse','justified_non_use','missed_opportunity','harmful_application','insufficient_evidence'}
DISPOSITIONS = {'add','refine','retire','profile_revision','ask_owner','no_change'}
BUCKETS = {'confirmed_catch','additional_finding_pending_review','confirmed_false_alarm','missed_understanding','unsupported_reference'}
STRESS = {'baseline','event_deduplication','reversal','three_regimes','adjacent_and_combined'}

class Refused(ValueError): pass

def need(value, message):
    if not value: raise Refused(message)

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def fingerprint(value): return hashlib.sha256(json.dumps(value,sort_keys=True).encode()).hexdigest()
def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def moment(value):
    try: result=dt.datetime.fromisoformat(str(value).replace('Z','+00:00'))
    except ValueError as e: raise Refused('Use an ISO timestamp with timezone.') from e
    need(result.tzinfo is not None,'A timezone is required.')
    return result

def local(path):
    path=Path(path).absolute()
    need(path.resolve()==path,'Symbolic links are outside this local workflow.')
    return path

def path_in(root,name):
    need(isinstance(name,str) and name and not Path(name).is_absolute() and '..' not in Path(name).parts and '\\' not in name,'Use a local relative path.')
    return local(local(root)/name)

def read_json(path): return json.loads(path.read_text())
def write_json(path,value): path.write_text(json.dumps(value,indent=2)+'\n')
def manifest(folder):
    return {p.relative_to(folder).as_posix():digest(local(p)) for p in sorted(folder.rglob('*')) if p.is_file()}

def create(root,team,title,practice=False):
    need(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',team),'Use a lowercase team name with dashes.')
    need(isinstance(title,str) and title.strip(),'Name the assignment.')
    base=local(Path(root)/'brain'/team)
    if not base.exists():
        import brain
        brain.start(Path(root),team,dt.date.today())
    runs=local(base/'learning-runs');runs.mkdir(parents=True,exist_ok=True)
    for drawer in DRAWERS: (base/'notes'/drawer).mkdir(parents=True,exist_ok=True)
    numbers=[int(p.name[3:]) for p in runs.glob('LR-*') if p.name[3:].isdigit()]
    run=runs/f'LR-{max(numbers,default=0)+1:03}'
    run.mkdir()
    write_json(run/'run.json',dict(schema_version=2,mode='private_preview',team=team,title=title,practice=practice,created_at=now()))
    (run/'gates').mkdir();(run/'transfers').mkdir()
    return run

def status(run,include_private=False):
    run=local(run);meta=read_json(run/'run.json')
    need(meta.get('schema_version')==2 and meta.get('mode')=='private_preview','Legacy run is read-only. Start a new version 2 run.')
    records=[];previous=None
    for folder in sorted((run/'gates').iterdir()):
        need(folder.is_dir() and re.fullmatch(r'\d\d',folder.name),'Unexpected gate entry.')
        entry=read_json(local(folder/'record.json'))
        need(entry.get('run_fingerprint')==digest(run/'run.json'),'Run metadata changed after preparation.')
        need(entry['number']==len(records)+1 and folder.name==f"{entry['number']:02}" and entry['previous']==previous,'Gate sequence changed or has a gap.')
        need(entry['data']==read_json(folder/'evidence.json'),'Gate data differs from its frozen evidence.')
        actual=manifest(folder);actual.pop('record.json',None)
        need(actual==entry['artifacts'],'Pinned gate evidence changed. Preserve the run and investigate.')
        previous=digest(folder/'record.json')
        if not include_private:
            entry=json.loads(json.dumps(entry));entry['data'].pop('private_flags',None)
        records.append(entry)
    transfers=[]
    for path in sorted((run/'transfers').glob('*.json')):
        saved=read_json(path)
        need(saved['run_revision']==previous and saved['fingerprint']==fingerprint(saved['assessment']),'Transfer assessment or its reviewed run changed.')
        transfers.append(saved['assessment'])
    return dict(meta=meta,gates=GATES,records=records,revision=previous,next_gate=len(records)+1 if len(records)<17 else None,transfers=transfers,
                assurance='synthetic_practice' if meta['practice'] else 'recorded_evidence_requires_host_verification')

def ids(items,label):
    need(isinstance(items,list),f'{label} must be a list.')
    result={}
    for item in items:
        need(isinstance(item,dict) and isinstance(item.get('id'),str) and item['id'] and item['id'] not in result,f'{label} requires unique IDs.')
        result[item['id']]=item
    return result

def check_fields(gate,data):
    need(isinstance(data,dict) and set(data)==set(gate['fields']),'Supply exactly the fields for this gate.')
    for name,kind in gate['fields'].items():
        value=data[name]
        if kind=='boolean': need(value is True,f'{name} must be verified before advancing.')
        elif kind=='json': need(isinstance(value,(dict,list)),f'{name} must be a JSON object or list.')
        elif isinstance(kind,list): need(value in kind,f'Invalid {name}.')
        else:
            need(isinstance(value,str) and value.strip(),f'{name} is required.')
            if kind=='timestamp': moment(value)

def payload(state,n): return state['records'][n-1]['data']
def candidates(state): return ids(payload(state,10)['candidates'],'Candidates')
def changes(state): return ids(payload(state,12)['changes'],'Changes')

def validate_stage(root,run,state,n,actor,data):
    check_fields(GATES[n-1],data)
    authors={r['actor'] for r in state['records'] if r['number'] in {3,4,10,11,12,14,15}}
    if n in {6,8,13,16}: need(actor not in authors,'Independent review requires a separate identity.')
    if n==4: need(actor==state['records'][2]['actor'],'Continue with the original analyst identity.')
    if n==8: need(actor==state['records'][5]['actor'],'Use the reviewer who froze independent math.')
    if n in {11,12}: need(actor==state['records'][9]['actor'],'Continue with the discovery author identity.')
    if n in {1,11}: need(data['lookup_status']!='unavailable','Unreadable guidance blocks claims of novelty. Resolve retrieval first.')
    if n==8:
        found=ids(data['findings'],'Findings')
        for item in found.values():
            need(item.get('bucket') in BUCKETS and item.get('evidence') and item.get('conclusion'),'Each finding needs a bucket, evidence and conclusion.')
        need(isinstance(data['private_flags'],list),'Private flags must be a list.')
    if n==9:
        need(data['status']!='blocked','Blocked pairs cannot enter discovery.')
        found=ids(payload(state,8)['findings'],'Findings');subset=data['verified_finding_ids']
        need(isinstance(subset,list) and len(subset)==len(set(subset)) and set(subset)<=found.keys(),'Name the verified finding subset.')
        if data['status']=='verified': need(set(subset)==found.keys(),'Full verification must cover all findings.')
    if n==10:
        for c in ids(data['candidates'],'Candidates').values():
            need(set(c.get('tags',{}))==TAGS and all(c['tags'].values()),'Candidates need all seven tags.')
            need(c['tags']['drawer'] in DRAWERS,'Unknown drawer.')
            tags=c['tags'];scope=tags['scope']
            need(isinstance(scope,dict) and scope.get('level') in {'org','shared','deliverables','assignment'} and isinstance(scope.get('jobs'),list) and scope['jobs'] and isinstance(scope.get('include_chat'),bool),'Scope needs a level, jobs and include_chat.')
            need(scope['level'] not in {'deliverables','assignment'} or (not scope['include_chat'] and 'all' not in scope['jobs']),'Local scopes require exact jobs and exclude general chat.')
            for tag in ('source','deliverable','assignment'):
                need(isinstance(tags[tag],list) and tags[tag] and all(isinstance(x,str) and x.strip() for x in tags[tag]),f'{tag} requires a nonempty list.')
            need(tags['learned_via'] in {'paired_learning','direct_teaching','human_feedback','post_ship_review','ordinary_investigation','policy_charter','owner_escalation'},'Unknown provenance channel.')
            need(c.get('finding_ids') and set(c['finding_ids'])<=set(payload(state,9)['verified_finding_ids']),'Candidate exceeds verified coverage.')
            need(c.get('evidence_depth') in {'observation','comprehension','rationale','discrimination','generalization'},'Name the supported evidence depth.')
    if n==12:
        proposed=ids(data['changes'],'Changes');classified=candidates(state)
        need(proposed.keys()==classified.keys(),'Give every candidate one disposition, including no change.')
        targets=[]
        for key,c in proposed.items():
            need(c.get('disposition') in DISPOSITIONS and c.get('reason'),'Each candidate needs a disposition and reason.')
            need(set(c.get('stress_tests',{}))==STRESS and all(c['stress_tests'].values()),'Record all five stress tests, including limitations.')
            if c['disposition'] in {'add','refine','retire'}:
                name=c.get('target');target=path_in(Path(root)/'brain'/state['meta']['team']/'notes',name)
                need(len(Path(name).parts)==2 and Path(name).parts[0]==classified[key]['tags']['drawer'] and name.endswith('.md'),'Target must match its classified drawer.')
                current=target.read_text() if target.exists() else ''
                need(c.get('current')==current,'Current text differs from the note store.')
                need((c['disposition']=='add')==(not target.exists()),'Use add for a new target and refine or retire for an existing target.')
                need(c.get('proposed') and c.get('supporting_evidence') and 'contrary_evidence' in c,'Supply exact proposal and both evidence fields.')
                targets.append(name)
        need(len(targets)==len(set(targets)),'Merge changes to the same target before discovery freezes.')
    if n==14:
        with tempfile.TemporaryDirectory() as temporary:
            build_preview(root,run,state,Path(temporary).resolve())
    if n==17:
        decisions=ids(data['decisions'],'Owner decisions');all_changes=changes(state)
        need(decisions.keys()==all_changes.keys(),'Record a separate owner decision for each candidate.')
        for key,item in decisions.items():
            need(item.get('decision') in {'approve','edit','defer','reject','acknowledge_no_change'},'Unknown owner decision.')
            need(item.get('proposal_fingerprint')==fingerprint(all_changes[key]),'Owner decision must name the exact reviewed proposal fingerprint.')
            if item['decision']=='edit': need(item.get('requested_edit'),'Record the requested edit for a new reviewed run.')

def build_preview(root,run,state,target):
    notes=local(Path(root)/'brain'/state['meta']['team']/'notes')
    before=manifest(notes)
    out=target/'preview';shutil.copytree(notes,out)
    for c in changes(state).values():
        if c['disposition'] in {'add','refine','retire'}:
            live=path_in(notes,c['target']);current=live.read_text() if live.exists() else ''
            need(current==c['current'],'The base changed after discovery. Start a new review of the changed base.')
            p=path_in(out,c['target']);p.parent.mkdir(parents=True,exist_ok=True)
            if c['disposition']=='retire': p.unlink()
            else: p.write_text(c['proposed'])
    import brain
    validation_root=target/'validation'
    validation_notes=validation_root/'brain'/state['meta']['team']/'notes'
    validation_notes.parent.mkdir(parents=True)
    shutil.copytree(out,validation_notes)
    rules=brain.ontology(Path(root))
    try:
        for folder in DRAWERS:
            for note in (validation_notes/folder).glob('*.md'):
                problems=brain.check_note(validation_root,folder,note.read_text(),rules,state['meta']['team'])
                need(not problems,f'{folder}/{note.name}: '+ '; '.join(problems))
        brain.rebuild(validation_root,state['meta']['team'])
        for generated in ('index.md','graph.md'):
            shutil.copyfile(validation_notes/generated,out/generated)
        for key,c in changes(state).items():
            if c['disposition'] in {'add','refine'}:
                header=brain.read(path_in(out,c['target']))[0]
                need(header.get('status')=='draft','Preview proposals must stay draft.')
                tags=candidates(state)[key]['tags'];meta=header.get('x-brain',{})
                for tag in TAGS:
                    need(meta.get(tag)==tags[tag],f'Proposal {tag} differs from classification.')
    finally:
        shutil.rmtree(validation_root)
    need(manifest(notes)==before,'The live base changed while preview was built.')
    write_json(target/'base-manifest.json',before)
    write_json(target/'preview-manifest.json',manifest(out))

def advance(root,run,actor,data,revision):
    run=local(run)
    # One writer across CLI and web requests. Crashes preserve the lock for inspection.
    lock=run/'writer.lock'
    try: fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError as e: raise Refused('A writer is active or interrupted. Inspect before removing writer.lock.') from e
    os.close(fd)
    temp=None
    try:
        state=status(run,True);n=state['next_gate']
        need(n and revision==state['revision'],'Gate revision changed or the run is complete. Refresh first.')
        need(isinstance(actor,str) and actor.strip(),'Name the responsible identity.')
        validate_stage(root,run,state,n,actor,data)
        temp=Path(tempfile.mkdtemp(prefix='.pending-',dir=run))
        if n==8:
            write_json(temp/'private-flags.json',data['private_flags'])
        if n==15: build_preview(root,run,state,temp)
        write_json(temp/'evidence.json',data)
        entry=dict(run_fingerprint=digest(run/'run.json'),number=n,role=GATES[n-1]['role'],actor=actor,data=data,previous=revision,recorded_at=now(),artifacts=manifest(temp))
        write_json(temp/'record.json',entry)
        os.rename(temp,run/'gates'/f'{n:02}');temp=None
        return status(run)
    finally:
        if temp and temp.exists(): shutil.rmtree(temp)
        lock.unlink()

def packet(run,role):
    state=status(run);completed=len(state['records'])
    allowed={'analyst':[1,2,3,4], 'reviewer':[1,2,3,4,5,6,7,8], 'learner':[1,3,4,5,6,7,8,9,10,11,12],
             'discovery_reviewer':[1,8,9,10,11,12], 'preview_reviewer':[1,9,10,11,12,13,14,15], 'owner':list(range(1,18))}
    need(role in allowed,'Unknown packet role.')
    minimum={'analyst':2,'reviewer':5,'learner':9,'discovery_reviewer':12,'preview_reviewer':15,'owner':16}
    need(completed>=minimum[role],'Required gates have not completed for this role.')
    records=json.loads(json.dumps([r for r in state['records'] if r['number'] in allowed[role]]))
    if role=='analyst':
        for record in records:
            if record['number']==1:
                record['data']={k:v for k,v in record['data'].items() if k in {'assignment','cutoff','profile_version','charter','packet'}}
    # Explicit field selection prevents private flag artifact paths from leaking in exports.
    return dict(role=role,assurance=state['assurance'],records=[{k:r[k] for k in ('number','role','actor','data')} for r in records])

def _transfer(run,data):
    state=status(run);need(len(state['records'])==17,'Finish owner review before recording later reuse.')
    need(isinstance(data,dict) and data.get('case_id') and data.get('note_id') and data.get('evidence'),'Name the case, note and located evidence.')
    need(data.get('outcome') in OUTCOMES,'Unknown transfer outcome.')
    need(data.get('kind') in {'correction','future'},'Choose correction replay or future assignment.')
    moment(data.get('cutoff'));need(moment(data['cutoff'])>=moment(payload(state,1)['cutoff']),'Later assessment predates the assignment.')
    if data['kind']=='future':
        need(data.get('unseen') is True,'Future transfer needs an unseen case.')
        old=[x for x in state['transfers'] if x['kind']=='future']
        need(not old or moment(data['cutoff'])>=max(moment(x['cutoff']) for x in old),'Assess future cases in calendar order.')
    approved={x['id'] for x in payload(state,17)['decisions'] if x['decision']=='approve'}
    if data['outcome'] in {'useful_reuse','justified_non_use'}:
        need(data['note_id'] in approved,'Positive reuse requires an owner-approved candidate identity.')
    if data['outcome']=='useful_reuse': need(data.get('retrieved') is True and data.get('independent_review'),'Useful reuse requires retrieval and independent review evidence.')
    if data['outcome']=='justified_non_use': need(data.get('evaluated') is True and data.get('independent_review'),'Justified non-use requires evaluated guidance and independent review.')
    if data.get('opportunity') is False or not data.get('independent_review'): need(data['outcome']=='insufficient_evidence','No opportunity or review means insufficient evidence.')
    metrics=data.get('metrics',{})
    need(isinstance(metrics,dict),'Metrics must be an object of actual measurements.')
    for key,value in metrics.items():
        need(key in {'input_tokens','cache_read_tokens','output_tokens','review_minutes','elapsed_minutes','reused_calculations','rebuilt_calculations','repeat_teaching'},'Unknown effort measurement.')
        need(value is None or (isinstance(value,(int,float)) and not isinstance(value,bool) and value>=0),'Measurements must be nonnegative or unknown.')
    if metrics: need(data.get('model') and data.get('stage'),'Measured usage needs its model and stage.')
    repeated=any(x.get('event_id') and x.get('event_id')==data.get('event_id') and x['note_id']==data['note_id'] for x in state['transfers'])
    data=dict(data,required_action='review_for_narrowing_or_retirement' if data['outcome']=='harmful_application' else 'none',credit='none' if state['meta']['practice'] or data['kind']=='correction' or repeated else 'reviewed_observation',recorded_at=now())
    name=fingerprint([data['case_id'],data['note_id']])
    with (run/'transfers'/f'{name}.json').open('x') as f: json.dump(dict(assessment=data,fingerprint=fingerprint(data),run_revision=state['revision']),f,indent=2)
    return status(run)

def transfer(run,data):
    run=local(run);lock=run/'writer.lock'
    try: fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
    except FileExistsError as e: raise Refused('Another writer is active or interrupted.') from e
    os.close(fd)
    try: return _transfer(run,data)
    finally: lock.unlink()

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('command',choices=['create','status','advance','packet','transfer']);p.add_argument('target');p.add_argument('--title',default='Paired assignment');p.add_argument('--practice',action='store_true');p.add_argument('--actor');p.add_argument('--record',type=Path);p.add_argument('--revision');p.add_argument('--role');a=p.parse_args()
    try:
        if a.command=='create': print(create(ROOT,a.target,a.title,a.practice));return
        run=Path(a.target)
        if a.command=='status': out=status(run)
        elif a.command=='packet': out=packet(run,a.role)
        else:
            need(a.record,'Supply --record with a JSON file.');data=read_json(a.record)
            out=advance(ROOT,run,a.actor,data,a.revision) if a.command=='advance' else transfer(run,data)
        print(json.dumps(out,indent=2))
    except (ValueError,OSError,KeyError,TypeError) as e: p.exit(1,f'Cannot advance: {e}\n')
if __name__=='__main__': main()
