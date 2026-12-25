# Step 65 · Can players finish the detour?

## Human playtest

**No human sessions have been recorded yet.** The results below came from scripted play. The next decision is whether players can follow the markers, step clear of doors and finish the optional route without feeling forced to sprint. Keep the current rank times until we have that feedback.

Open [playtest.html](../playtest.html) from the extracted game folder in a desktop browser. Use the same difficulty, kit and entry for two runs of each operation. Start with the main objective only. In the debrief choose **Playtest**, record how it felt and download the report. Choose **Repeat plan**, take the blue assignment and save another report. The plan includes the same objectives, door restrictions, camera placements and entry. Patrols, weather and other events can differ. Switch the order for the next pair to reduce the effect of learning the route.

- **Paper Trail** — On an RFID sleeve plan, compare the return when the tag actually chirps with a silenced run. Record whether the chirps were audible and how they affected movement. A quiet run without a confirmed report is a separate case.
- **Short Fuse** — Check whether the optional task is reachable before its cutoff and whether the 45-second challenge is legible while the main fuse runs.
- **Open Channel** — Compare link pressure with and without the assigned equipment. The first broadcast always goes out. A mirror or scrambler changes repeat alerts.
- **Last Watch** — Check whether the site task changes the route to the final guards. Record whether a surrender or restraint was practical. There is no extraction on this operation.

Try a slower second pair. If a door stops moving, step back, then try **Reverse** if still blocked. Check Vault, Clearance, Permits, Security and Inspectors. Pause to record any obstruction, including the side you approached from. An incomplete run is useful evidence.

Reports are created in memory only when the game starts with `?playtest=1`. No account, upload or remote collection is involved. Review free-text notes before sharing. Game records still save normally. Select two JSON files in the launcher to compare outcomes, elapsed time, return time, alarms, door stops and feedback.

## Automated route checks

Each of the five old stalls was replayed on the released Step 64 build. In four cases, a door opening toward the operator stopped against them. The driver waited for that same door to finish. Security already cleared on the current schedule. The revised driver backs up for up to 0.58 seconds using ordinary movement, then recalculates its path. Collision, guard movement and hinge physics are unchanged.

| Previously stalled room | Route | Result | Backstep at |
| --- | --- | ---: | ---: |
| Vault | 02 direct | Extracted in 74.80 s | 14.33 s |
| Clearance | 13 direct | Extracted in 66.73 s | 41.93 s |
| Permits | 19 direct | Extracted in 90.47 s | 40.10 s |
| Security | 16 walking indoors | Extracted in 89.17 s | None |
| Inspectors | 04 decoy | Extracted in 128.93 s | 64.57 s |

## Matched starts

Each cell shows elapsed seconds, final HP and rank or outcome. Field challenges can succeed incidentally on a direct run.

| Operation | Direct | With site task | Task completion |
| --- | --- | --- | --- |
| Paper Trail | 51.73 · 100 · A | 130.87 · 100 · S | Sleeve at 36.03 s |
| Short Fuse | 46.43 · 100 · S | 85.57 · 100 · S | Timer at 28.80 s |
| Open Channel | 37.83 · 94 · A | 90.47 · 99 · S | Mirror at 29.97 s |
| Last Watch | 180.77 · 0 · Lost | 327.27 · 94 · S | Blackout at 16.63 s |

The sleeve run took 79.14 seconds longer and saw a transfer. It had zero pulses compared with four on the direct route. Both Short Fuse runs met the field challenge. The mirror added 52.64 seconds to Open Channel. One Last Watch run ended in combat, so its duration cannot be used to price the detour. One pair per operation cannot establish win rates, sound quality or human rank difficulty.

[Per-run data](step65.csv) · [Prior comparison](step64.md)

Run `python tests/playtest_routes.py /tmp/nightshift-65` with a fresh folder to generate the CSV and per-run traces in Chromium. The 30 Hz driver uses map knowledge, scripted aim and full enemy locations to select a destination on Last Watch. It only fires on visible targets. Fingerprints match starting conditions within each pair. Use `python tests/playtest.py` for door contact, task expiry, map bearings, report download, local comparison and reset checks.
