# The map

<!-- Built by code/tools/brain.py index. Do not edit by hand. -->

How the notes connect. Read an arrow as a sentence: "this note **uses** that note".
The words on the arrows are explained in [the types of learning](../../../skill/references/types-of-learning.md).

```mermaid
flowchart LR
    subgraph knowledge
        n0["Forecast, revision and actual<br/><i>term</i>"]
        n1["How gross profit works<br/><i>metric</i>"]
        n2["Revenue by business line<br/><i>metric</i>"]
        n3["Spending by team<br/><i>table</i>"]
        n4["Spending limit and cushion<br/><i>metric</i>"]
        n5["Joining spending to team owners<br/><i>join</i>"]
        n6["Earlier start dates pull cost forward<br/><i>business</i>"]
        n7["Team list<br/><i>table</i>"]
        n8["Which source wins<br/><i>convention</i>"]
    end
    subgraph memory
        n9["Hiring dates moved earlier, Q4 2026<br/><i>event</i>"]
        n10["A service start moved to April 2027<br/><i>event</i>"]
        n11["A group of shop customers is expected back<br/><i>expectation</i>"]
        n12["What explains the other $150M?<br/><i>watch</i>"]
        n13["Why the Shop forecast is lower<br/><i>understanding</i>"]
    end
    subgraph playbooks
        n14["Check dates and offsets<br/><i>steps</i>"]
        n15["Explain a change in profit<br/><i>steps</i>"]
    end
    subgraph judgment
        n16["When a cost drop is a real saving<br/><i>choice</i>"]
        n17["Choosing the headline<br/><i>choice</i>"]
        n18["When to stop and what to leave open<br/><i>choice</i>"]
    end
    n1 -->|uses| n2
    n3 -->|uses| n0
    n4 -->|uses| n0
    n5 -->|joins| n3
    n5 -->|joins| n7
    n6 -->|explains| n4
    n6 -->|explains| n1
    n9 -->|explains| n4
    n9 -->|uses| n6
    n10 -->|uses| n6
    n10 -->|explains| n1
    n11 -->|watches| n2
    n11 -->|learned from| n13
    n11 -->|uses| n0
    n12 -->|watches| n1
    n12 -->|uses| n10
    n13 -->|explains| n2
    n14 -->|checks| n4
    n14 -->|uses| n6
    n14 -->|uses| n8
    n15 -->|checks| n1
    n15 -->|checks| n2
    n15 -->|uses| n16
    n15 -->|uses| n8
    n16 -->|uses| n6
    n17 -->|uses| n0
```

## If this changes, look again at these

