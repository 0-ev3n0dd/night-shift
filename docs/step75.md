# Step 75 — First map allocation and rendering delays

The map was ready 438 ms earlier at the median over 16 launches. The longest interval between menu draws improved slightly in aggregate but varied by run. The first full-size draw still causes a visible pause. Prepared deployment was nearly unchanged.

Windowed Chromium 156.0.8078.79 ran at 1280 × 720 on an AMD EPYC 9V74 host with a four-core quota. The packed builds were Step 74 (`1055681b9519`) and Step 75 (`346748d44d9e`), identified by SHA-256 prefix. Chromium reported SwiftShader and Canvas 2D `unavailable_software`. The hardware check rejected this configuration. Physical GPU and VRAM validation remain open.

## How the first map is built

The facility occupies 12,000 × 6,800 pixels. A single four-byte surface is about 311 MiB before browser overhead. Setting the canvas dimensions, asking for a 2D context and writing the first pixel are separate events. A browser can defer committing the backing storage until the first draw.

The initial opaque fill remains a single operation. Step 74's split-fill experiment increased that cost. An additional Chromium check isolated a difference in clipping between an ordinary canvas and an offscreen canvas. A white fill through a 99 × 44 radius elliptical clip had 494 partially transparent pixels on the ordinary canvas and zero on the offscreen canvas. The original rendering path preserves the water edges.

Step 75 makes three changes around that first draw.

* Allocate the 204,000 navigation slots up front. Blocked cells share an immutable empty list. Cells with eight open neighbors get a list in the same order as the original traversal. Cells near obstacles still check both orthogonal neighbors before accepting a diagonal. Patrol setup reads the room already stored on the cell.
* Schedule the next timer before drawing each batch so its delay overlaps current work. The soft submission budget is 12 ms. Each 128-row strip gets grain and shading together with a forced yield every twelve strips. Early deployments still wait for the complete floor outside mission time.
* Reuse wall shading gradients by height or face length. Fixed local coordinates let the same gradient follow camera turns. Each cache holds at most 128 entries. Moving light, damage, occlusion and changing power still render each frame.

## Cold launches

[Individual runs](step75.csv) used a fresh windowed Chromium process and profile per mission and build. Every set alternated which build ran first by mission. Each build came from an ephemeral loopback server. Timing begins at navigation and excludes browser process launch and public network latency. Mission selection happens after map readiness. A mission name identifies the subsequent deployment, so a slow menu run cannot be attributed to that mission.

| Median over eight launches per build | Step 74 (ms) | Step 75 (ms) |
| --- | ---: | ---: |
| First menu | 1137.95 | 1031.35 |
| First menu callback alone | 41.10 | 60.30 |
| Context | 0.10 | 0.10 |
| Fill | 421.00 | 315.45 |
| Whole first batch | 423.85 | 317.95 |
| Longest subsequent drawing batch | 27.25 | 22.05 |
| After first batch | 2325.85 | 2214.20 |
| Longest gap | 578.60 | 548.15 |
| Full map ready | 4073.50 | 3635.40 |
| First live callback | 127.65 | 127.85 |
| Deploy through refresh | 174.10 | 177.80 |

The two sets of four pairs both improved median readiness, by 320 and 476 ms. Longest menu gaps moved in opposite directions, 569 → 643 ms and 625 → 395 ms. The single worst gap on Step 75 reached 1027 ms. The first fill itself is unchanged and highly variable. The median number of batches fell from 31.5 to 21. Avoid attributing the entire change in readiness to that difference. The timers overlap and medians cannot be added.

* **First menu** ends when the first menu callback returns. The CSV separates the duration of that callback from the time since navigation.
* **Context** times the first 2D context request for the facility. **Fill** times the first full opaque rectangle. The draw can include allocation, clearing, driver and raster work. No synchronous pixel readback forces completion.
* **After first batch** spans the end of the first timer callback through the first menu callback with a complete map. **Longest gap** is the largest interval between successive menu callback completions during preparation.
* **Deploy** starts at the prepared briefing for entry 03 and ends on the refresh following the first live frame. It excludes any early deployment queue. The browser may present the frame later.

