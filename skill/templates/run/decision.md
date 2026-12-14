---
type: Decision
title: Decision for {run}
description: The review, the test result and the owner's decision. People fill in the top. The release tool reads it.
target: ""                       # such as brain/{team}/notes/judgment/my-note.md
live_fingerprint_at_start: new   # "new" for a new note, or the fingerprint of the live note
review:
  result: not run                # not run, pass, fail, or not needed (simple facts only)
  by: ""                         # such as human:reviewer. Not the author
  date: ""
  score: ""                      # out of 10
  opened_the_proof: false
  still_open: []                 # problems to solve first
  proposed_fingerprint: ""
  notes: ""
test:
  result: not run                # not run, pass, fail or unclear
  by: ""
  date: ""
  proposed_fingerprint: ""
  notes: ""
approval:
  decision: waiting              # waiting, approved or declined
  by: ""                         # the owner, such as human:name
  date: ""
  proposed_fingerprint: ""
---

# Decision for {run}

| Question | Who answers | Answer |
|---|---|---|
| Did the agent understand the lesson? | Reviewer | Not yet |
| Does it make new work better? | Tester | Not yet |
| May we use it? | Owner | Not yet |
