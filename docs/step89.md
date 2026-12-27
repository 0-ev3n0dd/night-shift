# Step 89 — Separating display timings

A player can now spend a few seconds looking at a very smooth map in the middle of a slow firefight. A single frame interval across both views can obscure how combat actually feels. The [optional comparison](../playtest.html) shows each view separately. There is no in-game performance overlay.

Report version 89 records which view was drawn and assigns the interval to that view when the next callback arrives. Night vision, rain and gunfire use the same snapshot, so changing inputs between callbacks cannot change the preceding sample. These three categories only include mission frames. The first mission frame after the map or security desk appears both under **Mission view** and **First frame back**. Switching between two tactical displays or resuming after a pause does not count as a return to the world.

Four additional fixed histograms use 8,016 bytes of counters per active playtest. Normal play does not allocate them. The launcher accepts versions 65, 67, 70, 82, 85 and 89. Reports before version 89 lack these separate timings. Versions 85 and 89 can both verify the starting equipment and mission layout.

## Checks

On Chromium 156.0.8078.79, 1280 × 720, SwiftShader, game `87b6eed1b918`, the [alternating display check](step89-views.csv) made ten visits each to the map and CCTV at the Security desk. The test independently grouped the 184 measured intervals by the requested view and verified every count, median and p95 against the game report. Each interval is rounded to the nearest millisecond before computing the reported percentiles.

| Display | Samples | Median (ms) | p95 (ms) |
| --- | ---: | ---: | ---: |
| All | 184 | 17 | 70 |
| Mission | 84 | 61 | 77 |
| Map | 50 | 16 | 17 |
| CCTV | 50 | 16 | 17 |
| First mission frame back | 20 | 58 | 66 |

The first frame back took about as long as drawing the mission in this sample. These data do not rule out larger spikes on other routes or machines.

The [90-second audio-enabled run](step89-combat.json) exercised rain, gunfire and night vision. All 1,393 intervals were mission frames. The first minute and final 30 seconds both measured 67 ms median and 83 ms p95. The worst interval was 150 ms. The browser audio device remained running for all 1,394 callbacks. Audible quality, physical GPU performance, natural navigation and mission balance still need desktop playtesting.

The final build also matched the deployed game at all 36 entry frames and states, sampled CCTV images, full frames after closing the displays, and scripted simulation checkpoints.

## Reproduce

Run on a desktop with the browser focused. Add `--require-hardware` to the two windowed checks to reject software rendering.

```sh
python tests/playtest.py
python tests/repeated_views.py --output /tmp/dock09-views.json
python tests/long_session.py --output /tmp/dock09-combat.json
```
