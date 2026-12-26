# Step 84 — Repeated combat and release assessment

The comparison uses the same Step 77 baseline (`8edfab27b111`) and Step 82 game (`4945a9508595`) throughout. Steps 83 and 84 extend the test tools. The two fresh browser runs from [Step 82](step82.md) are included once. The third browser process ran four more cycles per page, with replay, a hub return and a new deployment each time. Both builds ran first three times. The first cycle on a page includes first use.

Every cycle includes 240 uninstrumented combat frames with audio, rain and ten nearby guards. The input clock advances 50 ms per frame. The test checks matching simulation state at 60-frame boundaries. Night vision is active on one-based frames 80 through 159. The other 160 frames use the weapon light. The encounter changes over time, so differences between these segments alone cannot isolate the cost of night vision.

[Paired measurements](step84.csv) are in milliseconds. Each row is a complete pair. The table below uses the median of six per-cycle measurements for each build. A lower value indicates a shorter interval. The p95 is the nearest-rank 95th percentile within each cycle.

| Interval | Step 77 (ms) | Candidate (ms) | Pairs with lower candidate time |
| --- | ---: | ---: | ---: |
| Combat median | 82.60 | 80.72 | 4 of 6 |
| Combat p95 | 122.95 | 124.80 | 2 of 6 |
| Night vision p95 | 107.45 | 124.10 | 2 of 6 |
| Weapon light p95 | 123.70 | 124.00 | 3 of 6 |
| Longest combat frame | 193.10 | 194.25 | 3 of 6 |
| First hub frame | 25.85 | 25.70 | 3 of 6 |

All three first cycles had a higher combat p95 on the candidate, by 19.5, 10.0 and 16.6 ms. The night vision segment also took longer at p95 in each first cycle. On reused pages, two of three combat p95 measurements improved. The largest change was a drop from 180.4 to 120.7 ms in the second cycle of the third process. Those three repeats share browser state and are correlated.

The 2,880 frames show a small change in typical spacing and a recurring first-use risk. The game rendered fewer commands and passed the image and gameplay checks in [Step 82](step82.md). These timings do not establish smoother combat. Keep the branch in review and compare first cycles separately on an accelerated desktop before release.

## Scope and remaining validation

The Cloud run used windowed Chromium 156.0.8078.79 at 1280 × 720. The hardware gate rejected SwiftShader with software Canvas 2D. These tests establish software behavior on one machine. They cannot measure a physical panel, graphics memory pressure or a hardware renderer. Human navigation, rank, detour and extraction feedback remain separate from the automated checks.

## Reproduce

Use a focused graphical session and run these commands sequentially with the same browser, viewport, display and power settings. Add `--require-hardware` to each browser command for an accelerated comparison. Keep stage profiling off. The first report sets the baseline. The summary checks matching browser and renderer metadata, build hashes, frame counts and simulation checkpoints. Keep all reports from a single machine and session.

```sh
git show a00ec01:index.html > /tmp/step77.html
python tests/transitions.py --compare /tmp/step77.html --cycles 1 --frames 240 --output /tmp/forward.json
python tests/transitions.py --compare index.html --build /tmp/step77.html --cycles 1 --frames 240 --output /tmp/reverse.json
python tests/transitions.py --compare /tmp/step77.html --cycles 4 --frames 240 --output /tmp/repeat.json
python tests/combat_report.py /tmp/forward.json /tmp/reverse.json /tmp/repeat.json --output /tmp/paired.csv
python tests/long_session.py --output /tmp/live.json
```

The [standalone 90-second test](step83.md) also runs without the Python toolchain. It records actual animation intervals and local timing context. The fixed-clock paired runs and real-clock report answer different questions.
