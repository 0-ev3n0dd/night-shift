# Paper Trail | 50-run balance assessment

**The closest entry usually solved the approach. The return took most of the mission and often followed the same corridors.** In 11 of 13 completed comparisons without a rescue or an identical starting plan, the return paths overlapped by at least 90%. Collecting the supervisor changed that pattern. Three of the four successful rescues shared less than half their return path with the direct run.

[Run log · CSV](runs.csv) · [Test method and definitions](method.md) · [Route viewer](index.html)

Open `docs/step63/index.html` from the checkout to play back both routes, scrub time and compare room sequences. The map below shows pair 04. Starting at West Transfer added 37.63 seconds to the mission and left the route home almost unchanged.

![Direct and West Transfer approaches converge at Blending and follow the same route to Distribution](comparison.png)

## What was tested

The [Step 62 release](https://github.com/0-ev3n0dd/night-shift/commit/3924763b60d608334eb37e55e120cbf4f5208161) ran in Chromium for **25 matched pairs** on Operator difficulty. A scripted player used the MX-4 patrol kit. Each pair shared its initial case, exit, access restrictions, roster and weather. The script navigated using the game grid, fought visible guards, operated doors and completed timed interactions. It had precise aim, map knowledge and no human hesitation. It also got stuck in places a human might navigate easily.

The runs used all nine entries, 25 of 35 possible case origins and six assigned extraction markers. The player entered 85 named rooms across 18 of 19 buildings. Gate 01 saw no player visit. Distribution and Export east accounted for 14 of the 25 exit assignments. The game draws from the three farthest exits for each origin. This sample cannot establish long-term exit probabilities.

| Result | Direct | Alternative | All |
|---|---:|---:|---:|
| Extractions | 22 / 25 | 21 / 25 | 43 / 50 |
| Operator deaths | 0 | 3 | 3 |
| Driver stalls | 3 | 1 | 4 |
| Median successful finish | 66.8 s | 91.3 s | 73.0 s |
| Median time to case on wins | 10.0 s | 27.2 s | 13.8 s |
| Median return on wins | 51.7 s | 57.8 s | 55.6 s |
| S ranks | 22 | 21 | 43 |
| Ghost clears | 2 | 0 | 2 |

Each time is a separate median. No attempt reached the 270-second test cap. The four stalls remain in the denominator. All four ended 54–72 map units from a door center after six navigation retries. Recheck Vault (02), Clearance (13), Security (16) and Permits (19) by hand before attributing these to collision or access bugs. The paired player extracted in all four cases.

## Which choices mattered

Each row compares five alternative runs against the same five direct starts. Time changes use only pairs that finished both ways with an actual change of plan. The sample sizes are small.

| Change | Alternative wins | Median added time | What happened |
|---|---:|---:|---|
| Always start at West Transfer | 5 / 5 | 47.4 s (3 pairs) | The closest entry won all three timed comparisons. West Transfer was already closest in Admin, where both runs matched exactly. The direct Customs run stalled. |
| Cut D1 first | 5 / 5 | 15.3 s (5) | All five cuts drew a maintenance response. None was restored before extraction. Only two corresponding direct runs armed the tag, so the detour often bought little protection against it. |
| Defend the start for 110 s | 3 / 5 | 119.9 s (2) | The players at Receiving and Warehouse B died before the wait ended. All three survivors encountered a completed shift change, inspector visit and relocated case. One direct run stalled. |
| Walk indoors | 4 / 5 | 5.9 s (3) | All three completed comparisons returned along the same corridor within measurement tolerance. Detection came later in Cables and earlier in Bonded and Quarantine. |
| Rescue the supervisor after pickup | 4 / 5 | 18.5 s (4) | All five freed the hostage. Four escorted them out for 20 extra conduct points. The Gate 02 player died in Bulk Freight. The median successful return overlap was 43.5%. |

**The best example is Rail Depot, pair 22.** The direct player fired no shots and earned Ghost in 48.47 seconds. The rescue player picked up the case at the same 11.23-second mark, diverted to Pump Room, fired 17 shots, set off the tag and extracted with the supervisor in 118.37 seconds. The two runs received the same rank.

## Where the simulation showed up

- **Schedules.** The direct player recovered 24 cases, 21 before the earliest dispatch check at 18 seconds. No direct run saw a case transfer, completed handover or inspector arrival. Only the waiting group saw those events. In pair 14 a courier moved the case from Cold Desk to Chillers and a handover finished at 105.8 seconds. The delayed player collected the case there at 128.33 seconds.
- **Freight.** Fourteen runs saw a truck dock. Five saw both a priority assignment and a docking. No temporary freight lock engaged. Security can recall trucks and veto freight locks. This sample does not isolate the cause of each missed opportunity.
- **Security.** Guards or cameras spotted the player in 47 runs. The tag armed in 31 and sounded in 29. Across 165 chirps, two coincided with a fresh investigation at the end of the tick. The alarm did not give guards a live fix.
- **Hearing audit.** Eight diagnostic replays of tagged runs from pairs 04, 07, 19, 20 and 22 matched their recorded rows. Of 54 chirps, only five had an available guard within 330 map units. Three reached a guard after acoustic attenuation. One guard already held a squad role, one received a fresh clue while investigating and one patrol began investigating. These replays are a targeted check, excluded from the 50-run total.
- **Rain and workers.** The player moved under measurable rain masking in 39 runs. In 14, an ordinary worker came within 100 units. In Consolidation the driver withheld fire for six ticks because someone protected was in the firing line. There were no conduct violations or optional worker extractions. The player did not plan around rain or proactively escort workers, so their tactical value remains an open question.
- **Scoring.** All 43 wins earned S. Thirty-six ended at full health. The slowest win took 185.8 seconds and the lowest winning health was 66. Both cleared the existing thresholds of 270 seconds and 60 HP. Ghost and conduct distinguished runs that rank treated alike.

## Recommended next test

1. **Test mission timing first.** Compare the current schedule with staggered initial shift states. Keep the briefing accurate. Count transfers, handovers, freight diversions and actual route changes on the same direct starts. Preserve a viable early interception.
2. **Check return pressure on foot.** Start with Rail Depot and Tool Cage. Observe patrols in the corridors the case carrier actually crosses. The audit gives little reason to raise global hearing range or reveal extraction to the squad.
3. **Calibrate rank with human runs.** Include quiet clears, rescues and messy escapes. Record finish time, health and conduct. The automated results establish a scoring ceiling for this player and do not justify increasing enemy damage.

No gameplay or save behavior changed during this assessment.
