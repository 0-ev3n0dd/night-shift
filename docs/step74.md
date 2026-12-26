# Step 74 — Architecture rendering and startup hitches

## Scope

Step 74 preserves the facility layout, physics, simulation rates and art. The two packed builds were Step 73 (`e26bcfc2ebb7`) and Step 74 (`1055681b9519`), identified by SHA-256 prefix. Tests used windowed Chromium 156.0.8078.79 at 1280 × 720 on a four-core quota on an AMD EPYC 9V74 host. Chromium reported SwiftShader and `unavailable_software` for Canvas 2D. No physical GPU or VRAM measurements were available.

## Startup

The original renderer could submit the full 12,000 × 6,800 grain pattern, darkening pass and static lights in very few callbacks. The browser can delay rasterization until the callback returns. A timer around command submission alone misses that work.

* Keep the initial opaque fill in one draw. The first prototype split that fill too, and its median first batch took 417 ms versus 218 ms on the baseline in that trial.
* Apply the subsequent grain and shading in 128-row bands with the same world-space pattern. Even when submission is fast, pause every 16 bands. Also check the time budget during grain generation and between static lights.
* Keep the original canvas format. An opaque canvas passed the floor-only comparison but changed a moving yard frame. An offscreen worker changed puddle edges.

Each [fresh launch](step74.csv) used a new Chromium process and profile, a packed page served over loopback and the real menu loop. Each mission ran once per build. The first build alternated between missions. The mission names identify the subsequent deployment test. While the menu loads, the game has yet to choose a mission. Network latency from Pages and browser process launch time are excluded.

| Mission | Longest menu gap (ms) | Map ready (ms) | First live callback (ms) | Deploy through refresh (ms) |
| --- | ---: | ---: | ---: | ---: |
| Paper Trail | 1130.7 → 564.8 | 4507.0 → 3825.2 | 187.9 → 113.4 | 303.9 → 180.4 |
| Short Fuse | 707.9 → 611.7 | 4660.3 → 7217.7 | 198.4 → 147.9 | 252.3 → 208.6 |
| Open Channel | 778.5 → 618.9 | 4528.8 → 4226.6 | 188.4 → 174.9 | 226.4 → 213.9 |
| Last Watch | 650.8 → 868.7 | 4493.1 → 5805.2 | 106.0 → 149.8 | 169.7 → 196.1 |
| Median | 743.2 → 615.3 | 4517.9 → 5015.9 | 188.15 → 148.85 | 239.35 → 202.35 |

**Longest menu gap** is the largest interval between completed menu callbacks through map readiness. The longest floor timer after the first batch improved in all four pairs, with the median falling from 55.5 to 28.6 ms. The initial allocation and first drawing batch still dominated the timer measurements, at 599.8 → 456.9 ms. The first fill is unchanged in the final build, so the difference in first-batch time illustrates run variability.

**Map ready** measures from navigation to the end of the first menu callback with a finished floor. The first menu callback took 1434.85 → 1600.45 ms at the median. The median number of menu callbacks through readiness rose from 26 to 36.5. These runs show shorter interruptions overall at the cost of later median readiness. Neither improvement nor regression was uniform across pairs.

**Deploy** measures from the prepared briefing at entry 03 through the refresh callback following the first live frame, with audio running. It excludes time queued for an unfinished floor. These timings do not establish when the display physically showed the frame. Mission state matched across all pairs.

## Architecture

The renderer projects a wall's height as a single vector. Its horizontal components cancel in camera space. This avoids rejecting a surface based on its floor footprint alone and avoids widening the bounds as the camera turns. Ordinary elevated surfaces have separate face and roof checks. The full list still participates in foreground clipping and opacity updates. Training decorations, doors, illuminated loading walls and vehicles retain their extended artwork.

The stage test measures structures, casing and magazine draws, and the clipping work around those objects separately. Actor and device masking happen later. The architecture total also includes sorting, object shadows, dropped weapons and other setup. Browser rasterization can land inside any timer. The measured stages are nested and their percentiles cannot be added.

