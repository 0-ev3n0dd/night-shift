# Step 86 — Tactical map and security feed frame pacing

The full-screen map and security desk used to paint the full combat scene, night vision, rain and vignette, then cover them with a nearly opaque layer. The new path renders the selected display on an opaque navy background. Wall and door fades, aim smoothing and camera shake samples advance as before. Five live camera tiles still use their original projection, line of sight, smoke and doors. Doors beyond the maximum camera corner distance plus the leaf reach are skipped.

The game continues to simulate player movement, incoming fire, guard decisions, sound, objectives and replay while either view is open. The range and hub keep their separate layouts. No new controls were introduced.

## Measurements

[Per-frame intervals](step86.csv) in windowed Chromium 156.0.8078.79 at 1280 × 720, with SwiftShader and software Canvas 2D. The packed release was `9f8497bf08af` and Step 86 was `bc2240dfface`. Each view ran for 36 frames with fixed simulation steps at 30 Hz, on a fresh page per build. Both orders included a rainy firefight, walking with the map open, panning a zoomed map and checking the security console. Browser timing uses the next refresh callback. The CPU, renderer, display refresh and scheduling all affect this interval.

| View | First build | Release median / p95 (ms) | Step 86 median / p95 (ms) |
| --- | --- | ---: | ---: |
| Map | Release | 61.70 / 98.8 | 16.70 / 32.1 |
| Map | Step 86 | 62.85 / 102.7 | 16.60 / 45.4 |
| Zoom | Release | 56.40 / 82.5 | 16.65 / 24.2 |
| Zoom | Step 86 | 59.40 / 74.5 | 16.80 / 20.8 |
| CCTV | Release | 65.30 / 76.7 | 16.70 / 17.6 |
| CCTV | Step 86 | 66.55 / 80.7 | 16.60 / 20.3 |

The first frame back in combat still requires a world draw. After the feed sequence those two frames took 73.7 and 80.3 ms versus 64.9 and 65.4 ms on the release. Two transitions cannot establish a trend. The measured gains are specific to time spent in the displays. GPU performance and player feedback remain open.

## Checks

A separate untimed pass compared pixels inside the map, each camera tile, and the complete first world frame after closing both views. Simulation checkpoints included the random streams, player and guard states, camera sweeps, casings, replay length, aim and wall opacity. The map took precedence over CCTV when both keys were held. The margin outside the displays intentionally changed to a solid background.

Run the following against this step from a graphical desktop. For subsequent changes to map typography, use `--map-changed` to keep the world, camera and state comparisons. Add `--require-hardware` for an accelerated run.

```sh
git show 73ef460:index.html > ../step85.html
python tests/tactical_views.py --compare ../step85.html --output ../views.csv
python tests/rendering.py --require-worker --compare ../step85.html
```

The full ground image and 42 sampled frames matched the deployed game across ordinary gameplay, rain, night vision, combat, camera transitions, the hub, range and course. Integration, smoke, night vision, campus, optional intelligence and playtest suites passed.
