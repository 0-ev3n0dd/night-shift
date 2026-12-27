# Paper Trail · Phase 11

**Steps 126–133** cover one operation from the mission table to the next career chapter. This is the review build in [PR #107](https://github.com/0-ev3n0dd/night-shift/pull/107). The deployed Step 125 game predates this slice.

## Follow the shipment

Choose **Mission Select → Paper Trail**. The [waybill](briefing.png) gives the original room, exit, shift and earliest dispatch. The shipment seal follows the case to the [debrief](receipt.png). These screenshots show a staged recovery on Operator 02.

| Decision | What changes |
| --- | --- |
| Recover now or wait | A courier can lift the case, deliver it or drop it. Look for the torn seal at the inspection bay. Hold F to collect the case. Interrupt the lift and it stays there. |
| Release Vale at H | Vale may mark a planned destination with **?**. Reading a transfer order still requires finding it. A confirmed tag fix supersedes both. A waiting escort can call attention to her position. |
| Carry an armed case | Two consecutive direct chirps can lead a listener a short distance down the aisle. A missed chirp, vent-only sound or outage breaks that chain. The sleeve and Security override end the alarm. |
| Leave through X | The reader lights fill during the hold. Bring Vale inside while she is following. She can leave before the operator. If she is still waiting elsewhere, the prompt warns that she will be left behind. |
| Check the outcome | Compare the receipt to the waybill. On replay, press Tab to inspect the route. Courier transfers and witness events retain their time and place. Rescuing Vale can carry a lead into Short Fuse. |
| Try again | **Retry Same Shift** keeps the job, selected entry, courier schedule, candidate destinations and rain. **Replan Mission** also lets you change entry and kit. Guards reroll. Existing career costs and injuries apply. **All Missions** releases the old campaign plan. Numbered contracts stay fixed. |

## A quiet alternative

In the 50 standard runs, every route drew attention. Could a player finish unseen on the same map? We picked a layout with a late detection and tried a return entirely along the service roads. Both drivers took the case in Weigh In at 12 seconds. They used the same initial roster, kit, weather, cameras, locks, entrance and exit. The second driver withheld fire. Ordinary movement, collisions, patrols, hearing and detection remained active.

| Scenario 63083 | Finish | First detection | Shots | Rank |
| --- | ---: | ---: | ---: | --- |
| [Direct](direct.json) | 67.33 s | 58.80 s | 6 | A |
| [Service roads](apron.json) | 71.47 s | Unseen | 0 | S |

The longer route cost **4.14 seconds**. It earned Ghost. The pair demonstrates feasibility on one selected shift and is separate from the balance sample. Load the two linked JSON files together in [the local viewer](../../playtest.html) and choose **Compare return paths**.

![Two returns from Weigh In. The teal path cuts through buildings. The dashed gold path follows the roads to Cold Dock.](return.png)

## Regression sample

The [50-run CSV](paper.csv) matches [Step 121](../step121/paper.csv) byte for byte, including the four losses. Each pair used one starting fingerprint, Operator difficulty, the issued kit and a 30 Hz simulation. The driver has access to navigation data and reacts faster than a typical player.

| Approach | Extracted | Median successful time | S ranks |
| --- | ---: | ---: | ---: |
| Direct | 25/25 | 62.07 s | 0 |
| West Transfer | 4/5 | 98.82 s | 0 |
| Power cut | 4/5 | 73.90 s | 0 |
| Wait 110 seconds | 4/5 | 177.69 s | 0 |
| Walk indoors | 5/5 | 83.53 s | 0 |
| Rescue | 4/5 | 108.80 s | 4 |

**46/50 extracted**, 38 ended at full health and none recorded a conduct violation. Only three routes included a courier pickup. The sample cannot establish how often people will encounter the new prediction behavior. The focused pursuit test checks it directly. No rank thresholds or enemy detection settings changed.

## Reproduce

The packed game SHA-256 is `0e889443bb78449ca6e69316485e67cf523643d5c03ad7efd35c507c92f65699`. From the repo root, use the usual draft workflow, Python Playwright and Chromium.

```sh
node dev.mjs check --packed
for suite in waybill custody witness pursuit handoff receipt retry playtest replay_route materials integration cross_system
do
  python "tests/$suite.py" || exit 1
done
python tests/replayability.py ../paper-runs --jobs 3
python tests/export_balance.py ../paper-runs/runs.json ../paper-runs/paper.csv
cmp docs/step121/paper.csv ../paper-runs/paper.csv
python tests/paper_routes.py ../paper-examples
```

The playtest reader now accepts the 101-room port and earlier 98-room reports. Comparing different floor plans flags the mismatch and disables the overlay. Reports stay local. The two example files above were produced by the test driver with no human feedback.

The worker and fallback painters matched on the ground and 42 scene, camera, hub and range frames. The short Step 125 comparison matched simulation state across yard, rain, night vision and firefight scenes. Software Chromium timings do not predict desktop GPU performance. All four desktop archives were built and checked for matching game bytes. The Linux launcher ran in server mode and passed the save transfer and contract deployment checks.

## Human playtest checklist

Use **Start Playtest** in the local viewer. Save each report before leaving the debrief. Repeat the plan, keeping kit, entry and difficulty fixed. Change one decision per pair. Try reversing the order on a fresh plan.

- [ ] A first-time player can identify the original site, exit and earliest transfer without help.
- [ ] Check standing and crouched pickups at a wall and behind low cover. Interrupt one. Watch both wrists and look for duplicate or hidden cases.
- [ ] Wait for a courier. Compare a tip from Vale, a transfer order and a live tag. Check whether each source feels distinct.
- [ ] Try carrying an armed case in rain and after a blackout. Listen for the reader, the catches and the alarm separately.
- [ ] Ask Vale to wait just outside X, then recall her. Check the warning, arrival and rescue outcome. Repeat with a solo extraction.
- [ ] Compare the debrief and replay to what happened. Check the campaign lead on the next briefing.
- [ ] Retry after a loss, change the entrance and then roll a fresh campaign plan. Note unexpected changes.
- [ ] Record the slowest frame during rain and combat on an accelerated desktop. Test native launch and save transfer on Windows and macOS and browser selection on Linux.

These checks remain open. Keep human observations separate from the automated trials before tuning difficulty or expanding the slice.
