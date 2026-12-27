# Balance pass · Dock 09

The baseline is the [Phase 9 build](https://github.com/0-ev3n0dd/night-shift/commit/fa7c3f5). All routes used Operator difficulty and the issued kit in Chromium. The 30 Hz driver controls movement, aim and interactions. It uses navigation data and reacts very quickly. These are repeatable system comparisons. A human success rate still needs measured playtests.

## Paper Trail

Each of 25 starting layouts ran twice with the same initial simulation fingerprint. The direct driver picks the entry closest to the starting case. Its counterpart changes one tactic. [All 50 runs](paper.csv) are included, including deaths.

| Plan | Extracted | Median time on success | S ranks |
| --- | ---: | ---: | ---: |
| Direct | 25/25 | 62.07 s | 0 |
| West Transfer | 4/5 | 98.82 s | 0 |
| Cut power | 4/5 | 73.90 s | 0 |
| Wait 110 seconds | 4/5 | 177.69 s | 0 |
| Walk indoors | 5/5 | 83.53 s | 0 |
| Rescue | 4/5 | 108.80 s | 4 |

All 50 runs drew attention. Thirty-eight ended at full health. The four S ranks went to rescues. Keep the extra minute for the escort. The sample favors direct play for speed and optional work for distinction. It gives little evidence on stealth.

## Other operations

The [other six runs](other.csv) used one matched pair per operation. They include the driver's door backstep behavior. One route prioritized the main objective and its counterpart visited the optional site first.

- Short Fuse took 50.07 and 103.50 seconds against a fixed 360 second par. Open Channel took 46.00 and 94.20 seconds against 330. Both had large margins even with a detour.
- For those two operations the new S time starts at 150 seconds. Add 15 seconds per started 1,500 units between charges and 15 per started 2,400 units from the assignment to the nearer main objective. Moving the entry point cannot inflate it. The fuse, transmit timer and mission failure conditions are unchanged.
- Last Watch ended in one death and one driver stall after 14 of 40 guards. A successful clearance now pays twice a recovery operation, or 840 credits on Operator. The old 540 barely exceeded the 470 paid for a relay. Surrender and lethal clearance pay the same base fee. Leave the time limit for S at 20 minutes until we have completed human routes.

The [six repeat runs](retuned.csv) matched on every recorded field except the intended time targets and base pay. The new times are provisional. Compare experienced and first-time players in all four missions, particularly stealth, an interrupted transmission, a long detour with an injury and Last Watch in a solo career. Keep save data and old best times.

## Reproduce

Run from the repo root. For the exact baseline, point the assessment at the Step 120 build. The CSV exporters only write to the named paths.

```sh
python tests/replayability.py /tmp/paper --jobs 3
python tests/export_balance.py /tmp/paper/runs.json /tmp/paper.csv
python tests/operation_balance.py /tmp/other.csv
python tests/balance.py
```

The separate balance checks sampled 50 plans for each mission, varied all nine entries, staged settlements for 12 difficulty and mission combinations, and checked all equipment prices. The new sampled S targets were 135–195 seconds for Paper Trail before a rescue, 195–255 seconds for Short Fuse and 165–210 seconds for Open Channel. These are sample ranges.
