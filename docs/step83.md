# Step 83 — 90-second desktop frame check

This offline check drives a Paper Trail firefight against the browser’s real animation timestamps. It keeps rain over the yard, alternates night vision every 15 seconds and requests a short burst every three seconds. It starts ten guards near the operator. The operator has extra health for the benchmark. The game keeps its normal simulation time cap, so slow machines can run fewer simulation ticks in 90 seconds. Shot counts, actor positions and encounters can differ between devices. Use the fixed-delta combat pairs for exact state comparisons.

## Run it

```sh
python tests/desktop_check.py --long-session Night-Shift-90s.html
```

Open the generated file in a desktop browser. Choose **Run check** and keep it focused at the same size. Gunfire plays at reduced volume. After 90 seconds choose **Save results**. The file contains the game and uses an in-memory profile. It works offline, writes no game saves and sends no reports.

The table shows frame counts, median intervals and p95 intervals in milliseconds. The first minute and last 30 seconds use active browser time. Rain, gunfire and night vision groups may overlap. The JSON also records the ten longest qualifying samples as described in [Step 82](step82.md). The offline check cannot verify hardware acceleration.

## Verification

[Saved report from the Cloud desktop](step83-session.json) · Chromium 156.0.8078.79 · 1280 × 720 · software Canvas 2D · build `4945a9508595`.

| Period | Intervals | Median (ms) | p95 (ms) |
| --- | ---: | ---: | ---: |
| First minute | 783 | 67 | 100 |
| Last 30 seconds | 383 | 67 | 117 |
| Night vision | 589 | 67 | 100 |
| Gunfire | 400 | 83 | 100 |

The test covered 90.014 seconds, 1,166 intervals in rain and 54 player shots. Audio ran on all 1,167 sampled frames and peaked at 54 voices. The median held steady, while the p95 rose 17 ms in the later period. The worst interval was 249.9 ms near the start. Its callback included 121.5 ms of simulation and 114.4 ms of scene rendering. All five recorded late stalls occurred with 144 casings and fragments present. Counts alone do not establish their contribution to a stall.

The automated check downloads the report, checks time boundaries and the sample cap, verifies active sound and rain, and confirms the pre-existing storage marker is untouched. Run it in a focused graphical session with Python, Playwright and Chromium.

```sh
python tests/long_session.py --output /tmp/session.json
python tests/long_session.py --require-hardware --output /tmp/accelerated.json
```

The second command rejects software and unconfirmed acceleration before measuring. A physical GPU and human playtests remain outstanding.
