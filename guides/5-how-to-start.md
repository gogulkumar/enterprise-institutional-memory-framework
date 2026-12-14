# How to start

Take one step at a time. You can stop after any step and keep what works.

| Step | What you do | Go on only if |
|---|---|---|
| **1. Find the problem** | For a few weeks, write down what a person had to notice and what it changed | The same kind of problem keeps coming back |
| **2. Ask for a review** | Run the [draft challenge](../report-agents/draft-challenge/SKILL.md) by hand, next to your normal review | It finds things that matter |
| **3. Add memory** | Give it a few approved notes | The notes change decisions for the better |
| **4. Teach one lesson** | Turn one edit into a [learning run](../skill/references/how-a-run-works.md) and test it | It helps on a new case |
| **5. Come back on time** | Try a calendar reminder first. Then try the [watcher](../code/automation/README.md) | Reminders are not enough |
| **6. Try a second job** | Use it to prepare another review | It finds problems earlier than today |

Steps 1 to 4 need no automation.

## Make it yours

1. Read [the $18M example](2-how-it-learns.md) from start to end.
2. Copy this repo to a **private** place. Your notes will hold real company information.
3. Make a folder `brain/<your company>/notes/`, and write a few notes of your own. [This page](../skill/references/what-a-note-looks-like.md) shows how. Five good notes are better than fifty.
4. Update the [scope list](../settings/topics.md) and write a [brief](../settings/weekly-commentary-brief.md) for one job.
5. Run `python3 code/tools/brain.py index`, and then `python3 code/tools/brain.py check`.

## Agree on this first

| Decision | Who decides |
|---|---|
| Which report do we start with? | Finance lead |
| Who reviews, and who tests? | Finance lead |
| Which files may the agent read? | Data owner |
| Which mistakes are serious? | Finance lead |
| How much extra work is acceptable? | Finance lead |
| What makes us stop? | Finance lead |

## Stop at once if

- something was sent without approval
- the agent read a file it should not read
- a deadline or an open question was lost
- reviews got worse after a change

Turn the switch off, give the last checked draft to a person, and start again only after the owner confirms the fix.

Next: [Scenarios](6-scenarios.md)

## What could come later

Each of these is a separate decision with its own test:

- check that different teams' forecasts agree with each other
- compare old forecasts with what really happened
- list the questions finance can never answer, because the data is missing
- check if approved projects delivered what they promised
