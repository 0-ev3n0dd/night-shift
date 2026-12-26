# Step 85 — Hardware and human playtest validation

**Open.** See the [follow-up checks and updated procedure](step85-followup.md). The available Cloud desktop uses SwiftShader. No accelerated run or human feedback is recorded here. These initial tests used the unchanged Step 82 game.

## First combat and repeated combat

The [six Step 84 pairs](step84.csv) included three browser launches. The four cycles from the last launch contribute one first cycle and all three repeats. The table reports median p95 intervals across cycles, in milliseconds.

| Segment | Step 77 first | Candidate first | Step 77 repeat | Candidate repeat |
| --- | ---: | ---: | ---: | ---: |
| All combat | 118.1 | 128.1 | 139.0 | 120.7 |
| Night vision | 105.1 | 130.9 | 127.8 | 118.4 |
| Weapon light | 118.1 | 127.3 | 148.2 | 120.7 |

The first night vision segment was slower on the candidate in all three comparisons. The segments cover different parts of the firefight. The data cannot distinguish a goggles effect from other changes in the scene or deferred drawing. Repeats on one process cannot establish how the game will perform on a new device.

## Desktop procedure

Use the three paired browser commands in [Step 84](step84.md#reproduce) with `--require-hardware` on each. Then run the following in the same desktop session. All four browser commands accept `--browser` for a specific Chrome or Chromium executable.

```sh
python tests/long_session.py --require-hardware --output /tmp/live.json
python tests/combat_report.py /tmp/forward.json /tmp/reverse.json /tmp/repeat.json --require-hardware --live /tmp/live.json --output /tmp/paired.csv
```

The Python runner adds the browser, driver, graphics device, renderer and Canvas status to its local copy of the 90-second report. The standalone download in the offline kit omits that metadata. The comparison checks the candidate hash and duration, matches the browser details and prints first and repeat results separately. Keep the desktop reports local or review device details before sharing. A browser capability check cannot confirm GPU residency for every canvas.

## Software verification

The hardware check rejected the Cloud browser. The [software rerun](step85-session.json) produced 1,174 intervals, 56 shots and 1,175 running audio frames with zero stopped frames. Its first and later median intervals were 67 and 83 ms, with both p95s at 100 ms. [Step 83](step83.md) recorded matching 67 ms medians and p95s of 100 and 117 ms. The late p95 increase did not recur. Both checks use real time, so the simulated events differ.

The comparison accepted the matching software session and produced the same paired CSV as Step 84. It rejected a hardware requirement, a short session, a different build, missing desktop metadata and a changed driver. The launcher test exercised downloads and reports from versions 65, 67, 70 and 82, missing return times, incomplete runs, different plans and the rank time boundary.

## Human procedure

Use [the four mission scenarios](step65.md#human-playtest) in the [playtest launcher](../playtest.html). Keep the kit, difficulty, pace and entry fixed. Compare a direct route with a repeat that includes the blue site assignment. Reverse the order on a second pair. Record confusing markers, door stops, sprint pressure and whether the reward justified the detour. Record incomplete attempts as well.

The comparison now shows sprint duration and the margin against the mission's rank time target. It uses the recorded pace result even when rounded times match. Other requirements still affect rank. Completed runs with matching mission fields and valid extractions show the change in return time. Last Watch has no extraction. The reports cannot establish identical patrols, route restrictions or equipment by themselves. Leave rank limits and extraction tuning unchanged until human sessions are available.
