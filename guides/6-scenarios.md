# Scenarios: how everything connects

This page shows what happens in real situations. Which question comes in, which notes get used, in which order, and what is learned.

All names and numbers are made up.

## The loop

Each turn makes the next one a little better. That is the whole idea.

```mermaid
flowchart LR
    W[Do the work] --> R[A person reviews it]
    R --> L[Find out why they changed it]
    L --> C{Is the learning complete?}
    C -- No --> L
    C -- Yes --> P[Propose a note]
    P --> T[Test it, before against after]
    T -- Still weak --> L
    T -- Better --> A[The owner approves]
    A --> B[The brain grows]
    B --> N[Connected notes are checked again]
    N --> W
```

**What speeds it up:** each new note connects to older ones, so the next question finds more.
**What slows it down:** notes nobody trusts, notes nobody checks again, and tests nobody runs.

## How the kinds of learning depend on each other

Build from the bottom up. If a lower part is wrong, everything above it is in doubt.

```mermaid
flowchart BT
    T[Tables] --> J[Joins]
    T --> M[Metrics]
    J --> M
    W[Terms and conventions] --> M
    M --> E[Events]
    BU[How the business works] --> E
    E --> U[Understanding]
    U --> X[Expectations]
    E --> C[Choices]
    U --> C
    M --> S[Steps]
    C --> S
    X -- met or missed --> U
```

Read it like this: you cannot describe an event without a metric you trust. You cannot judge without an event. And when an expectation is met or missed, your understanding changes.

## How deliverables share notes

One note can help several reports. That is why each note says who it is for.

```mermaid
flowchart LR
    subgraph Everyone
        A1[Spending limit]
        A2[Gross profit]
        A3[Forecast words]
        A4[When to stop]
    end
    subgraph The finance team
        B1[Tables and joins]
        B2[Check dates and offsets]
        B3[When a cost drop is a saving]
    end
    subgraph One job
        C1[Choosing the headline]
        C2[Customers expected back]
    end
    A1 --> WC[Weekly commentary]
    A3 --> WC
    B2 --> WC
    C1 --> WC
    A2 --> DC[Draft challenge]
    B3 --> DC
    B2 --> DC
    C2 --> DC
    WC -. "an event found here" .-> DC
    DC -. "can help here" .-> WC
    A2 --> MB[Monthly review<br/>not started]
    B1 --> MB
```

A note made for one job is not used in another until someone checks that it fits.

---

## Scenario 1. "Write the weekly note"

**The question:** what should the first line be?

```mermaid
flowchart TD
    Q[Write the weekly note] --> D[Read the numbers]
    D --> F[Find notes for this job and date]
    F --> J[Choice: choosing the headline]
    J --> K[Metric: spending limit]
    K --> P[Steps: check dates and offsets]
    P --> X{Is the limit broken?}
    X -- Yes --> Y[Lead with the decision]
    X -- No --> Z[Lead with the largest change]
    X -- Limit is missing --> M[Say what you know and ask]
```

| | |
|---|---|
| **Notes used, in order** | Choice → metric → steps |
| **If a note is missing** | Work from the files, and say what is unknown |
| **What we may learn** | If the reviewer changes the first line, go to scenario 2 |

*The path with the limit check needs the new note from LR-042, which is **not live yet**. Today the agent leads with the largest change.*

## Scenario 2. "Learn from this edit"

**The question:** why did the person change it?

```mermaid
flowchart TD
    Q[A person edited the draft] --> B[Save what the agent knew before]
    B --> S{Did a note already cover it?}
    S -- Yes, not found --> F1[Fix the search]
    S -- Yes, not used --> F2[Fix the job instructions]
    S -- No --> I[Compare the draft, the edit and the numbers]
    I --> E[Save the event, with dates]
    E --> W{Do we know why?}
    W -- No --> H[Ask one question]
    H --> W
    W -- Yes --> J[Write the choice, linked to the event]
    J --> C{What did we miss?}
    C -- Something important --> I
    C -- Nothing that changes the note --> A[Answer the same questions again]
    A --> T[Compare before and after]
```

| | |
|---|---|
| **Notes made, in order** | Event → choice |
| **How before and after are tied** | The same five questions. Each better answer names the note that caused it |
| **How we measure it** | The old note against the new one, on cases nobody has seen |

## Scenario 3. "Here is a new table"

**The question:** can we trust a total from it?

```mermaid
flowchart TD
    Q[A new table arrives] --> R[What does one row mean?]
    R --> K[Which columns point to one row?]
    K --> T[Table note]
    T --> J{Does it join to a table we know?}
    J -- Yes --> C[Find the join condition]
    C --> V{Same total before and after?}
    V -- No, too high --> D[A row matches twice. Add the dates]
    D --> V
    V -- No, too low --> L[Some rows match nothing. List them]
    L --> V
    V -- Yes --> N[Join note]
    J -- No --> M[Write that it stands alone]
    N --> X[Which metrics can now use it?]
```

**Real example in this repo:** [spending](../brain/sample-company/notes/knowledge/spending-by-team.md) joined to [team owners](../brain/sample-company/notes/knowledge/team-list.md). Match on the team only, and the total is $512M. Match on the team **and** the date, and it is the correct $406M. See [the join note](../brain/sample-company/notes/knowledge/spending-to-team-owner.md).

