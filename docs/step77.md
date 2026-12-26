# Step 77 — First menu frame, deployment latency and startup memory

The menu appeared earlier in six of eight launch pairs. Peak renderer memory was lower in every pair. The first deployment took about 182 ms in both builds.

## How the grid changed

The port has 204,000 navigation cells. Step 76 allocated an array of neighbors for each passable cell. The new grid represents each of the eight possible moves with a bit and uses that mask to select a shared, immutable array of offsets. There are 256 possible patterns, of which the initial facility uses 31. Step 76 cells referenced 162,131 distinct lists, including the shared empty one.

Route searches use the offsets directly and can skip a visited index before looking up its destination. Cover, flanking, retreat and worker paths use the same order. Both orthogonal moves must remain open for a diagonal. Restoring or destroying a partition reassigns affected cells without editing a shared array. Door sweeps, wedges and trucks still use live collision checks. Patrol shuffling now swaps references with a temporary variable while consuming the same random stream.

The isolated grid diagnostic stops the menu and floor renderer, times grid creation through patrol pool construction, then requests garbage collection before measuring the page's JavaScript heap. Three alternating pairs gave median grid times of 237 and 150 ms. Individual Step 77 samples were 531, 116 and 150 ms, so this also had a slow outlier. Median retained heap fell from 32.80 to 24.16 MiB. The diagnostic compared the paths from all nine entries to Security with the walls intact, with all timber panels down and after restoration. All paths matched.

## Worker timing experiment

The first eight launches compared Step 76 with a prototype that scheduled its floor worker from a timer after the first animation callback. Four pairs gave mixed first-menu results. Median time to the first menu draw rose from 1,152 to 1,224 ms and readiness from 4,676 to 5,272 ms. Deployment was slower in all four pairs. Step 77 keeps the immediate worker launch. These samples appear as `worker` in the [raw data](step77.csv) and are excluded from the release comparison.

## Fresh launches

Each of four missions ran twice per build with alternating order and a fresh browser each time. Timing starts at navigation over loopback. Menu and readiness are observed at the end of a menu callback. They do not measure physical display time. The deployment measurement starts at **Deploy** in a prepared briefing and ends on the refresh after the first live frame.

| Median over eight launches per build | Step 76 | Step 77 |
| --- | ---: | ---: |
| First menu draw | 1,454 ms | 949 ms |
| Floor ready | 4,656 ms | 4,038 ms |
| Longest interval between menu draws | 106 ms | 110 ms |
| Deployment setup | 19 ms | 26 ms |
| First live frame callback | 130 ms | 138 ms |
| Deploy through refresh | 182 ms | 182 ms |
| Renderer peak at readiness | 563.5 MiB | 545.2 MiB |
| Renderer peak after hub return | 576.4 MiB | 561.9 MiB |

The median within-pair first-menu improvement was 294 ms. The difference of the two build medians was 505 ms. Launch times varied considerably, so neither figure is a guarantee. The small change in the longest menu interval split evenly between faster and slower pairs. Memory is the largest Linux renderer process high-water RSS, excluding other processes and VRAM.

## Repeated deployments

The separate `repeat` series reuses a prepared page for five rounds of all four missions. Deployments matched on mission plan, actor state, fixtures and random streams. The overall median dropped from 91 to 83 ms across 20 pairs. Only 11 pairs were faster, and three Step 77 entries exceeded 200 ms, all on Paper Trail. The Step 76 sample had one entry over 200 ms. The slower Paper Trail samples spent most of their time in the first live callback. This makes the first live frame a higher priority for the next step than further worker scheduling changes.

In the separate `paper` follow-up, 12 pairs repeated Paper Trail alone. Navigation improved in 11 pairs, with a median of 4.1 ms versus 13.7 ms. Setup improved in 11 pairs from a median of 27.9 to 16.0 ms. Total entry improved in eight pairs, from a median of 134 to 89 ms. The median within-pair improvement was only 7 ms and one entry still took 231 ms. The setup savings were more consistent than the total latency change. These measurements have different mission sequences and are kept separate.

## Sustained combat

Each run included 240 rendered combat frames with rain, night vision and sound, then replay and a hub return. Gameplay state matched in both pairs.

| Order | Step 76 median / p95 interval | Step 77 median / p95 interval |
| --- | ---: | ---: |
| Step 76 first | 126 / 250 ms | 150 / 414 ms |
| Step 77 first | 135 / 280 ms | 116 / 245 ms |

The second build was slower in both comparisons. These samples show considerable variability on this software renderer. They do not establish a consistent change in combat performance.

## Validation

The packed builds were `2a3faf9bf420` and `8edfab27b111` by SHA-256 prefix. Windowed Chromium 156.0.8078.79 ran at 1280 × 720 on an AMD EPYC 9V74 host with a four-core quota. Chromium reported SwiftShader and Canvas 2D `unavailable_software`. The hardware check rejected this environment. GPU timings, VRAM and human playtesting remain open.

The full 81.6 million floor pixels and all 42 sampled frames matched, including camera edges, zoom changes, range and hub returns. The ordered traversal check covered every cell. All eight timber partitions passed movement and reset tests. The cover comparison matched 28 searches and 240 gameplay snapshots across four missions.

All 18 regression and comparison scripts passed, including cancellation and fallback, flanking, guard cover, door access, maintenance, shifts, freight, escorts, security feeds, lockdown, replay and hub recovery.

## Reproduce

Use Chromium with Python Playwright and a graphical session. Run the timing scripts individually with the game window focused. Add `--require-hardware` to the windowed runs to reject software devices.

```sh
git show 6c08f38:index.html > /tmp/step76.html
python tests/early_entry.py
python tests/partitions.py
python tests/maintenance.py
python tests/cover_search.py --compare /tmp/step76.html
python tests/rendering.py --require-worker --compare /tmp/step76.html
python tests/startup_grid.py --runs 3 --compare /tmp/step76.html
python tests/cold.py --runs 2 --require-worker --compare /tmp/step76.html --output /tmp/cold.json
python tests/loading.py --runs 5 --compare /tmp/step76.html --output /tmp/loading.json
python tests/loading.py --mission 1 --runs 12 --compare /tmp/step76.html --output /tmp/paper.json
python tests/transitions.py --cycles 1 --frames 240 --compare /tmp/step76.html --output /tmp/combat.json
python tests/transitions.py --cycles 1 --frames 240 --compare index.html --build /tmp/step76.html --output /tmp/reverse.json
```

To reproduce the scheduling experiment, start with a disposable copy of Step 76. Replace the immediate worker start with the following line and run that copy's cold test against the unmodified Step 76 file with `--runs 1`.

```js
requestAnimationFrame(()=>setTimeout(()=>{if(groundJob&&!startGroundWorker())scheduleGround()},0));
```
