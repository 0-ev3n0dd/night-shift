# Step 82 — Long-session frame stall diagnostics

The optional local playtest report now records up to five intervals of 50 ms or more during the first minute and another five later. Each section keeps the longest intervals in descending order. The comparison page shows the worst qualifying interval in each period when samples exist. The game HUD is unchanged.

## Reading a sample

- `activeMs` is the start of the interval in active play time. Mode transitions clear the previous timestamp so a pause cannot extend a sample. An interval crossing the minute belongs to the first minute.
- `gapMs` is the difference between consecutive animation timestamps. It uses the full interval, even when the histogram groups values of 500 ms or more.
- `callbackMs` measures execution from the start of the previous frame through HUD submission. It includes `simulationMs` for interval accounting and simulation updates, and `sceneMs` for aim, world, effects and interface rendering. Score and audio work also sit inside the callback.
- `betweenMs` uses the performance clock from the end of the previous draw to the start of the next callback. This can include deferred drawing, browser scheduling and refresh waits. The animation timestamps and callback times are sampled differently. Do not add these columns or treat them as GPU measurements.
- The view, night vision, rain, firing effects, particle count, casing count and audio voice count belong to the preceding draw. Only scalar values are retained. There are no screenshots, microphone data, input logs or device identifiers.

Open `playtest.html` next to the packed game. Choose **Start playtest**, then **Playtest report** from pause or the debrief. Download the report before restarting. The comparison tool accepts versions 65, 67, 70 and 82. Normal play leaves the recorder disabled. Reports stay on the device.

## Branch checks against Step 77

[32 rotated entries](step82-entry.csv) matched on deployment state. First-deployment median times were 114.95 ms on Step 77 and 111.50 ms on Step 82. Later medians were 51.15 and 49.65 ms respectively. These are instrumented measurements on four fresh pages per build.

[960 combat intervals](step82-combat.csv) used the default game with reporting off. All sampled simulation checkpoints matched. Both orders completed replay and hub return.

| First build | Step 77 median / p95 (ms) | Step 82 median / p95 (ms) |
| --- | ---: | ---: |
| 77 | 86.0 / 127.8 | 90.2 / 147.3 |
| 82 | 79.2 / 118.1 | 78.1 / 128.1 |

The median result changed direction with order. The p95 was higher on the branch in both comparisons. Keep this release risk open. These tests ran in windowed Chromium 156.0.8078.79 at 1280 × 720 with software Canvas 2D. SHA-256 prefixes were `8edfab27b111` and `4945a9508595`.

Across all 36 first frames the candidate issued 88,571 selected display commands versus 93,762 on Step 77. All first images, states, floor pixels and 42 sampled scenes matched.

## Reproduce

```sh
git show a00ec01:index.html > /tmp/step77.html
python tests/playtest.py
python tests/entry_frames.py --compare /tmp/step77.html
python tests/rendering.py --require-worker --compare /tmp/step77.html
python tests/first_use.py --compare /tmp/step77.html --output /tmp/entry.json
python tests/transitions.py --compare /tmp/step77.html --frames 240 --cycles 1 --output /tmp/combat.json
python tests/transitions.py --compare index.html --build /tmp/step77.html --frames 240 --cycles 1 --output /tmp/reverse.json
```

The playtest check uses synthetic intervals to exercise exact boundary conditions. It verifies downloaded data, the ten-sample limit across two periods, the preceding view, pause handling, reset, report compatibility and local-only requests.