## Scenario 4. "Did it happen as we expected?"

**The question:** is the expectation met, missed or still open?

```mermaid
flowchart TD
    D[The date arrives] --> E[Open the expectation]
    E --> A{Is it the same group,<br/>period and meaning?}
    A -- No --> O[Leave it open]
    A -- Yes --> R{What do we have?}
    R -- A new forecast --> F[Say: back in the forecast.<br/>Wait for the real result]
    R -- The real result --> H{Did it happen?}
    H -- Yes --> M[Mark it met]
    H -- No --> X[Mark it missed]
    X --> U[Was our understanding wrong?]
    U --> G[Check every note that used it]
```

| | |
|---|---|
| **Notes used, in order** | Expectation → understanding → metric |
| **Real example** | [Customers expected back](../brain/sample-company/notes/memory/shop-customers-expected-back.md), due on 29 January 2027 |
| **What we may learn** | If it is missed, [why Shop is lower](../brain/sample-company/notes/memory/why-shop-is-lower.md) may be wrong too |

## Scenario 5. "Is this really a saving?"

**The question:** can leaders count on this money next quarter?

```mermaid
flowchart TD
    Q[The draft says: better efficiency] --> S[Steps: explain a change in profit]
    S --> M[Metric: gross profit. Do the totals tie?]
    M --> B[Business: did a date move?]
    B --> E[Event: service starts in April]
    E --> J[Choice: when is it a saving?]
    J --> K{How much is proven?}
    K --> P[$350M is timing]
    K --> W[$150M: open a watch]
    W --> H[Ask the cost owner]
    H -- answer arrives --> K
```

**Notes used, in order:** steps → metric → business → event → choice → watch.

## Scenario 6. "Something changed"

**The question:** which notes can we no longer trust?

```mermaid
flowchart TD
    C[A table, rule or date changed] --> N[Find the note about it]
    N --> G[Look at the map:<br/>what depends on it?]
    G --> L[Check each of those notes]
    L --> R{Still right?}
    R -- Yes --> D[Set a new check date]
    R -- Narrower now --> S[Say where it no longer applies]
    R -- No --> V[Write a new version.<br/>Keep the old one]
    V --> G2[Check what depends on that one]
```

The [map](../brain/sample-company/notes/graph.md) has a table with the title "If this changes, look again at these". It answers the second step.

## Scenario 7. "It is due in an hour, and we don't know"

**The question:** do we learn now, or deliver now?

```mermaid
flowchart TD
    Q[Unknown word or number, deadline close] --> L[One quick look in the files]
    L --> F{Found proof?}
    F -- Yes --> U[Use it in this draft only]
    F -- No --> S[Say what is not known]
    U --> D[Deliver on time]
    S --> D
    D --> R[Open a learning run afterwards]
```

Delivering comes first. Nothing found in a hurry becomes a rule.

## Scenario 8. "We learned it, but not all of it"

**The question:** is it safe to use a lesson that is not complete?

```mermaid
flowchart TD
    A[After-learning answers] --> C{Which level did we reach?}
    C -- 1 or 2: see, understand --> E[Save only a fact or an event]
    C -- 3: explain --> H[Ask: when would it be different?]
    C -- 4: tell apart --> N[Propose a narrow note]
    C -- 5: reuse, tested --> R[Ready for approval]
    H --> M[Add the gap to the coverage map]
    N --> M
    M --> T{Can we fill the gap now?}
    T -- Yes --> L[Learn that part again]
    T -- Needs a person --> P[Ask one question]
    T -- Needs a new case --> W[Wait, and watch for it]
    L --> A
```

**Real example:** [the coverage map of LR-042](../brain/sample-company/learning-runs/LR-042/coverage.md). It reached level 3, with one part still open.

## Scenario 9. "Someone edited the skill"

**The question:** does the skill still do what we built it for?

```mermaid
flowchart TD
    E[The skill changes] --> F[The tool sees a new fingerprint]
    F --> K[Go through section 5<br/>of the review checklist]
    K --> M{Is every question still asked?}
    M -- No --> B[Put it back, or say where it is now]
    M -- Yes --> P[Run old examples with both versions]
    B --> K
    P --> W{Did anything get worse?}
    W -- Yes --> B
    W -- No --> S[Save the new fingerprint]
```

This is the check on the skill **itself**. See section 5 of [the review checklist](../skill/checklist/learning-skill-checklist.md).

---

## All scenarios side by side

| Scenario | Starts with | Kinds used or made | Ends with |
|---|---|---|---|
| 1. Write the note | A request or a date | choice, metric, steps | A draft |
| 2. Learn from an edit | A reviewed version | event, choice | A proposal |
| 3. New table | A file | table, join, metric | A total you can trust |
| 4. Expectation is due | A date | expectation, understanding | Met, missed or still open |
| 5. Is it a saving? | A claim | steps, metric, business, event, choice, watch | Safer wording |
| 6. Something changed | A changed note | any | Notes that were checked again |
| 7. Deadline | A gap | none | A careful draft, and a run for later |
| 8. Not complete | Weak answers | any | A narrower note, or more learning |
| 9. The skill changed | An edit to the skill | none | A skill that was checked |

Next: check your own setup with the [checklists](../skill/checklist/README.md).
