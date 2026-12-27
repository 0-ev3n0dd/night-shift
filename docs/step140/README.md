# Short Fuse · Phase 11

Steps 134–140 take the second operation from the mission table through extraction and into Open Channel. [Paper Trail](../step133/README.md) is deployed. [Short Fuse](https://github.com/0-ev3n0dd/night-shift/pull/108) is a separate review build.

## Play the pair

Choose **Mission Select → Short Fuse**. Operator 01 can jump straight in. To follow the story, complete Paper Trail with Operator 02 or 03.

| Moment | What to look for |
| --- | --- |
| [Briefing](briefing.png) | A is the archive. B carries the radio log. In chapter two, making B safe first preserves the log if you extract. |
| [Entry](planning.png) | Click a unit to plan the first stop. Mint marks the approach. Amber marks the timed leg. You can change your mind in the field. |
| [Reader](reader.png) | Hold F at either unit for 2.6 seconds. Tools halve that time. Releasing after the midpoint saves one stage on that unit. |
| [Clock](pressure.png) | The first completed unit starts 90 seconds. The optional override adds 30 seconds once, even during the crossing. Watch for the remaining room and warnings at 15 and 5 seconds. The rank target is separate. |
| [Debrief](report.png) | Go back to your entry. Check the order, completion times, margin and radio log. In replay, press Tab to check the event trail. |

After a loss, **Retry Same Pair** preserves the plan and entry. **Replan Mission** lets you change the entry and gear. **All Missions** clears a retried campaign plan. Contracts keep their assigned job. Guards can react differently and career costs still apply. Screenshots above show staged states in the packed browser game.

## Scripted routes

Two batches used all 13 layouts in both orders. Before running a batch, take the first seed for each layout starting at 65001 or 68001. Use the entry closest to A for both runs. This makes the starting state consistent within a pair and favors A on approach. Compare fingerprints for the sites, restrictions, cameras, squad, equipment, civilians and random state. The driver moves and fights in the live simulation at 30 Hz. It never moves the operator by writing coordinates or forces a hit.

| Batch | Extracted | Both safe | Combat losses | Driver stops |
| --- | ---: | ---: | ---: | ---: |
| [First](routes.csv) | 24/26 | 24 | 2 | 0 |
| [Replication](replication.csv) | 23/26 | 25 | 2 | 1 |
| Total | 47/52 | 49 | 4 | 1 |

Successful runs took a median 50.20 seconds. No run timed out. The 49 completed crossings had 48.03–77.77 seconds left. This is ample time for the direct automated route. Keep the timer and ranks unchanged until people have tried navigation, optional tasks and interruptions. B first extracted 25 times and A first 22. These results reflect the selected shifts and driver.

The two early losses were Staff Room first and Fabrication first. The other two came on the return from Warehouse B and Rail Depot. At seed 68067 the driver blocked door 56 with its own body and stopped after six replans.

**Three diagnostic runs stay out of the sample.** On seed 68067 the same driver backed away at 10.03 seconds and extracted at 50.37. On the two Staff Room first losses, the driver tried the optional job before either unit. Seed 65007 still ended in a loss. On seed 68002 it completed the timer override at 49.93 seconds and extracted at 162.57. With that follow-up, every layout has at least one completed run in each order.

## Compare a crossing

Open [the local viewer](../../playtest.html) in a checkout and load [A first](AB.json) and [B first](BA.json) together. Both are from West Transfer on seed 65006. The shorter return explains most of the 12.83-second difference. Toggle **Compare return paths** to align both runs at the second disarm.

| First stop | First safe | Second safe | Return | Total | Shots |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dispatch · A | 12.87 s | 33.30 s | 27.10 s | 60.40 s | 32 |
| Workshop · B | 21.27 s | 38.23 s | 9.34 s | 47.57 s | 16 |

The viewer uses event times rounded to hundredths. Subtracting exported timestamps may differ from the simulation by 0.01 seconds.

## Reproduce

Use Python with Playwright and Chromium on the path. Run from the project root. The two CSV commands write to scratch paths. The example command refreshes the two checked-in reports.

```sh
node dev.mjs check --packed
for check in charge_brief fuse_routes charge_devices charge_stages charge_clock charge_review
do
  python "tests/$check.py" || exit 1
done
python tests/charge_runs.py /tmp/first.csv
python tests/charge_runs.py /tmp/second.csv --base 68001
python tests/charge_followups.py
python tests/charge_example.py
```

The six focused checks cover 48 briefings, 260 paths, 96 pose combinations, interrupted holds at 30/60/120 Hz, real F key releases, audio buffers, extension races, six retry paths and both career outcomes. Another 22 suites covered progression, contracts, Paper Trail, operators, replay, performance reporting, menus, navigation, mission orders, the hub, materials, anatomy and audio. The viewer also passed four archived Step 95 comparisons, including compact layout, legacy and invalid input.

Packed game SHA-256 `ee00935736ef6d9b4d5b85907125df4916c0f3a0a182e139cee314c7d7aad58a`. The offline playtest archive opened the comparison and launched Short Fuse from the keyboard in Chromium. All four desktop archives contain that game. Linux server mode passed loopback, asset, second-launch, save transfer, reload, hub and contract checks.

## Human playtest checklist

- Compare both orders using **Repeat plan** in the playtest report. Keep entry and kit fixed. Record time spent finding the remaining room and returning to the entry.
- Release F on either side of the reader midpoint. Check standing, crouched and rotated poses, and try remapping interact.
- Try one run muted. Check the room and warnings in a firefight. Listen again with headphones from behind a door.
- Try the Staff Room crossing, the door by Fabrication and an override detour. Check the story handoff after a loss and after a win.
- Native Windows and macOS launch, automatic browser selection, accelerated GPU timing and human balance remain unverified. Desktop builds are unsigned.
