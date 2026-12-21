import React, {useEffect, useState} from 'react';
export default function Workflow({run}) {
  const [state,setState]=useState(null),[error,setError]=useState(''),[busy,setBusy]=useState(false);
  async function request(action, extra={}) {
    setBusy(true);setError('');
    try {
      const response=await fetch('/api',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action,run,...extra})});
      const result=await response.json();if(result.error)throw Error(result.error);setState(result);
    } catch(e){setError(e.message);} finally{setBusy(false);}
  }
  useEffect(()=>{request('gates');},[run]);
  async function save(event) {
    event.preventDefault();const f=Object.fromEntries(new FormData(event.target));
    await request('gate_record',{revision:state.revision,form:{...f,number:state.records.length+1,files:f.files.split('\n').map(x=>x.trim()).filter(Boolean)}});
  }
  return <article><h2>Execution gates</h2><p>Pin evidence for each checkpoint in order. These records are coordinator attestations. Host isolation and the substance of each review require separate verification.</p>
    {error&&<p role="alert">{error}</p>}
    <button disabled={busy} onClick={()=>request('gates')}>Check saved evidence</button>
    {state&&<><p>{state.records.length} of 17 gate attestations recorded</p>
      {state.gates.map(g=>{const record=state.records[g.number-1];return <details key={g.number} open={g.number===state.records.length+1}><summary>{g.number} · {g.title} · {record?'Recorded':g.number===state.records.length+1?'Next':'Pending'}</summary><p>{g.stage} — {g.evidence}</p>{record&&<><p>{record.summary}</p><small>{record.actor} · {record.recorded_at}</small></>}</details>})}
      {state.records.length<17&&<form key={state.records.length} onSubmit={save}><h3>Record gate {state.records.length+1}</h3><label>Responsible session or owner identity<input name="actor" required/></label><label>Existing evidence files inside this run, one relative path per line<textarea name="files" required/></label><label>Verified finding and remaining limits<textarea name="summary" required/></label><p>Use observable evidence and concise conclusions. Keep private model reasoning out of records.</p><button disabled={busy}>Pin gate evidence</button></form>}
      {state.records.length===17&&<p>Owner review recorded. This workflow grants no live write or publication permission. Assess later reuse separately.</p>}
    </>}
  </article>;
}
