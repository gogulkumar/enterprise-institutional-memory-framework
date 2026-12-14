# The map

<!-- Built by code/tools/brain.py index. Do not edit by hand. -->

How the notes connect. Read an arrow as a sentence: "this note **uses** that note".
The words on the arrows are explained in [the types of learning](../../../skill/references/types-of-learning.md).

```mermaid
flowchart LR
    subgraph knowledge
        n0["Spending on equipment becomes cost later<br/><i>business</i>"]
        n1["Operating margin<br/><i>metric</i>"]
        n2["The three parts of Alphabet<br/><i>entity</i>"]
        n3["The quarterly results table<br/><i>table</i>"]
        n4["From the press release to a sentence<br/><i>lineage</i>"]
        n5["Traffic acquisition costs<br/><i>term</i>"]
    end
    subgraph memory
        n6["Cloud demand is larger than supply<br/><i>understanding</i>"]
        n7["How fast is depreciation growing?<br/><i>watch</i>"]
        n8["Spending on equipment in 2025<br/><i>expectation</i>"]
        n9["Spending on equipment in 2026<br/><i>expectation</i>"]
        n10["The $3.5B EU fine, Q3 2025<br/><i>event</i>"]
        n11["A $1.4B legal charge, Q2 2025<br/><i>event</i>"]
        n12["Gains on shares lifted net income in 2025<br/><i>event</i>"]
        n13["The $2.1B Waymo pay charge, Q4 2025<br/><i>event</i>"]
        n14["YouTube growth slows after an election year<br/><i>expectation</i>"]
    end
    subgraph playbooks
        n15["Review a quarter<br/><i>steps</i>"]
    end
    subgraph judgment
        n16["Which profit shows how the business did<br/><i>choice</i>"]
    end
    n0 -->|explains| n1
    n1 -->|uses| n3
    n3 -->|uses| n2
    n4 -->|uses| n3
    n6 -->|uses| n0
    n7 -->|watches| n1
    n7 -->|uses| n0
    n8 -->|watches| n0
    n9 -->|watches| n0
    n9 -->|learned from| n8
    n10 -->|explains| n1
    n10 -->|uses| n2
    n11 -->|explains| n1
    n12 -->|uses| n1
    n13 -->|explains| n1
    n13 -->|uses| n2
    n14 -->|watches| n3
    n15 -->|checks| n3
    n15 -->|checks| n1
    n15 -->|uses| n16
    n15 -->|uses| n6
    n16 -->|learned from| n12
    n16 -->|uses| n1
```

## If this changes, look again at these

| If this changes | Look again at | Because |
|---|---|---|
| [Spending on equipment becomes cost later](knowledge/equipment-becomes-cost.md) | [Cloud demand is larger than supply](memory/cloud-supply.md) | new equipment is what adds supply |
| [Spending on equipment becomes cost later](knowledge/equipment-becomes-cost.md) | [How fast is depreciation growing?](memory/depreciation-speed.md) | explains why it grows |
| [Spending on equipment becomes cost later](knowledge/equipment-becomes-cost.md) | [Spending on equipment in 2025](memory/equipment-spending-2025.md) | how much was spent |
| [Spending on equipment becomes cost later](knowledge/equipment-becomes-cost.md) | [Spending on equipment in 2026](memory/equipment-spending-2026.md) | how much is spent |
| [Operating margin](knowledge/operating-margin.md) | [Spending on equipment becomes cost later](knowledge/equipment-becomes-cost.md) | more depreciation lowers the margin |
| [Operating margin](knowledge/operating-margin.md) | [How fast is depreciation growing?](memory/depreciation-speed.md) | faster depreciation lowers the margin |
| [Operating margin](knowledge/operating-margin.md) | [The $3.5B EU fine, Q3 2025](memory/eu-fine-2025-q3.md) | it turned a rise into a fall |
| [Operating margin](knowledge/operating-margin.md) | [A $1.4B legal charge, Q2 2025](memory/legal-charge-2025-q2.md) | it kept the margin almost flat |
| [Operating margin](knowledge/operating-margin.md) | [Gains on shares lifted net income in 2025](memory/share-gains-2025.md) | operating income leaves these gains out |
| [Operating margin](knowledge/operating-margin.md) | [The $2.1B Waymo pay charge, Q4 2025](memory/waymo-pay-charge-2025-q4.md) | it turned a rise into a fall |
| [Operating margin](knowledge/operating-margin.md) | [Review a quarter](playbooks/review-a-quarter.md) | step 3 looks for one-time items |
| [Operating margin](knowledge/operating-margin.md) | [Which profit shows how the business did](judgment/which-profit-to-use.md) | this is the number to lead with |
| [The three parts of Alphabet](knowledge/parts-of-alphabet.md) | [The quarterly results table](knowledge/quarterly-results.md) | the columns follow the three parts of the business |
| [The three parts of Alphabet](knowledge/parts-of-alphabet.md) | [The $3.5B EU fine, Q3 2025](memory/eu-fine-2025-q3.md) | the whole fine sits in Google Services |
| [The three parts of Alphabet](knowledge/parts-of-alphabet.md) | [The $2.1B Waymo pay charge, Q4 2025](memory/waymo-pay-charge-2025-q4.md) | it made the loss in Other Bets larger |
| [The quarterly results table](knowledge/quarterly-results.md) | [Operating margin](knowledge/operating-margin.md) | both numbers come from this table |
| [The quarterly results table](knowledge/quarterly-results.md) | [From the press release to a sentence](knowledge/release-to-sentence.md) | the table is the second step |
| [The quarterly results table](knowledge/quarterly-results.md) | [YouTube growth slows after an election year](memory/youtube-after-elections.md) | the column youtube_ads |
| [The quarterly results table](knowledge/quarterly-results.md) | [Review a quarter](playbooks/review-a-quarter.md) | step 1 ties the totals |
| [Cloud demand is larger than supply](memory/cloud-supply.md) | [Review a quarter](playbooks/review-a-quarter.md) | an open story to check each time |
| [Spending on equipment in 2025](memory/equipment-spending-2025.md) | [Spending on equipment in 2026](memory/equipment-spending-2026.md) | last year's plan went up twice |
| [Gains on shares lifted net income in 2025](memory/share-gains-2025.md) | [Which profit shows how the business did](judgment/which-profit-to-use.md) | three calls explained net income with gains on shares |
| [Which profit shows how the business did](judgment/which-profit-to-use.md) | [Review a quarter](playbooks/review-a-quarter.md) | for step 4 |

