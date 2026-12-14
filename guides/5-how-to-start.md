# How to start with your own work

You do not need our examples, our field or our way of working. Start empty, with one job of your own.

## Set up (five minutes)

```bash
python3 -m pip install -r requirements.txt
python3 code/tools/brain.py start my-team
```

This makes two folders on your computer. Git ignores both, so your work stays private.

| Folder | What goes there |
|---|---|
| `examples/my-team/` | Your files: a draft, the reviewed version, and the numbers or notes behind them |
| `brain/my-team/` | What the skill learns from them. Fill in `topics.md` and `brief.md` first |

## Your first lesson

1. Find one piece of work that a person corrected. Put the draft and the reviewed version in `examples/my-team/`.
2. Tell your AI agent:

   > Follow skill/SKILL.md. Learn from these two files. Use only my files and my brief.

3. Answer its one question, if it has one.
4. Read what it proposes. Is it true for your team? If you approve it, it becomes part of your brain.

## Go step by step

You can stop after any step and keep what works.

| Step | What you do | Go on only if |
|---|---|---|
| **1. Find the problem** | For a few weeks, write down what a person had to notice | The same kind of problem keeps coming back |
| **2. Check drafts** | Use [check-draft](../report-agents/check-draft/SKILL.md), next to your normal review | It finds things that matter |
| **3. Teach one lesson** | Turn one edit into a [learning run](../skill/references/how-a-run-works.md), and test it | It helps on a new case |
| **4. Use the lessons** | Let [write-report](../report-agents/write-report/SKILL.md) use your approved notes | The drafts need fewer corrections |
| **5. Come back on time** | Try a calendar reminder first. Then try the [watcher](7-working-alone.md) | Reminders are not enough |

## Agree on this first

- Which report or job do we start with?
- Who reviews a lesson, who tests it, and who approves it?
- Which files may the agent read?
- Which mistakes are serious?
- What makes us stop?

## Stop at once if

- something was sent without approval
- the agent read a file it should not read
- a deadline or an open question was lost
- the work got worse after a change

Next: [Scenarios](6-scenarios.md)
