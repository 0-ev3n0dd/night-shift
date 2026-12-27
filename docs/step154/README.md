# Paper Trail · Phase 12

Vale saw a shipment disappear from the port log. Bring back evidence of the transfer. You can switch approaches during play until you secure proof. The order is a physical document. A queue snapshot shows the scheduled movement. The tag shows a last known position. Each can lead somewhere different.

Open **Mission Select → Paper Trail**. Check **Tab** for leads and square evidence markers. Zoom to read room names. Approach the marked desk and use **Interact** (default F). Hold to open the wheel when several options overlap. A single timed action needs a continuous hold. The original pickup and the witness route still work.

## Decisions in the field

| Approach | What to do | Tradeoff |
| --- | --- | --- |
| Original case | Reach A before pickup, follow the trail to delivery, or recover the dropped case after interrupting a courier. | A sighting can arm a motion-sensitive tag. Running then makes the tag sound more often. |
| Signed order | Take the Dispatch slip and free Vale at H. Bring her inside X and sign together. | Both must remain inside during signing. A Security screenshot cannot replace the slip. |
| Admin export | Get the order, view the live Security queue before pickup, or document the courier. Bring a Terminal or Security card to Admin. | A linked export draws guards. During an alert, Customs must verify the flagged file. Disabling Security first allows a quiet copy. |
| Archive backup | Cut the Archive feed at its breaker. Remove the drive during the outage. Restore power at Customs if necessary and verify the drive there. | Restoration interrupts drive removal. A removed drive survives restoration. No card or network is needed. |
| Observation | Focus on the moving courier for about two seconds. Keep the carrier in sight while they cover ground. Match the recorded seal at powered Clearance. | Smoke, interrupted focus or a stopped transfer can cost the opportunity. A map signal cannot establish custody. |
| Freight clerk | Take the paper order to an unrestrained shift worker in Receiving, Bonded, Warehouse B, Bulk Freight or Export A. Ask them to stop and follow. Have them countersign in their own room. | Panic and misconduct can prevent cooperation. Keep the signer alive through extraction. Losing them reopens the case. |
| Supervisor | Restrain the guard with double chevrons and present a record. With the paper and a second source, the supervisor can verify it immediately. Otherwise confirm the statement at powered Clearance. | The supervisor must stay alive and in custody until verification. Misconduct closes cooperation. |

### Change the transfer

- With evidence and a Freight or Security card, request a reroute at powered Customs while Security is online. An available operator and courier still have to make the handoff. The case stays in the world. The destination can fail if power or access changes.
- With a record and Security card, issue a manual lockdown at Security. It interrupts the transfer, draws a local response and can lock doors. A courier already carrying the shipment drops it. The command cannot reveal a hidden carrier's location.
- A flagged ledger can be cleared at Customs, or cut Security and repeat the export at Admin. The earlier audit remains on record. Destroyed stations cannot accept a hold.
- Evidence without physical pickup leaves the shipment on site. It never grants a second case, a second extraction or a duplicate reward.

### Get out

X is always available once proof is secured. To add Y, book freight at Clearance with a Freight or Security card before committing. A verified backup, Customs audit, confirmed surveillance, worker signature or recovery of a redirected delivery also qualifies. Y opens a 60-second window at Warehouse B or Bonded west. A lockdown or local outage interrupts the three-second gate hold. The deadline continues. An escorted Vale can leave at either active handoff. Filing with Vale happens directly at X.

In **The Salvage List**, a successful extraction with a network trace or manual lockdown advances Short Fuse patrols. Verified surveillance, a backup or a supervisor statement marks a post. Vale must actually escape to grant her Security card. A failed attempt or a separate contract cannot overwrite the chapter lead.

## Matched trials

[All 50 attempts](paper.csv) cover ten consecutive scenarios, each with five approaches starting at West Transfer. The driver uses the same layout, starting roster, kit, shift, entry, and random state within a group. It steers, aims, shoots, operates doors and calls ordinary interaction functions. The simulation runs at 30 ticks per second without presentation. The driver can use internal positions for navigation. It never changes actor positions, assigns free badges, grants damage or skips ahead. These results describe this driver and entry choice.

| Opening | Extractions | Median time on wins | Median shots on wins |
| --- | ---: | ---: | ---: |
| Case first | 7/10 | 85.37 s | 11 |
| Vale and order | 7/10 | 86.17 s | 20 |
| Connected export | 10/10 | 82.19 s | 24 |
| Cut Security first | 9/10 | 86.97 s | 21 |
| Freight clerk | 9/10 | 74.93 s | 17 |

There were six losses, one stalled return and one attempt that reached the 270-second test limit while recalling Vale. The two navigation failures are in scenarios 75337 and 75339. All ten connected exports were flagged and required Customs. The clerk was quickest by median time. Both deserve comparison from other entries before changing ranks, pressure or timers. The 50 runs did not compare every route. Outages, observation, testimony, rerouting, manual lockdown and Y have separate state and interruption tests.

The [five example reports](runs/) share scenario 75336. Use the interactive comparison to check why the long crossing to Consolidation costs 140.53 seconds while the clerk finishes in 25.43. Those are selected examples.

## Human checks still open

- Start without the guide. Find and interpret each evidence marker. Record the first point at which the next action or its cost is unclear.
- Compare West Transfer, Bonded west and an eastern entry on a repeated layout. Try an undetected export, a traced export and an interrupted worker route.
- Lose contact with an escort and recover them at a doorway. Compare X and Y on the same layout. Record interruptions and missed departures.
- Check whether the fast clerk and reliable Customs route crowd out other strategies. Keep any failed attempts in the comparison.

## Reproduce

Use Chromium on PATH and the Playwright Python package. Run from the repository root.

```sh
node dev.mjs check --packed
python tests/paper_evidence.py
python tests/paper_people.py
python tests/paper_routing.py
python tests/paper_gate.py
python tests/paper_strategies.py /tmp/paper-trials
python desktop/paper_playtest.py /tmp/paper-kit
```

The four targeted tests stage positions and faults to isolate each dependency. The matched trials use live movement. Open Paper-Trail-Routes.html from the kit to compare the five sample reports. Use playtest.html for your own paired reports.
