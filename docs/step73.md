# Step 73 — Cold starts, first-frame stalls and sustained combat rendering

The first menu draw arrived about 3.1 seconds earlier at the median. The complete map took about four seconds in either build. Starting a mission as soon as possible can still involve a wait.

Windowed Chromium 156.0.8078.79 ran at 1280 × 720 on an AMD EPYC 9V74 host with a four-core quota. The browser reported SwiftShader and Canvas 2D `unavailable_software`. The hardware gate rejected this setup. These are software-renderer measurements. Physical GPU performance, VRAM use and actual display latency remain open.

## Cold entry

Each [row](step73.csv) used a fresh browser process and profile, loading one packed build over loopback. The builds were Step 72 (`b471c196e922`) and Step 73 (`e26bcfc2ebb7`), identified by SHA-256 prefix. One pair per mission alternated which version ran first. This small sample captures first use in Chromium. It excludes process launch, public network latency and cold disk caches.

**Menu** starts at navigation and ends when the first menu callback finishes drawing. **Map ready** ends at the first menu callback with a complete floor. After that, the test selects entry 03 and draws the briefing. **Deploy** starts with mission setup and ends at the refresh callback after the first live frame. It includes setup, simulation, drawing, audio and the refresh wait. The browser can present pixels later.

| Mission | Menu (ms) | Map ready (ms) | First live callback (ms) | Deploy (ms) |
| --- | ---: | ---: | ---: | ---: |
| Paper Trail | 4775.6 → 1066.5 | 4775.6 → 4089.5 | 196.0 → 90.2 | 353.6 → 154.1 |
| Short Fuse | 5431.6 → 1782.9 | 5431.6 → 4223.4 | 131.1 → 175.2 | 206.3 → 243.7 |
| Open Channel | 3873.5 → 1571.8 | 3873.5 → 3667.8 | 249.4 → 126.1 | 386.4 → 182.7 |
| Last Watch | 4140.0 → 934.7 | 4140.0 → 4585.4 | 129.6 → 142.5 | 184.4 → 175.3 |
| Median | 4457.8 → 1319.2 | 4457.8 → 4156.5 | 163.6 → 134.3 | 280.0 → 179.0 |

Mission setup fell from 58.7 to 35.2 ms at the median. First-frame simulation went from 37.25 to 32.95 ms. The subsequent refresh wait went from 34.45 to 16.55 ms. Short Fuse and Last Watch both spent longer inside the live callback. Last Watch also finished the map later. Repeat with more fresh profiles before attributing these differences to particular mission logic.

## What changed

* The menu and hub can run while the facility floor draws in batches. The timer targets 8 ms between yields. A single canvas operation can overrun that budget. Step 73 delivered 18–32 menu callbacks through map readiness with worst gaps of 354–595 ms. Step 72's single callback leaves no gap to measure, recorded as zero in the CSV.
* Early Deploy keeps the selected entry and shows **Preparing site** on the existing button. Backing out, losing focus or losing pointer capture cancels the request. The simulation clock starts after preparation. Direct mission rendering, replay and security feeds finish any remaining work before reading the surface.
* The floor uses an independent random stream and restores the active drawing context after each batch. An experimental worker changed puddle edge pixels, so the shipped drawing path still uses an ordinary canvas. Navigation allocates eight neighbor slots per cell and trims each list to the actual count in the original order.
* The visibility mask and flashlight beams reject more geometry outside each cone. Patrol lights account for beam direction at screen edges. Ceiling lamps skip offscreen glows. Ray count, light resolution, rain density and actor detail are unchanged.

## Sustained combat

Two pairs alternated order in one browser with isolated pages. Each run advanced 240 frames of 50 ms of simulation each. Ten nearby guards fought in rain with automatic fire, two night vision switches and sound, followed by replay and a hub return. All four gameplay checkpoints per pair agreed, including 70 shots fired and 144 accumulated casings at the end.

| Run in execution order | Median interval (ms) | p95 (ms) | Worst (ms) |
| --- | ---: | ---: | ---: |
| 1 · Step 72 | 119.15 | 281.8 | 398.9 |
| 1 · Step 73 | 124.80 | 275.4 | 556.1 |
| 2 · Step 73 | 118.25 | 241.9 | 668.6 |
| 2 · Step 72 | 137.50 | 333.3 | 1001.0 |
| Pooled · Step 72 | 126.50 | 314.2 | 1001.0 |
| Pooled · Step 73 | 121.45 | 257.6 | 668.6 |

The pooled p95 improved by 18%. The first pair had a slower median and worse maximum on Step 73. Browser scheduling, CPU contention and deferred canvas work all contribute to these intervals. Two pairs cannot establish a consistent speedup.

| Per-frame timer | Median (ms) | p95 (ms) |
| --- | ---: | ---: |
| Simulation | 16.45 → 15.50 | 58.5 → 49.1 |
| Audio update | 0.50 → 0.50 | 2.6 → 2.6 |
| Drawing and other callback work | 72.25 → 68.15 | 202.9 → 142.4 |
| Architecture within drawing | 41.40 → 39.30 | 119.2 → 82.5 |
| Entire game callback | 91.75 → 88.40 | 251.5 → 184.3 |
| Time outside callback | 32.80 → 31.95 | 81.2 → 66.9 |

The drawing estimate subtracts simulation and audio update time from the full callback. Architecture includes structures and occlusion of airborne casings and magazines. Time outside the callback includes the benchmark audio meter, scheduling and deferred drawing. These timers overlap and cannot isolate GPU time. The next investigation should split architecture into structure painting, clipping and moving object work, and trace the long menu gaps during floor preparation.

## Reproduce

Use Python Playwright and Chromium on a focused desktop. Keep the window size fixed and run one timing test at a time. Add `--require-hardware` to both timing commands for accelerated validation.

```sh
git show b7b193e:index.html > /tmp/night-shift-72.html
python tests/cold.py --compare /tmp/night-shift-72.html --output /tmp/cold.json
python tests/transitions.py --compare /tmp/night-shift-72.html --cycles 2 --frames 240 --stages --output /tmp/combat.json
python tests/early_entry.py
python tests/render_geometry.py
python tests/rendering.py --compare /tmp/night-shift-72.html
python tests/desktop_check.py --missions /tmp/night-shift-desktop.html
```

The early entry test holds the timer across clicks, keyboard input, cancellation and resume. It compares all 204,000 navigation lists against ordered traversal. The rendering test hashes all 81.6 million floor pixels in strips before checking moving scenes, camera transitions, the hub and training areas. Pixel reads run separately from timing. The offline desktop export measures prepared mission entries and records per-frame combat timers under `sustained.combat.stages`. It skips browser cold-start measurements.
