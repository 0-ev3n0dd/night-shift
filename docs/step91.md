# Steps 90–91 — Reviewing two routes

[Example from the scripted Paper Trail pair](step91.png)

The direct run took 51.73 seconds. With the detour, the operator reached Documents at 36.03 seconds, found the case in the west terminal at 79.40 seconds and extracted at 130.87 seconds. The case moved during this run. The extra 79.14 seconds cannot all be attributed to walking to Documents. Both runs used the same starting conditions.

Open the local launcher and choose two version 90 reports. The solid mint line represents the first file. The dashed gold line represents the second. A ring marks each operator at the selected time. Hide either line, drag the time control or select a completed objective, door stop or map check. A shorter run stays at its endpoint. The description above the diagram warns when plans or equipment differ. Earlier reports still work in the table.

Only opt-in reports include this path. Sampling starts every 0.25 seconds of mission time. At 1,536 points, the game keeps alternate samples and doubles the interval. Export includes the current endpoint, even between samples. Straight segments may cut corners. The first 128 map checks retain positions and durations. The first 40 door stops keep their existing detail. The operator's actions are recorded at interaction time, independently of sampling. The diagram contains room boundaries, not a collision model. It does not track guards, workers or unobserved courier movement.

## Verification

```sh
python tests/playtest.py
python tests/route_reports.py ../route-check
python tests/route_viewer.py ../route-check
```

All eight scripted runs across four operations matched the [Step 65 outcomes and elapsed times](step65.csv), including the unsuccessful Last Watch direct route. The synthetic 51-minute path used a two-second sample interval and kept its starting point and endpoint. The launcher test covers 375, 768 and 1440 pixel widths, event jumps, hiding a path, malformed records, older versions and local-only requests.

These are scripted checks. They cannot establish where a person became disoriented or whether a detour felt worthwhile. Ask for those details in the playtest notes.
