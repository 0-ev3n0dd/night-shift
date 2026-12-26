# Step 72 — Mission loading and sustained combat

Step 72 shortened mission setup in all 16 pairs and reduced simulation CPU time. Full combat frame intervals were mixed and the pooled result was slower. Physical GPU and graphics memory validation remain open.

## Mission entry

Windowed Chromium 156.0.8078.79 ran at 1280 × 720 on an AMD EPYC 9V74 host with a four-core CPU quota. Chromium reported SwiftShader and `unavailable_software` for Canvas 2D. The hardware check rejected this configuration. These measurements compare Step 71 (`a2d88a613d23`) with Step 72 (`b471c196e922`) on the software renderer.

The loading test ran four seeds for each mission with entry 03 and sound enabled. The order alternated by mission and seed. The test selected the mission, prepared the briefing and displayed the entry map before timing the normal Deploy handler. **Setup** covers that handler. **Frame** covers the first live game callback, including simulation and drawing. **Total** includes the subsequent wait for the next refresh callback. It approximates the interruption perceived by the player. It cannot measure when pixels reach the display.

| Mission | Setup, Step 71 → 72 | Frame, Step 71 → 72 | Total, Step 71 → 72 |
| --- | ---: | ---: | ---: |
| Paper Trail | 126.50 → 45.15 | 69.85 → 48.35 | 211.00 → 104.75 |
| Short Fuse | 120.75 → 8.00 | 49.25 → 41.55 | 188.65 → 62.05 |
| Open Channel | 94.25 → 7.85 | 42.75 → 59.10 | 152.50 → 86.15 |
| Last Watch | 68.45 → 8.10 | 35.85 → 38.50 | 118.00 → 60.90 |
| Overall | 102.90 → 8.90 | 44.65 → 47.00 | 160.25 → 80.25 |

All values are medians in milliseconds. [Individual measurements](step72.csv) include fixture, squad, worker and route timings. The navigation timer spans both setup and the first simulation updates. Some timers are nested, so adding their medians will misstate total time.

The slowest load was the first Paper Trail run in both builds, 480.9 → 389.4 ms. The Step 72 first callback still took 218.3 ms. Capturing a fresh browser per mission would help separate first-use cost from Paper Trail's unique work.

## Changes and safeguards

* The first boot pass finds lamp positions on the fixed wall geometry. Subsequent deployments reuse coordinates, recreating every live fixture, camera and circuit. Median fixture installation fell from 86.25 to 0.20 ms. The test damages a lamp and cuts power between deployments. Fixture locations, circuit membership, objectives, staff, patrols, transfers and random state matched in every pair.
* Worker placement tests nearby guards against the room boundary and required clearance. Paper Trail worker setup fell from 31.00 to 6.55 ms at the median.
* Guard routing stops when the destination first gets its parent in the breadth-first search. Disconnected destinations still use the nearest reachable cell. A previously scored teammate limits the depth of subsequent flank searches. Tied scores keep the first guard.
* Distant guards still process contact loss. They skip the eye transforms outside the maximum sight envelope. Binary sight checks may stop at any opaque obstruction. Projectile and light queries still find the nearest surface.
* Foot placement uses the same movement magnitude for pace and visual weight.

## Rendered combat

Each pair used one windowed browser with isolated profiles. Build order alternated. Each run used the same rain, ten nearby guards, automatic fire, two night vision switches, audio output, replay and a return to the hub. Four checkpoints per run matched at 60-frame intervals. Each run fired 70 shots and reached the 144-case limit. The benchmark advances the simulation by 50 ms per frame. The 240 frames span 12 simulated seconds.

| Pair in execution order | Median interval (ms) | p95 (ms) | Worst (ms) |
| --- | ---: | ---: | ---: |
| 1 · Step 71 | 127.8 | 251.5 | 527.2 |
| 1 · Step 72 | 176.2 | 411.1 | 725.5 |
| 2 · Step 72 | 128.8 | 255.6 | 462.0 |
| 2 · Step 71 | 134.3 | 320.9 | 618.8 |

The pooled median rose from 129.55 to 144.95 ms. The pooled p95 rose from 294.9 to 347.6 ms. The order reversal changed which build performed better. These software results leave a possible rendering regression open. Separate simulation, canvas submission and refresh delays under sustained load before drawing conclusions about GPU performance.

## Simulation timing

Each run covers 12 simulated seconds per mission at 120 Hz, with a separate warm-up before the four missions. The test alternated build order over three pairs. Rendering and audio are excluded. Times are in milliseconds. The p95 columns describe the slowest five percent boundary for batches of 24 updates. Each value is the median over three runs.

| Mission | Step 71 total | Step 72 total | Step 71 p95 | Step 72 p95 |
| --- | ---: | ---: | ---: | ---: |
| Paper Trail | 1,143.0 | 799.5 | 32.9 | 28.0 |
| Short Fuse | 988.7 | 745.8 | 30.9 | 23.9 |
| Open Channel | 817.8 | 643.0 | 28.0 | 23.4 |
| Last Watch | 788.4 | 657.8 | 29.6 | 25.0 |

The median combined run fell from 4,000.2 to 2,771.1 ms. Each combined run sums the four missions before taking the median. An independent comparison matched all 240 state snapshots, including random streams, guard routes, damage, ammo, civilians, doors, truck and debris.

## Reproduce on a desktop

Use Python Playwright and Chromium with a focused, windowed session. Run benchmarks separately. Pass `--browser /path/to/chrome` to select a different executable for the windowed tests. Use `--require-hardware` for hardware comparisons. Omit it for a software run.

```sh
git show d391292:index.html > /tmp/step71.html
python tests/loading.py --compare /tmp/step71.html --require-hardware --output /tmp/loading.json
python tests/transitions.py --compare /tmp/step71.html --frames 240 --cycles 2 --require-hardware --output /tmp/combat.json
python tests/firefight.py --compare /tmp/step71.html --runs 3
python tests/rendering.py --compare /tmp/step71.html
python tests/cross_system.py
python tests/integration.py
```

The windowed checks log the reported adapter, driver, renderer and Canvas 2D status. The hardware gate requires accelerated Canvas and rejects known software renderers. Verify acceleration under `chrome://gpu` and monitor dedicated and shared GPU memory with the platform tools. The browser's capability report cannot attribute individual surfaces to VRAM.

### Offline check

```sh
python tests/desktop_check.py --missions /tmp/Night-Shift-Mission-Check.html
```

Open the HTML locally and choose **Run check**. Keep the same window size and leave the test in focus. It plays reduced-volume gunfire, loads all four missions, then runs 240 combat frames, replay and a hub return. **Save results** downloads stage timings, frame intervals, resolution, canvas size estimates and audio measurements. The offline file uses a temporary profile. It has no access to Chromium's hardware diagnostics, so check acceleration separately.
