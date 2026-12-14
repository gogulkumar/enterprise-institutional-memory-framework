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
| [guardrails.yaml](../code/automation/guardrails.yaml) | On and off switches, and limits | A person |
| [calendar_sla.yaml](../code/automation/calendar_sla.yaml) | Dates, deadlines and how urgent each job is | A person |
| [responsibilities.yaml](../code/automation/responsibilities.yaml) | What each job needs, and when it is finished | A person |
| [sources.yaml](../code/automation/sources.yaml) | The files the watcher may look at | A person |
| `work_queue.db` | Open jobs, and the last version seen of each file | The program |
| [watcher.py](../code/automation/watcher.py) | Finds changes | |
| [triage.py](../code/automation/triage.py) | Picks the next job and tracks it | |

## Try it

First add your own files to `sources.yaml` and your dates to `calendar_sla.yaml`. Both are empty at the start. Then set `watching` and `dispatching` to `true` in `guardrails.yaml`, and run:

```bash
python3 code/automation/watcher.py     # the first run only saves the starting point
python3 code/automation/watcher.py     # later runs create a job for each change
python3 code/automation/triage.py next
python3 code/automation/triage.py list
```

When the agent needs an answer from a person, send the question yourself. Then record it:

```bash
python3 code/automation/triage.py ask W-1 Q-018 "link to the message"
```

When a real answer comes back, use the same question number:

```bash
python3 code/automation/triage.py answer W-1 Q-018
```

"I will check later" is not an answer. Leave the job waiting. When the work is finished:

```bash
python3 code/automation/triage.py done W-1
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
- The same change never creates two jobs. A change of only spaces or blank lines creates none.
- A reviewed file starts a **comparison**, and not a learning run.
- A missing file is reported as an error. It is never counted as "nothing changed".
- If a job is picked up and then dropped, it becomes ready again after a set time.
- A job with no instructions is shown in the list as `no instructions`. It does not stop the others.
- Silence from a person is never a yes.
