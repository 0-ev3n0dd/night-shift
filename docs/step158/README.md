# Phase 12 · Campaign field guide

[Paper Trail](../step154/README.md) opens the campaign. Choose Operator 02 or 03 to carry results across chapters. Operator 01 allows standalone practice. Hold Interact to pick from overlapping actions. No new keys are required.

## Short Fuse · Step 155

The electrician starts in the Workshop. Find them, ask them to stop and then follow, and lead them to the unit you want completed **second**. Release Interact once that reader reaches halfway. With the electrician nearby and power on, hold Interact again and pick **Assign tech**. They wait at that reader. Complete the other unit yourself.

The electrician needs four uninterrupted seconds of network access after the first disarm. A lockdown, reader outage or lost Security link interrupts confirmation. The original countdown keeps running. Restoring service allows another attempt. Panic, injury to a protected person, death or recalling the electrician can end the assignment. Check the map before relying on them.

You can still finish locally or through Security with the right credentials. Completing B first saves the radio log in the campaign. Assigning A to the electrician is one way to make that happen. Assignment alone never saves the log.

## Open Channel · Step 156

Use a Security card to arm the recorder at the Security desk **before** linking the relay. Keep the network and relay powered through ten seconds of actual upload progress. Time away from an idle relay cannot create a recording. A cut during capture loses the intercept.

Recover the stored recording in person at Security. The reader needs power to release it. A power interruption after storage preserves the recording. Destroying the console loses it. A stored recording can qualify for extraction even if the live upload is incomplete.

The saved Short Fuse log or a recovered backup cipher identifies the buyer on the recording. Without either, taking the encrypted copy leaves the buyer unidentified. A decoded recording supplies identity independently of the continuous-trace bonus. You can still finish the relay locally or forward a packet at Dispatch.

## Last Watch · Step 157

Restrain a guard and choose **Call for calm** nearby. Each speaker can make one appeal, up to two speakers in a deployment. A restrained supervisor has more authority. Vale, buyer identification and a recovered duty roster lend weight to the appeal. Harm to protected people closes this option.

Nearby listeners weigh the call against confidence under pressure, experience and aggression. Doors, distance, machinery and hearing damage reduce reach. Active combatants refuse. An unconvinced guard can investigate the speaker. A local call still works during a network outage. The one-time Security broadcast remains separate. Account for everyone before the operation ends.

## Campaign checks · Step 158

The staged campaign test uses ordinary interactions and settlement, with positions and encounters arranged for repeatability. It carries evidence from an Archive drive and Vale’s gate rescue through technician-assisted disarm, a decoded recording, and a local appeal. It checks ending 3 and the four operator backups. The previous release accepts all four, and the new build accepts a previous operator file.

The stability test exercised ten deployments and hub returns in one Chromium tab, including two 7,200-sample replay rollovers. The tracked retired objects were released after each return. Post-collection hub heap ranged from 28.54 to 28.89 MiB over cycles 3–8. This checks JavaScript memory. Physical desktop frame pacing, graphics memory and human balance remain open.

### Repeated routes and timing

The combined build reproduced [the 50 Paper Trail CSV rows](../step154/paper.csv) and the five sample routes. Four complete reports matched byte for byte. The clerk report differed only in the canvas allocation estimate, 315.11 MiB versus 314.93 MiB. The eight earlier demonstration plans produced seven extractions. Last Watch’s direct attempt failed at 154.27 seconds. Its roster run took 312.33 seconds with nine responses. These older comparisons exercise the original and Step 145 solutions. The new electrician, recording and local cooperation paths have staged tests and still need full human runs.

| Operation | Step 145 median | Phase 12 median |
| --- | ---: | ---: |
| Paper Trail | 0.355 ms | 0.329 ms |
| Short Fuse | 0.123 ms | 0.131 ms |
| Open Channel | 0.116 ms | 0.117 ms |
| Last Watch | 0.105 ms | 0.109 ms |

Each cell gives the median cost of an idle simulation tick and interaction lookup across five matched starts in headless Chromium 156. The script alternates build order, warms up for 60 ticks and times 180 more. These small differences can reflect normal scheduling noise. The sample excludes drawing, GPU work, combat and input latency.

### Reproduce

With Chromium and Python Playwright available, run from the repository root.

```sh
git show e0ef9a4:index.html > /tmp/night-shift-step145.html
python tests/phase12_campaign.py --compare /tmp/night-shift-step145.html
python tests/phase12_cost.py --compare /tmp/night-shift-step145.html
python tests/phase12_kit.py
python tests/fuse_technician.py
python tests/channel_record.py
python tests/local_appeals.py
python tests/charge_followups.py
python tests/stability.py
python tests/branch_routes.py /tmp/night-shift-branches
```

The electrician changes the Short Fuse roster fingerprint. The Step 140 follow-up test now checks both the full roster and the original fingerprint with just the electrician omitted. Its door stop and both Staff Room attempts are preserved.

### Human sessions still needed

- Repeat the [Paper Trail comparison](../step154/README.md#human-checks-still-open) from different entry points. Include losses and attempts where a prompt was hard to find.
- Try the same Short Fuse layout locally, through Security and with the electrician. Record how often an escort stops at a door and whether the interruption is clear.
- Compare recording with and without the cipher. Check whether the debrief explains who was identified and which field bonus was missed.
- Compare one local appeal in a quiet room, under machinery noise and across a closed door. Check how readily the player can distinguish a refusal from a call that was never heard.
- Save paired playtest reports. Review failures and actual hardware results before adjusting deadlines, scoring or AI response thresholds.
