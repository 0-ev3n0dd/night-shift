# Paper Trail · Finding a way out

For a blind session, play once before reading this guide. Keep the report even if you lose. The game records routes only in local playtest mode.

## One witness, two outcomes

On shift 75332, both operators entered through West Transfer, found a freight worker in Receiving at 15.63 seconds and learned which bay held the shipment. Both lost the online records at 38.4 seconds. The difference started with what they asked the worker to do.

| Decision | [Take the worker along](runs/75332-loader.json) | [Arrange a meeting](runs/75332-rendezvous.json) |
| --- | --- | --- |
| First complication | The worker fled at 25.60 s. | The worker waited in Receiving. |
| Case collected | 41.83 s | 37.87 s |
| Evidence accepted | Carbon copy at 53.87 s | The worker identified the seal at 60.87 s. |
| Extraction | Distribution at 101.97 s | Lockdown diverted the team to Export east. The operator escaped at 121.10 s. |

The meeting took longer. It made the worker a viable source despite a purge and a disputed order. Lockdown came from the state of the port when proof was accepted. Asking someone to wait never triggers a diversion by itself.

Open **Paper-Trail-Witness.html** in the offline kit to follow both recorded paths. In the repository, open **playtest.html** and choose both files in **runs**. These are simulated routes.

## Choosing leads

Hold the map and tap Interact (defaults **Tab** and **F**) to cycle through alternatives. Release the map to keep the pin. Cycle to **Clear pin** to return to automatic guidance. You can still act on any other lead. The map stays live, and selecting an idea grants no evidence.

- **Work areas** mark both rooms on a scheduled run when they differ. A worker can leave either room. Stop a worker, ask them to follow and ask about the load. A tip identifies the bay. To prove it, show the original seal to that same worker. If you already have Dispatch paperwork, a clerk can countersign in their assigned room instead.
- **Wait or follow** changes how much danger the worker faces. Meet again with the case or bring the worker along. Panic interrupts the check. After a worker flees, the regroup pin shows the previous meeting place. Find the worker, wait for them to calm down and ask them to follow again. Restraint or misconduct prevents cooperation. If the signer dies before reaching safety, you lose that proof. The case stays with you.
- **Records and witnesses** can establish proof independently. A live truck, observed courier, Dispatch order or captured queue changes the options. Check a docked truck before it leaves, trail a moving courier, take the order to Vale or consider a ledger export. A live reader and the correct credentials still matter.
- **Archive recovery** starts at the actual breaker. If maintenance restores power before removal, the pin returns to the breaker. Once you have the drive, verify it at Customs. Temporary outages point to the correct power room. Permanent reader damage closes that path.
- **Handoffs** can change even if Vale signs at the assigned X. Keep moving to the new X and bring Vale if you want her to escape. A signature alone cannot award her career badge. The tactical map shows the cause of the diversion. A booked freight gate still has its own power, time and lockdown restrictions.

## Blind sessions still needed

1. Observe an unprompted attempt. Before showing alternatives, ask which clue the player trusted, where they thought the case was and why. Compare that answer with the first recorded clue and the first pin kept when the map closed. Looking at a clue does not establish comprehension.
2. Repeat the same plan, entry and kit. Change a single decision about an escort, a reader or a document. Compare time to pickup, time to proof, actual exit, lost leads and failed holds. Include interrupted runs. When X changes, ask what caused the diversion and which exit the player expected.
3. Repeat across western and eastern starting positions. Record whether a guard actually delivered the case after a reassignment. A request and a completed transfer are different events.
4. On a physical desktop, keep resolution and graphics settings fixed. Record hardware and browser in the notes. Compare the frame interval, first frame back from the map, rain, night vision, gunfire and audio stability. Report perceived input delay separately.

No human data or physical desktop timings are included. Rank targets and mission clocks remain unchanged.

## Scripted comparisons

### Reference build

The [50 reference runs](baseline.csv) used the deployed game at 091e957, ten consecutive shifts beginning with 75332 and five strategies per shift. All began at West Transfer with identical starting conditions within each group. This sample compares routes under the investigation rules before the Step 168 changes.

| Opening preference | Extracted | Median successful time | Median shots on success |
| --- | ---: | ---: | ---: |
| Recover using the first lead | 8/10 | 100.55 s | 22 |
| Order and Vale | 7/10 | 86.17 s | 20 |
| Admin export | 9/10 | 92.13 s | 24 |
| Disable Security before export | 9/10 | 86.97 s | 21 |
| Clerk countersignature | 6/10 | 64.72 s | 16 |

