# Step 64 · Mission pacing and extraction

## What changed

In Paper Trail, the briefing describes the activity already underway. The times below are the earliest opportunities for each event, in seconds from deployment. Available staff, check-ins, door access, travel, power and alarms still decide what actually happens.

| Schedule | Dispatch check | Tour | Break | Handover |
| --- | ---: | ---: | ---: | ---: |
| Early shift | 18–30 | 31 | 36 | 90 |
| Courier due | 1–3 | 12 | 28 | 44 |
| Watch change | 9–13 | 4 | 26 | 1 |
| Priority unload | 4–7 | 8 | 15 | 34 |

Priority unload starts with a truck already reversing, subject to clearance. A freight door in an outer building can now qualify if it crosses a planned route. The usual warnings and safety checks still apply.

The carrier can slow down to space out the alarm pulses or sprint to cover more ground. At full speed the alarm carries farther and chirps twice as often. A desk cut or the RFID sleeve silences it. The guards still have to hear the sound.

Each operation draws a site task and a field challenge. Either can qualify a run for S, as can a supervisor rescue or an unseen clear. S also requires finishing under the target time with at least 60 HP. The distance allowance uses the original case location and exit, so players can compare entries against the same target. See the [player guide](../README.md#planning-a-mission).

## Direct approaches

[Results by start](step64.csv) compare the 25 direct approaches from [Step 63](step63/README.md) with the same seeds, case origins, nearest entries, exits, hostage rooms and rain directions. The player ignores the optional tasks. New schedules can change subsequent events and random draws. This compares the combined changes, without isolating their individual effects.

| Metric | Step 63 | Step 64 |
| --- | ---: | ---: |
| Extractions | 22 / 25 | 22 / 25 |
| Driver stalls | 3 | 3 |
| Median successful time | 66.82 s | 66.80 s |
| S ranks | 22 | 3 |
| Case transfers started | 0 | 1 |
| Handovers started / finished | 0 / 0 | 7 / 2 |
| Trucks docked | 3 | 6 |
| Freight doors temporarily secured | 0 | 1 |
| Alarm pulses across all attempts | 70 | 125 |

**The rank change separated fast clears from unseen ones.** The three S runs all earned Ghost. The other 19 wins earned A. The three stalls occurred on the same starts as before, pairs 02, 13 and 19. No direct run ended in a combat loss.

**The facility was busier, but most returns followed the same path.** Four starts had priority loads, five had early handovers, five kept the original schedule and eleven had early courier checks. A guard picked up the case in pair 16. Pairs 15 and 20 completed a handover. The first truck locked a freight door in pair 23, but the driver did not have to reroute around it. Median return overlap was 100%. Only pair 09 fell below 75%, at 40.2%. There is little evidence yet that a faster alarm by itself changes the route a player will choose.

## Taking a detour

The driver used normal movement, combat and interaction to visit the blue marker before the case. The first start for each schedule happened to offer a decoy. Two additional runs used the first starts offering a sleeve and a trace. All six starts were retained. This sample is too small to estimate a player success rate.

| Pair | Assignment | Site | Completed | Time | Change vs direct | HP | Result |
| --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 01 | Decoy | Bonded | Yes | 97.10 s | +26.73 s | 100 | S |
| 02 | Trace | Bond Office | Yes | 84.87 s | — | 100 | S |
| 03 | Decoy | Weigh In | Yes | 83.47 s | +4.97 s | 57 | A |
| 04 | Decoy | Outbound | Yes | 72.87 s | — | 100 | Stalled |
| 07 | Sleeve | Documents | Yes | 108.77 s | — | 0 | Lost |
| 09 | Decoy | Bonded | Yes | 63.87 s | +23.20 s | 100 | S |

All six tasks were completed. Four attempts ended in extraction, one in combat loss and one in a driver stall. On pair 03, the detour gave a guard time to move the case. The operator completed the decoy but missed S by three HP. On pair 04 the driver completed its task, then stalled in Inspectors at (8754, 2970) on the way back to the case. Stalled times record the last simulated tick. Only paired extractions have a time difference.

## Reproduction and limits

Run these commands in the repository with Chromium and Python Playwright installed. Choose two fresh output folders.

```sh
python tests/timing.py /tmp/nightshift-direct
python tests/timing.py /tmp/nightshift-assignments --assignments
python tests/mission_orders.py
```

The direct run writes a CSV and one JSON trace per start. The assignment run writes six JSON traces. The driver runs at 30 Hz on Operator with map knowledge and strong aim. Six navigation retries count as a driver stall. The 270-second simulation cap is independent of the rank target. Return overlap measures the percentage of post-pickup samples within 120 world units of the other path, averaged in both directions. The CSV's `heard` counter samples a guard entering investigation at the end of a tick. It cannot attribute every response to a chirp.

Human testing is still needed for the previously reported door stalls, alarm audibility and the time targets. The other three operations have interaction tests only in this study.
