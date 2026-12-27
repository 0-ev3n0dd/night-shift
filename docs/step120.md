# Field contracts

The mission table carries one additional offer per operator. Highlight the gold row to see the location and terms, then use **Plan entry** as usual. A successful extraction opens the next contract. You can return to the table and retry an outstanding offer after defeat.

![Second Tide at the mission table](step120.png)

Offers rotate through recovery, disposal and interception. They vary the sites, locks, cameras, shift, assignments and bonus condition. You can still complete the job if you miss the bonus. Keep your conduct record clean to qualify.

| Condition | Career bonus |
| --- | ---: |
| Avoid detection | 240 CR |
| Complete both optional objectives | 200 CR |
| Fire at most 12 rounds | 180 CR |
| Finish under par | 160 CR |
| Extract with at least 80 HP | 140 CR |

Operator 01 tracks completions and bonuses without money. Operators 02 and 03 keep their usual pay, expenses and injury rules. Contracts leave story progress and campaign best times untouched. Retries keep the plan. Guards can react differently each time.

Run `python tests/dispatch.py` on the packed build. The test checks 60 generated plans, global randomness isolation, menu flow, failure, retry, awards, persistence and profile separation. It stages settlement conditions and does not play all 60 missions.
