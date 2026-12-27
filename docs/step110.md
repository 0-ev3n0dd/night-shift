# Phase 7 · Tactical depth

## Read the approach

![Receiving approach to the Documents room in Paper Trail](step110.png)

Select a staging point with its number or hover over an alternative. The dashed line estimates a walk from the actual spawn to an initial target. In Short Fuse the planner starts from both charges. Last Watch uses the optional assignment (+) since the main objective spans the facility. Entry distances use the same scale as the HUD.

The planner treats locked and barricaded doors as closed and counts known cameras within range of the suggested path. A camera behind a wall can still count. A zero does not guarantee safety. The estimates exclude patrols, moving objectives, new obstructions and outages. The planning search runs in short batches before deployment. The map still works while estimates are being calculated.

## Use the existing Interact control

- **Card readers.** Search a fallen guard or restrain a compliant guard. Terminal (T) and Freight (F) cards work in their respective districts. The supervisor and CCTV operator start with Security (S) cards that open all three kinds of reader. A scan releases the latch. Open or ease the door separately. Card access lasts one mission. Reader power loss also releases the latch. Alarm locks and freight diversions have separate controls.
- **Mobile cover.** Look for yellow corners and the two-way arrow on a work table. Face its edge, hold Interact and choose Move table. Use movement controls to reposition it, then tap Interact to release. Raise cover locks the wheels and lifts the surface. Lower it to move again. The 24 tables stay near their stations, leave clearance around objectives and remain destructible. Security and dispatch consoles are fixed.
- **Ventilation.** At a numbered grille in the west terminal, listen for footsteps and voices or tap the grille to divert a nearby patrol. Sound travels both ways. Listening amplifies the duct return. The prompt describes audible events without identifying a person. A guard hearing the tap through a duct investigates the local outlet.

## Guards under fire

Guards can ask one nearby teammate to cover a move or reload. The teammate needs their own recent contact, ammunition and an audible path to the guard. The handoff supplies no coordinates. Suppression, a casualty or the end of the short support window breaks the handoff. Two separate bursts against a position make guards favor other cover for six seconds.

## Verification

Run individually against the packed game with Chromium and Python Playwright.

```sh
python tests/keycards.py
python tests/worktables.py
python tests/overwatch.py
python tests/grilles.py
python tests/approaches.py
python tests/map_controls.py
python tests/map_navigation.py
python tests/integration.py
```

The planning sweep checked 180 approaches across 20 seeded deployments for endpoint, clearance, lock, distance, camera counts and unchanged simulation state. The control tests cover keyboard, mouse, zoom and clipping. The work table checks include 30, 60 and 144 Hz, live grid updates, standing fire, interruption, replay and reset. Extended guard, audio, outage, lockdown and mission tests cover the affected features. These checks do not measure human route preference or hardware frame pacing.
