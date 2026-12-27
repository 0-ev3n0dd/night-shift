# Step 95 — Doors, return paths and display timing

[GitHub Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/52077318504) published `54ff249` including aimed door handling. The Pages build record and repository files matched the packed game and launcher. The cloud proxy denied a direct request to the public site. The browser check used copies of those files from the published commit.

## Navigation

The [local viewer](../playtest.html) can start both paths at the moment each run unlocks extraction. **Compare return paths** appears for two completed extractions with matching plans and starting kits. It fits the two routes to the available space. Earlier travel and interactions disappear while this view is active. A route may start between position samples, so the start position is interpolated. The two elapsed times come from actual mission events. Full comparisons still support interrupted runs and Last Watch.

The 13-run CSV matched the Step 65 record byte for byte. The same four scripted pairs as [Step 65](step65.md) reproduced their outcomes and times. They advanced the game at 30 Hz. No player feedback or real-time measurements come from those scripts.

| Operation | Direct finish | Site task finish | Direct return | Site task return | Return overlap |
| --- | ---: | ---: | ---: | ---: | ---: |
| Paper Trail | 51.73 s | 130.87 s | 44.46 s | 51.47 s | 93.1% |
| Short Fuse | 46.43 s | 85.57 s | 17.23 s | 26.70 s | 76.2% |
| Open Channel | 37.83 s | 90.47 s | 6.23 s | 6.30 s | 100% |
| Last Watch | Loss at 180.77 s | 327.27 s | — | — | — |

The [Step 93 overlap measure](step93.md) uses a 120-unit tolerance in both directions. Here it uses the exported operator samples from extraction availability onward. Each operation has one pair. In Paper Trail, 72.13 of the extra 79.14 seconds elapsed before extraction opened. The direct route produced four case chirps and the detour produced none. Short Fuse had the largest return difference at 9.47 seconds. These are good comparisons to repeat with players before adjusting timers or ranks.

![Aligned return paths on Paper Trail](step95.png)

The separate [50-run Paper Trail comparison](step93.md) replayed each case on the published game and on the Step 95 candidate `829958e63c55` with recording enabled. Every recorded simulation result matched. There were 49 extractions and one loss, again in the delayed Sorting run. The CSV matched the previous study in every field except file size. Empty display event lists added 13 bytes per report. The long synthetic recording test included 150 display returns and 900 characters of notes. The report occupied 41,414 bytes and retained 128 individual returns.

## Door stops

The scripted driver stepped out of the swing at Vault, Clearance, Permits and Inspectors. Those four approaches registered player obstructions lasting 0.20, 0.13, 0.17 and 0.23 seconds respectively. Security recorded 0.17 seconds blocked without the operator in the swing. All five attempts extracted. The duration sums blocked ticks, excluding gaps between them.

A manual swing releases immediately on contact. Earlier reports only counted doors waiting to clear, which missed these stops. New reports identify interrupted easing in each direction and guard bracing as separate events. They record the operator's position, never the guard's. Letting go voluntarily adds no stop.

## Combat and tactical displays

Chromium 156.0.8078.79 reported SwiftShader and `unavailable_software` for Canvas 2D. The hardware check rejected this environment. The measurements below used a focused 1280 × 720 browser on a virtual display. No human reports or accelerated desktop samples were available.

The [six comparison pairs](step95-combat.csv) compare Step 85 at `7291f19` with the deployed game at `54ff249`. Both orders ran in fresh browsers, followed by four alternating cycles in one browser. All four simulation checkpoints in every 240-frame pair matched. The columns labeled day cover frames with goggles off.

- In fresh sessions, combat p95 changed from 80.2 to 83.6 ms and from 85.1 to 82.1 ms. The direction depended on the run.
- In the final repeated cycle p95 reached 101.8 ms on the deployed build, against 78.7 ms on Step 85. The slowest interval was 244.6 ms on frame 43, before night vision. The next hardware check should include repeated fights.
- A separate 90-second run on the deployment recorded 59 shots and 1,401 intervals. The first minute and last 30 seconds both returned 67 ms median and 83 ms p95. No stopped audio frames were detected. These counters cannot measure audible glitches.

### Investigating the slower fourth cycle

