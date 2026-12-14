# Inside the agent

| Folder | What it is | Who changes it |
|---|---|---|
| [brain](brain/README.md) | What the team knows | The release tool, after the owner approves |
| [task-skills](task-skills/) | The jobs the agent can do | The skill owner |
| [learning-skill](learning-skill/SKILL.md) | How the agent studies an edit | The skill owner |
| [learning_runs](learning_runs/README.md) | Investigations and proposed changes. Not live | The learning agent |
| [lifecycle](lifecycle/SKILL.md) | How to close or update old stories | The skill owner |
| [scope](scope/topics.md) | What the agent may learn about | The finance lead |
| [ledger](ledger/learning-and-outcomes.md) | What we expected, and what happened | The tester |
| [activation_harness](activation_harness/README.md) | Remembers to come back to unfinished work. **Off at the start** | The harness owner |
| [tools](tools/) | One small script that checks, searches and releases | The harness owner |

## Why the files are not all the same type

| Type | Used for | Why |
|---|---|---|
| Markdown with a short header | Notes, skills, learning runs | People can read it, and tools can sort it |
| YAML | Settings and decisions | Short lists that people fill in and code must obey |
| Python | Checking, releasing, watching | The same steps must run the same way every time |
| SQLite | The list of open work | It is safe if the program stops halfway |

## Who can do what

- The agent reads, checks, drafts and proposes.
- A person owns the numbers, the deadline, the approval and what is sent.
