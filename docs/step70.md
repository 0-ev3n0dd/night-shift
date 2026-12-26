# Step 70 · Session performance and audio recovery

## Scope

A private windowed Chromium 156.0.8078.79 session ran at 1280 × 720 on Linux with SwiftShader and software Canvas 2D. The host exposed no physical GPU. The Step 69 run lasted 150.52 seconds and the final Step 70 run lasted 163.9 seconds after setup. Each covered 1,524 refresh intervals in one tab. A separate range test accelerated 30 minutes of simulation. Physical GPU memory, audible quality on speakers, and multi-hour play remain open.

## Frame intervals

Each row compares Step 69 → Step 70 in milliseconds. The middle two columns give the median of three per-cycle measurements. The last column gives the longest interval across all three cycles. Lower is better. See [all 36 scene summaries](step70.csv).

| Scene | Median | p95 | Longest |
| --- | ---: | ---: | ---: |
| Firefight | 120.10 → 126.60 | 262.70 → 258.00 | 721.90 → 696.70 |
| Firefight replay | 27.60 → 19.50 | 66.20 → 50.10 | 157.50 → 128.70 |
| Hub after combat | 36.70 → 38.40 | 53.90 → 64.80 | 177.90 → 163.20 |
| Paper Trail | 97.10 → 93.85 | 198.80 → 185.30 | 496.30 → 725.50 |
| Extraction replay | 17.30 → 17.20 | 38.50 → 36.10 | 319.30 → 153.30 |
| Hub after extraction | 28.85 → 33.80 | 43.30 → 75.30 | 58.90 → 226.00 |

Firefight replay intervals fell most consistently. The p95 for combat and the scripted mission also fell, but typical combat intervals and both hub p95 values increased. The longest mission interval rose to 725.5 ms. The first Step 70 cycle was particularly slow. The earlier prototype with slightly different replay scaling also gave different timings. Each build ran separately, Step 69 first. Host load and build order may influence these results, so they do not establish a general frame rate gain.

Every cycle used a six-second simulated firefight with ten guards, rain and two night vision transitions. The operator fired 33 rounds. After review and a hub visit, the driver completed the direct Paper Trail route in 51.73 simulated seconds at rank A. It then replayed the extraction and returned to the hub. The test checked foreground focus, running output, signal at the master bus, ambient loops, and the absence of active mission voices in review and the hub.

The test uses real refresh callbacks and a fixed input clock. Combat advances 50 ms per frame. The full route advances six 30 Hz simulation ticks per displayed frame. Those intervals include the cost of six updates. They are unsuitable as a live FPS estimate. The baseline harness isolated playback randomness and both builds kept camera shake off the route driver's random stream. Session duration excludes initial page load.

## Graphics

- The 12,000 × 6,800 port remains at full resolution. Its RGBA pixels alone require about 311.28 MiB. Discarding the temporary grain tile saves 1 MiB of canvas pixels and lets its 1 MiB CPU array go out of scope.
- At 720p the estimated total was 314.93 MiB in combat, 317.66 MiB during replay and 330.15 MiB in the hub. A replay keeps just one scaled background of at most 2,097,152 pixels. Larger views draw directly. Exiting review drops the background. Repeated resize notifications with identical dimensions leave the main surface alone.
- A first cache implementation slightly changed sampling at fractional offsets. The final cache retains the original transform. Replay comparisons at 1280 × 720, 999 × 613 and 2048 × 1400 matched the direct draw exactly. Thirty gameplay comparisons also matched the release across weather, night vision, combat and camera changes.
- At successive post-extraction hub visits, Linux reported 985.92, 1016.63, 1067.34 MiB of renderer resident memory and 50.45, 54.09, 58.39 MiB for the GPU process. Renderer residency grew 81.42 MiB from the first return to the third, despite a constant canvas estimate. These process totals include unrelated browser resources. The run allowed normal garbage collection. It cannot distinguish delayed reclamation from continued growth. Neither process residency nor the canvas estimate measures device VRAM.

## Audio

The mixer keeps one context and six ambient loops. The game skips new one-shot sounds while the device clock is stopped. A user gesture resumes a suspended context or rebuilds a closed context with fresh scheduling deadlines. Sample selection, pitch and generated effects have an independent random stream. Warm caches and muted playback no longer change the random draws used by the simulation.

The final session sampled up to 48 simultaneous one-shot voices. Decoded PCM at post-extraction hub returns measured 10.23, 10.88, 11.29 MiB as additional takes entered the cache. These numbers count unique sample and ambient buffers plus impulse responses. They exclude the browser's internal mixer and decoder allocations.

The range stress test fired 1,350 rounds, held at 144 physical cases and settled at 49 cached takes. It ran 60 updates per simulated second and rendered every five simulated seconds. Audio ran on real time, so compressed bursts reached the 120-voice limit. This test checks bounds and cleanup. It cannot demonstrate that every shot is audible at normal speed.

The recovery test suspended and closed real Web Audio contexts, verified recovery on keyboard input and cycled 24 deployments with delayed sounds. After forced collection, none of 24 retired hub canvases, 24 replay canvases or 24 sampled voice objects remained reachable through weak references. This does not rule out other sources of renderer growth. Separate tests covered positioning, reflections, ventilation, hearing, vehicle noise, guard calls, casing sounds, hub transitions and report compatibility.

## Reproduce

Use Python Playwright with Chromium on the path. Run each windowed session separately with the same resolution and no other workloads. Keep the browser focused and confirm the reported graphics backend.

```sh
git show f8ea2a9:index.html > /tmp/night-shift-69.html
python tests/session.py --baseline /tmp/night-shift-69.html --output /tmp/step69.json
python tests/session.py --output /tmp/step70.json
python tests/session_recovery.py
python tests/range_soak.py
python tests/rendering.py --compare /tmp/night-shift-69.html
python tests/playtest.py
```

Use `--cycles 30` on both session commands to extend the comparison. Alternate the build order for repeat measurements. Each completed stage saves its results. For normal-speed human play use [the local playtest](../README.md#optional-playtest). Keep sound on, hold window size constant and compare the same route. Record audible interruptions separately from counts of frames with a stopped device.