I repeated four cycles with the deployed build going first and [stage timers enabled](step95-stages.csv). The fourth-cycle p95 was 76.3 ms on the deployment and 84.0 ms on Step 85. The earlier spike did not repeat at the same point. The timers add overhead, so keep this result separate from the six uninstrumented pairs.

On the deployment, [23 of 960 intervals](step95-stage-groups.csv) lasted at least 100 ms. Their median simulation time was 6.6 ms, close to 6.0 ms for shorter intervals. Scene drawing rose from 37.3 to 69.1 ms, including an increase from 23.7 to 39.6 ms for architecture. The median time outside the callback rose from 19.1 to 30.7 ms. These are separate medians from a software renderer. Some browser drawing can be deferred beyond the callback.

Individual outliers still had different causes. Cycle two's worst interval included 90.1 ms of simulation. Cycle three's included 159.9 ms drawing the scene. Keep both timers in the hardware investigation. Rendering quality and simulation rules are unchanged.

### Night vision and guard decisions

The [optics control](step85-followup.md) replayed the Step 95 candidate four times. The two disposable control runs skipped only the final goggles composite. All four runs matched simulation checkpoints. With goggles active, the normal and control medians were 67.70 and 57.35 ms in the first pair and 66.65 and 57.25 ms in the reverse pair. The software renderer spent more time on night vision in both orders. The shipped visual effects remain intact.

The original Step 85 guard comparison also reproduced 608 post assignments, 208 retreats and 5,740 worker checks. All 28 cover searches and 240 gameplay snapshots matched.

### First frame after closing a display

Version 95 records the position, mission time, source and interval for the first 128 returns to the mission. Each interval belongs to the frame just drawn. Pauses and switches between map and CCTV are excluded. The totals cover every return even when event storage fills up. Ordinary play has no playtest recorder.

The new standalone check runs ten map and ten CCTV visits after the 90-second firefight. Each visit includes five display frames, one return and three following mission frames. The first four mission frames warm up the scene. The independent interval log matched all 184 intervals per pass. For the two Step 95 checks it also matched the source and duration of every [first frame back](step95-returns.csv).

| Scenario | Mission median / p95 | Back from map | Back from CCTV |
| --- | ---: | ---: | ---: |
| Deployment, separate check | 60 / 79 ms | 59 / 78 ms | 58 / 72 ms |
| Step 95, separate check | 59 / 92 ms | 60 / 64 ms | 57 / 61 ms |
| Step 95, after combat | 58 / 68 ms | 57 / 62 ms | 56 / 60 ms |

Each source has ten samples per pass, so its p95 is the maximum. The data show no consistent extra cost on the first frame back here. They do not establish a speedup. Step 95 recorded 1,382 combat intervals before the combined display check, with 59 shots, 67 ms median, 83 ms p95 and zero stopped audio frames.

## Reproduce

Use a fresh output directory and keep the desktop window focused. The default desktop command requires hardware acceleration. For software diagnostics only, add `--allow-software` and label the results separately. The standalone HTML runs without Python after export and cannot verify an accelerated canvas.

```sh
git show 7291f19:index.html > ../step85.html
python tests/desktop_validation.py --compare ../step85.html --output ../desktop
python tests/desktop_check.py ../combat-and-displays.html --displays
python tests/optics_control.py --output ../optics.csv --require-hardware
python tests/guard_posts.py --compare ../step85.html
python tests/cover_search.py --compare ../step85.html
python tests/playtest.py
python tests/playtest_routes.py ../history
cmp docs/step65.csv ../history/step65.csv
python tests/route_reports.py ../routes
python tests/route_viewer.py ../routes
git show 54ff249:index.html > ../deployed.html
python tests/transitions.py --compare ../deployed.html --build ../step85.html --cycles 4 --frames 240 --stages --output ../stages.json --require-hardware
python tests/tactical_views.py --compare ../deployed.html
python tests/navigation_regression.py --compare ../deployed.html --output ../navigation
```

To repeat the measurements on the deployed build, run the original desktop command in a checkout of `54ff249` against `7291f19`. Run `python tests/repeated_views.py --output ../views.json --require-hardware` for the separate display sequence. For the hardware comparison use the same monitor, viewport and browser version for both games.

The open work is a physical desktop pass and [matched player runs](step65.md#human-playtest) across the four operations. Review the route, door stops, display returns and player feedback together. Keep the rank and extraction targets unchanged pending those results.
