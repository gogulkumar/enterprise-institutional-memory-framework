import React from "react";
const stages = [
  {
    title: "Assignment name",
    responsibility: "Who relies on this work and what could go wrong?",
    "learning-profile":
      "P1 · What question must be resolved? When should the analyst qualify or stop?",
    resources: "What can the source establish? What remains unavailable?",
    cutoff: "Reporting cutoff",
    family: "Original source name",
    revision: "Source revision",
    known: "When was it available?",
    basis: ["actual", "forecast", "unknown", "not_applicable"],
    input: "Permitted original source text · S1",
    model: "Model version",
    task_skill: "Task skill version",
    profile: "Profile version",
    tools: "Tool versions",
    evidence_packet: "Evidence packet version",
    brain: "Approved guidance revision or empty",
  },
  {
    analyst: "Analyst session ID",
    reviewer: "Separate reviewer session ID",
    lookup: ["empty", "no_match", "found", "unavailable"],
    receipt: "What guidance did the analyst actually retrieve?",
    draft: "Original output",
    locator: "Location in S1",
    observation: "What did the analyst observe?",
    question: "Which question followed?",
    action: "What was checked?",
    result: "What did the check establish?",
    uncertainty: "What remained uncertain?",
    next_check: "Next check or why none was needed",
    disposition: ["continue", "stop", "escalate"],
    reason: "Reason for the decision",
  },
  {
    difference:
      "What did the original evidence support? Compare with the communicated result.",
    finding: ["supported_error", "supported_success", "unresolved", "no_error"],
    category: [
      "unknown",
      "resource",
      "knowledge",
      "investigation",
      "judgment",
      "writing",
      "retrieval",
      "activation",
      "execution",
      "profile",
      "changed_world",
      "no_error",
    ],
    status: ["unresolved", "hypothesis", "supported"],
    reason: "Which observation supports the diagnosis or leaves it open?",
    recommendation: "What should happen next?",
  },
  {
    operation: [
      "no_change",
      "task_skill_fix",
      "profile_fix",
      "resource_fix",
      "retrieval_fix",
    ],
    reason:
      "What did you learn? Include the existing guidance, next decision, exception and a way to test it.",
  },
];
export default function Intake({ step, send, busy, data }) {
  return (
    <form
      onSubmit={async (e) => {
        e.preventDefault();
        if (
          step === 1 &&
          !confirm(
            "Freeze the original attempt? This locks the setup and decision.",
          )
        )
          return;
        await send("capture", {
          version: data.version,
          step,
          form: Object.fromEntries(new FormData(e.target)),
        });
      }}
    >
      <h3>
        {
          [
            "Set up one decision",
            "Record the independent attempt",
            "Record the reviewer’s finding",
            "Choose the smallest repair",
          ][step]
        }
      </h3>
      <p>
        {
          [
            "Use one original source and one problem. For multiple sources, linked decisions or specialist notes, use the full assignment files. Use ISO times with a timezone, such as 2026-03-01T12:00:00Z.",
            "Enter the work returned by a separate analyst. Keep the reference withheld until freeze.",
            "Have a separate reviewer check S1 before comparing any reference. Limit this finding to what S1 and D1 support.",
            "Use this form for repairs and no change. Reusable Brain proposals require an isolated specialist and the full assignment workflow.",
          ][step]
        }
      </p>
      {Object.entries(stages[step]).map(([key, val]) => (
        <label key={key}>
          {Array.isArray(val) ? key : val}
          {Array.isArray(val) ? (
            <select name={key} required defaultValue="">
              <option value="" disabled>
                Select…
              </option>
              {val.map((v) => (
                <option key={v} value={v}>
                  {v.replaceAll("_", " ")}
                </option>
              ))}
            </select>
          ) : val.length > 28 || ["draft", "input"].includes(key) ? (
            <textarea name={key} required />
          ) : (
            <input name={key} required />
          )}
        </label>
      ))}
      {step === 1 && (
        <label>
          <input type="checkbox" required name="unexposed" /> The analyst has
          not seen the answer
        </label>
      )}
      <button className="primary" disabled={busy}>
        {step === 1 ? "Save and freeze attempt" : "Save stage"}
      </button>
    </form>
  );
}
