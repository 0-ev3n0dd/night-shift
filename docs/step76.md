# Step 76 — First-draw hitch reduction and accelerated rendering validation

The longest menu interval fell in all eight paired launches. Its median dropped 77%. This improves responsiveness during floor preparation. The facility took about the same time to become ready, and both the first menu frame and prepared deployment took longer in this sample.

## Cold launches

[All 16 launches](step76.csv) used fresh windowed Chromium 156.0.8078.79 processes at 1280 × 720 on an AMD EPYC 9V74 host with a four-core quota. Each of four missions ran twice per build. Pair order alternated. The packed game SHA-256 prefixes were `346748d44d9e` and `2a3faf9bf420`. The game was served from loopback. Public download time is outside this test.

| Median per build | Step 75 | Step 76 |
| --- | ---: | ---: |
| End of first menu draw from navigation | 957 ms | 1,193 ms |
| Longest interval between menu draws | 442 ms | 103 ms |
| Complete map observed on a menu frame | 4,098 ms | 4,099 ms |
| Prepared Deploy through first live refresh | 172 ms | 201 ms |
| Renderer high-water RSS at readiness | 529 MiB | 563 MiB |
| Renderer high-water RSS after return to hub | 587 MiB | 576 MiB |

The worst interval was 1,551 ms on Step 75 and 201 ms on Step 76. The interval metric starts after the first menu draw. Callback timing cannot establish when pixels reached the display. All deployment state comparisons matched. The small sample leaves uncertainty about the entry slowdown. Recheck worker launch timing and contention before making more changes.

Memory readings use the largest Linux renderer process high-water mark at each checkpoint. They exclude other processes and graphics memory. Peak usage at readiness increased by 34 MiB at the median. Neither the lower post-return reading nor transferring ownership proves the GPU avoids extra copies.

## Rendering path

A prototype using separate floor bands changed 317,189 color channels in the second 12,000 × 1,024 strip. The full 12,000 × 6,800 surface remains intact. Its nominal four-byte pixel storage is 311 MiB.

A dedicated worker runs the same seeded painter on an OffscreenCanvas and transfers an ImageBitmap to the map canvas once. The main thread can keep rendering the menu or hub. On Step 75 the first main-thread fill took a median 291 ms. On Step 76 acquiring the bitmap context and submitting the completed bitmap took 0.3 ms. The latter excludes worker painting and deferred presentation. The separate trace measures only the marked calls on the main thread.

Offscreen clipping changed water edges. The worker now composites the original 33 pavement patches before shadows and lighting. The embedded PNG adds about 667 KiB of base64. The packed file grew from 12,557,009 to 13,242,670 bytes. Regenerating the sheet and repacking reproduced the candidate byte for byte.

Missing APIs, worker errors, transfer failure or a 30-second timeout return to the incremental main-thread painter. A synchronous consumer can stop an unfinished worker and finish the floor immediately. Only a complete map releases queued deployment. The worker is terminated and its script URL is revoked.

## Checks and limits

Full-floor RGBA and startup random state matched. So did 42 frames covering the yard, rain, night vision, combat, turning and zooming at two aspect ratios, the hub, range and course. The worker and injected transfer failure both passed early entry, cancellation and deployment. Separate tests covered the timer fallback, navigation, security feeds, replay, recovery, architecture, shadows, guards, night vision and playtest reporting.

A trace interrupted during a second windowed test failed the combat precondition. Rerunning in isolation matched the 60-frame combat state through replay and hub return. Median traced callback time rose from 123 to 135 ms and the median remaining wait from 38 to 47 ms. A single traced pair cannot isolate the effect of sampling the transferred floor. Repeat sustained combat without tracing before drawing conclusions about throughput.

The offline mission export produced a downloadable report with worker startup timing, four deployments and 240 combat frames. The saved profile marker survived and the only page request observed was the document.

Chromium identified SwiftShader and reported Canvas 2D as `unavailable_software`. The hardware gate refused this configuration. Accelerated output, frame pacing and VRAM still need a physical GPU. Browser support for acceleration alone cannot establish that the browser accelerates this particular large surface.

## Reproduce

Use Python with Playwright, Chromium and a graphical session. Run windowed tests one at a time with the window focused. Omit `--require-hardware` for software checks. Keep `--require-worker` to detect fallback on the candidate.

```sh
git show 0704e2f:index.html > /tmp/step75.html
python tests/ground_worker.py
python tests/early_entry.py
python tests/rendering.py --compare /tmp/step75.html --require-worker --require-hardware
python tests/cold.py --compare /tmp/step75.html --runs 2 --require-worker --require-hardware --output /tmp/cold.json
python tests/canvas_trace.py --compare /tmp/step75.html --require-hardware --output /tmp/trace.json
python tests/desktop_check.py --missions /tmp/Night-Shift-Desktop-Check.html
```

On a desktop without the test environment, open the exported HTML and keep it active. Choose **Run check** after site preparation and **Save results** at the end. The report includes startup, four deployments and 240 combat frames. The benchmark panel and local file loading affect timing. Record the browser graphics status and physical GPU separately.
