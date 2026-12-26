# Step 78 — First live frame and mission entry consistency

The game now skips drawing more objects outside the viewport. The entry comparison found fewer drawing calls at every mission and entrance combination. The median cold entry was faster in this sample. Repeated deployments were mixed.

## Rendering changes

- Separate the loading bay stop, lane and exit markings from the moving truck. Check grilles, freight pads and totes before submitting artwork or clipping.
- Project camera and lamp mounts at their actual height. Check the security fan separately, since a camera outside the view can still illuminate a visible area.
- Test the rotating door faces and raised top separately. Include beacons, wedges, truck lights and the extended wall lights at Receiving. Keep opacity history and the occlusion list intact.
- Leave simulation, sight, random draws, floor resolution and visual effects unchanged. An experiment that used a canvas pattern for roof sampling changed pixels and was discarded.

## Measured results

[All 64 deployments](step78.csv) used windowed Chromium 156.0.8078.79 at 1280 × 720 on an AMD EPYC 9V74 host with a four-core quota. SHA-256 prefixes for the packed builds were `8edfab27b111` and `19703768f7d0`. The cold test used two pairs per mission, each launch in a fresh process over loopback. The repeat test used six rounds of all four missions with one page per build. Both tests alternated build order and compared seeded deployment state.

Times below are medians in milliseconds except the last row. Each test starts at **Deploy** after the map and briefing are ready. The first live frame simulates 50 ms of play. The final wait ends on the next animation callback. It measures a refresh opportunity, without measuring physical presentation.

| Stage | Cold 77 | Cold 78 | Repeat 77 | Repeat 78 |
| --- | ---: | ---: | ---: | ---: |
| Mission setup | 12.9 | 17.5 | 7.6 | 8.2 |
| Simulation | 52.4 | 24.4 | 3.7 | 3.2 |
| Floor submission | 0.1 | 0.1 | 0.0 | 0.1 |
| Road, pads and grilles | 16.2 | 11.7 | 6.1 | 5.8 |
| Architecture | 33.7 | 30.5 | 22.2 | 22.8 |
| Lighting | 4.5 | 5.6 | 0.9 | 0.6 |
| Weather, smoke and optics | 0.9 | 1.4 | 0.1 | 0.1 |
| Audio update | 0.7 | 0.4 | 0.1 | 0.1 |
| Other frame work | 40.4 | 35.8 | 4.8 | 4.5 |
| Whole first frame | 162.1 | 111.2 | 40.6 | 39.7 |
| Refresh wait | 15.2 | 14.4 | 14.3 | 13.6 |
| **Deploy through refresh** | **204.8** | **158.4** | **62.4** | **64.0** |
| Slowest deployment | 408.4 | 237.7 | 281.9 | 293.8 |

The cold median difference was 46.4 ms. Five of eight pairs improved and the median within-pair saving was 21.4 ms. Surface submission improved in seven pairs and architecture in six. Unchanged simulation code also varied widely. The measurements cannot attribute the whole gain to drawing changes. The renderer high-water mark at map readiness stayed close to 546 MiB in both builds.

Thirteen of 24 repeated pairs improved. The repeat p95 rose from 130.5 to 143.1 ms. The first Paper Trail entry on each page was the slowest, with about 66 ms in simulation and 65–68 ms outside the named groups. The slowest cold Step 78 entry was Last Watch, with 108.5 ms outside the groups and a 38.2 ms refresh wait. These outliers warrant further work.

The first floor blit has a one-use timer. Later roof draws belong to architecture. Other work includes aiming, the visibility polygon, actors, equipment, the interface and ungrouped effects. Deferred canvas rendering can be charged to a later call. A displayed zero can mean a duration below the clock resolution. Stage medians cannot be summed to reconstruct the total.

## Visual checks

A separate test used all nine entrances in every mission. All 36 first live images, actor states and random streams matched. Selected display commands fell from 93,762 to 88,711 across those frames, a 5.4% reduction. The counter covers rectangle fills and strokes, text, path fills and strokes, clips and image draws. It excludes offscreen rasterization and occurs outside the timing runs.

The full 81.6 million floor pixels and 42 sampled frames matched, including rain, night vision, combat, camera turns, zoom, the hub and both training areas. Across a separate 36-frame moving firefight, architecture rectangles fell from 85,607 to 82,475, roof samples from 1,152 to 995 and wear samples from 2,324 to 2,191.

Expanded architecture tests matched unfiltered output in 1,620 checks, including rotating doors and the truck. Regression checks passed for freight, vehicles, camera feeds, door probes, lighting, night vision, shadows, projected geometry, queue cancellation, fallback, replay and hub transitions. The offline check saved four complete deployment records and 240 combat frames. Each stage breakdown summed to its deployment total and the profile marker survived.

## Sustained combat risk

Both 240-frame comparisons showed slower intervals on Step 78, including the reversed order. The seeded firefight state matched. The tests included rain, night vision, audio, replay and hub return. [Frame intervals](step78-combat.csv) are in milliseconds.

| Run order | Step 77 median / p95 | Step 78 median / p95 |
| --- | ---: | ---: |
| Step 77 first | 117.4 / 213.6 | 126.4 / 278.9 |
| Step 78 first | 120.0 / 238.2 | 136.9 / 377.3 |

The earlier cold entry and fewer draw calls do not establish a general speedup. Treat the combat result as a possible regression. Before promoting this branch, compare the new architecture and lighting checks separately under sustained combat and repeat on a hardware renderer where available.

Chromium reported SwiftShader with Canvas 2D `unavailable_software`. The hardware gate rejected this environment. Accelerated desktop performance, physical display timing and VRAM remain unverified.

## Reproduce

Use Python with Playwright, Chromium and a graphical session. Run timed tests separately in a focused window. Pass `--require-hardware` to the windowed tests to reject software rendering. Use the same viewport, zoom and power settings throughout.

```sh
git show a00ec01:index.html > /tmp/step77.html
python tests/entry_frames.py --compare /tmp/step77.html
python tests/architecture.py --compare /tmp/step77.html
python tests/rendering.py --require-worker --compare /tmp/step77.html
python tests/loading.py --compare /tmp/step77.html --runs 6 --output /tmp/loading.json
python tests/cold.py --compare /tmp/step77.html --runs 2 --require-worker --output /tmp/cold.json
python tests/transitions.py --compare /tmp/step77.html --frames 240 --cycles 1 --output /tmp/combat.json
python tests/transitions.py --compare index.html --build /tmp/step77.html --frames 240 --cycles 1 --output /tmp/reverse.json
python tests/desktop_check.py --missions /tmp/Night-Shift-Desktop-Check.html
```

The optional offline mission check exports stage timings under `deployments` in the saved JSON. Its four missions run in order on one page. The report includes gameplay timings after deployment and leaves the game profile untouched.
