# Step 69 · Mission lifetime and memory

A replay can keep 7,200 samples. Most doors stay still for hundreds of consecutive samples. The recorder now reuses an unchanged door list and unchanged individual actor rows. A changed value gets a new snapshot. Each sample can stand alone after older samples expire. Playback finds the last sample at or before the requested time with a binary search, including duplicate timestamps at mission end.

## Mission boundaries

The Step 68 hub kept the last security roster and operator alive. After combat, collision indexes could also retain the previous world. These were references to the last mission. The test did not establish that every prior mission stayed resident.

- Reset now releases both collision indexes and discards the previous training floor canvas. The hub and range get an empty security state.
- The local collision cache holds at most 640 tile and radius combinations. A miss rebuilds candidates in the same order. The test visits all 2,508 combinations on the port and checks the first tile again after eviction.
- Casing physics reuses temporary lists of moving doors and nearby actors. Membership refreshes every tick. Expired effects are removed in place. The limits remain 144 cases and physical fragments combined and 140 floor marks.

## Measurement

Each build ran in a fresh tab of headless Chromium 156.0.8078.79. Ten cycles ran consecutively in that tab, with a replay and a rendered hub return after each one. The harness requested garbage collection through Chromium DevTools and read `Runtime.getHeapUsage().usedSize` at fixed checkpoints. Weak references checked whether retired objects could be collected.

| Checkpoint | Step 68 heap (MiB) | Step 69 heap (MiB) |
| --- | ---: | ---: |
| Initial hub | 39.02 | 39.01 |
| First full replay | 73.80 | 50.60 |
| First replay after rollover | 73.65 | 50.62 |
| Second full replay | 84.23 | 56.90 |
| Second replay after rollover | 84.00 | 56.90 |
| Hub after cycle 8 | 46.08 | 45.60 |
| Hub after direct extraction | 47.20 | 46.67 |
| Hub after optional assignment | 47.43 | 46.94 |

The total live JavaScript heap at full capacity fell by 23.20 MiB (31%) and 27.33 MiB (32%). The hub measurements include code and caches warmed up by combat and the route driver. No tracked retired objects remained reachable after any of the ten Step 69 hub returns.

The two long recordings used the real recorder with scripted poses at 125 ms intervals. Every third guard turned. A door moved, another was destroyed, a worker left and a guard died. The test filled history, added 240 samples, then verified the retained interval and past states. This stresses recording capacity without running 15 minutes of AI. Savings depend on how much moves.

The six combat cycles used the simulation at 120 Hz with extra player health and injected wood, glass and grit. One ran 36 simulated seconds and five ran four seconds each. The long run fired 120 player rounds. All reached both debris limits. The final two cycles used the existing 30 Hz Paper Trail route driver through extraction with normal health. The test paused each replay, jumped between timestamps, resumed playback and returned to the hub.

## Correctness and limits

All ten outcomes and replay histories matched Step 68. The harness compared SHA-256 digests of the JSON for every block of up to 256 samples. Paper Trail took 51.73 seconds on the direct route (A) and 130.87 seconds with the optional assignment (S). The separate 13-route CSV matched Step 65 byte for byte, including the Last Watch loss.

The [firefight harness](../tests/firefight.py) matched all 240 simulation snapshots across four operations, including casing positions and sleep state. Fourteen focused suites passed. They covered the hub and range, collision and vehicle contacts, casing physics, ballistics, inspections, playtest reports, radio, smoke, shifts, escorts, morale, changing conditions and extraction.

The comparison used muted, scripted simulation with manual frames. The measurements cover live JavaScript heap after forced collection. Browser process size, graphics buffers, audio, real-time frame pacing and multi-hour sessions remain unmeasured. A real desktop session with audio and hardware acceleration is the next check.

## Reproduce

Run from the repository root with Python Playwright and Chromium on the path. Use a fresh output directory for the route check.

```sh
git show 1ae36c9:index.html > /tmp/night-shift-68.html
python tests/stability.py --compare /tmp/night-shift-68.html
python tests/playtest_routes.py /tmp/night-shift-69-routes
cmp docs/step65.csv /tmp/night-shift-69-routes/step65.csv
```

Omit `--compare` for a single-build check. The heap checks run in the test harness only. No in-game collector calls or telemetry were added.
