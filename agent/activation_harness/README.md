# Coming back to unfinished work

A good review can still end with an open question. The answer may arrive tomorrow, when nobody is thinking about it. This folder makes sure the work starts again.

**It is off.** First show that the reviews help. Then find out if a simple calendar reminder is enough. Turn this on only if it is not.

## The two parts

- **The watcher** looks for files that changed and dates that are near. It does not use AI, so waiting costs no AI usage.
- **The dispatcher** picks the most urgent job that is ready and writes a short handoff note for the agent.

It does **not** start an AI agent, send messages or change any finance file. You open the handoff note and give it to the agent. Connecting it to your own agent is a later step.

## The files

| File | What it holds | Who changes it |
|---|---|---|
| [guardrails.yaml](guardrails.yaml) | On and off switches, and limits | A person |
| [calendar_sla.yaml](calendar_sla.yaml) | Dates, deadlines and how urgent each job is | A person |
| [sources.yaml](sources.yaml) | The files the watcher may look at | A person |
| `work_queue.db` | Open jobs, and the last version seen of each file | The program |
| [watcher.py](watcher.py) | Finds changes | |
| [triage.py](triage.py) | Picks the next job and tracks it | |

## Try it

Set `watching` and `dispatching` to `true` in `guardrails.yaml`. To get learning jobs (P3) too, also turn on `background_learning`. Then:

```bash
python3 agent/activation_harness/watcher.py     # the first run only saves the starting point
python3 agent/activation_harness/watcher.py     # later runs create a job for each change
python3 agent/activation_harness/triage.py next
python3 agent/activation_harness/triage.py list
```

When the agent needs an answer from a person, send the question yourself. Then record it:

```bash
python3 agent/activation_harness/triage.py ask W-1 Q-018 "link to the message"
```

When a real answer comes back, use the same question number:

```bash
python3 agent/activation_harness/triage.py answer W-1 Q-018
```

"I will check later" is not an answer. Leave the job waiting. When the work is finished:

```bash
python3 agent/activation_harness/triage.py done W-1
```

## How urgent is it?

| Level | Meaning |
|---|---|
| P0 | A report is due now |
| P1 | Work we started, and can continue |
| P2 | Getting ready for something soon |
| P3 | Learning, when there is time |

A job that is waiting never blocks the others.

## Safety rules

- The file version and the new job are saved together. If the program stops, neither is lost.
- The same change never creates two jobs.
- A missing file is reported as an error. It is never counted as "nothing changed".
- If a job is picked up and then dropped, it becomes ready again after a set time.
- Silence from a person is never a yes.
