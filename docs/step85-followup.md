# Step 85 — First combat and matched playtests

[Release 7291f19](https://github.com/0-ev3n0dd/night-shift/actions/runs/52021518042) contains Steps 78–84 and the first Step 85 tools. This follow-up investigates the initial firefight and improves the comparisons used to evaluate the detour. Physical GPU results and human feedback are still open.

## Is the night vision pass responsible for the slow start?

In one 240-frame CPU profile, the four longest intervals were frames 16, 14, 2 and 4. All preceded the first use of goggles on frame 80. Three included more than 30 ms of simulation. The profile also showed guard post assignment during radio calls and repeated obstacle scans during retreats. Timings with profiling enabled are diagnostic.

A separate [control experiment](step85-optics.csv) replayed four 240-frame fights on the deployed game. A disposable page omitted only the final night vision composite in one pass of each pair. In each run the goggles were active on frames 80–159 and the weapon light was off during that segment. The same calls to exposure, detection, weather, sound and ballistics ran in both versions. All 60-frame simulation checkpoints matched. The control changes the image and is confined to the test.

| First pass | Normal median / p95 (ms) | Control median / p95 (ms) |
| --- | ---: | ---: |
| Normal | 74.30 / 99.30 | 64.75 / 79.90 |
| Control | 70.45 / 95.70 | 61.20 / 80.80 |

With the composite, the median night segment took 9.55 and 9.25 ms longer on this software renderer. Before goggles, the normal pass was already 3.30 and 2.30 ms slower. The effect costs time but cannot explain stalls before the goggles switch on. The game retains full resolution, color, glare, vignette and shadow effects.

## Guard response

When choosing a post, a guard now computes the candidate score before checking for occupants and tracing a line of sight. A cell that cannot beat the best valid score is skipped. The original order breaks ties. Retreating guards and workers stepping aside now use the same local obstacle lists as movement. The lists include moving trucks and allow for doors swinging beyond the frame.

- Across 16 deployments, all 608 guard positions and watch targets, 208 withdrawal results and 5,740 worker movement checks matched the release. The post search used 9,795 sight checks instead of 87,546 and 9,813 occupancy checks instead of 87,577.
- All 28 cover searches, 240 simulation snapshots and the 13 [scripted route results](step65.csv) matched. The scripted Last Watch direct attempt still ended in a loss. Checks for morale, cross-system behavior, night vision, guard behavior, replay and hub transitions passed.
- In the [first two timing pairs](step85-guards.csv) the guard changes alone reduced p95 from 90.1 to 86.3 ms and 91.3 to 90.2 ms. Both median intervals increased. This comparison used game hashes `4945a9508595` and `663b140e971f`.

## Final package

The [final fresh runs](step85-final.csv) used `4945a9508595` and `9f8497bf08af`, including the updated local playtest recorder. Each was a 240-frame firefight with rain, live sound, ten guards, 80 frames of night vision, then replay and a hub return. The first game alternated. Both pairs matched at all simulation checkpoints.

| Order | Release median / p95 (ms) | Follow-up median / p95 (ms) | Night vision p95 (ms) |
| --- | ---: | ---: | ---: |
| Release first | 65.80 / 90.40 | 65.85 / 87.80 | 88.20 → 92.70 |
| Follow-up first | 66.60 / 84.90 | 62.75 / 79.70 | 81.20 → 79.60 |

Overall p95 fell in both pairs. Night vision changed in opposite directions. The worst single frame in the release-first pair rose from 161.7 to 186 ms. These two pairs do not establish a general improvement or eliminate first-use stalls.

The [90-second check](step85-final-session.json) measured 1,396 intervals in rain with 59 shots and 0 stopped audio frames. The median stayed at 67 ms and the p95 at 83 ms across both periods. The longest interval was 150.0 ms. The real-clock session can simulate different shot counts from one run to the next.

All these comparisons used windowed Chromium 156.0.8078.79 at 1280 × 720 with SwiftShader. The default desktop validation command rejected that renderer before starting the benchmark. The explicit software run completed with matching build and device metadata.

## Comparing the same assignment

Open [the launcher](../playtest.html) and follow the [mission scenarios](step65.md#human-playtest). The opt-in version 85 report captures the issued loadout, empty pockets, room IDs, hostage location, initial door restrictions and cameras. These values are copied before anything is unlocked, disabled or swapped. Reports contain no account or device identifiers. Only the local automated desktop check adds browser and driver details.

The launcher flags mismatches and keeps the two event columns available without attributing a time difference to the detour. Versions 65, 67, 70 and 82 remain readable with a warning that a complete match cannot be verified. Patrols, weather and player actions can still differ. The comparison does not change ranks, timers, controls or the game HUD.

## Reproduce

Use Python with Playwright and a focused Chromium window. Save the baseline outside the checkout. The desktop command creates a new output directory, runs both first-use orders, four alternating cycles and a 90-second session. It checks the device and build identity before writing the combined CSV. Add `--browser` to select a Chrome executable. The default rejects software rendering. The Cloud diagnostic uses `--allow-software --fresh-only` to omit the four repeated cycles.

```sh
git show 7291f19:index.html > ../release.html
python tests/desktop_validation.py --compare ../release.html --output ../desktop-results
python tests/optics_control.py --build ../release.html --output ../optics.csv --require-hardware
python tests/guard_posts.py --compare ../release.html
python tests/cover_search.py --compare ../release.html
python tests/playtest.py
python tests/playtest_routes.py ../route-results
cmp docs/step65.csv ../route-results/step65.csv
```

For the original comparison of Steps 77 and 85, use the Step 77 baseline at `a00ec01` and run the desktop command from a checkout of `7291f19`. Keep human sessions separate from synthetic routes. Collect direct and detour pairs for all four operations before changing rank or extraction timing.
