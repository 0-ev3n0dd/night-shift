# Step 81 — Repeated deployment and guard simulation

## What changed

A CPU profile of 96 Last Watch starts pointed to repeated patrol shuffles. The facility has 53,046 candidate cells across 98 rooms. The largest room pool contains 1,475 cells. Patrol stop selection now shuffles indices in two reusable 1,475-element arrays totaling 11,800 bytes. The loop receives its own copy of the chosen position. Spawn selection still has its own list for fallback choices.

The connection index preserves the original order of doors and passages. Each mission filters the current locks when the guards pick routes. The assignment check can use the same index for reachability. Each deployment connects lamps to the newly created breaker panels in a single pass. No mutable guard, fixture or door state is cached across deployments.

## Results

[96 CPU pairs](step81-cpu.csv) rotated the first mission and entry, varied mission seeds and compared the simulation after six ticks. Both builds took the same random draws and produced matching patrols, tasks, traits, fixtures, circuits, player and civilian state. This diagnostic excludes drawing and audio. Squad setup sits inside total setup. Each entry below gives the median and p95 in milliseconds.

| Stage | Step 80 | Step 81 | Faster pairs |
| --- | ---: | ---: | ---: |
| Squad creation | 2.45 / 4.5 | 1.70 / 3.4 | 82 of 96 |
| Mission setup | 3.20 / 9.0 | 2.40 / 9.7 | 74 of 96 |
| Six simulation ticks | 1.30 / 3.8 | 1.40 / 4.0 | 37 of 96 |
| Setup plus simulation | 4.50 / 12.8 | 3.95 / 13.9 | 70 of 96 |

[72 windowed deployments](step81-entry.csv) include audio, the first rendered frame and the wait until the next refresh. The first series ran all missions six times per build. The second ran Last Watch twelve times per build. Orders alternated and simulation snapshots matched. These times are medians in milliseconds.

| Series | Setup 80 | Setup 81 | Total 80 | Total 81 | Total p95 80 | Total p95 81 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All missions | 4.45 | 3.95 | 35.45 | 36.00 | 63.0 | 52.9 |
| Last Watch only | 4.85 | 3.20 | 37.65 | 41.60 | 102.7 | 78.8 |

The isolated setup improvement carried over to the windowed setup stage. Whole deployment medians increased and only half the pairs improved. Last Watch's 356 ms repeat stall did not recur. The worst Step 81 entry across the two series took 151.1 ms. The small samples and variable simulation and drawing times leave occasional stalls open. For the twelve-pair series p95 is the maximum.

Step 80 and Step 81 packed SHA-256 prefixes were `8f365c394643` and `43c5b9553d9c`. Chromium 156.0.8078.79 used a 1280 × 720 viewport. Software rendering limits the conclusions about hardware pacing.

A second CPU check against deployed Step 77 matched 144 paired starts, including door access and guard weapon choice. All 36 entry images, state and drawing counts matched Step 80. The guard, campus, shift, lighting, lockdown, mission orders, integration, cross-system, 80-deployment mission and session recovery suites passed.

## Reproduce

Use the packed Step 81 build. Run the windowed commands one at a time with the browser focused. Add `--require-hardware` to the loading commands for an accelerated desktop check.

```sh
git show 4af65de:index.html > /tmp/step80.html
python tests/deployment_cpu.py --compare /tmp/step80.html --runs 24 --output /tmp/cpu.json
python tests/loading.py --compare /tmp/step80.html --runs 6 --output /tmp/all.json
python tests/loading.py --compare /tmp/step80.html --mission 4 --runs 12 --output /tmp/watch.json
python tests/entry_frames.py --compare /tmp/step80.html
```
