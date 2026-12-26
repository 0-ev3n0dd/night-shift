# Step 71 — Combat and hub transitions

Returning from replay took less time in every measured cycle. Combat results varied with run order. Physical GPU validation remains open.

## Windowed comparison

Two experiments used Chromium 156.0.8078.79 at 1280 × 720 on a four-core CPU quota. The cloud desktop exposed SwiftShader and reported Canvas 2D as `unavailable_software`. These numbers describe this software renderer. They cannot establish desktop GPU performance, VRAM use or audible quality.

* Separate runs kept each build in its own browser for six cycles. Step 70 ran first. The memory readings come from these runs.
* Four additional pairs ran in one browser with two isolated pages, switching which build went first each cycle. Only the foreground page advanced. Guard state, ammunition, shot and casing counts, player health and random streams matched within each pair.

The interval includes the time from one refresh callback to the next. The first hub interval starts **before** entering the hub. Setup measures the synchronous part of that interval. Each cycle includes a deployment, 60 combat frames with ten nearby guards, rain and two night vision switches, eight replay frames, hub entry and 24 stationary or turning hub frames. Fixed simulation deltas keep gameplay comparable even when a frame stalls. Audio uses the actual device clock. A clock and signal check runs during the test.

Values below are medians of per-cycle statistics in milliseconds. Each combat p95 is the 57th of 60 sorted intervals. [All cycle results](step71.csv) include outliers and setup times.

| Metric | Separate Step 70 | Separate Step 71 | Alternating Step 70 | Alternating Step 71 |
| --- | ---: | ---: | ---: | ---: |
| First mission interval | 314.85 | 460.35 | 442.55 | 718.70 |
| Typical combat interval | 111.40 | 132.72 | 133.90 | 131.10 |
| Combat p95 | 193.05 | 263.85 | 297.55 | 264.00 |
| Hub setup | 38.80 | 3.05 | 55.80 | 2.40 |
| First hub interval | 181.85 | 38.20 | 238.00 | 32.10 |
| Subsequent hub p95 | 81.50 | 101.50 | 104.60 | 101.55 |

The combat p95 improved in two pairs and worsened in two. Mission entry was slower in both aggregate comparisons. The slowest paired Step 71 deployment spent 779 ms in setup and 1,213.5 ms through the first frame. Investigate setup, first draw and presentation separately before attributing the delay to a single cause.

## What changed

* The hub and connected range share one deterministic floor. Re-entering the hub rebuilds collision objects, stations and targets while reusing the artwork. The timed course has its own floor. Hiding the tab during a mission releases the parked artwork.
* Combat skips offscreen brass, airborne debris, marks and door details. Structures keep updating fade history. Camera bounds include height and room for protruding geometry and mounted lights. The hub also skips distant range targets and architecture.
* Illuminated wall samples reuse the player's flashlight blocker list for the current frame. Wall samples lie within the floor cone. Each ray still checks for occlusion, door glass and smoke. Guards and projectiles keep their own visibility and collision tests.

All 42 frame hashes matched Step 70 across live play, viewport changes, hub visits, range and timed course. The geometry test checked 17,161 filtered rays against full local searches. The 5,296 wall rays considered 38,726 candidate objects in total, down from 630,224. All distances matched. The recovery test tracked 24 retired annexes, 24 replay surfaces, 24 voice objects and one discarded hub floor. None remained reachable after collection. Ten stability cycles also passed, including two replay rollovers and both extraction routes.

## Renderer memory

The hub artwork uses 2,180 × 1,830 × 4 bytes, or 15.22 MiB. With the artwork parked, estimated live canvas pixels in combat rose from 314.93 to 330.15 MiB. Both builds held 330.15 MiB in the hub. There is no floor per visit.

Linux resident set size (RSS) sums the Chromium renderer processes, which can include spare renderers, native allocations, shared pages and caches. The diagnostic requests garbage collection and memory pressure **after** gameplay in an isolated browser. The game never requests either operation.

| Hub checkpoint, MiB | Step 70 | Step 71 |
| --- | ---: | ---: |
| First renderer RSS | 817.7 | 824.4 |
| Sixth renderer RSS | 886.3 | 914.6 |
| Renderer RSS after collection | 680.3 | 681.8 |
| Renderer RSS after pressure | 678.8 | 679.4 |
| Used JS heap after collection | 38.44 | 38.43 |

In a separate two-cycle Step 71 probe, after the final hub check, audio shutdown and collection, clearing the full-site canvas reduced renderer RSS from 644.74 to 331.42 MiB. The JS heap stayed at 38.73 MiB. The 12,000 × 6,800 surface accounts for 311.28 MiB of pixel storage. This explains a large fixed cost. The first-to-sixth increase was recoverable in this test. A longer session could still expose growth. Clearing this map during play would discard artwork needed on the next mission.

## Reproduce

Use Python Playwright and a windowed Chrome or Chromium. Keep the browser focused, the desktop scale fixed and the machine otherwise idle. Add `--browser /path/to/chrome` to select a browser. The hardware gate rejects a software fallback. Drop `--require-hardware` to reproduce a software run.

```sh
git show e8a54e1:index.html > /tmp/night-shift-70.html
python tests/transitions.py --require-hardware --build /tmp/night-shift-70.html --output /tmp/before.json
python tests/transitions.py --require-hardware --output /tmp/after.json
python tests/transitions.py --require-hardware --compare /tmp/night-shift-70.html --cycles 4 --output /tmp/pairs.json
python tests/rendering.py --compare /tmp/night-shift-70.html
python tests/render_geometry.py
python tests/session_recovery.py
python tests/stability.py
```

On other operating systems the JSON can omit Linux RSS. Check Canvas acceleration in `chrome://gpu` and capture dedicated and shared GPU memory with the platform performance monitor. Record adapter, driver, display refresh rate and early versus late samples. A reported capability alone cannot confirm where each canvas is stored.

### Offline desktop check

```sh
python tests/desktop_check.py --transitions /tmp/Night-Shift-Transition-Check.html
```

Open the file in a desktop browser, choose **Run check**, and leave the window focused. The file plays reduced-volume gunfire. **Save results** stores three cycles locally, including raw frame intervals, resolution, build hash, estimated canvas and audio sizes and voice counts. The offline version uses an in-memory profile. It does not request process memory, pressure or device identifiers. Verify acceleration separately.
