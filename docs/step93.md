# Step 93 — Matched Paper Trail regression

[50 route comparisons](step93.csv) · [Original scenarios](step63/method.md)

The driver ran each of the 50 scenarios twice, first on the deployed Step 89 game with normal recording and then on Step 92 with voluntary playtesting enabled. **The two builds matched on every scenario** across all fields returned by the driver, including event timing, contacts, health, worker outcomes, path samples and score. Each candidate replay also opened its route view. The browser used a 30 Hz simulation step and the existing recovery movement for blocked doors.

| Group | Extracted | Median change vs direct | Return overlap range |
| --- | ---: | ---: | ---: |
| Direct | 25/25 | — | — |
| West Transfer | 5/5 | +42.05 s | 67–100% |
| Cut power | 5/5 | +15.53 s | 100% |
| Delayed entry to objective | 4/5 | +116.87 s | 62–97% |
| Walk indoors | 5/5 | +5.34 s | 100% |
| Rescue attempt | 5/5 | +25.90 s | 4–97% |

Changes and overlap use completed pairs. Pair 01 already started at West Transfer and is excluded from that comparison. Return overlap measures the share of path samples within 120 game units of any point on the other return, averaged in both directions. A 100% result allows small differences in position and any difference in timing.

- The only loss was the delayed Sorting run in pair 11 at 48 seconds. Four of the five rescue attempts brought the supervisor out. Seven door stops were recorded across seven runs. No run reached the driver's stall or time limit.
- All five power and all five walking comparisons covered the same return corridors by this measure. Three of the four successful rescues had less than 50% return overlap. A useful human check is whether those detours feel worthwhile or simply longer.
- The route reports contained 164–748 position samples and used 7,098–17,923 bytes without survey text or frame timing. These tests advance the simulation directly. Human timing, frame pacing, audio quality and hardware rendering require separate validation.

The driver knows the layout and does not measure player confusion. The results support leaving mission timers and grades unchanged until matched human playtests are available.

## Reproduce

Use the two archived builds and a fresh output directory. The script also accepts a later working tree for regression checks.

```sh
git show 80479e1:index.html > ../step89.html
python tests/navigation_regression.py --compare ../step89.html --output ../navigation-results
```

The measured game hashes start with `87b6eed1b918` and `184f0e05fcec`. The CSV uses the same pair order as Step 63. Raw paths are generated locally.