### Sustained firefight

Two pairs alternated build order at the same resolution. Each run used 240 frames at 50 ms of simulated time per frame, ten nearby guards, rain, automatic fire, two night vision switches, live audio, replay and a hub return. All gameplay checkpoints matched at 60-frame intervals, ending with 70 shots fired and 144 casings. [Per-run stage measurements](step74-combat.csv) include medians, p95s and maxima.

| Run in execution order | Median frame interval (ms) | p95 (ms) | Worst (ms) |
| --- | ---: | ---: | ---: |
| 1 · Step 73 | 170.05 | 346.6 | 553.5 |
| 1 · Step 74 | 143.70 | 338.1 | 744.2 |
| 2 · Step 74 | 118.50 | 261.3 | 555.9 |
| 2 · Step 73 | 162.10 | 428.5 | 1067.4 |
| Pooled · Step 73 | 165.80 | 373.8 | 1067.4 |
| Pooled · Step 74 | 128.45 | 303.9 | 744.2 |

| Timer across 480 frames per build | Median (ms) | p95 (ms) |
| --- | ---: | ---: |
| Structure drawing | 50.75 → 40.00 | 104.7 → 96.4 |
| Object clipping | 0.40 → 0.40 | 2.6 → 2.0 |
| Casing and magazine drawing | 0.50 → 0.50 | 2.8 → 2.1 |
| Architecture total | 53.30 → 42.60 | 111.9 → 100.4 |
| Simulation | 20.65 → 15.85 | 68.2 → 52.9 |
| Entire game callback | 122.25 → 92.75 | 298.0 → 239.8 |
| Time outside the callback | 42.85 → 34.55 | 92.4 → 72.0 |

The median and p95 improved in both pairs. The worst frame in the first pair was slower on Step 74. Variation in unchanged simulation work makes it difficult to attribute all the gains to the new bounds. Structure drawing still accounts for most architecture time. The next investigation should distinguish command submission from deferred browser rasterization and measure the cost of the first allocation separately.

## Visual checks

An isolated viewport test compared 840 renders with the same surfaces painted without culling. All pixels matched across ten examples, twelve headings and seven edge positions. The examples include a timber panel, a door and a wall on the illuminated loading lane.

A separate 36-frame firefight counted actual drawing calls at the same scripted focus changes. Final scene state matched. Structure calls to the rectangle helper fell from 95,777 to 85,607. Roof image draws fell from 1,394 to 1,152 and surface wear draws from 2,593 to 2,324. These are submission counts, independent of elapsed time.

The ground comparison matched all 81.6 million pixels and the original startup random state. All 42 sampled frames matched across moving scenes, camera transitions, hub, range and course. Early Deploy, cancellation, all 204,000 navigation lists, hub and training transitions, lighting and moving shadows passed. The offline export preserved the test save and recorded all three new stage timers on 240 frames.

## Reproduce

Run the two timing commands separately in an active, fixed-size desktop session. Pass `--require-hardware` to each for accelerated validation. Use `--runs` on the cold test to collect additional sets of four pairs. Pixel checks and drawing counts run separately so readbacks and counters do not skew timings.

```sh
git show f490d9f:index.html > /tmp/night-shift-73.html
python tests/cold.py --compare /tmp/night-shift-73.html --output /tmp/cold.json
python tests/transitions.py --compare /tmp/night-shift-73.html --cycles 2 --frames 240 --stages --output /tmp/combat.json
python tests/architecture.py --compare /tmp/night-shift-73.html
python tests/rendering.py --compare /tmp/night-shift-73.html
python tests/early_entry.py
python tests/desktop_check.py --missions /tmp/night-shift-desktop.html
```

The offline mission check saves `structures`, `clipping` and `objects` per frame in `sustained.combat.stages`. It measures prepared deployments and combat. Fresh browser startup requires the separate cold test.
