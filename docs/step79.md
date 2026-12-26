# Step 79 — Combat frame pacing and first-use stalls

The packed build SHA-256 prefixes are `8edfab27b111` (Step 77), `19703768f7d0` (Step 78) and `240cc0e68559` (Step 79).

## What changed

The view still uses 481 rays. Before testing 24 sectors, the renderer now excludes cover below the eye and footprints beyond reach. Short rear sectors use a separate list. Both lists are rebuilt from live geometry so crouching, swinging doors, vehicle motion and damage take effect immediately. Sloped shots and guard vision keep their own height checks.

The renderer also skips offscreen smoke, dust, splinters, impacts and muzzle flashes. The bounds include the elevation of the effect and both ends of a moving spark. A flash can still light the visible floor when the muzzle is outside the frame. These changes leave simulation rates, particle counts, random draws and the original artwork intact.

## Separating the Step 78 changes

[480 profiled frames](step79-layers.csv) compare two packed builds with two temporary hybrids. The architecture group covers doors, roofs, grilles, bay markings and freight. Lighting includes fixtures, CCTV, thresholds and room lights. Each page ran the same seeded firefight twice with sound, replay and hub return. The second pass reversed the order and reused the pages. Final simulation samples matched within each pass.

| Variant in first pass order | Median gap, first pass | Median gap, reverse | Architecture, first pass | Architecture, reverse |
| --- | ---: | ---: | ---: | ---: |
| Step 77 | 119.4 | 124.8 | 37.2 | 41.1 |
| Architecture only | 126.1 | 129.2 | 41.1 | 44.4 |
| Both groups (Step 78) | 101.0 | 129.7 | 33.5 | 40.2 |
| Lighting only | 137.7 | 105.8 | 40.8 | 35.2 |

All timings are milliseconds. Architecture alone tracked 4–7 ms slower than the baseline. Even with that code held constant, the lighting comparison changed direction. Unmodified simulation varied from 10.6 to 20.9 ms across runs. With only 60 frames per variant per order, page warm-up and machine load can dominate. The test cannot identify a single cause for the Step 78 slowdown.

## First use

[32 deployments](step79-entry.csv) rotate the starting mission across four fresh pages per build. On each page, the other three missions follow in campaign order, wrapping around. Build order alternates. The same seed and entry are used in both builds. Setup begins after briefing and floor readiness. Total time includes setup, the first live callback and the wait for the next browser refresh opportunity. The measurements exclude startup and do not measure physical presentation.

| Median (ms) | 78 first | 79 first | 78 later | 79 later |
| --- | ---: | ---: | ---: | ---: |
| Deploy to refresh | 208.2 | 123.7 | 73.0 | 63.3 |
| Setup | 29.3 | 11.9 | 8.8 | 8.1 |
| Whole live callback | 170.6 | 94.4 | 51.9 | 44.5 |
| Architecture | 59.5 | 30.5 | 22.8 | 22.3 |
| Guard decisions | 7.1 | 2.9 | 1.7 | 1.4 |
| Rays | 10.7 | 4.9 | 2.0 | 2.3 |
| Actors | 13.1 | 8.7 | 1.5 | 1.0 |
| HUD | 16.6 | 7.7 | 1.0 | 0.9 |
| HUD text | 8.5 | 3.2 | 0.2 | 0.2 |

All four first deployments and eight of twelve later deployments were faster in this sample. For every mission, starting first took longer than the median of its three later entries. Even Paper Trail went from 130.6 ms first to 94.2 ms later on Step 79. The cost follows first use across missions.

Later entries still had stalls. The worst Step 79 repeat was Last Watch at 356.3 ms with 114.4 ms in setup and 163.7 ms in simulation. The worst Step 78 repeat was 139.5 ms. Several unchanged stages varied substantially. Four first entries per build are too few to credit the observed improvement to the visibility or effect changes alone.

The timers overlap. Rays include guard and light queries as well as the player's view. Actor drawing covers the operator renderer. HUD text sits inside the HUD time. Instrumenting each ray adds overhead. Use these columns to locate work and keep them separate from normal gameplay benchmarks.

## Sustained combat

