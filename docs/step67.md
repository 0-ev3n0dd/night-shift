# Step 67 · Rendering and frame pacing

**Results were mixed.** The ten-guard firefight showed the largest reduction in long waits between frames. Its 95th percentile fell from 238.3 to 200.6 ms. The night vision median increased by 3.85 ms, and the rain front's 95th percentile rose by 11.1 ms. All 30 sampled images matched the [Step 66 release](https://github.com/0-ev3n0dd/night-shift/commit/63ceaaefcec13bb78e719bbb8b1b14b7a722154f) pixel for pixel.

## Frame intervals in milliseconds

Lower is better. The median describes typical frames. The 95th percentile (p95) shows how long the slower frames took. Each cell shows Step 66 → Step 67.

| Dock 09 scene | Median interval | p95 interval | Median callback work |
| --- | ---: | ---: | ---: |
| Yard, normal weather | 88.00 → 85.45 | 140.7 → 136.9 | 72.55 → 70.35 |
| Rain front | 94.60 → 89.85 | 126.2 → 137.3 | 74.10 → 67.90 |
| Rain front with night vision | 85.85 → 89.70 | 139.4 → 122.5 | 53.95 → 55.05 |
| Rain front with ten guards firing or reacting | 140.40 → 136.50 | 238.3 → 200.6 | 103.25 → 97.10 |

Headless Chromium 156 on Linux ran the packed builds at 1280 × 720 in separate contexts. The camera turned through the same yard with three nearby guards or ten in the firefight. The test kept their flashlights active, raised player health and used the same seeded inputs. The game advanced at a fixed 1/60 second per frame to keep the two simulations aligned. Audio was muted. Browser refresh callbacks ran at their actual speed.

Each scene used three paired runs with alternating build order, six warm-up frames and 30 measured intervals per run. Each column reports the median of that statistic across the runs. Intervals measure the real gap between callback starts. Callback work covers updates and drawing commands. It can exclude deferred painting. The test reads pixels in a separate pass.

These short samples were sensitive to host load. Individual runs sometimes reversed the overall result. For example, the firefight p95 pairs were 181.1 → 200.6, 269.3 → 313.6 and 238.3 → 161.0 ms. The cloud timings do not predict desktop FPS. Long frames remain a problem here. Validate the rain and night vision results on a hardware-accelerated desktop before tuning further.

## What changed

- The visibility mask still traces 481 rays. Each 15° group shares a conservative list of obstacles, rebuilt during that draw. Flashlight and door probe beams retain their original corner rays, smoke and actor shadows.
- The renderer keeps a local list of static building pieces. Doors, destruction, truck movement and opacity changes stay live. Camera bounds include shake, focus, pitch, screen scale and probe movement.
- The game skips offscreen rain strokes, splash rings, light sources, markings and character draws. Rain density, silhouettes, texture resolution and the night vision composite remain unchanged. Glare checks discard fixtures beyond the original 380-unit range earlier.

Across 12 firefight frames, 11,865 grouped rays examined 45,873 obstacle candidates. The same rays with ordinary spatial queries examined 1,198,083. Every hit distance matched. The geometry suite also compared 3,690 door rays against the full level and checked 512 camera selections, including cache boundaries.

The image checks covered 20 moving yard frames with focus, weather, night vision and combat plus ten threshold and camera transitions at 640 × 720 and 1536 × 640. These are sampled views. Desktop GPU output and long sessions remain unverified.

## Reproduce

Run from the repository root with Python Playwright and Chromium available. Keep other browser jobs idle for timings. Omit `--runs 3` to check only the images and simulation.

```sh
work=$(mktemp -d)
git show 63ceaae:index.html > "$work/step66.html"
python tests/rendering.py --compare "$work/step66.html" --runs 3
for suite in render_geometry shadows night_vision lighting changing_conditions probe integration cross_system guards ballistics campus focus playtest
do
    python "tests/$suite.py" || exit 1
done
```

The integration check now forces a delivery at deployment. Its old assertion could intermittently expect a truck in the static casing index. The game has checked moving truck parts separately since Step 66. The test now verifies the dynamic registration and rejects stale static entries.

## Desktop follow-up

Start an [opt-in playtest](../playtest.html), hold the same window size and repeat a plan in the same browser. Include a pass through the yard with night vision and rain. Save both JSON reports, then select them together in the launcher. The comparison shows median and p95 intervals, with sample counts. Prioritize slowdowns that recur on the same route across several runs.

Intervals use browser animation timestamps before the game caps elapsed time. Pauses and the first frame after resuming are excluded. Night vision, local outdoor rain and gunfire can overlap. Gunfire means a projectile or muzzle flash was active. Bins are rounded to milliseconds with 500 ms and above grouped together. Only the summary goes into the local report. Version 65 files still open alongside version 67 files.
