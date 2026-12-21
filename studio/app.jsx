import Workflow from "./workflow.jsx";
import Intake from "./intake.jsx";
import React, { useState, useEffect } from "react";
import { createRoot } from "react-dom/client";
import {
  Layers,
  Compass,
  FileText,
  ScanSearch,
  Lightbulb,
  Files,
  Scale,
  ArrowRight,
  RefreshCw,
  Lock,
  Plus,
  ChevronRight,
  FlaskConical,
} from "lucide-react";
import "./app.css";
const stages = [
  ["Setup", "Responsibility", Compass, "What does the reader need to decide?"],
  [
    "Turn 1",
    "Independent attempt",
    FileText,
    "What did the analyst do with the available evidence?",
  ],
  [
    "Turn 2",
    "Evidence review",
    ScanSearch,
    "Which decisions can the reviewer support?",
  ],
  [
    "Turn 3",
    "Learning discovery",
    Lightbulb,
    "What should the next analyst do differently?",
  ],
  [
    "Review",
    "Private preview",
    Files,
    "Which changes are ready for independent review?",
  ],
  [
    "Test",
    "Verification",
    Scale,
    "Did a fresh analyst make a better decision?",
  ],
];
const nice = (s) => String(s ?? "").replaceAll("_", " ");
async function api(data) {
  const r = await fetch("/api", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const j = await r.json();
  if (j.error) throw Error(j.error);
  return j;
}
function Card({ title, tag, children }) {
  return (
    <article>
      <header>
        <h3>{title}</h3>
        {tag && <mark>{nice(tag)}</mark>}
      </header>
      {children}
    </article>
  );
}
function Detail({ obj }) {
  return (
    <dl>
      {Object.entries(obj).map(([k, v]) => (
        <React.Fragment key={k}>
          <dt>{nice(k)}</dt>
          <dd>
            {Array.isArray(v) ? v.join(", ") || "—" : String(v ?? "") || "—"}
          </dd>
        </React.Fragment>
      ))}
    </dl>
  );
}
function Verify({ data, send, busy }) {
  const { spec: s } = data;
  const changes = s.changes.filter((c) => c.operation !== "no_change");
  const [open, set] = useState(false);
  const [stage, select] = useState("correction");
  const [change, pick] = useState(changes[0]?.id);
  const [test, setTest] = useState(true);
  const [err, error] = useState("");
  async function save(e) {
    e.preventDefault();
    let form = Object.fromEntries(new FormData(e.target));
    form.withheld = !!form.withheld;
    for (let side of ["control", "candidate"])
      form[side] = Object.fromEntries(
        Object.keys(s.context).map((k) => [k, form[side + k]]),
      );
    if (!test) form.result = "untested";
    try {
      await send("verify", { form });
      set(false);
    } catch (ex) {
      error(ex.message);
    }
  }
  return (
    <>
      <div className="grid">
        {["understanding", "correction", "generalization"].map((key, i) => {
          const rows = s.evaluations.filter((e) => e.stage === key);
          return (
            <article key={key}>
              <b>{["Understanding", "Correction", "Generalization"][i]}</b>
              <p>
                {
                  [
                    "Explain the limits",
                    "Replay the original",
                    "Try unfamiliar work",
                  ][i]
                }
              </p>
              <mark>
                {rows.length
                  ? rows.map((e) => e.result).join(" · ")
                  : "Untested"}
              </mark>
            </article>
          );
        })}
      </div>
      <p>
        These are reviewer assessments. Check baseline quality, regressions and
        other changes before attributing a gain.
      </p>
      {data.revision && changes.length > 0 && !open && (
        <button className="primary" onClick={() => set(true)}>
          <Plus size={17} />
          Record comparison
        </button>
      )}
      {!changes.length && <p>There is no proposed change to test.</p>}
      {open && (
        <form onSubmit={save}>
          <h3>Compare two independent attempts</h3>
          <label>
            Change
            <select
              name="change"
              value={change}
              onChange={(e) => pick(e.target.value)}
            >
              {changes.map((c) => (
                <option key={c.id}>{c.id}</option>
              ))}
            </select>
          </label>
          <blockquote>
            {changes.find((c) => c.id === change)?.reason}
          </blockquote>
          <p>
            Give the candidate only screened guidance. Withhold previous drafts
            and answers from both analysts. Set the criteria before reviewing
            their outputs.
          </p>
          <label>
            Case name
            <input required name="case" />
          </label>
          <div className="pair">
            <label>
              Test
              <select
                name="stage"
                value={stage}
                onChange={(e) => select(e.target.value)}
              >
                {["correction", "generalization", "understanding"].map((k) => (
                  <option key={k}>{k}</option>
                ))}
              </select>
            </label>
            <label>
              Exposure
              <select key={stage} name="exposure">
                {(stage === "correction"
                  ? ["exposed"]
                  : stage === "generalization"
                    ? ["unknown", "exposed", "held_out"]
                    : ["unknown", "exposed", "held_out"]
                ).map((k) => (
                  <option value={k} key={k}>
                    {nice(k)}
                  </option>
                ))}
              </select>
            </label>
          </div>
          <label>
            Opportunity
            <select
              name="opportunity"
              onChange={(e) => setTest(e.target.value !== "none")}
            >
              <option value="applicable">Apply the lesson</option>
              <option value="inapplicable">Recognize an exception</option>
              <option value="none">No meaningful opportunity</option>
            </select>
          </label>
          <div className="pair">
            {["control", "candidate"].map((k, i) => (
              <section key={k}>
                <h4>{i ? "Candidate" : "Control"}</h4>
                {test && (
                  <>
                    <label>
                      Fresh session ID
                      <input required name={i ? "right" : "left"} />
                    </label>
                    <label>
                      Actual output
                      <textarea required name={k + "_result"} />
                    </label>
                  </>
                )}
                {Object.entries(s.context).map(([key, value]) => (
                  <label key={key}>
                    {nice(key)}
                    <input required defaultValue={value} name={k + key} />
                  </label>
                ))}
              </section>
            ))}
          </div>
          {test && (
            <>
              <label>
                <input type="checkbox" required name="withheld" /> Both analysts
                worked without reference answers
              </label>
              <label>
                Independent reviewer session
                <input required name="reviewer" />
              </label>
              <label>
                Result
                <select name="result" required defaultValue="">
                  <option value="" disabled>
                    Choose a result
                  </option>
                  <option>pass</option>
                  <option>mixed</option>
                  <option>fail</option>
                </select>
              </label>
            </>
          )}
          <label>
            {test
              ? "Assessment against criteria, regressions and limits"
              : "Why was the lesson untested?"}
            <textarea required name="assessment" />
          </label>
          {err && <p role="alert">{err}</p>}
          <button disabled={busy} className="primary">
            Save assessment
          </button>{" "}
          <button type="button" onClick={() => set(false)}>
            Cancel
          </button>
        </form>
      )}
      {[...s.evaluations].reverse().map(({ outputs, ...e }) => (
        <Card key={e.id} title={e.case_id} tag={e.result}>
          <p>
            {nice(e.stage)} · {nice(e.case_exposure)} · {nice(e.opportunity)} ·{" "}
            {e.change_ids.join(", ")}
          </p>
          <div className="pair">
            {["control", "candidate"].map((k) => (
              <section key={k}>
                <b>{k}</b>
                <pre>{outputs[k + "_result"]}</pre>
                <details>
                  <summary>Conditions</summary>
                  <Detail obj={e[k + "_context"]} />
                </details>
              </section>
            ))}
          </div>
          <h4>Assessment</h4>
          <pre>{outputs.assessment}</pre>
          <small>Attribution · {nice(e.credit)}</small>
        </Card>
      ))}
    </>
  );
}
function App() {
  const [runs, list] = useState([]),
    [data, show] = useState(null),
    [step, go] = useState(0),
    [err, error] = useState(""),
    [busy, wait] = useState(true);
  async function send(action, extra = {}) {
    wait(true);
    error("");
    try {
      const d = await api({
        run: data?.run,
        revision: data?.revision,
        action,
        ...extra,
      });
      show(d);
      if (d.run !== data?.run) go(0);
      if (action === "capture") move(step + 1);
      if (action === "demo" || action === "create")
        list((old) => [d.run, ...old]);
    } catch (e) {
      if (action === "verify") throw e;
      window.scrollTo(0, 0);
      error(e.message);
    } finally {
      wait(false);
    }
  }
  useEffect(() => {
    api({ action: "list" })
      .then(({ runs }) => {
        list(runs);
        if (runs.length) send("read", { run: runs[0] }); else wait(false);
      })
      .catch((e) => {wait(false);error(e.message)});
  }, []);
  const s = data?.spec,
    locked = data?.locked,
    ready = data?.revision,
    issue = data?.status.issue;
  const intake = data?.intake;
  const limit =
    intake != null && intake < 4
      ? intake
      : !locked
        ? 1
        : issue
          ? 2
          : !ready
            ? 4
            : 5;
  const move = (i) => {
    go(i);
    error("");
    window.scrollTo(0, 0);
  };
  const docs = (names) =>
    names.map((n) => (
      <Card key={n} title={nice(n.replace(".md", "").replaceAll("-", " "))}>
        <pre>{data.docs[n]}</pre>
      </Card>
    ));
  return (
    <>
      <aside>
        <div className="brand">
          <Layers /> Learning Studio
        </div>
        <button
          disabled={busy}
          onClick={() => {
            const team = prompt(
              "Team name for a single-decision assignment (lowercase letters, numbers and dashes)",
            );
            if (team) send("create", { team });
          }}
        >
          <Plus size={16} />
          New assignment
        </button>
        <small>Assignment</small>
        <select
          aria-label="Assignment"
          value={data?.run || ""}
          disabled={busy}
          onChange={(e) => send("read", { run: e.target.value })}
        >
          <option disabled value="">
            Choose a run
          </option>
          {runs.map((r) => (
            <option key={r}>{r}</option>
          ))}
        </select>
        <nav>
          {stages.map(([label, title, Icon], i) => (
            <button
              key={label}
              disabled={!data || i > limit || busy}
              className={step === i ? "active" : ""}
              onClick={() => move(i)}
            >
              <Icon size={19} />
              <span>
                <small>{label}</small>
                {title}
              </span>
              {i > limit ? (
                <Lock size={13} />
              ) : step === i ? (
                <ChevronRight size={16} />
              ) : null}
            </button>
          ))}
        </nav>
        <button disabled={busy} onClick={() => send("demo")}>
          <FlaskConical size={17} />
          New practice run
        </button>
      </aside>
      <main>
        <header>
          <span>Coordinator workspace</span>
          <button
            disabled={busy}
            onClick={async () => {
              list((await api({ action: "list" })).runs);
              if (data) send("read");
            }}
          >
            <RefreshCw size={15} />
            Refresh runs
          </button>
        </header>
        {err && <p role="alert">{err}</p>}
        {!data ? (
          <article>
            <h1>Follow one assignment</h1>
            <p>
              Try a fictional expense review or initialize an assignment with
              the repository walkthrough and refresh.
            </p>
            <button
              className="primary"
              disabled={busy}
              onClick={() => send("demo")}
            >
              Open practice case <ArrowRight size={16} />
            </button>
          </article>
        ) : (
          <>
            <div className="intro">
              <small>
                {s.assignment_id || data.run} / {stages[step][0]}
              </small>
              <h1>{stages[step][1]}</h1>
              <p>{stages[step][3]}</p>
              <div className="tags">
                {data.run.startsWith("studio-demo-") && (
                  <mark>Practice data</mark>
                )}
                <mark>{locked ? "Baseline frozen" : "Preparing baseline"}</mark>
                <mark>Isolation · {nice(s.access.isolation)}</mark>
              </div>
            </div>
            {issue && <p role="alert">Record check · {issue}</p>}
            {intake === step && step < 4 && (
              <Intake
                key={data.run + step}
                data={data}
                step={step}
                busy={busy}
                send={send}
              />
            )}
            {step === 0 && intake !== 0 && (
              <>
                {docs(s.profile_files)}
                <Card title="Source packet" tag={s.cutoff}>
                  <Detail obj={s.context} />
                  {s.sources.map((x) => (
                    <details key={x.id}>
                      <summary>
                        {x.id} · {x.path} · {nice(x.role)}
                      </summary>
                      <Detail obj={x} />
                    </details>
                  ))}
                </Card>
              </>
            )}
            {step === 1 && intake !== 1 && (
              <>
                {docs(s.baseline_files)}
                <Card title="Approved guidance" tag={s.brain_lookup.status}>
                  {s.brain_lookup.receipt}
                </Card>
                {s.decisions.map(({ evidence, ...d }) => (
                  <Card
                    key={d.id}
                    title={d.id + " · " + d.question}
                    tag={d.disposition}
                  >
                    <Detail obj={d} />
                    {evidence.map((e, i) => (
                      <blockquote key={i}>
                        {e.source_id} / {e.locator} · {e.observation}
                      </blockquote>
                    ))}
                  </Card>
                ))}
                {!locked && (
                  <Card title="Before revealing the reference">
                    <p>
                      Complete the setup, original output, trace and decisions
                      in the run files. Confirm no reference exposure. Freezing
                      pins this baseline once.
                    </p>
                    <button
                      disabled={busy}
                      onClick={() => {
                        if (
                          confirm(
                            "Freeze this original attempt? It cannot be frozen again.",
                          )
                        )
                          send("freeze");
                      }}
                    >
                      Freeze attempt
                    </button>
                  </Card>
                )}
              </>
            )}
            {step === 2 && intake !== 2 && (
              <>
                {!s.audit.length && (
                  <p>
                    Add a reviewer finding for each decision in assignment.yaml,
                    then refresh.
                  </p>
                )}
                {s.audit.map((a) => (
                  <Card
                    key={a.id}
                    title={a.id + " · " + a.decision_ids.join(", ")}
                    tag={a.finding}
                  >
                    {s.decisions
                      .filter((d) => a.decision_ids.includes(d.id))
                      .map((d) => (
                        <blockquote key={d.id}>{d.result}</blockquote>
                      ))}
                    <p>{a.difference}</p>
                    {a.diagnoses.map((d, i) => (
                      <section key={i}>
                        <b>
                          {nice(d.category)} · {d.status}
                        </b>
                        <p>{d.reason}</p>
                        <small>
                          {d.source_ids.join(", ")} /{" "}
                          {d.decision_ids.join(", ")}
                        </small>
                      </section>
                    ))}
                    <h4>Recommended action</h4>
                    {a.recommended_action}
                  </Card>
                ))}
              </>
            )}
            {step === 3 && intake !== 3 && (
              <>
                {!s.changes.length && (
                  <p>
                    Record the remedy or explicit no change in assignment.yaml
                    and refresh.
                  </p>
                )}
                {s.changes.map((c) => (
                  <Card key={c.id} title={c.id} tag={c.operation}>
                    <p>{c.reason}</p>
                    <Detail
                      obj={{
                        audits: c.audit_ids,
                        sources: c.source_ids,
                        support: c.support_kind,
                        target: c.target,
                        base: c.base_fingerprint,
                      }}
                    />
                    {c.producer && <Detail obj={c.producer} />}
                  </Card>
                ))}
              </>
            )}
            {step === 4 && (
              <Card
                title="Review package"
                tag={ready ? "Private preview" : "Pending"}
              >
                <p>
                  Check the evidence, affected readers and exceptions. The owner
                  decides on reuse separately. Nothing is published here.
                </p>
                {s.changes.map((c) => (
                  <section key={c.id}>
                    <b>
                      {nice(c.operation)} · {c.id}
                    </b>
                    <p>{c.reason}</p>
                    {data.drafts?.[c.id] && (
                      <>
                        <small>{c.target}</small>
                        <pre>{data.drafts[c.id]}</pre>
                      </>
                    )}
                  </section>
                ))}
                {!ready && (
                  <button
                    disabled={busy}
                    className="primary"
                    onClick={() => send("preview")}
                  >
                    Check and build preview
                  </button>
                )}
              </Card>
            )}
            {step === 5 && (
              <Verify key={data.run} data={data} send={send} busy={busy} />
            )}
            <Workflow key={data.run} run={data.run} />
            <footer>
              {step > 0 && <button onClick={() => move(step - 1)}>Back</button>}
              {step < limit && (
                <button className="primary" onClick={() => move(step + 1)}>
                  {stages[step + 1][1]} <ArrowRight size={16} />
                </button>
              )}
            </footer>
          </>
        )}
      </main>
    </>
  );
}
createRoot(document.getElementById("root")).render(<App />);
