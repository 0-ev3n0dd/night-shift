# Step 66 · Simulation regression and performance

The median time to simulate four 12-second firefights fell from **8,114.6 ms to 4,244.1 ms** on this host, a **47.7% reduction**. All 240 sampled states matched the [Step 65 release](https://github.com/0-ev3n0dd/night-shift/commit/f00dee1b05ceab43f1065b7d2697f4aeef524e87). Rendering and audio output are outside this measurement. Frame pacing still needs a separate test.

## What changed

- Guards reuse search storage. They check doors near their route and discard flank candidates when distance or the minimum remaining cost rules out a better result. They still evaluate reachable ties in the original order.
- Collision checks reject distant actors before measuring their exact distance. Light beams use nearby obstacles, and sound propagation tracks visited doors in a byte array.
- Debris and casings skip distant pairs. The collision loop updates positions immediately so one contact can still cause another during the same tick.
- A truck could arrive after the static casing index was built or drive out of its original cells. Casings now check the current truck body and cab. A moving bumper can push resting brass, and a casing resting on the roof falls once the truck moves out from under it.

The truck fix intentionally changes those contacts. No changes to guard counts, simulation frequency, detail settings, mission rules or rank thresholds were needed.

## Paired benchmark

Chromium 156.0.8078.79 on Linux ran both packed builds in separate browser contexts. Each pass warmed up first. Both builds used the same two random seeds per operation, deployment history, player starting position, two nearby guards, alert, firing pattern and elevated player health. A separate comparison pass sampled every 24 updates at 120 Hz. It checked random state, player health and ammo, shots and hits, detection, guards and their next waypoints, civilians, doors, truck position and casing positions and sleep states.

Three timed pairs alternated which build ran first. Each mission total sums 60 batches of 24 updates. The p95 columns give the median of each run’s 57th fastest batch. The combined result uses the median of whole runs. The timing excludes setup and snapshot serialization.

| Mission | Step 65 ms | Step 66 ms | Step 65 batch p95 ms | Step 66 batch p95 ms |
| --- | ---: | ---: | ---: | ---: |
| Paper Trail | 2,181.3 | 1,306.3 | 85.0 | 38.7 |
| Short Fuse | 2,238.3 | 1,154.9 | 91.7 | 28.8 |
| Open Channel | 1,858.4 | 1,011.5 | 72.5 | 44.3 |
| Last Watch | 1,850.7 | 875.2 | 81.7 | 37.9 |

| Run order | Build | Paper Trail ms | Short Fuse ms | Open Channel ms | Last Watch ms |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | Step 65 | 2,181.3 | 2,017.7 | 2,064.9 | 1,850.7 |
| 2 | Step 66 | 1,143.2 | 1,154.9 | 968.4 | 875.2 |
| 3 | Step 66 | 1,306.3 | 942.2 | 1,011.5 | 984.1 |
| 4 | Step 65 | 2,335.7 | 2,756.8 | 1,858.4 | 3,035.1 |
| 5 | Step 65 | 1,935.6 | 2,238.3 | 1,399.9 | 1,626.3 |
| 6 | Step 66 | 1,317.5 | 1,200.4 | 1,241.6 | 851.4 |

Scheduling and garbage collection can affect individual runs. These are repeatable inputs for comparing builds on the same machine. The short firefights cover one part of the port and leave rare contacts and late events to separate tests.

## Regression checks

All 25 focused Chromium suites listed below passed. Coverage includes hub and mission transitions, guard coordination, door and vehicle contacts, lighting, sound, equipment, treatment, civilian escort, 36 lockdown routes and extraction.

`tests/cross_system.py` compares guard flank scores and paths with an exhaustive traversal, checks search counter rollover, compares nearby doors and beam geometry with full scans and checks 144 interacting fragments against all pairs. A delivery runs through the same lane used for navigation, ray hits and casing contacts. The test advances physics at 120 Hz, matching the largest substep the game uses.

The old partition test also failed on the release. The expanded port has eight timber openings. The updated test breaks all eight and checks sound, guard routing, player traversal in both directions, debris and restoration.

All 13 scripted routes reproduced [the Step 65 results](step65.csv) byte for byte. All five door recovery runs extracted. Of the eight matched direct and assignment routes, seven extracted and direct Last Watch again ended in a loss at 180.77 seconds. The comparison includes timing, health, ranks, task outcomes, chirps, transfers and backsteps. The route driver uses 30 Hz for these scenarios. These checks do not establish how easy the missions feel to human players.

## Reproduce

From the repository root, use Python with Playwright and Chromium installed. Run the timing comparison on an idle machine. The benchmark reads both packed HTML files and keeps each test browser’s local data isolated.

```sh
work=$(mktemp -d)
git show f00dee1:index.html > "$work/step65.html"
python tests/firefight.py --compare "$work/step65.html" --runs 3
python tests/playtest_routes.py "$work/routes"
diff -u docs/step65.csv "$work/routes/step65.csv"
```

Run the focused browser suites separately from the benchmark. Each suite loads the packed game in a fresh browser.

```sh
for suite in integration campus cross_system casings ballistics partitions \
    guards coordination door_guards vehicles maintenance acoustics ventilation \
    lighting shadows probe stealth extraction mission_complications playtest \
    mission_orders lockdowns distribution treatment escorts
do
    python "tests/$suite.py" || exit 1
done
```
