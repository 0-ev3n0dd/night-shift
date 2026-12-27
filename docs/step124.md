# Performance and display resolution

Choose **Settings → Render scale**. The default 100% preserves the existing resolution. 85% and 75% trade some sharpness for shorter frame intervals. The whole display including the menu scales. Aim coordinates, field of view, simulation, mission timers, shadow coverage, weather, lighting and the source map stay the same.

When holding a corner, the renderer can reuse one eye-level visibility outline. This saves 481 rays per repeat view. It checks eye position, height, angle and each relevant obstacle. Moving a door or cart, breaking glass, dropping below cover or a passing vehicle can invalidate the outline. Fog always edits a private copy. NPC perception, projectiles and dynamic shadows still run independently.

## Measurement

The table summarizes four alternating pairs in Chromium at 1280 × 720. Each pass sampled 42 frames after six warmups. These are the medians across the four runs. Timings are milliseconds per frame, with lower numbers indicating faster rendering.

| Scene | Median at 100% | Median at 75% | p95 at 100% | p95 at 75% |
| --- | ---: | ---: | ---: | ---: |
| Yard | 42.58 | 32.55 | 52.10 | 47.00 |
| Rain | 45.93 | 32.40 | 54.90 | 41.20 |
| Night vision | 49.55 | 33.88 | 62.05 | 43.20 |
| Firefight | 70.10 | 53.18 | 77.00 | 66.55 |

This compares two resolutions in the same build. It does not establish a speedup at the default resolution. Moving the camera prevents the stationary cache from helping these timed scenes. The full-resolution night vision cost identified in Step 105 remains open. The software renderer still has long combat frames at 75%. Check the same routes on a physical GPU.

## Verification

- Gameplay state, random stream, shots, health, shadow counts and sampled guards matched in all 16 timing pairs. The 75% display used 960 × 540 pixels at 1× pixel density, a 43.75% reduction in display pixels. The large map allocation is unchanged.
- At 100%, all 42 sampled frames matched Step 123 pixel for pixel. The full floor and startup random state matched too. Compared all 215,488 sampled eye rays against full collision queries. Repeated stationary queries cast zero additional rays until the view or a relevant obstacle changed.
- A separate trial with an opaque canvas showed mixed results, including a slower combat median. We kept the existing canvas format.

```sh
git show d63d93a:index.html > /tmp/step123.html
python tests/rendering.py --compare /tmp/step123.html
python tests/graphics_scale.py --runs 4 --frames 42
python tests/sight_effects.py
python tests/architecture.py
```
