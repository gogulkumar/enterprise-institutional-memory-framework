"""Local coordinator API for the shared version 2 assignment engine."""
import json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'code/tools'))
import assignment as a

def main(data):
    action=data.get('action')
    if action=='list':
        runs=[str(p.parent.relative_to(ROOT/'brain')) for p in (ROOT/'brain').glob('*/learning-runs/LR-*/run.json')]
        return dict(runs=sorted(runs),gates=a.GATES)
    if action=='create':
        run=a.create(ROOT,data['team'],data['title'],data.get('practice') is True)
    elif action=='demo':
        from practice import demo
        run=demo(ROOT)
    else:
        run=a.path_in(ROOT/'brain',data['run'])
        a.need(len(run.relative_to(ROOT/'brain').parts)==3 and run.parent.name=='learning-runs','Choose an assignment run.')
    if action=='advance': result=a.advance(ROOT,run,data['actor'],data['data'],data.get('revision'))
    elif action=='transfer': result=a.transfer(run,data['data'])
    elif action=='packet': return a.packet(run,data['role'])
    elif action in {'read','create','demo'}: result=a.status(run)
    else: raise a.Refused('Unknown action.')
    if len(result['records'])>=15:
        preview=run/'gates/15/preview'
        result['preview_notes']={str(p.relative_to(preview)):p.read_text() for drawer in a.DRAWERS for p in (preview/drawer).glob('*.md')}
    result['run']=str(run.relative_to(ROOT/'brain'))
    result['proposal_fingerprints']={k:a.fingerprint(v) for k,v in a.changes(result).items()} if len(result['records'])>=12 else {}
    return result

if __name__=='__main__':
    try: print(json.dumps(main(json.load(sys.stdin))))
    except (ValueError,OSError,KeyError,TypeError) as e: print(json.dumps(dict(error=str(e))))
