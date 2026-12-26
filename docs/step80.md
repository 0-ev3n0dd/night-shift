# Step 80 — Roof rendering and deferred canvas work

The renderer now checks raised surfaces against the viewport on both screen and world axes. The two extra axes reject rotated tops that miss a screen corner. Plain roofs use their exact footprint with the existing three-pixel screen allowance. Scarred, ruined and panel surfaces, the clipboard and security desks retain their extra margin. The renderer still draws faces independently, keeps opacity history, and samples the original map. There is no second floor texture or per-roof cache.

## Where the time went

[Three Chromium traces](step80-trace.csv) used the Step 79 build with the same 18 combat frames in each pass. The middle pass omitted map samples inside structures only. Each pass covered night vision on and off, gunfire, rain and live audio. Final simulation state matched. The trace counts the union of main-thread Skia draw spans during the callback and after it, up to the next animation callback. Times are medians in milliseconds. The commit interval overlaps deferred draws.

| Pass | Callback | Draws inside callback | Wait | Draws during wait | Commit during wait | Frame interval |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Full | 65.37 | 18.66 | 26.04 | 21.06 | 25.31 | 93.40 |
| Skip roof samples | 35.89 | 0.21 | 50.61 | 36.53 | 49.84 | 82.35 |
| Full | 59.21 | 20.39 | 24.43 | 19.78 | 23.61 | 84.65 |

Omitting roof samples shifted substantial work into the browser commit. Near the end of the sequence the control's overall median was only 2.3 ms below the second full pass. The control changes the image and is confined to the trace script. Timing the next rectangle alone overstates the opportunity. The game skips only surfaces that cannot contribute a pixel.

## Verification

- All 59,652 visible quadrilaterals in 345,600 independently clipped cases survived. The old bounds admitted 64,062 candidates and the new ones admitted 60,417. The checks use three viewports, 72 rotations and two scales.
- All 1,620 rendered architecture edge checks matched unfiltered drawing. In a 36-frame moving firefight, roof samples fell from 995 to 923 and structure rectangle fills from 82,475 to 82,187. Wear and gradient counts were unchanged.
- All 36 first images and seeded deployment states matched. Selected display commands fell from 88,711 to 88,571. The worker floor matched across 81.6 million pixels. All 42 sampled images matched across zoom, rain, night vision, combat, the hub and training.

## Windowed timing

[Two untraced 240-frame pairs](step80-combat.csv) used opposite build orders and fresh browser processes. All seeded combat checkpoints matched. Each run also entered replay and returned to the hub.

| First build | Step 79 median / p95 (ms) | Step 80 median / p95 (ms) |
| --- | ---: | ---: |
| 79 | 69.9 / 95.5 | 68.1 / 99.5 |
| 80 | 72.0 / 113.3 | 69.3 / 102.2 |

Both median intervals improved slightly. The slow tail was mixed. Across [32 deployments](step80-entry.csv), nine of 16 pairs improved. The overall median went from 37.85 to 38.45 ms and the worst from 108.8 to 157.1 ms. Last Watch took 31.1–37.9 ms on Step 79 and 31.8–41.5 ms on Step 80. The 356 ms stall from Step 79 did not recur in these four pairs. Step 81 isolates setup and simulation across more seeds.

Packed SHA-256 prefixes were `240cc0e68559` and `8f365c394643`. These runs used windowed Chromium 156.0.8078.79 at 1280 × 720 on SwiftShader. Canvas 2D was software-only. Timing varied significantly across Cloud sessions. Compare paired builds within this session. Physical display timing, VRAM and accelerated rendering remain unverified.

## Reproduce

Use Python with Playwright and Chromium. Run the windowed tests in isolation with the window focused. Add `--require-hardware` to reject software rendering.

```sh
git show f484617:index.html > /tmp/step79.html
python tests/roof_trace.py --build /tmp/step79.html --output /tmp/trace79.json
python tests/architecture.py --compare /tmp/step79.html
python tests/entry_frames.py --compare /tmp/step79.html
python tests/rendering.py --require-worker --compare /tmp/step79.html
python tests/transitions.py --compare /tmp/step79.html --frames 240 --cycles 1 --output /tmp/combat.json
python tests/transitions.py --compare index.html --build /tmp/step79.html --frames 240 --cycles 1 --output /tmp/reverse.json
python tests/loading.py --compare /tmp/step79.html --runs 4 --output /tmp/loading.json
```
