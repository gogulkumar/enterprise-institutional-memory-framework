# How it thinks while it works

The brain does not hold a script for every case. It gives the agent enough understanding to choose a good next question.

## The loop

```mermaid
flowchart LR
    A[Identify the decision and prior expectations] --> B[Choose a question that could change the answer]
    B --> C[Open the proof]
    C --> D{Could one more answer change the decision?}
    D -- Yes --> C
    D -- No --> E[Write what is known and what is open]
```

## Choosing the first question

Take the $500M profit story. The agent could study all three revenue lines first. That would add detail, but it would not answer the important question: **can we count on this money next quarter?**

So it starts with the cost dates. That one file can change the answer.

## Following a second question

Shop revenue fell by $400M. A memory note says one group of customers should come back soon. Now a second question makes sense: is this the same group?

If it is a different group, the note does not apply. The agent must check and not assume.

## Knowing when to stop

Continue independent checks where possible. Qualify or stop the affected part when

- another answer would not change the decision
- the next file is not available
- the review time is over

It then hands over the amount it checked, the claim that is not supported, the smallest open question and who can answer it.

## Staying quiet

If the draft is clear and the proof is there, the right answer is "No important problem found in the checks I completed." An agent that always finds a problem is as tiring as one that never does.

## Using only what is allowed

Each job says which forecasts may be compared. If the job says "latest only", older numbers stay out, even if they appear in a note or an earlier draft. The [search tool](../code/tools/brain.py) leaves out notes that are not approved, are out of date range, or belong to a different kind of comparison.

Next: [How to prove it works](4-how-to-prove-it.md)