## Sustained combat

[Per-pair timings](step75-combat.csv) cover two alternating pairs of 240 frames each. Each 12-second simulated fight has ten nearby guards, rain, two changes of night vision state, automatic fire and audio. The harness checks state every 60 frames, then visits replay and returns to the hub.

| Run in execution order | Median interval (ms) | p95 (ms) | Worst (ms) |
| --- | ---: | ---: | ---: |
| 1 · Step 74 | 107.00 | 205.3 | 704.6 |
| 1 · Step 75 | 113.00 | 202.3 | 614.7 |
| 2 · Step 75 | 103.15 | 186.4 | 342.6 |
| 2 · Step 74 | 116.90 | 279.8 | 510.4 |
| Pooled · Step 74 | 110.90 | 243.6 | 704.6 |
| Pooled · Step 75 | 107.30 | 197.6 | 614.7 |

The pooled interval p95 fell 18.9%. The two pairs disagreed on median frame time. Architecture took 36.8 → 36.3 ms at the median and 79.1 → 73.3 ms at p95. Simulation p95 varied from 45.2 to 32.8 ms despite matching gameplay state at each checkpoint. All four runs finished with 70 shots fired and 144 accumulated casings. These samples show less time in the slowest frames overall, with too much variation to credit any single optimization.

## Browser trace

The separate trace brackets the first opaque fill with performance marks. The automatic menu loop is disabled here. The combat trace uses the same seeded encounter for 60 frames, with marks bracketing each game callback and subsequent refresh. It counts the union of Chromium's recorded Skia drawing events on the renderer main thread to avoid double-counting nested calls. **Deferred** covers draw spans after the game callback returns and before the next refresh callback. Commit and finalization can contain those same spans. Renderer events omit other threads, driver work, GPU execution and display scanout. Tracing adds overhead, so compare the untraced runs above for pacing.

| One trace per build, Step 74 first | Step 74 (ms) | Step 75 (ms) |
| --- | ---: | ---: |
| Initial opaque fill | 1002.19 | 839.79 |
| CreateSkSurface inside fill | 0.05 | 1.26 |
| Median game callback | 136.70 | 71.30 |
| Median recorded drawing inside callback | 41.14 | 22.20 |
| Median wait from callback return to refresh | 48.63 | 27.83 |
| Median deferred drawing | 34.33 | 20.51 |
| Median commit time after callback | 44.21 | 26.51 |

The named surface creation event accounts for only a small part of the initial draw. The trace does not identify how much of the rest was memory commitment. Substantial drawing happens after the callback on both builds. With one instrumented run per build in fixed order, these values locate the work but cannot establish the size of a speedup.

## Verification

All 81.6 million floor pixels and 42 sampled frames matched Step 74. The 840 angle and viewport checks passed. In a separate 36-frame firefight, the renderer created 20 linear gradients for structures, down from 4,648. Both versions used 85,607 structure rectangles, 1,152 roof draws and 2,324 wear draws. Gameplay state matched at the end of that check.

All 204,000 navigation lists matched the original ordered traversal. Early entry, cancellation, patrols, facility access, timber destruction, hub and mission transitions, lighting, shadows, night vision, session recovery and collision tests passed. The cold test also compared mission state across builds for all eight pairs.

Run each timing test separately with a focused desktop window. Add `--require-hardware` to the timing and trace commands when checking accelerated Canvas 2D. Keep readback and allocation counting separate from timing.

```sh
git show eaf08bc:index.html > /tmp/night-shift-74.html
python tests/cold.py --compare /tmp/night-shift-74.html --output /tmp/cold.json
python tests/transitions.py --compare /tmp/night-shift-74.html --cycles 2 --frames 240 --stages --output /tmp/combat.json
python tests/canvas_trace.py --compare /tmp/night-shift-74.html --output /tmp/trace.json
python tests/architecture.py --compare /tmp/night-shift-74.html --allocations
python tests/rendering.py --compare /tmp/night-shift-74.html
python tests/early_entry.py
```