| If this changes | Look again at | Because |
|---|---|---|
| [Forecast, revision and actual](knowledge/forecast-words.md) | [Spending by team](knowledge/spending-by-team.md) | every row is a forecast, not a result |
| [Forecast, revision and actual](knowledge/forecast-words.md) | [Spending limit and cushion](knowledge/spending-limit.md) | the cushion compares a limit with a forecast |
| [Forecast, revision and actual](knowledge/forecast-words.md) | [A group of shop customers is expected back](memory/shop-customers-expected-back.md) | being back in a forecast is not the same as real revenue |
| [Forecast, revision and actual](knowledge/forecast-words.md) | [Choosing the headline](judgment/choosing-the-headline.md) | the headline describes a forecast, not a result |
| [How gross profit works](knowledge/gross-profit.md) | [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | a later start lifts profit for one quarter only |
| [How gross profit works](knowledge/gross-profit.md) | [A service start moved to April 2027](memory/service-start-moved-2027-q1.md) | this is $350M of the $500M rise |
| [How gross profit works](knowledge/gross-profit.md) | [What explains the other $150M?](memory/unexplained-150m.md) | the reason decides if the higher profit will last |
| [How gross profit works](knowledge/gross-profit.md) | [Explain a change in profit](playbooks/explain-a-profit-change.md) | step 1 ties the totals |
| [Revenue by business line](knowledge/revenue-by-line.md) | [How gross profit works](knowledge/gross-profit.md) | revenue is the first half of the sum |
| [Revenue by business line](knowledge/revenue-by-line.md) | [A group of shop customers is expected back](memory/shop-customers-expected-back.md) | Shop revenue should rise when the group returns |
| [Revenue by business line](knowledge/revenue-by-line.md) | [Why the Shop forecast is lower](memory/why-shop-is-lower.md) | a possible reason for the lower Shop line |
| [Revenue by business line](knowledge/revenue-by-line.md) | [Explain a change in profit](playbooks/explain-a-profit-change.md) | step 2 looks under a flat total |
| [Spending by team](knowledge/spending-by-team.md) | [Joining spending to team owners](knowledge/spending-to-team-owner.md) | the money |
| [Spending limit and cushion](knowledge/spending-limit.md) | [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | a date change can use up the cushion |
| [Spending limit and cushion](knowledge/spending-limit.md) | [Hiring dates moved earlier, Q4 2026](memory/hiring-dates-moved-2026-q4.md) | this is why the cushion was used up |
| [Spending limit and cushion](knowledge/spending-limit.md) | [Check dates and offsets](playbooks/check-dates-and-offsets.md) | step 4 compares the change with the limit |
| [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | [Hiring dates moved earlier, Q4 2026](memory/hiring-dates-moved-2026-q4.md) | the cost moved because dates moved |
| [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | [A service start moved to April 2027](memory/service-start-moved-2027-q1.md) | the cost moved because a date moved |
| [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | [Check dates and offsets](playbooks/check-dates-and-offsets.md) | step 2 looks for a moved date |
| [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | [When a cost drop is a real saving](judgment/calling-it-a-saving.md) | explains why a moved date looks like a saving |
| [Team list](knowledge/team-list.md) | [Joining spending to team owners](knowledge/spending-to-team-owner.md) | the owner |
| [Which source wins](knowledge/which-source-wins.md) | [Check dates and offsets](playbooks/check-dates-and-offsets.md) | for when the plan and the table disagree |
| [Which source wins](knowledge/which-source-wins.md) | [Explain a change in profit](playbooks/explain-a-profit-change.md) | for when two sources disagree |
| [A service start moved to April 2027](memory/service-start-moved-2027-q1.md) | [What explains the other $150M?](memory/unexplained-150m.md) | that event explains the other $350M |
| [Why the Shop forecast is lower](memory/why-shop-is-lower.md) | [A group of shop customers is expected back](memory/shop-customers-expected-back.md) | we expect a return because we think it is only a delay |
| [When a cost drop is a real saving](judgment/calling-it-a-saving.md) | [Explain a change in profit](playbooks/explain-a-profit-change.md) | for the words you may use at the end |

## Who each note helps

| Note | Kind | Helps | Checked by a person | Check again on |
|---|---|---|---|---|
| [Forecast, revision and actual](knowledge/forecast-words.md) | term | The whole company | Yes | 2027-10-05 |
| [How gross profit works](knowledge/gross-profit.md) | metric | The whole company | Yes | 2027-10-05 |
| [Revenue by business line](knowledge/revenue-by-line.md) | metric | The whole company | Yes | 2027-10-05 |
| [Spending by team](knowledge/spending-by-team.md) | table | The finance team | Yes | 2027-06-30 |
| [Spending limit and cushion](knowledge/spending-limit.md) | metric | The whole company | Yes | 2027-10-05 |
| [Joining spending to team owners](knowledge/spending-to-team-owner.md) | join | The finance team | Yes | 2027-06-30 |
| [Earlier start dates pull cost forward](knowledge/start-dates-move-cost.md) | business | The whole company | Yes | 2027-10-05 |
| [Team list](knowledge/team-list.md) | table | The finance team | Yes | 2027-06-30 |
| [Which source wins](knowledge/which-source-wins.md) | convention | The whole company | Yes | 2027-10-05 |
| [Hiring dates moved earlier, Q4 2026](memory/hiring-dates-moved-2026-q4.md) | event | weekly-commentary | Yes | 2027-01-31 |
| [A service start moved to April 2027](memory/service-start-moved-2027-q1.md) | event | draft-challenge | Yes | 2027-04-30 |
| [A group of shop customers is expected back](memory/shop-customers-expected-back.md) | expectation | draft-challenge | Yes | 2027-01-29 |
| [What explains the other $150M?](memory/unexplained-150m.md) | watch | draft-challenge | Yes | 2027-01-08 |
| [Why the Shop forecast is lower](memory/why-shop-is-lower.md) | understanding | draft-challenge | Yes | 2027-01-29 |
| [Check dates and offsets](playbooks/check-dates-and-offsets.md) | steps | The finance team | Yes | 2027-10-05 |
| [Explain a change in profit](playbooks/explain-a-profit-change.md) | steps | draft-challenge | Yes | 2027-10-05 |
| [When a cost drop is a real saving](judgment/calling-it-a-saving.md) | choice | The finance team | Yes | 2027-10-05 |
| [Choosing the headline](judgment/choosing-the-headline.md) | choice | weekly-commentary | Yes | 2027-10-05 |
| [When to stop and what to leave open](judgment/when-to-stop.md) | choice | The whole company | Yes | 2027-10-05 |

**Not connected to anything yet:** [When to stop and what to leave open](judgment/when-to-stop.md). Ask if each one is useful, or what it belongs with.
