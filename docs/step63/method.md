# How to reproduce the Paper Trail trials

Use the packed game from [3924763](https://github.com/0-ev3n0dd/night-shift/commit/3924763b60d608334eb37e55e120cbf4f5208161) with the Step 63 test scripts. The game and test scripts travel together on the assessment branch. The run set pins the game's SHA-256 in [trials.js](trials.js). The tests need Python 3, Playwright and Chromium on PATH. The recorded sample used Chromium 156 on Linux.

From the repository root, use a separate output folder to keep the recorded baseline intact.

```sh
python tests/replayability.py ../trials --jobs 4
python tests/replay_report.py ../trials/runs.json ../trials/report
cp docs/step63/index.html ../trials/report/
python tests/tag_audit.py ../trials 4 7 19 20 22
```

For one comparison use `python tests/replayability.py ../check --pair 4`. The runner accepts 30, 60 or 120 Hz. Keep both members at the same rate. The data here uses 30 Hz, a coarser simulation step than the normal 120 Hz browser substeps. Changing it can change movement, shots, reactions and the random sequence. This is a gameplay assessment, not a frame rate test.

## Sampling

- Five groups of five origin rooms span the port. The room list is in [the runner](../../tests/replayability.py). For each room, start at integer seed 63001 and take the first seed for which the game's shuffled site pool selects that origin. This samples by location, without rejecting any guards, exits or outcomes.
- Seed both random streams before briefing and clear the isolated browser's route history. The two members of a pair share their initial access restrictions, camera mounts, guard positions and traits, civilian positions, transfer options and weather. The export checks a fingerprint and the case, hostage and exit fields. Outcomes can diverge after the first action, including random draws for later events such as priority freight.
- Use the default MX-4 patrol kit and Operator difficulty. The direct player starts at the nearest marker by straight-line distance, heads for the displayed case marker and then the assigned exit. In the alternative, change the entry, visit D1 first, defend the start until 110 seconds, walk indoors, or attempt the rescue after pickup. Pair 01 is a repeatability check because West Transfer is already nearest. Exclude it from estimates of the effect of changing entrances.
- All ten deployments in a group share a test question. Do not compare unrelated groups as if they had the same rooms. A comparison of completion times includes only pairs that extracted twice. Medians of differences use the matched runs. A failed attempt never gets a fabricated finish time.

## What the player can do

[The driver](../../tests/replayability.js) calls the packed game's live update loop. It turns, moves, uses doors, shoots, reloads and performs contextual actions through the game's own functions. It never writes the player's coordinates, advances the clock without simulation, teleports a guard, guarantees hits or grants invulnerability. Combat, injuries, alarm calls, work schedules, task interruptions, escorts, weather and extraction continue throughout. Waiting players can defend themselves.

The player knows the navigation grid and door state. It can respond quickly to exposed guards within 440 map units, including alerted guards outside its forward view. It aims programmatically, checks for protected people in the firing line, and follows the armed case using the normal objective marker. The rescue policy knows the captive's position. It does not improvise, listen to audio or switch routes strategically to exploit rain. Audio and rendering are off. These advantages and limitations make the data useful for route comparisons and timing, not for estimating human win rates.

A stall ends the script after six navigation retries in the same leg. The script also stops at 270 seconds, the game's S-rank time threshold. The game itself allows longer play. A stall does not prove that a person cannot cross a particular doorway. The game awards S for winning under 270 seconds with at least 60 HP. Conduct and Ghost are separate.

## Reading the files

[The log](runs.csv) records one row per deployment. [The viewer](index.html) uses the local data in `trials.js`. Keep the three files together. Each trace is sampled every half-second with a final point at the stop. Connecting lines approximate the route around corners. Room sequences use the simulation tick.

- `time`, `pickup`, `contact`, `tagAt`, `cut`, `restored` and `released` are mission seconds. An empty timestamp means the event did not happen. `contact` is the first confirmed visual detection. `tagAt` is the first time a report armed the case tag.
- `distance`, `yard` and `rainTravel` are game units. `rain` counts seconds with local rain masking above 0.2. `guardChecks` counts seconds with at least one overdue check-in. `escortWait` counts seconds spent waiting for a moving escort to catch up.
- `detours` counts route recalculations due to newly blocked cells. `waits` counts driver retries. `opens` and `kicks` count attempts. `protected` counts ticks where an identified protected person suppressed fire. `civilianClose` and `nearSupervisor` mean a worker within 100 units or the guard inspector within 300. Proximity alone says nothing about a change of behavior.
- `rotation` records break coverage. `shiftStarted` records a handover attempt and `shift` a completion. `inspection` requires the inspector to arrive. `maintenance` records a responder assigned to D1. `dock` requires a truck to reach its bay. `diverted` tests whether an active freight lock intersected the driver's remaining route.
- `pings` counts double chirps. `heard` counts chirps whose tick ended with a guard investigating a fresh sound. An immediate switch to combat can hide a reaction, or another simultaneous sound could contribute. [The audit](../../tests/tag_audit.py) observes the actual tag call, checks acoustic reach and fresh sound clues, and rejects any replay that diverges from its original row. Audit replays do not add to the 50 runs.
- `sharedReturnPct` measures spatial overlap after pickup. For each run, count the share of return samples within 120 units of any sample on the other return path, then average both shares. This tolerance is roughly one doorway plus a player's width. A value of 100% means the traces stayed close despite possible timing differences. It is not proof of identical actions.
