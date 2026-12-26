# Step 68 · Desktop frame pacing under load

The windowed comparison ran on a **software-rendered Linux desktop**. The host exposed no physical graphics device. Chromium 156 reported SwiftShader and software Canvas 2D. The results describe this virtual display only. A hardware-accelerated desktop run remains open.

## Frame intervals

The median is the typical gap between browser callbacks. The 95th percentile (p95) describes long gaps. Lower numbers are better. Each cell compares Step 67 → Step 68 in milliseconds, pooling both orders of the same test.

| Scene | Intervals per build | Median | p95 | Longest |
| --- | ---: | ---: | ---: | ---: |
| Rain | 160 | 112.55 → 92.50 | 243.20 → 193.50 | 596.30 → 335.20 |
| Night vision | 160 | 98.75 → 98.50 | 243.90 → 168.90 | 644.30 → 407.40 |
| Sustained combat | 480 | 133.35 → 136.70 | 260.80 → 227.00 | 538.80 → 491.00 |

The typical combat interval increased by 3.35 ms even as its p95 fell by 33.8 ms. The runs were sensitive to host load. The first rain run had a longer p95 with Step 68 and the second night vision run had a longer p95 with Step 68. The second pair reversed the build order. The size and direction of any gain on a gaming PC require separate measurement.

| Scene | Pair | Step 67 median | Step 68 median | Step 67 p95 | Step 68 p95 |
| --- | --- | ---: | ---: | ---: | ---: |
| Rain | 1 | 103.80 | 95.35 | 184.70 | 211.90 |
| Rain | 2 | 117.90 | 89.55 | 261.40 | 171.70 |
| Night vision | 1 | 124.35 | 92.35 | 303.90 | 140.90 |
| Night vision | 2 | 84.45 | 99.70 | 118.40 | 218.10 |
| Sustained combat | 1 | 137.15 | 139.40 | 279.10 | 231.30 |
| Sustained combat | 2 | 130.85 | 132.75 | 228.10 | 225.90 |

## What ran

The reference is [the Step 67 release](https://github.com/0-ev3n0dd/night-shift/commit/1a1627591b4827f8128691b234de7c24195208f6). Each build used a separate context in windowed Chromium, a 1280 × 720 viewport and the same seeded input. The browser window had to stay visible and focused. Runs included the opening frames and used an active weather front. Audio was muted.

- Rain and night vision each ran 80 frames with three nearby guards. The night vision pass used the same camera sweep through the yard with active guard flashlights.
- Sustained combat ran 240 frames with ten nearby guards, repeated bursts, reloads and night vision toggles at four and eight simulated seconds. Each run fired 69 player rounds and reached the 144-object casing and debris limit.
- For repeatability, the game advanced by 50 ms per frame, six 1/120-second updates. Real refresh times were measured separately using the browser clock. The test checks health, ammunition use, simulation time, random state, guard motion, cover choices and case count every 20 frames. Pixel reads ran separately from timing.

## Changes and verification

Profiling the release showed several guards searching for cover on the opening frame and repeated work in scene drawing. Each guard now remembers occupancy and sight checks for one search. The next search reads live door positions, actors and smoke again. Low-cover checks use nearby props within the travel and contact bounds. Rain reuses the roof outlines and splash locations. Night vision retains its viewport gradients and updates gain and glare every frame.

A trial change to map transparency altered the rotated image and was discarded. All 30 sampled frames in the final render comparison matched byte for byte at three viewport sizes. The game retains the same rain density, resolution, guard counts, simulation step and debris limit.

Across a separate four-operation check and warm-up, all 28 cover searches chose the same positions and paths. All 240 simulation snapshots matched. Within the searches, occupancy calls fell from 8,516 to 4,327 and cover height calls fell from 257,156 to 2,933. Those counts describe the search workload only.

Eight focused suites passed covering guards, shadows, night vision, weather, cross-system interactions, rendering geometry, integration and local playtests. An intermittent crouch test put a randomly placed worker between the operator and its target. Both builds reproduced the same three interceptions in 80 deployments. The test now checks the worker explicitly before checking the unobstructed shot.

The exported desktop check ran through a local Chromium test origin and downloaded a JSON report with 80, 80 and 240 samples. It preserved a pre-existing storage entry and made no extra requests. Direct file navigation was blocked on this managed desktop.

## Reproduce

Use Python Playwright with Chromium on the path. Run windowed tests on an idle desktop with the game focused. The script prints the graphics device and Canvas 2D status. Check those before interpreting the timings.

```sh
work=$(mktemp -d)
git show 1a16275:index.html > "$work/step67.html"
python tests/pacing.py --compare "$work/step67.html" --runs 2 --output "$work/intervals.json"
python tests/cover_search.py --compare "$work/step67.html"
python tests/rendering.py --compare "$work/step67.html"
python tests/desktop_check.py "$work/desktop-check.html"
```

The standalone HTML runs the current build at the browser's actual window size. It uses a temporary profile and sends no results. Keep the window focused and unchanged until the comparison table appears. **Save results** downloads a local JSON file containing resolution, frame intervals and shot and casing counts. A standalone report measures one build. Use the same window size, browser, power mode and graphics settings for repeat runs.