[960 frame intervals](step79-combat.csv) cover two fresh browser processes with opposite build orders, rain, ten nearby guards, night vision during the middle third and active audio. Each build advances 12 seconds of simulation per run. This test omits the diagnostic stage timers and pixel reads.

| Run order | Step 77 median / p95 | Step 79 median / p95 |
| --- | ---: | ---: |
| Step 77 first | 133.7 / 271.2 | 149.3 / 302.7 |
| Step 79 first | 149.0 / 369.8 | 120.9 / 243.2 |

The first build in each pair had shorter median and p95 intervals. The 15.6 ms median loss in one order became a 28.1 ms gain in the other. This leaves the earlier regression unresolved. Both builds matched on seeded combat samples every 60 frames, including player health, shot and casing counts, and guard state. Replay and return to the hub completed in all four runs.

## Deferred canvas work

A diagnostic page ran the same 60-frame firefight three times and omitted only the static roof map samples on the middle run. All three final state samples matched. The probe counted the deployment draw and the combat frames, with 1,434 roof locations and 131,735 other rectangle fills in each run. The gap median covers only combat.

| Pass | Median gap (ms) | First rectangle after roof over 1 ms | Total time inside those first rectangles (ms) | Other rectangles over 1 ms |
| --- | ---: | ---: | ---: | ---: |
| Normal | 150.5 | 434 | 2,662.0 | 11 |
| Skip roof samples | 169.9 | 0 | 1.5 | 19 |
| Normal | 93.3 | 246 | 1,907.2 | 6 |

Omitting the samples eliminated the long calls immediately after roof draws. It also produced the slowest overall median interval. The browser can finish queued work on a subsequent command or during the wait for a refresh. A faster callback alone gives little evidence of smoother play. Keep this control out of the release build. Trace the work between callbacks before changing the roof renderer.

A temporary experiment copied roof textures from the floor at native resolution with a padded border. Comparing repeated renders at five angles still found differences of 93–1,791 pixels at 1280 × 720. These copies were discarded. The game continues to sample the original map.

## Verification and limits

In 434 views, all 208,754 eye rays matched an exhaustive search. The number of footprints passed into sector filtering fell from 1,006,152 to 256,812 (74.5%). This count measures filtering work alone. Cases included every door at two angles, shattered panes, desk and crate height boundaries, and four truck positions.

In a synthetic edge test at 12 rotations, 1,494 of 10,260 particles required drawing. All pixels matched the unfiltered version. The separate geometry suite passed 3,690 door rays and 512 block comparisons.

Against Step 77, all 36 entry images and seeded states matched. The 81.6 million floor pixels and 42 sampled frames also matched, including zoom, combat, rain, night vision, the hub, the range and the course. The worker supplied the floor. Ballistics, impacts, lighting, shadows, night vision, the door probe, cross-system checks and hub-to-mission integration passed.

Windowed Chromium 156.0.8078.79 reported SwiftShader and Canvas 2D `unavailable_software` at 1280 × 720 with a four-core quota. The hardware check rejected this configuration. Hardware performance, VRAM and physical presentation remain open.

## Reproduce

Use Python with Playwright and Chromium. Run windowed tests separately, leaving the test window focused. Add `--require-hardware` to each windowed command to reject software rendering. Use the exact Step 77 and 78 snapshots for the temporary hybrids. Their splice points are specific to this pair of releases.

```sh
git show a00ec01:index.html > /tmp/step77.html
git show 3756675:index.html > /tmp/step78.html
python tests/combat_layers.py /tmp/step77.html /tmp/step78.html --output /tmp/layers.json
python tests/first_use.py --compare /tmp/step78.html --output /tmp/entry.json
python tests/transitions.py --compare /tmp/step77.html --cycles 1 --frames 240 --output /tmp/combat.json
python tests/transitions.py --compare index.html --build /tmp/step77.html --cycles 1 --frames 240 --output /tmp/reverse.json
python tests/roof_cost.py
python tests/sight_effects.py
python tests/render_geometry.py
python tests/entry_frames.py --compare /tmp/step77.html
python tests/rendering.py --compare /tmp/step77.html --require-worker
```
