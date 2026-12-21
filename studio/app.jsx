import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { Layers, Plus, RefreshCw, FlaskConical } from "lucide-react";
import "./app.css";
const nice = (s) => s.replaceAll("_", " ");
async function api(data) {
  const r = await fetch("/api", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const result = await r.json();
  if (result.error) throw Error(result.error);
  return result;
}
function Fields({ fields, examples = {} }) {
  return Object.entries(fields).map(([name, kind]) => (
    <label key={name}>
      {nice(name)}
      {kind === "boolean" ? (
        <>
          <input type="checkbox" name={name} required /> Verified from evidence
        </>
      ) : Array.isArray(kind) ? (
        <select name={name}>
          {kind.map((v) => (
            <option key={v} value={v}>
              {nice(v)}
            </option>
          ))}
        </select>
      ) : (
        <textarea
          name={name}
          defaultValue={
            examples[name] ? JSON.stringify(examples[name], null, 2) : undefined
          }
          required
          placeholder={
            kind === "json"
              ? "JSON array or object"
              : kind === "timestamp"
                ? "2030-03-01T12:00:00Z"
                : "Evidence and concise finding"
          }
        />
      )}
    </label>
  ));
}
function App() {
  const [runs, setRuns] = useState([]),
    [state, setState] = useState(null),
    [selected, select] = useState(1),
    [error, setError] = useState(""),
    [busy, setBusy] = useState(false),
    [creating, create] = useState(false),
    [packet, setPacket] = useState(null);
  async function send(action, extra = {}) {
    setBusy(true);
    setError("");
    try {
      const result = await api({
        action,
        run: state?.run,
        revision: state?.revision,
        ...extra,
      });
      if (action === "packet") setPacket(result);
      else {
        setState(result);
        select(result.next_gate || 17);
        setPacket(null);
        setRuns((await api({ action: "list" })).runs);
      }
      return result;
    } catch (e) {
      setError(e.message);
    } finally {
      setBusy(false);
    }
  }
  useEffect(() => {
    api({ action: "list" })
      .then((x) => setRuns(x.runs))
      .catch((e) => setError(e.message));
  }, []);
  async function submit(e) {
    e.preventDefault();
    const raw = Object.fromEntries(new FormData(e.target));
    const data = {};
    for (const [k, kind] of Object.entries(state.gates[selected - 1].fields)) {
      try {
        data[k] =
          kind === "boolean"
            ? raw[k] === "on"
            : kind === "json"
              ? JSON.parse(raw[k])
              : raw[k];
      } catch {
        setError("Enter valid JSON for " + nice(k));
        return;
      }
    }
    await send("advance", { actor: raw.actor, data });
  }
  const gate = state?.gates[selected - 1],
    record = state?.records[selected - 1];
  return (
    <>
      <aside>
        <div className="brand">
          <Layers /> Learning Studio
        </div>
        <button disabled={busy} onClick={() => create(true)}>
          <Plus size={16} /> New assignment
        </button>
        <select
          aria-label="Assignment"
          value={state?.run || ""}
          onChange={(e) => send("read", { run: e.target.value })}
        >
          <option value="" disabled>
            Choose an assignment
          </option>
          {runs.map((r) => (
            <option key={r}>{r}</option>
          ))}
        </select>
        <nav>
          {state?.gates.map((g) => (
            <button
              key={g.number}
              className={selected === g.number ? "active" : ""}
              onClick={() => {
                select(g.number);
                setPacket(null);
              }}
            >
              <span>
                <small>
                  {g.stage} · {g.number}
                </small>
                {g.title}
              </span>
              <small>
                {state.records[g.number - 1]
                  ? "Recorded"
                  : state.next_gate === g.number
                    ? "Next"
                    : "Pending"}
              </small>
            </button>
          ))}
        </nav>
        <button disabled={busy} onClick={() => send("demo")}>
          <FlaskConical size={16} /> Completed practice case
        </button>
      </aside>
      <main>
        <header>
          <span>Private coordinator workspace</span>
          <button disabled={busy || !state} onClick={() => send("read")}>
            <RefreshCw size={16} /> Check records
          </button>
        </header>
        {error && <p role="alert">{error}</p>}
        {creating && (
          <form
            onSubmit={async (e) => {
              e.preventDefault();
              const f = Object.fromEntries(new FormData(e.target));
              const result = await send("create", {
                ...f,
                practice: f.practice === "on",
              });
              if (result) create(false);
            }}
          >
            <h2>Start a paired assignment</h2>
            <label>
              Team
              <input name="team" required pattern="[a-z0-9]+(-[a-z0-9]+)*" />
            </label>
            <label>
              Assignment title
              <input name="title" required />
            </label>
            <label>
              <input type="checkbox" name="practice" /> Synthetic practice, with
              no learning credit
            </label>
            <p>
              Use this route for an authorized paired exercise. Lookup and job
              design need no run.
            </p>
            <button disabled={busy}>Create</button>
            <button type="button" onClick={() => create(false)}>
              Cancel
            </button>
          </form>
        )}
        {!state ? (
          <article>
            <h1>Learn from complete work</h1>
            <p>
              Follow preparation, independent analysis, review, discovery and a
              private preview. Test later reuse separately.
            </p>
            <p>
              Start an assignment or inspect the synthetic support example. Role
              packets are exports for a host that enforces access. This
              coordinator workspace is unsuitable for a blind analyst.
            </p>
          </article>
        ) : (
          <>
            <div className="intro">
              <small>{state.meta.title}</small>
              <h1>
                {gate.number} · {gate.title}
              </h1>
              <p>{gate.evidence}</p>
              <mark>
                {state.meta.practice
                  ? "Synthetic practice · no learning credit"
                  : "Recorded evidence · host verification required"}
              </mark>
            </div>
            <p>
              {state.records.length} of 17 gates recorded. The engine validates
              structure, order and pinned records. A host must enforce fresh
              sessions and tool access.
            </p>
            {record ? (
              <article>
                <h2>Recorded evidence</h2>
                <p>
                  {record.actor} · {record.recorded_at}
                </p>
                {Object.entries(record.data).map(([k, v]) => (
                  <section key={k}>
                    <h3>{nice(k)}</h3>
                    <pre>
                      {typeof v === "string" ? v : JSON.stringify(v, null, 2)}
                    </pre>
                  </section>
                ))}
              </article>
            ) : selected === state.next_gate ? (
              <form key={state.run + selected} onSubmit={submit}>
                <h2>Submit {nice(gate.role)} evidence</h2>
                <label>
                  Responsible identity
                  <input name="actor" required />
                </label>
                <Fields
                  fields={gate.fields}
                  examples={
                    selected === 17
                      ? {
                          decisions: Object.entries(
                            state.proposal_fingerprints,
                          ).map(([id, proposal_fingerprint]) => ({
                            id,
                            decision: "defer",
                            proposal_fingerprint,
                          })),
                        }
                      : gate.examples
                  }
                />
                {selected === 17 && (
                  <>
                    <p>
                      Use these fingerprints to bind each owner decision to its
                      reviewed proposal.
                    </p>
                    <pre>
                      {JSON.stringify(state.proposal_fingerprints, null, 2)}
                    </pre>
                  </>
                )}
                <p>
                  Record inputs, actions, calculations, results and concise
                  conclusions. Exclude private model reasoning.
                </p>
                <button className="primary" disabled={busy}>
                  Validate and freeze this gate
                </button>
              </form>
            ) : (
              <article>
                Complete preceding gates before submitting this record.
              </article>
            )}
            <article>
              {state.preview_notes && (
                <section>
                  <h2>Resulting private preview</h2>
                  <p>
                    Inspect the exact proposed store before recording preview
                    review.
                  </p>
                  {Object.entries(state.preview_notes).length === 0 ? (
                    <p>The preview has no notes.</p>
                  ) : (
                    Object.entries(state.preview_notes).map(([name, text]) => (
                      <details key={name}>
                        <summary>{name}</summary>
                        <pre>{text}</pre>
                      </details>
                    ))
                  )}
                </section>
              )}
              <h2>Role packet</h2>
              <p>
                Exports contain only the fields allowed for the selected role.
                Raw flag tallies stay outside discovery exports.
              </p>
              <div className="tags">
                {[
                  "analyst",
                  "reviewer",
                  "learner",
                  "discovery_reviewer",
                  "preview_reviewer",
                  "owner",
                ].map((role) => (
                  <button
                    key={role}
                    disabled={busy}
                    onClick={() => send("packet", { role })}
                  >
                    {nice(role)}
                  </button>
                ))}
              </div>
              {packet && <pre>{JSON.stringify(packet, null, 2)}</pre>}
            </article>
            {state.records.length === 17 && (
              <article>
                <h2>Later reuse</h2>
                <p>
                  Record an authorized correction replay or a later unfamiliar
                  assignment. No opportunity or unavailable independent review
                  means insufficient evidence.
                </p>
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    try {
                      send("transfer", {
                        data: JSON.parse(
                          new FormData(e.target).get("transfer"),
                        ),
                      });
                    } catch {
                      setError("Enter a valid transfer JSON record.");
                    }
                  }}
                >
                  <label>
                    Transfer record
                    <textarea
                      name="transfer"
                      required
                      defaultValue={JSON.stringify(
                        {
                          case_id: "",
                          note_id: "",
                          kind: "future",
                          cutoff: "",
                          unseen: true,
                          outcome: "insufficient_evidence",
                          opportunity: false,
                          retrieved: false,
                          evaluated: false,
                          independent_review: "",
                          evidence: "",
                        },
                        null,
                        2,
                      )}
                    />
                  </label>
                  <button disabled={busy}>Record assessment</button>
                </form>
                {state.transfers.map((t) => (
                  <pre key={t.case_id + t.note_id}>
                    {JSON.stringify(t, null, 2)}
                  </pre>
                ))}
              </article>
            )}
          </>
        )}
      </main>
    </>
  );
}
createRoot(document.getElementById("root")).render(<App />);
