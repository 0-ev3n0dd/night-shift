# Phase 6 visual and performance checks

[Character poses and armory preview](step100.md) · [Test sources](../tests)

The latest measurements cover the packed isometric game including the material, lighting, particle and interface changes. Step 100's measurements cover the character pass alone.

## Review at playing scale

- The mission table uses the space below the map to describe the goal in two lines. The briefing keeps the mission and field tasks in separate columns. The combat HUD leaves the center free of permanent prompts.
- Menu clicks and selection were exercised at 800 × 900, 1280 × 720 and 1920 × 800. The armory uses the in-game painter for all uniform and armor combinations.
- The floor worker and the synchronous fallback should produce the same ground and seed. Compare pixels **within** the current build, including changing flashlight angles, focused aim, strobing shots, camera transitions, repeated hub arrivals, free practice and the course.
- The deployed game has different artwork. Compare simulation states and timing across versions. Test movement and pose constraints separately since the world state checks do not cover every joint.

## Timing results

Headless Chromium 156 in the cloud at 1280 × 720. Four pairs per scene in alternating order. Each run drops six warmup frames and samples 42 browser callbacks. Values below are medians across runs in milliseconds. The p95 column summarizes the individual runs' 95th percentiles.

| Scene | Median gap, Step 95 → 105 | p95 gap, 95 → 105 | Median callback work, 95 → 105 |
| --- | ---: | ---: | ---: |
| Yard | 40.37 → 41.80 | 48.70 → 52.75 | 31.80 → 32.35 |
| Rain | 45.65 → 46.60 | 53.70 → 56.25 | 33.67 → 33.70 |
| Night vision | 47.15 → 49.60 | 56.50 → 57.60 | 29.15 → 30.75 |
| Firefight | 72.17 → 71.50 | 85.60 → 87.30 | 53.25 → 51.30 |

All 16 pairs agreed on elapsed time, random state, player shots and health, caster count and sampled enemy states. The largest median gap increase was 2.45 ms in night vision (5.2%). The firefight slowdown seen in the earlier sample did not repeat at the median. All four p95 gaps increased. The short runs are sensitive to browser scheduling. Check longer sessions on an accelerated desktop before drawing conclusions about player frame rates. Keep the [physical display and human route checks](step95.md) open.

## Reproduce

Run from the repository root with Git history, Chromium and Python Playwright available. Run timings alone. Omit the timing-only flag when the two builds are supposed to be visually identical.

```sh
git show 780d0fa:index.html > /tmp/night-shift-95.html
python tests/rendering.py --compare /tmp/night-shift-95.html --runs 4 --frames 42 --timing-only
python tests/materials.py
python tests/menu.py
python tests/hud.py
python tests/architecture.py
python tests/shadows.py
python tests/impacts.py
python tests/integration.py
```