## Who each note helps

| Note | Kind | Helps | Checked by a person | Check again on |
|---|---|---|---|---|
| [Spending on equipment becomes cost later](knowledge/equipment-becomes-cost.md) | business | The finance team | **Not yet** | 2027-12-14 |
| [Operating margin](knowledge/operating-margin.md) | metric | The finance team | **Not yet** | 2027-12-14 |
| [The three parts of Alphabet](knowledge/parts-of-alphabet.md) | entity | The finance team | **Not yet** | 2027-02-15 |
| [The quarterly results table](knowledge/quarterly-results.md) | table | The finance team | **Not yet** | 2027-02-15 |
| [From the press release to a sentence](knowledge/release-to-sentence.md) | lineage | The finance team | **Not yet** | 2027-02-15 |
| [Traffic acquisition costs](knowledge/traffic-costs.md) | term | The finance team | **Not yet** | 2027-12-14 |
| [Cloud demand is larger than supply](memory/cloud-supply.md) | understanding | The finance team | **Not yet** | 2027-02-15 |
| [How fast is depreciation growing?](memory/depreciation-speed.md) | watch | The finance team | **Not yet** | 2027-02-15 |
| [Spending on equipment in 2025](memory/equipment-spending-2025.md) | expectation | The finance team | **Not yet** | 2027-02-15 |
| [Spending on equipment in 2026](memory/equipment-spending-2026.md) | expectation | The finance team | **Not yet** | 2027-02-15 |
| [The $3.5B EU fine, Q3 2025](memory/eu-fine-2025-q3.md) | event | The finance team | **Not yet** | 2027-02-15 |
| [A $1.4B legal charge, Q2 2025](memory/legal-charge-2025-q2.md) | event | The finance team | **Not yet** | 2027-02-15 |
| [Gains on shares lifted net income in 2025](memory/share-gains-2025.md) | event | The finance team | **Not yet** | 2027-02-15 |
| [The $2.1B Waymo pay charge, Q4 2025](memory/waymo-pay-charge-2025-q4.md) | event | The finance team | **Not yet** | 2027-02-15 |
| [YouTube growth slows after an election year](memory/youtube-after-elections.md) | expectation | The finance team | **Not yet** | 2027-02-15 |
| [Review a quarter](playbooks/review-a-quarter.md) | steps | The finance team | **Not yet** | 2027-12-14 |
| [Which profit shows how the business did](judgment/which-profit-to-use.md) | choice | The finance team | **Not yet** | 2027-02-15 |

**Not connected to anything yet:** [Traffic acquisition costs](knowledge/traffic-costs.md). Ask if each one is useful, or what it belongs with.