The clerk route was fastest among successful attempts but lost four of ten. The Vale strategy hit the simulation time limit once. Admin strategies may fall back to another lead. The table describes the initial intention. The CSV records the proof actually secured, including losses after verification.

### Freight contacts

[Receiving](receiving.csv) was a first pass on the new witness mechanic with one marked post. Each policy got a tip on only two of ten shifts. Ten of the 20 attempts ended while waiting in the work area. In 75341 the operator returned with the seal, obtained proof and died on the way out. This led to marking both stops on cross-room shifts and a way to seek a contact again after they panic. The pins use public shift information, never the live position of an unescorted worker.

[West Transfer](west.csv) used the two-stop work route. Both policies obtained the same tip on seven of ten shifts. All seven escorted contacts fled during the trip. In the return strategy, the operator managed to issue Wait six times and used the seal as proof three times. The remaining runs succeeded through the carbon copy or Dispatch. Both policies extracted ten times, with median times of 108.77 s for the escort strategy and 125.40 s for the return strategy. Waiting did not guarantee safety. In 75335 both workers fled and both runs needed B.

The [Receiving retest](receiving-retest.csv) used the same ten starts and checked the second work area. Matching fingerprints verified the starts. The driver obtained a tip on eight attempts, up from four, and extracted on ten attempts, up from three. Eight ended in losses. Two stalled in Sorting on the same shift, 75337. Replaying the stall found a surrendering guard and a fighting guard together directly ahead. Both work pads were reachable on the navigation grid. The driver stopped after six replans. Keep this encounter for a human check.

The retest changed the driver's search behavior as well as the map. These results cannot isolate the effect of the new pins. The carbon copy still supplied eight of ten successful proofs at Receiving and fifteen of twenty at West Transfer. Check whether human players discover the witness option before making B harder to reach.

The two policies begin identically. They try the nearest scheduled worker for up to 40 seconds and use ordinary investigation leads if the worker route fails. One takes the contact along. The other asks them to wait if the command is available and allows more time to return to them. A pair can end before that choice ever arises. The driver uses internal geometry and actor state for movement, sight checks, combat and issuing commands. It selects objectives through revealed leads. It runs 30 simulation updates per second without rendering, human input or changes to actor positions. Matched fingerprints check the starting layout, roster, weather and random state.

The first pass and West Transfer were recorded during development. The Receiving retest used the revised build. The later build also keeps a regroup pin at the last meeting point after the worker panics and checks booked freight access when Vale signs under lockdown. The scripted driver switches to other evidence after a lost escort. It never attempts the manual regroup path.

### Delivery checks

In five staged checks a guard started at the shipment after Security changed the delivery. The guard walked the route, opened doors as necessary and delivered the case. The printed slip stayed unchanged. Returning to the original bay paired the tag. The deliveries were Tool Cage to Checkpoint, Sorting to Dispatch, Warehouse B to Returns, Quarantine to Clean Hall and Survey to Dry Dock. Only the courier and doors advanced during the walk. This checks delivery mechanics in isolation. Live interruptions and the time a human takes to investigate still matter.

On 75334 at Receiving, a live Security request at 4.87 s led to a completed delivery. The network records were erased at 39.87 s. The operator obtained a Dispatch order at 44.90 s, recovered the relocated cargo at 85.57 s and matched the physical order. The transmitter compromised Distribution at 93.20 s and the operator left via Export east. This was a simulated mission with the whole facility running.

### Browser measurements

In Chromium 156, five matched starts gave median idle update times of 1.130 ms on the release, 0.808 ms with automatic guidance and 1.034 ms with a worker pin. Each measurement includes the normal interaction lookup after one second of warmup and excludes drawing and audio. A concurrent run during the contact trials produced 3.131, 4.242 and 2.465 ms respectively. Shared CPU load makes this unsuitable for inferring a speedup or predicting physical desktop frame pacing.

### Reproduction

Run the reference suite on the released game with `python tests/paper_strategies.py /tmp/reference`. For a fresh comparison on the current build use the following commands from the repository root.

```sh
node dev.mjs check --packed
python tests/dock09_inquiry.py
python tests/dock09_discovery.py
python tests/dock09_relocation.py
python tests/dock09_contacts.py /tmp/receiving.csv --entry 2
python tests/dock09_contacts.py /tmp/west.csv --entry 7 --reports /tmp/west
python tests/phase12_kit.py
git show 091e957:index.html > /tmp/dock09-091e957.html
python tests/phase12_cost.py --compare /tmp/dock09-091e957.html --discovery
python desktop/paper_playtest.py /tmp/paper-trail
```
