# Night Shift — Development roadmap

> A single mission should be playable 50 times and still produce interesting situations.

Deepen the original isometric game before expanding the campaign. Give objects a purpose, let actions have consequences, and reward players for understanding the facility. Keep the experimental 3D build shelved.

## Resume here

**Active phase** — Phase 12, Deep Mission Branching and Systemic Gameplay · Reopened for Paper Trail at Dock 09

**Deployed** — [Dock 09 investigation #113](https://github.com/0-ev3n0dd/night-shift/pull/113) shipped at `091e957`. [GitHub Pages](https://github.com/0-ev3n0dd/night-shift/actions/runs/52363026514) succeeded.

**Release references** — [Characters](docs/step100.md) · [Tactical systems](docs/step110.md) · [Career rules](docs/step115.md) · [The Salvage List](docs/step119.md) · [Field contracts](docs/step120.md) · [Balance](docs/step121/README.md) · [Backups](README.md#operator-backups) · [Rendering](docs/step124.md) · [Desktop packages](desktop/README.md)

**Paper Trail** — [Investigation guide and 50-run results](docs/step167/README.md). Picking up an unverified case keeps the investigation open.

**Validation** — [Historical Paper Trail results](docs/step154/README.md) · [Campaign checks](docs/step158/README.md) · [Previous release](https://github.com/0-ev3n0dd/night-shift/actions/runs/52127574743)

**In development** — [Paper Trail discovery, Step 168](docs/step168/README.md) on `feature/paper-trail-discovery`. Map pins, a freight witness who can identify the seal, compromised handoffs after filing with Vale, and local comparison of two witness outcomes.

**Resume here** — Step 168 remains open. Collect blind human attempts from West Transfer, Receiving and an eastern entrance. Compare first clue versus first retained pin, survival of the contact, time between pickup and verification, actual courier delivery and understanding of X diversions. Record physical desktop timings during rain, night vision, combat and map returns. Keep rank times unchanged and other operations on hold.

**Earlier validation** — Step 158. Automated campaign, route, save compatibility, simulation timing and memory checks passed. Compare [human runs](docs/step158/README.md#human-sessions-still-needed) from multiple entrances, particularly the clerk and audit strategies. Check hardware pacing before changing deadlines or rank thresholds. Keep the [Phase 11 comparisons](docs/step145/README.md) available.

**Open desktop checks** — Test native launch and save transfer on Windows and macOS, and automatic browser selection on Linux. Only the Linux launcher in server mode has been tested. Desktop playtests are unsigned.

**Open validation from Phase 5C** — The player reported a smooth experience. Keep [accelerated desktop measurements](docs/step95.md#reproduce) and [matched human routes](docs/step65.md#human-playtest) open for all four operations. Recheck sustained combat spikes, the Short Fuse return, the Paper Trail alarm and door interruptions before changing ranks or timers.

## Development phases

Phases 1–5 retain the original ten simulation systems and their numbering. Phases 6–12 build on those systems. Later work can proceed while earlier validation remains open.

| Phase | Priority | Focus | Current state |
| --- | --- | --- | --- |
| 1. Physical simulation | Critical | 1 Ballistics and destruction · 3 Movement and weapon handling · 7 Doors and interactions | Integration deployed, extensions open |
| 2. Sensory simulation | Critical | 4 Lighting and stealth · 5 Environmental sound | Integration deployed |
| 3. Human simulation | Critical | 2 Reactive enemy intelligence · 6 Injuries and medical simulation | Partially implemented |
| 4. Equipment simulation | High | 8 Inventory and equipment management | Planned equipment milestones deployed through Step 42 |
| 5. Living environments | High | 9 Non-lethal gameplay and civilians · 10 Living facility | Steps 86–95 deployed, hardware and human validation open |
| 6. Production quality overhaul | High | Character art and movement, environment, effects and interface | Steps 96–105 deployed, desktop checks open |
| 7. Tactical depth | High | Access, barricades, coordination, infiltration and planning | Steps 106–110 deployed |
| 8. Game progression | High | Persistent operators, economy and campaign consequences | Steps 111–115 deployed |
| 9. Content expansion | High | Environments, factions, arsenals and operations | Steps 116–120 deployed |
| 10. Release preparation | High | Balance, accessibility, saves, performance and distribution | Steps 121–125 deployed, manual testing open |
| 11. Vertical-slice production | High | Mission branches across Dock 09 | Deployed through Step 145, human checks open |
| 12. Deep Mission Branching and Systemic Gameplay | Active | Evidence, people, infrastructure and lasting consequences | Reopened · Paper Trail investigation, Steps 159–168 |

Checked items describe implemented behavior. Open items describe remaining work. **Partial** identifies an existing feature that needs further work. Track release status separately in the log.

## Phase 1 — Physical simulation

**Goal** — Movement, weapons, projectiles and objects obey consistent physical rules.

### 1A. Ballistics and destruction

- [x] Ammunition-specific velocities, material impacts, tracers and physical casings.
- [x] Wooden door and crate penetration, breakable glass, shootable lighting and electronics.
- [x] Progressive door and crate damage, persistent fragments, debris sounds and guard reactions.
- [x] Centered recoil, increasing sustained spread and tighter focused fire.
- [x] Shots can penetrate timber partitions and ordinary desks. Timber breaches open routes for movement and sound. Desks retain a low base.

### 1B. Physical movement

- [x] Acceleration, deceleration, directional momentum, weight transfer and planted stops.
- [x] Weapon inertia, armor speed modifiers and carried weight for weapons, attachments, armor and remaining equipment. Magazine bodies and rounds now contribute independently.
- [ ] **Partial** — Sprint-to-fire transitions follow weapon weight. Refine stance blending during simultaneous turns and crouches.
- [x] Link player stamina, recovery, breathing, aim stability and audible exertion.
- [x] Plant player and guard boots during midstance and synchronize their steps with sound. Animate belt pouches, holster, sling and slung weapon during movement.

### 1C. Weapon handling and cover

- [x] Player high ready near walls, chest carry during sprints and weapon inertia during rapid turns.
- [x] Switch primary shoulders with a rebindable key. Adjust automatic peeks for the selected shoulder.
- [x] Turn between connected inside and outside faces of the same cover class while preserving automatic attachment and minimum-exposure peeks.
- [x] Support focused primary weapons on reachable ledges and corners.
- [x] Vault shallow mission crates and desks with a clear landing.
- [ ] **Partial** — Refine procedural arm placement and contextual transitions for players and guards.
- [x] Reloads retain their stage and ammunition through swaps. Players can retain magazines or drop them in an emergency.

### 1D. Doors and interactions

- [x] Ease doors open and shut, stop at a gap, peek through it and stop the swing against characters.
- [x] Let the player push through partially open doors with speed, hinge resistance and momentum.
- [x] Give guards deliberate bracing and yielding behavior.
- [ ] **Partial** — Expand electronic locks and observation panels. Add keycards. Mechanical lockpicking is implemented in Step 34.
- [x] Guards open and brace doors, close clear doors behind patrols and secure alternate interior routes during alerts.
- [ ] Move or overturn furniture and account for its position in collision, cover and navigation.

### 1E. Remaining physical interactions

- [x] Penetration through furniture and partitions, grazing ricochets on metal and stone, primary ammunition choices and progressive collapse.
- [x] Drag fallen guards behind cover, search for armor and post assignments, and let patrols discover and investigate their new position.
- [x] Review collision, animation, performance and interactions across the hub, training and missions.

### Development order

1. Movement, acceleration and momentum (deployed).
2. Weapon inertia and ready positions (deployed).
3. Stamina, breathing and equipment weight (deployed).
4. Foot placement and equipment animation (deployed).
5. Shoulder switching, connected cover, weapon support and low vaults (deployed).
6. Door physics and contextual interactions (deployed).
7. Body dragging and environmental interactions (deployed).
8. Remaining ballistics and destruction (deployed).
9. Phase 1 integration, regression testing and optimization (deployed).
10. Phase 2 dynamic lighting and stealth (deployed).
11. Phase 2 emergency power and outage response (deployed).
12. Phase 2 night vision, equipment tradeoffs and bright light exposure (deployed).
13. Phase 2 moving shadows, overlapping light sources and character silhouettes (deployed).
14. Phase 2B equipment rattle, water footsteps and directional reflections (deployed).
15. Phase 2B ventilation sound paths, machinery masking and electrical outages (deployed).
16. Phase 2B temporary hearing impairment and alert-dependent ambience (deployed).
17. Phase 2C stealth integration (deployed).
18. Phase 3A individual guard traits and stress responses (deployed).
19. Phase 3A morale, panic, retreat and surrender (deployed).
20. Phase 3A search memory, wounded teammates and disabled equipment (deployed).
21. Phase 3B squad information sharing and radio disruptions (deployed).
22. Phase 3B audible guard communication and coordinated room searches (deployed).
23. Phase 3B missing patrol checks, reinforcements from actual posts and wounded teammate assistance (deployed).
24. Phase 3C localized injuries for players and guards (deployed).
25. Phase 3C armor impacts, bleeding and severe injury effects (deployed).
26. Phase 3C treatment animations and wounded guard decisions (deployed).
27. Phase 4A individual magazines, persistent round counts and chamber state (deployed).
28. Phase 4A magazine inspection, retention and recoverable dropped magazines (deployed).
29. Phase 4A vest and belt slots, carried weight and equipment placement (deployed).
30. Phase 4A weapon recovery and ammunition compatibility (deployed).
31. Phase 4A medical supplies and inventory animations (deployed).
32. Phase 4A weight distribution and physical inventory integration (deployed).
33. Phase 4B door wedges and contextual deployment (deployed).
34. Phase 4B lockpicking tools and quiet entry (deployed).
35. Phase 4B observation equipment and under-door inspection (deployed).
36. Phase 4B expanded medical equipment (deployed).
37. Phase 4B non-lethal equipment and restraints (deployed).
38. Phase 4C saved loadout presets (deployed).
39. Phase 4C interactive armory workbench (deployed).
40. Phase 4C weapon inspection (deployed).
41. Phase 4C attachment model detail (deployed).
42. Phase 4C physical kit preparation (deployed).
43. Phase 5A civilian behavior and threat reactions (deployed).
44. Phase 5A civilian commands and compliance (deployed).
45. Phase 5A civilian restraints (deployed).
46. Phase 5A civilian escorting (deployed).
47. Phase 5A hostage rescue (deployed).
48. Phase 5A rules of engagement and conduct scoring (deployed).
49. Phase 5B scheduled guard rounds and check-ins (deployed).
50. Phase 5B scheduled breaks and relief coverage (deployed).
51. Phase 5B supervisor inspections (deployed).
52. Phase 5B shift changes (deployed).
53. Phase 5B freight handling and worker routines (deployed).
54. Phase 5B machinery operations and power dependencies (deployed).
55. Phase 5B maintenance responses to outages (deployed).
56. Phase 5B vehicle arrivals and departures (deployed).
57. Phase 5B facility lockdowns (deployed).
58. Phase 5C moving objectives (deployed).
59. Phase 5C optional intelligence (deployed).
60. Phase 5C mission complications (deployed).
61. Phase 5C changing conditions (deployed).
62. Phase 5C consequences lasting through extraction (deployed).
63. Phase 5C Paper Trail replayability and balance testing (automated assessment deployed).
64. Phase 5C mission timing, objectives and rank calibration (deployed).
65. Phase 5C objective balance and navigation (deployed, human testing open).
66. Phase 5C cross-system regression testing and performance optimization (deployed).
67. Phase 5C rendering performance and frame pacing (deployed).
68. Phase 5C desktop performance validation and frame-stutter reduction (deployed, physical GPU testing open).
69. Phase 5C full-mission stability and memory optimization (deployed).
70. Phase 5C long-session frame pacing, graphics memory and audio stability (deployed).
71. Phase 5C hardware performance validation, renderer memory investigation and combat and hub transition stutter reduction (deployed, physical GPU testing open).
72. Phase 5C mission-loading stalls, sustained combat performance and hardware validation (deployed, physical GPU testing open).
73. Phase 5C cold starts, first-frame stalls and sustained combat rendering (deployed, physical GPU testing open).
74. Phase 5C architecture rendering and startup hitches (deployed, physical GPU testing open).
75. Phase 5C first map allocation and rendering delays (deployed, physical GPU testing open).
76. Phase 5C first-draw hitch reduction and accelerated rendering validation (deployed, physical GPU testing open).
77. Phase 5C first menu frame, deployment latency and startup memory (deployed, physical GPU testing open).
78. Phase 5C first live frame and mission entry consistency (deployed, physical GPU testing open).
79. Phase 5C combat frame pacing and first-use stalls (deployed, physical GPU testing open).
80. Phase 5C roof rendering and deferred canvas work (deployed, hardware checks open).
81. Phase 5C repeated mission setup and guard simulation (deployed).
82. Phase 5C long-session frame stall diagnostics (deployed).
83. Phase 5C real-time long-session validation (deployed, hardware checks open).
84. Phase 5C repeated combat and release assessment (deployed, hardware validation open).
85. Phase 5C hardware and human playtest validation (deployed, accelerated and human runs open).
86. Phase 5C tactical map and security feed frame pacing (deployed).
87. Phase 5C facility overview and room-level navigation (deployed).
88. Phase 5C deployment and map control clarity (deployed).
89. Phase 5C playtest timing by display and first frame back (deployed).
90. Phase 5C local route recording for matched runs (deployed).
91. Phase 5C interactive route comparison and navigation review (deployed).
92. Phase 5C in-game replay navigation and route review (deployed).
93. Phase 5C matched navigation and replay regression across 50 Paper Trail runs (deployed).
94. Phase 5C replay zoom and continuity between route and actor views (deployed).
95. Phase 5C physical desktop and human navigation validation with the route viewer (tools deployed, external validation open).

## Phase 2 — Sensory simulation

**Goal** — Players can read and influence the facility through sight and sound.

### 2A. Lighting

- [x] Shootable fixtures, room breakers, player flashlight and reduced detection in darkness.
- [x] Guard flashlights, beam-dependent recognition, reversible room breakers, light beneath doors and gradual visual adaptation.
- [x] Moving player and guard silhouettes in overlapping flashlight beams, room lights, exterior fixtures and emergency light. The player beam also casts shadows on walls and doors.
- [x] Shared standby generator, amber emergency lighting, Generator room isolation and local guard inspections of failed circuits.
- [x] Reusable helmet goggles occupy the equipment slot. Limited peripheral vision and temporary glare offset increased visibility in darkness.

### 2B. Acoustics

- [x] Spatial weapon sounds, speed and surface-dependent footsteps, casing and glass disturbances, and door-dependent propagation.
- [x] Equipment rattle based on load and movement, individual boot splashes and directional reflections from nearby surfaces and moving doors.
- [x] Paired ventilation paths and local machinery masking for players and guards under mains, blackout and standby conditions.
- [x] Temporary hearing impairment for players and guards, shared search radio traffic and power-dependent PA warnings.

### 2C. Stealth integration

- [x] Combine illumination, movement, smoke, local sound and environmental evidence in detection. Verified that cutting Generator power makes movement harder to see and footsteps easier to hear.

## Phase 3 — Human simulation

**Goal** — Individuals act on limited knowledge, personal condition and self-preservation.

### 3A. Individual guards

- [x] Gradual recognition, last-known-position searches, evidence discovery, cover, varied kits and suppression reactions.
- [x] Confidence, aggression, experience, reaction timing, stress, hesitation and cover decisions under fire.
- [x] Morale, panic, local retreat, regrouping and surrender. Last Watch accepts living surrenders.
- [x] Personal memory of completed searches, local responses to wounded teammates and follow-up sweeps around disabled equipment.

### 3B. Coordination

- [x] Interruptible radio calls, coordinated investigation and flanking, monitored CCTV and replay feedback.
- [x] Per-recipient radio delivery, limited short-range handsets, Security repeater outages, delayed reports and replay feedback.
- [x] Audible contact, evidence and search calls, interruptible local handoffs and paired room searches.
- [x] Missing patrol checks, reinforcements arriving from real locations and assistance for wounded teammates.

### 3C. Injuries and treatment

- [x] Localized injuries for players and guards with armor absorption, medkits and guard first aid.
- [x] Arm instability, leg mobility loss, torso stamina and breathing effects.
- [x] Armor disorientation, bleeding, severe impairment and stabilization.
- [x] Treatment animations and guard decisions to fight, retreat, call for help or surrender.

## Phase 4 — Equipment simulation

**Goal** — Each carried item has a physical presence, purpose and tradeoff.

### 4A. Physical inventory

- [x] Individual magazines, persistent ammunition counts, automatic retention and chamber state.
- [x] Inspection, manual retention decisions and recoverable dropped magazines.
- [x] Automatic vest and belt slots, visible player equipment, dynamic carried weight and reload hand placement.
- [x] Recovery of guard primaries and compatible reserve ammunition, including full-pocket trades.
- [x] Individual medical packets, visible belt slots, treatment and recovery animations, and one-use guard supplies.
- [x] Live vest, belt, weapon, helmet and transfer weights with handling, exertion, motion and noise effects.

### 4B. Equipment

- [x] Flash grenades, smoke, decoys, aimed throws, cancellation and basic medkits.
- [x] One contextual prompt and an action wheel for nearby interactions, personal kit and practice controls. Direct shortcuts are optional.
- [x] Recoverable door wedges, timed placement, local guard detours and destructive breaches.
- [x] Reusable lockpicks, interrupted quiet entry, local sound and distinct powered locks.
- [x] Reusable door probe with a pannable view directly into the room, optical occlusion, light limits and audible insertion.
- [x] Lightweight bleeding-control wraps, medical wheel choices and field resupply.
- [x] Cuffs for surrendered and stunned guards, timed deployment, visible supply and secured guard reporting.

### 4C. Armory

- [x] Walkable hub, saved kit, weapon attachments and connected training range.
- [x] Four local loadout presets with legacy migration, preview, copy, save and cancel.
- [x] Interactive workbench with clickable primary fittings, model previews, handling stats and weight differences.
- [x] Weapon inspection for all six weapons using the existing inventory hold, with a live view of the equipped weapon.
- [x] Detailed sights, muzzle devices and grips across the workbench, player and guards.
- [x] Physical kit preparation with five selectable reserve pockets, utility and helmet previews, primary ammunition choice and saved packing per preset.

## Phase 5 — Living environments

**Goal** — The facility operates independently, and player actions disrupt its routines.

### 5A. Civilians and non-lethal play

- [x] Paper Trail workers with independent movement, local threat perception, flight and shelter.
- [x] Stop and Take cover commands with hearing, panic and reachable shelter checks in Paper Trail.
- [x] Civilian restraints with shared supply, interruption handling and separate debrief counts in Paper Trail.
- [x] Follow, Wait, separation, threat reactions and optional civilian extraction in Paper Trail.
- [x] Optional Paper Trail hostage rescue with interruptible release, escort, extraction and separate outcomes.
- [x] Non-lethal resolutions through voluntary surrender or securing stunned guards with cuffs.
- [x] Rules of engagement and a separate per-run conduct score across all four missions, including responsibility for protected casualties and credit for rescues.

### 5B. Facility routines

- [x] Staggered guard rounds, physical checkpoint reports, interruption recovery, overdue checks and replay markers across all four missions.
- [x] Staggered patrol breaks with reserve coverage, physical handoffs, radio recall and replay markers.
- [x] Supervisor tours of reserve posts and announced patrol checkpoints, local coverage checks, radio reports and replay findings.
- [x] Staggered changes at Security and reserve posts with physical handovers, interrupted exchanges and patrol reassignment.
- [x] Paper Trail workers carry freight, return empty totes and recover interrupted deliveries.
- [x] Paper Trail cargo lifts pause and resume on local power, with worker safety checks, moving shutters and motor noise that masks footsteps.
- [x] Local workers check stalled lifts and breakers, coordinate with patrols and resume freight after safe resets.
- [x] Trucks alternate between two South Yard bays, yield to people and obstacles, provide temporary cover and depart.
- [x] Security initiates temporary lockdowns after confirmed reports. Powered locks, workforce routines, truck dispatch and the PA respond together.

### 5C. Mission variability

- [x] Variable objective sites, randomized access restrictions, patrols and extraction choices on Dock 09.
- [x] A patrol guard can move the Paper Trail case once. A dispatch slip, sightings and the Security desk help track the case. Interrupted transfers leave it recoverable.
- [x] Optional transfer orders in Dispatch and Security show a planned route and timing on the map. The case tag supersedes the plan.
- [x] A priority delivery can temporarily lock one interior freight door in Paper Trail. Blue lights, two warning tones and the live map give players time to intervene or detour.
- [x] A passing downpour in Paper Trail masks quiet sounds according to listener location, roof and door state. Players can follow it on the map and in replay.
- [x] Expand Dock 09 to 19 buildings with multi-room facilities, a shared yard and six electrical rooms serving 98 rooms.
- [x] In Paper Trail, a confirmed report to staffed Security arms the case alarm through extraction. Nearby guards can investigate chirps after pickup. D1 pauses the alarm and disabling the console stops it.
- [x] [50 automated Paper Trail deployments](docs/step63/README.md) across 25 paired starts. Recorded routes, outcomes, timing, alarms, rescues, transfers, maintenance, deliveries, inspections, shifts, rain and worker proximity. Human decisions and controller feel remain untested.
- [x] [Compare staggered starts with Step 63](docs/step64.md), adjust extraction pressure with movement and distinguish S-rank clears by objectives, rescue or stealth.
- [x] Offer a rotating site assignment and field objective on every mission. Keep plans stable through entry selection. Show outcomes on the map and in the debrief.
- [x] Recheck the five stalled approaches, distinguish a blocked door from standing in its swing and mark off-screen objectives on the zoomed map.
- [x] Close obsolete assignments, check cuff availability on issue and provide an opt-in local comparison of two runs.
- [x] Record bounded operator routes, map checks and completed interactions for voluntary playtests.
- [x] Compare player paths and jump to map checks and completed actions on a common timeline.
- [x] Navigate the standard after-action replay by path, time and recorded events.
- [x] Compare the route recorder against 50 release runs, including door recovery and return overlap.
- [x] Inspect the same time and map area across route and detailed replay views.
- [x] [Align returns](docs/step95.md) from the moment extraction opens, identify stopped manual swings and record separate map and camera return intervals.
- [ ] Validate rank, navigation, optional task pacing and extraction pressure in human playtests.
- [x] Compare the four operations against the release, verify navigation and collision optimizations, and check dynamic truck contacts. See [Step 66](docs/step66.md).
- [x] Check grouped visibility rays, offscreen drawing and frame pacing across weather, night vision and combat. Add local timing summaries to playtest reports.
- [x] Compare [windowed rain, night vision and sustained firefights](docs/step68.md) on the virtual Linux desktop. Verify cover choices and sampled pixels.
- [x] [Check repeated deployments](docs/step69.md), debris saturation, replay rollover and hub returns. Release mission references and share unchanged snapshots.
- [x] [Exercise audio-enabled sessions](docs/step70.md), replay scaling, real Web Audio suspension and replacement, and a 30-minute simulated range session. Include optional first-minute and later timings in local reports.
- [x] Keep bounded slow-frame context in opt-in playtest reports. Compare the first active minute with later play.
- [x] Skip hidden world rendering on the live tactical map and CCTV while keeping simulation and fades active.
- [x] Separate the facility overview from zoomed room and circuit detail. Keep stale case locations private.
- [x] Keep entry and exit markers readable. Verify deployment, zoom and map controls across window sizes and key bindings.
- [x] Split playtest intervals by view and verify returns from tactical displays against an independent frame log.
- [ ] Verify pacing on a hardware-accelerated desktop and investigate long-session spikes.

## Work across every phase

Profile performance, improve animation blending, add tools for inspecting perception and collisions, and maintain regression tests. Preserve visual consistency, accessible controls, existing saves and standalone HTML distribution while gradually separating source modules. Use [HANDOFF.md](HANDOFF.md) for technical details and [README.md](README.md) for the build workflow.

## Phase 6 — Production quality overhaul

Keep the original isometric camera. Use a shared articulated character model for operators, guards and civilians. Check proportions, contact and depth at gameplay scale, including crouch, lean, sprint, reload and weapon swaps. Keep hit detection, cover and existing loadouts compatible.

- [x] 96. Character model redesign and anatomical proportions
- [x] 97. Procedural animation and joint placement
- [x] 98. Locomotion, foot planting and weight transfer
- [x] 99. Weapon handling and physical equipment animations
- [x] 100. Character customization and equipment visualization
- [x] 101. Environmental textures, materials and asset detail
- [x] 102. Lighting, shadows and atmospheric effects
- [x] 103. Ballistic impacts, destruction and particle effects
- [x] 104. UI, menus and HUD redesign
- [x] 105. Visual consistency and performance validation

## Phase 7 — Tactical depth

- [x] 106. Electronic locks, keycards and access permissions
- [x] 107. Movable furniture and improvised barricades
- [x] 108. Advanced enemy coordination and tactical adaptation
- [x] 109. Expanded stealth and infiltration methods
- [x] 110. More dynamic mission planning and intelligence

## Phase 8 — Game progression

- [x] 111. Persistent operator profiles
- [x] 112. Equipment purchasing and unlocking
- [x] 113. Mission rewards and operational expenses
- [x] 114. Persistent injuries and equipment loss
- [x] 115. Campaign progression and consequences

## Phase 9 — Content expansion

- [x] 116. New environments and facilities
- [x] 117. Additional factions and enemy archetypes
- [x] 118. New weapons, attachments and equipment
- [x] 119. Narrative-driven operations
- [x] 120. Procedurally generated mission contracts

## Phase 10 — Release preparation

- [x] 121. Comprehensive balancing
- [x] 122. Accessibility and settings
- [x] 123. Save management
- [x] 124. Performance optimization
- [x] 125. Desktop packaging and distribution

## Phase 11 — Vertical-slice production

**Paper Trail** is the first complete operation to polish. A player should understand why the manifest matters, recognize the same case when it changes hands, and be able to reconstruct what happened after extraction. Keep the other operations playable. Preserve the original isometric camera, existing controls, operator saves, varied sites and optional rescue.

- [x] 126. Operation briefing and shipment identity. Connect Vale, the evidence, the shift and the assigned exit to the rolled plan.
- [x] 127. Physical custody. Show the same sealed case on site, in transit, during pickup and on the operator.
- [x] 128. Witness rescue. Let Vale provide a useful lead, signal when she needs help and give clear feedback on escort readiness.
- [x] 129. Tag pursuit and stealth. Use only audible polls to let individual guards follow a trail. Check power loss, the sleeve, masking and stale information.
- [x] 130. Environmental storytelling and extraction. Give pickup sites and exits recognizable in-world details, physical feedback and distinct sound cues.
- [x] 131. Debrief and replay. Show how the evidence moved, the fate of the witness and what the player earned. Connect to the replay.
- [x] 132. Retry and replanning. Offer a fair comparison of approaches with the same job after defeat while keeping fresh rolls available.
- [x] 133. End-to-end acceptance. Compare 50 routes with the Step 121 baseline, test visual and campaign transitions and provide a playable build and human playtest checklist.

A release candidate must preserve a direct recovery, a moved case, an interrupted pickup, power changes, optional rescue, quiet and detected extractions, a retry and a handoff to Short Fuse. Record any unresolved defects and distinguish automated runs from human evidence. Campaign expansion remains outside this pass.

### Short Fuse

Make the order of the two sites a meaningful decision. Carry the Paper Trail lead into the briefing, keep the clock readable under pressure and make the result matter in Open Channel. Keep both orders viable on all 13 layouts. Use the existing interact control. Preserve independent jobs, career chapters and contracts.

- [x] 134. Mission briefing. Identify each site, the shared deadline, the optional job and the consequences of visiting B first.
- [x] 135. Route planning. Compare both starting sites and preview the timed leg on the entry map without revealing live guards.
- [x] 136. Device art and character interaction. Give each unit an identity, animate the operator working and keep safe units visible.
- [x] 137. Interrupted work. Retain a completed stage on the correct unit, support tools and keep the clock independent of player actions.
- [x] 138. Pressure and feedback. Show the remaining room, urgency, extension and failure. Add distinct spatial sounds and accessible visual cues.
- [x] 139. After-action review. Reconstruct order, timing and radio log outcome. Support same-job retry, replanning and the handoff to Open Channel.
- [x] 140. Acceptance. Exercise all 13 pairs in both orders, run continuous routes, check regressions and deliver a playable test build.

### Mission branches

Give every mission another way to achieve its main goal using existing systems. Show the opportunity and its cost before commitment. A failed detour must leave the standard route playable. Keep the 90-second Short Fuse timer and rank rules while the human comparisons remain open.

- [x] 141. Short Fuse. Stage a unit, then use a working Security network to finish from the desk. Let physical power cuts trade remote control for a silent first disarm.
- [x] 142. Paper Trail. Use Dispatch paperwork and a living witness to prove the shipment without recovering the original. Preserve the courier and the case as a fallback.
- [x] 143. Open Channel. Carry a partial intercept to Dispatch with a valid card, or stay to identify the buyer.
- [x] 144. Last Watch. Use restraints, the supervisor and the command net to seek a stand-down. Respect local combat, morale and broken communications.
- [x] 145. Integration. Exercise alternate completions, interruptions, losses and fallbacks. Check map guidance, replay, career continuity, retries and packaged play.

## Phase 12 — Deep Mission Branching and Systemic Gameplay

### Paper Trail

Prove what moved through Dock 09. Let players combine leads in the field, abandon a failing plan and reach extraction with different kinds of evidence. A different spawn, entrance or button label alone does not count as another solution. Give the player enough information to weigh a risk before committing. Keep the existing interaction wheel and avoid a route selection menu.

- [x] 146. Mission dependencies and consequences. Track proof separately from possession of the physical case. Check every prerequisite until an action completes.
- [x] 147. Intelligence and discovery. Distinguish physical records, system snapshots and direct observation. Tie field guidance to what the player has learned.
- [x] 148. Primary solutions. Add electronic and offline evidence chains alongside case recovery, courier interception and Vale’s signature.
- [x] 149. NPC cooperation and negotiation. Seek corroboration from port workers and question a detained supervisor. Respect safety, custody and refusal.
- [x] 150. Infrastructure. Use real power circuits, freight routing and lockdown controls to alter the handoff.
- [x] 151. Escalation and recovery. React to exposure, damage, interrupted transfers and lost cooperation. Preserve another playable path.
- [x] 152. Alternative extraction. Earn a second way out and preserve a fallback when conditions change.
- [x] 153. Cross-mission consequences. Carry verified outcomes into Short Fuse on successful career extraction. Isolate contracts and retries.
- [x] 154. Scripted replayability and balance. Compare matched runs, failures, tradeoffs and reports. [Human validation](docs/step154/README.md#human-checks-still-open) remains open through Step 158.

### Remaining operations

- [x] 155. Short Fuse. Map the two devices, technicians, radio evidence, network power and extraction to a shared set of dependencies. Preserve one authoritative deadline.
- [x] 156. Open Channel. Build competing intelligence sources, buyer identification, handoffs and consequences for losing a source.
- [x] 157. Last Watch. Connect accumulated evidence, command authority, squad trust and custody to distinct end states.
- [ ] 158. Campaign verification and balance.
  - [x] Reproduce the 50-run Paper Trail comparison, exercise all four campaign handoffs, verify operator backups against the previous release and test the packaged viewer.
  - [x] Check simulation costs, repeated deployments, replay rollover and hub memory in Chromium.
  - [ ] Compare human routes and profile frame pacing on physical desktops. Revisit Phase 11 production tasks with the results.

### Reopened · Dock 09 belongs to Paper Trail

A player followed A, collected the case and walked out. The old comparison proved preselected strategies could finish, but never asked how players discover a strategy. Keep Steps 146–158 as release history. Focus all new mission design on Paper Trail. Preserve access to earlier operations, their saves and the experimental branch history.

**Design test** — An operator who finds the case by accident should have something to investigate. An operator who understands the transfer can earn a short, clean extraction. A player who loses the network, witness and paperwork must still have a physical path. Use existing controls and make every change in the objective explainable.

- [x] 159. Conceal the original bay across mission selection, briefing, entry route calculations, world guide, HUD and tactical map. Plan from known sources. Compare live and stale knowledge.
- [x] 160. Separate physical possession from authenticated proof. Allow investigation before and after pickup. Expose the next step and keep the mission playable after losing every optional source.
- [x] 161. Generate distinct circumstances for the accepted shift. Support valid orders, conflicting records, a planted case, a transmitter and scheduled destruction of records. Preserve the same facts on retry.
- [x] 162. Make intelligence depend on witnesses, custody and physical access. Use workers, Vale, supervisor, Dispatch, Security, observation and loading vehicles. Give each a distinct cost or limitation.
- [x] 163. Integrate the running facility. Make evidence vulnerable to alert escalation and power changes. Interrupt actions on destruction, loss of custody and vehicle departure. Keep snapshots separate from live movement.
- [x] 164. Make extraction depend on exposure. Explain the risk before commitment, keep the timed freight alternative, preserve a reliable fallback, and allow clean escapes.
- [x] 165. Carry Dock 09 findings through extraction into receipts, replay and existing career outcomes. Check loss, retry, contracts, and backup isolation without redesigning other chapters.
- [x] 166. Exercise changed objectives and failure recovery across rolled layouts. Include a blind pickup regression, lost witnesses, destroyed desks, physical fallback and compromised handoffs.
- [x] 167. Compare 50 live simulated attempts from several entries. Let the driver use discovered leads for objective selection. Record stalls and bad outcomes alongside wins. Compare matched starts and document any privileged navigation information.
- [ ] 168. Human discovery and balance. Start without instructions. Ask where the player thinks the shipment is, how they know, what might change and why extraction is available. Compare quick and long routes before adjusting rank or timers. Carry forward Step 158 hardware checks.
  - [x] Expose alternatives on the live map using existing controls and keep discoveries distinct from proof.
  - [x] Support taking a worker along or returning to a meeting place. Recheck identity, safety, contact, conduct and physical possession.
  - [x] Follow interrupted investigations and handoff diversions through the local report and comparison viewer.
  - [ ] Observe blind human runs. Compare unprompted decisions with the simulation results before changing balance.
  - [ ] Capture physical desktop performance and input feel with the current build.

## Visual development backlog

- [ ] Explore a possible 3D conversion in a separate prototype. Use one Receiving room, the original isometric camera and rigged characters. Compare cover visibility, animation quality, performance and asset production effort with the current game. Evaluate existing engines and a custom renderer before deciding on a full conversion. The original game remains the active build.

## Progress log

Append a row for each meaningful milestone or handoff. Update the relevant checklist and **Resume here** in the same change. Record what was actually tested and any unresolved issues. Mark a release deployed only after GitHub confirms it.

| Reference | Change | Verification and release |
| --- | --- | --- |
| [#8](https://github.com/0-ev3n0dd/night-shift/pull/8) | 1A, 2A and 3A — Environmental destruction and guard responses | 11 suites passed. Pages confirmed. |
| [#9](https://github.com/0-ev3n0dd/night-shift/pull/9) | 3A and 3B — Recognition, discoveries and interruptible reports | Pages confirmed. Patrol test setup stabilized in #10. |
| [#10](https://github.com/0-ev3n0dd/night-shift/pull/10) | 1A, 2C and 4B — Centered recoil, smoke and aimed throws | 13 suites passed. Pages confirmed. Live browser verification remained blocked by the workspace network. |
| [#12](https://github.com/0-ev3n0dd/night-shift/pull/12) | 1B step 1 — World-space momentum, braking, weight transfer and cover response | 14 Chromium suites passed, including simulated 30/60/120/144 FPS. Scripted Receiving clip reviewed. Human playtesting pending. Pages confirmed. Workspace proxy blocked direct verification with HTTP 403. |
| [#13](https://github.com/0-ev3n0dd/night-shift/pull/13) | 1B and 1C step 2 — Weighted turn response, automatic ready positions and trigger transitions | 15 Chromium suites passed. Reviewed scripted Receiving clip and three weapon poses. Human timing feedback pending. Pages confirmed. Proxy blocked direct verification with HTTP 403. |
| [#14](https://github.com/0-ev3n0dd/night-shift/pull/14) | 1B step 3 — Player stamina, load, recovery, breathing and sight motion | 16 Chromium suites passed. Checked armory and HUD. Six seconds of Receiving shuttles left 51% stamina with light armor and 27% with heavy armor. Breathing is player feedback only. Human audio and timing review pending. Pages confirmed. Direct verification blocked by HTTP 403. |
| [#15](https://github.com/0-ev3n0dd/night-shift/pull/15) | 1B step 4 — Planted boots and equipment follow-through | 17 Chromium suites passed. Reviewed scripted player footage and guard reload poses. Tight pivots and leans can still shift a planted boot to limit leg reach. Human playtesting pending. Pages confirmed. Direct verification blocked by HTTP 403. |
| [#16](https://github.com/0-ev3n0dd/night-shift/pull/16) | 1C step 5 — Primary shoulder transfer, mirrored cover and focused HUD | 18 Chromium suites passed. Reviewed Receiving clip. Matching the left corner reduced lateral lean from 28.5 to 18 units. Right-hand firing grip and sidearm retained. Human playtesting pending. Pages confirmed. |
| [#16](https://github.com/0-ev3n0dd/night-shift/pull/16) | 1B step 4 revision — Slower gait and synchronized footfalls for players and guards | 18 Chromium suites passed. At 177 units/s, forward and lateral cadence now average 2.4 steps/s, previously 7.1 and 10.9. Reviewed 1× side-by-side Receiving footage. Ground lock covers midstance only, so fast strafes may still slide. Human timing feedback pending. Pages confirmed. Direct verification blocked by HTTP 403. |
| `feature/connected-cover` | 1C step 5 — Inside and outside corner turns | 19 Chromium suites passed. Reviewed a scripted two-turn South Yard clip at normal speed. Requires a usable perpendicular face of the same cover class. Human timing feedback pending. Not deployed. Next up is weapon support. |
| `feature/weapon-support` | 1C step 5 — Fore-end support at ledges and corners | 20 Chromium suites passed. Matched 18-shot MX-4 groups on plate 02 measured 1.08 and 0.71 world units RMS radius unsupported and supported. Reviewed both range poses. Results are for this test sequence. Human tuning pending. Not deployed. Next up is vaulting. |
| `feature/low-vault` | 1C step 5 — Low-cover vaulting | 21 Chromium suites passed, including South Yard approaches from four sides, the Dispatch desk, obstruction checks and stance recovery at 30, 60 and 144 Hz. Reviewed scripted South Yard footage. Limited to shallow mission crates and desks. Human animation and combat tuning pending. Not deployed. Next up is controlled door movement. |
| `feature/controlled-doors` | 1D step 6 — Controlled door swings | 22 Chromium suites passed. Checked both directions at 30, 60 and 144 Hz, blocked opening and closing, sight and shot clearance, movement, hearing and guard takeover. Reviewed a scripted Receiving clip. Hand reach is capped and human timing feedback is pending. Not deployed. Next up is pressure and momentum. |
| `feature/body-push` | 1D step 6 — Walk through a partial door | 23 Chromium suites passed. Checked Receiving from both sides, hinge and latch approaches, West Transfer, crouch, walk, sprint, regripping, locks and an obstructing guard. Reviewed a scripted Receiving clip. Guards obstruct physically but do not deliberately brace yet. Human tuning pending. Not deployed. Next up is guard response. |
| `b66bc69` | Release of #17–21 | GitHub confirmed the Pages deployment. The published commit’s game blob matched GitHub and loaded in Chromium. Network restrictions prevented direct verification of the public page and Pages artifact. |
| `feature/guard-bracing` | 1D step 6 — Contested doors | 24 Chromium suites passed. Tested both sides of Receiving and West Transfer, patrol recovery, pressure, interruption and kicks. Reviewed scripted footage. Rechecked the door and guard behavior after HUD and smoke adjustments. Human timing feedback pending. Not deployed. Next up is securing doors. |
| `3e177a0` | Release of #22 | GitHub confirmed deployment. The game blob matched the deployed commit and opened in Chromium. The public URL returned HTTP 403 from the workspace. |
| `feature/guard-locks` | 1D step 6 — Patrol closure and alert security | 25 Chromium suites passed. Checked 36 mission and entrance combinations with added locks, radio assignments, patrol traffic, interruption, power loss, console release and breach. Reviewed scripted Receiving footage. Guards skip closures when the panel swings away from their destination or the crossing is busy. Human pacing review pending. Not deployed. Next up is door wedges. |
| `afaa0bf` | Release of #23 | GitHub confirmed Pages deployment. The game blob matched the deployed commit and opened in Chromium. Direct access to the public URL returned HTTP 403 from this workspace. |
| `feature/body-drag` | Phase 1, Step 7 — Body handling and searches | 26 Chromium suites passed. Tested movement at 30, 60 and 144 Hz, obstacles, cover, discovery, saved radio locations, interrupted searches, remapping, quieter crouched drags and mission reset. Reviewed scripted South Yard footage. Collision uses the actor footprint, so individual limbs can overlap scenery. Human tuning pending. Not deployed. Continue with Step 8. |
| `39c6768` | Release of #24 | Pages deployment succeeded. The game file matched the release commit and opened in Chromium. The public URL returned HTTP 403 from this workspace. |
| `feature/ballistics-step8` | Phase 1, Step 8 — Ballistics and destruction | 27 Chromium suites passed, including saved kit migration, multi-frame penetration, cover collapse, player and guard ricochets, tracer paths and resets. Reviewed scripted Admin footage. Training skips ricochets and destruction. Only the primary gets ammunition choices. Human balance testing pending. Awaiting deployment. Continue with Step 9. |
| `f2a9f8a` | Release of #25 | Pages deployment succeeded. The packed game matched the release blob and ran in Chromium. The public URL returned HTTP 403 from this workspace. |
| `feature/integration-step9` | Phase 1, Step 9 — Integration and performance | 27 existing suites, cross-mode integration and seeded firefights passed. Checked the build round trip. Indexed casing collisions, reused particle storage and cleared lingering range particles. Median combined simulation time fell 16% over three runs. Rendering and audio excluded. Human animation review remains open. Awaiting deployment. Next is Step 10, Phase 2A. |
| `630052e` | Release of #26 | Pages deployment succeeded. The packed game matched the release blob and passed the Chromium integration test. The public URL returned HTTP 403 from this workspace. |
| `feature/lighting-step10` | Phase 2, Step 10 — Dynamic lighting and stealth | All 30 Chromium scripts and the pack round trip passed. Tested lamp activation, darkness adaptation, recognition, cover, smoke, stun, power cycling, camera recovery and rendered pixels at multiple door angles. Reviewed a scripted Receiving blackout and restoration. Shadows cover the operator in guard beams. Human stealth balance testing remains open. Awaiting deployment. Continue 2A with emergency power. |
| `d9589d9` | Release of #27 | Pages deployment succeeded. The packed game matched the release blob and passed the Chromium integration test. The public URL returned HTTP 403 from this workspace. |
| `feature/emergency-step11` | Phase 2, Step 11 — Emergency power and outage response | 30 existing Chromium scripts and the new outage suite passed. Verified pack round trip and reviewed scripted Receiving footage. Tested shared startup, isolation, damaged lamps, local restoration, repeat outages, stun and task interruption. One assignment per outage. Human balance testing remains open. Awaiting deployment. Continue 2A with night vision. |
| `8166dc7` | Release of #28 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. Direct public access returned HTTP 403 from this workspace. |
| `feature/night-vision-step12` | Phase 2, Step 12 — Night vision | 32 Chromium scripts and pack round trip passed. Tested saved gear, remapping, weight, brightness, exposure through smoke and cover, backup lighting, recovery, muzzle flash and resets. Reviewed the armory and scripted Receiving footage. Mission-only. Human glare tuning pending. Awaiting deployment. Continue with moving shadows. |
| `37ec334` | Release of #29 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. Direct public access returned HTTP 403 from this workspace. |
| `feature/shadows-step13` | Phase 2, Step 13 — Dynamic shadows | 33 Chromium scripts passed after correcting the boot silhouette and rerunning affected tests. Verified pack round trip and reviewed scripted Receiving footage. Pixel tests cover overlapping beams, stance, weapon, doors, walls, smoke, fixtures and blackout. Approximate visual projections for living actors. Awaiting deployment. Continue with Phase 2B acoustics. |
| `1f17a6f` | Release of #30 | Pages deployment succeeded. The packed file matched the release blob and passed Chromium integration. Public access returned HTTP 403 from this workspace. |
| `feature/acoustics-step14` | Phase 2B, Step 14 — Environmental acoustics | 34 Chromium scripts and pack round trip passed. Checked wet and dry boot contacts, load and speed, muted guard hearing through open and closed doors, material filtering, reflected stereo energy and the South Yard puddle. Rendered a stereo demo. Two early returns per sound at most. Human mix tuning pending. Awaiting deployment. Continue with ventilation and machinery masking. |
| `eb3b1ae` | Release of #31 | Pages deployment succeeded. The release blob matched the packed game and passed Chromium integration. Public access returned HTTP 403 from this workspace. |
| `feature/ventilation-step15` | Phase 2B, Step 15 — Ventilation and machinery masking | 35 Chromium scripts and pack round trip passed. Checked grille clearance, delayed stereo returns, local investigations, fan and pump masking, standby and power restoration. Rendered a stereo comparison. One duct hop per sound. Headphone tuning pending. Awaiting deployment. Next is Step 16. |
| `dcfb1c3` | Release of #32 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. Direct public access returned HTTP 403 from this workspace. |
| `feature/hearing-step16` | Phase 2B, Step 16 — Hearing and facility alerts | 36 Chromium scripts and pack round trip passed. Checked suppression, occlusion, flash exposure, guard recovery, local suspicion, power cuts, rendered filtering, radio and PA. Rendered stereo demo. Facility-wide loops approximate speakers and radio traffic. Headphone tuning pending. Awaiting deployment. Next is Phase 2C, Step 17. |
| `d415cb1` | Release of #33 | Pages succeeded. The packed file matched the release blob and passed Chromium integration. The workspace received HTTP 403 from the public URL. |
| `feature/stealth-step17` / `6156625` / [#34](https://github.com/0-ev3n0dd/night-shift/pull/34) | Phase 2C, Step 17 — Stealth integration | 37 Chromium scripts and pack round trip passed. Tested local clues, hard sight limits, partial smoke, CCTV, movement, stance, patrol beams and power states. In the Generator aisle, the same footfall became audible and first-frame recognition gain fell 29% after power loss. Each guard stores one position per clue type. Playtest tuning pending. Awaiting deployment. Next is Phase 3A, Step 18. |
| `7202ebd` | Release of #34 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. The public URL returned HTTP 403 from this workspace. |
| `feature/guard-traits-step18` / `c065af3` / [#35](https://github.com/0-ev3n0dd/night-shift/pull/35) | Phase 3A, Step 18 — Guard traits and stress | 38 Chromium scripts and byte-identical pack round trip passed. Matched carbine first shots took 60 versus 86 ticks at 120 Hz with fixed jitter. Tested cover choice, support, stress recovery, flash, radio continuity and stealth. Balance tuning pending. Awaiting deployment. Next is Step 19. |
| `22f5958` | Release of #35 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. The public URL returned HTTP 403 from this workspace. |
| `feature/morale-step19` / `4742c89` / [#36](https://github.com/0-ev3n0dd/night-shift/pull/36) | Phase 3A, Step 19 — Morale, panic, retreat and surrender | All 39 Chromium scripts passed after fixing navigation cell handling and morale changes during panic. Verified pack round trip, captured retreat and surrender footage and tested interrupted calls, blocked exits, smoke, support, regrouping and mixed Last Watch clearance. Single-room retreats and visual weapon drops. Balance tuning pending. Awaiting deployment. Next is Step 20. |
| `691d01c` | Release of #36 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. Direct public access returned HTTP 403 from this workspace. |
| `feature/search-step20` / `f8f9685` / [#37](https://github.com/0-ev3n0dd/night-shift/pull/37) | Phase 3A, Step 20 — Search memory and evidence | 40 Chromium scripts and byte-identical pack round trip passed. Checked incomplete sweeps, expiry, redirection, frozen wound reports, casualty exclusion, cameras, monitors and security console. Captured a scripted three-stop search. Maximum eight remembered checks per guard. Medical assistance remains open. Awaiting deployment. Next is Step 21. |
| `4928339` | Release of #37 | Pages deployment succeeded. The packed game matched the release blob and passed Chromium integration. Direct public access returned HTTP 403 from this workspace. |
| `feature/radio-step21` / `b5a1429` / [#38](https://github.com/0-ev3n0dd/night-shift/pull/38) | Phase 3B, Step 21 — Squad information sharing and radio disruptions | 41 Chromium scripts and byte-identical pack round trip passed. Checked latency, interrupted calls, in-flight outages, stale orders, recovery and replay. Captured three scripted transmissions. Handset range uses an indoor distance approximation. Deployed at `3eebaba` in Pages run 51271013387. The network proxy blocked direct public verification. |
| `feature/search-step22` / `9bdf0f9` / [#39](https://github.com/0-ev3n0dd/night-shift/pull/39) | Phase 3B, Step 22 — Audible communication and coordinated room searches | 42 Chromium scripts and byte-identical pack round trip passed. Checked stereo output, split squads, lost callers, distinct search sites and private histories. Two synthetic voices, one pair per order. Deployed at `1567d6a` in Pages run 51271955162. The proxy blocked direct public verification. |
| `feature/welfare-step23` / `5e1d7d4` / [#40](https://github.com/0-ev3n0dd/night-shift/pull/40) | Phase 3B, Step 23 — Patrol checks, reinforcements and assistance | 43 Chromium scripts passed during development. Verified dispatch isolation, physical travel, depleted posts, aid interruption and a byte-identical pack round trip. Two reserve posts and one treatment per guard. Deployed at `6e9ca7f` in Pages run 51273568197. Direct verification was blocked by the proxy. |
| `feature/injuries-step24` / `beccbf8` / [#41](https://github.com/0-ev3n0dd/night-shift/pull/41) | Phase 3C, Step 24 — Localized injuries | 44 Chromium scripts passed during development. Verified posture, absorption, guard fire, movement, breathing, treatment and byte-identical packing. Three approximate regions, no individual limb tracking. Deployed at `171874f` in Pages run 51274386175. The proxy blocked direct public verification. |
| `feature/trauma-step25` / `79a8b2e` / [#42](https://github.com/0-ev3n0dd/night-shift/pull/42) | Phase 3C, Step 25 — Armor impacts, bleeding and severe injury effects | 45 Chromium scripts passed during development. Verified armor, bleeding at four simulation rates, pause, treatment interruption, guard aid, death, restart and byte-identical packing. Armor shock applies to the armored player. Deployed at `6e7ccac` in Pages run 51275321291. The proxy blocked direct public verification. |
| `feature/treatment-step26` / `f56f3d4` / [#43](https://github.com/0-ev3n0dd/night-shift/pull/43) | Phase 3C, Step 26 — Treatment animations and wounded guard decisions | 46 Chromium scripts passed across runs. Fixed evidence retry regression and reran ten scripts. Verified interrupted poses, morale paths, local and failed relay calls, aid and pack round trip. Recorded a scripted preview. One helper per request, three treatment regions. Deployed at `c596489`. Pages succeeded, release file matched the tested build and integration passed. The workspace proxy returned HTTP 403 for the public URL. |
| `feature/magazines-step27` / `4de8af0` / [#44](https://github.com/0-ev3n0dd/night-shift/pull/44) | Phase 4A, Step 27 — Individual magazines and chamber state | Players and guards retain partial magazines and chambered rounds. Reserves reset per deployment and replenish in training. All 47 Chromium scripts passed across runs, including six-weapon depletion, interrupted swaps and tracer order. Reran 12 after final adjustments. Syntax and pack round trip passed. Deployed at `71b1337`. Pages succeeded, the release blob matched and integration passed. The workspace proxy returned HTTP 403 for the public URL. |
| `feature/retention-step28` / `f9ab6ab` / [#45](https://github.com/0-ev3n0dd/night-shift/pull/45) | Phase 4A, Step 28 — Inspection, retention, emergency reloads and recovery | Added remappable controls and noisy drops. Guards retain magazines and training recycles drops. All 48 Chromium scripts passed across runs. Checked interruptions, identity, depletion, wall obstruction, remapped door interactions, training and pack round trip. Deployed at `e6f4a65`. Pages succeeded, the tested release blob matched and integration passed. The workspace proxy returned HTTP 403 for the public URL. |
| `feature/rig-step29` / `5c7f625` / [#46](https://github.com/0-ev3n0dd/night-shift/pull/46) | Phase 4A, Step 29 — Vest and belt slots, weight and visible equipment | Automatic player pockets, gear occupancy, inspection and armory mass. Guard visuals unchanged. All 49 Chromium scripts passed across runs. Tested 40 kits and six weapon types. Fixed recovery after interrupted emergency draws and reran 12 scripts. Verified syntax, pack round trip and scripted previews. Awaiting deployment. Next is Step 30 for weapon recovery and compatibility. |
| `feature/recovery-step30` / `708ee3b` / [#47](https://github.com/0-ev3n0dd/night-shift/pull/47) | Phase 4A, Step 30 — Weapon recovery and ammunition compatibility | Guard primary kits, compatible spare trades, shell limits and interrupted pickup. Saved kit unchanged. All 50 Chromium scripts passed across runs. Reran 12 after polish. Verified surrender, chamber state, mass, occlusion, pack round trip and scripted HUD preview. Primary weapons only. Awaiting #46 and deployment. Next is Step 31 for medical inventory. |
| `feature/medical-step31` / `e49f939` / [#48](https://github.com/0-ev3n0dd/night-shift/pull/48) | Phase 4A, Step 31 — Medical supplies and inventory animations | Two physical packets on medkit loadouts, timed dressing and one-use recovery from guards. Quick heals remain immediate. All 51 Chromium scripts passed across runs. Reran 12 after visual adjustments. Checked 30, 60 and 144 Hz, interruption, mass, one-time rewards, guard aid, scripted animation preview and pack round trip. Awaiting #46, #47 and deployment. Next is Step 32 for weight distribution and integration. |
| `feature/distribution-step32` / `5add912` / [#49](https://github.com/0-ev3n0dd/night-shift/pull/49) | Phase 4A, Step 32 — Weight distribution and physical inventory integration | Armory and live inspection share location weights. Transfers preserve mass. Load affects exertion, torso and belt motion, rattle and turn inertia. All 52 Chromium suites passed across runs, including issue, movement and drawing for 9,720 kits. Syntax and byte-identical repack passed. Weights are tuned for gameplay and placement is automatic. Pending review on Step 31. Next up is Step 33, door wedges. |
| `32a8c48` / [Pages](https://github.com/0-ev3n0dd/night-shift/actions/runs/51437187685) | Phase 4A, Steps 29–32 released | PRs #46–49 merged into main in order. Pages built and deployed the combined release. The committed index matched the tested Step 32 build. Network access to the public page and artifact download returned 403, so live rendering was unverified. |
| `feature/wedges-step33` / `854f59e` / [#50](https://github.com/0-ev3n0dd/night-shift/pull/50) | Phase 4B, Step 33 — Door wedges | Two reusable 180 g belt stops, timed placement, same-side recovery, map markers and individual guard detours. Guards cannot remove stops. All 53 Chromium suites passed across runs, including 11,664 kit configurations. Rechecked 13 affected suites and byte-identical repack. In review. Next up is Step 34. |
| `feature/context-actions` / `eb77f31` / [#51](https://github.com/0-ev3n0dd/night-shift/pull/51) | Phase 4B — Interaction and HUD revision before Step 34 | One Interact binding, radial selection and optional shortcuts. Simulation stays live while selecting. All 54 Chromium suites passed across runs, 12 rerun after polish. Tested 960×540 to 1920×1080 and byte-identical repack. In review on #50. Next up is Step 34. |
| [#51](https://github.com/0-ev3n0dd/night-shift/pull/51) | Phase 4B — Compact wheel | Anchored above ammo without full-screen shading. Checked pointer alignment, HUD clearance and unchanged scene pixels at 960×540, 1280×720 and 1920×1080. Five Chromium suites and byte-identical repack passed. In review. Step 34 remains next. |
| [#51](https://github.com/0-ev3n0dd/night-shift/pull/51) | Phase 4B — Door handle placement | Open ring centered on the visible handle, with the selected action above. Checked pointer and camera alignment, partially open doors, and non-door placement at three viewport sizes. Pending deployment. Step 34 remains next. |
| [#51](https://github.com/0-ev3n0dd/night-shift/pull/51) | Phase 4B — Gameplay HUD cleanup | Shared weapon and spare counters, combined health and armor bar, inspection-only details and one contextual bleeding prompt. Removed routine stance and pause reminders. 18 targeted Chromium suites passed across runs, including eight after the pressure prompt revision. Byte-identical repack passed. In review, pending deployment. Step 34 remains next. |
| `feature/context-actions` / [#51](https://github.com/0-ev3n0dd/night-shift/pull/51) | Phase 4B — Hold Interact and remember actions | Hold for a choice, release to use and tap to repeat. Browser storage keeps one preference per context. Single actions retain direct controls. Checked cancellation, remapping, changing targets, saved defaults, HUD and mission regressions in Chromium. Preferences are session-only when storage is blocked. In review, unpublished. Next is Step 34. |
| `feature/context-actions` / [#51](https://github.com/0-ev3n0dd/night-shift/pull/51) | Phase 4B — Sprint door shortcut | Sprint + Interact kicks a closed door without changing the saved wheel default. Sealed barricades remain impassable. Controls, bindings, interactions, doors, guard response and wedge checks passed. In review, unpublished. Next is Step 34. |
| `cd75da7` / [Pages](https://github.com/0-ev3n0dd/night-shift/actions/runs/51485648111) | Phase 4B — Step 33 and interaction updates released | Merged #50 then #51 into main. Both Pages runs succeeded. The public URL returned HTTP 403 from the development environment. |
| `feature/lockpicks-step34` | Phase 4B, Step 34 — Quiet entry | Reusable 120 g lockpicks, belt transfer, timed hand animation, local clicks and guard investigation. Leaves the door closed. Excludes powered locks and barricades. Checked 13 Chromium suites across runs, including remapped controls and equipment mass. Unpublished. Proposed next step is observation equipment. |
| [#52](https://github.com/0-ev3n0dd/night-shift/pull/52) | Phase 4B — Fixture alignment | Wall panels and lamps follow their mounting surfaces. Vent grilles stay aligned to the floor. Checked seven camera angles, both wall directions, lighting, shadows, ventilation, outages, integration and quiet entry. Rendering only. In review, unpublished. Step 35 remains proposed. |
| [#52](https://github.com/0-ev3n0dd/night-shift/pull/52) | Phase 4B — Timber breaches and sprint carry | Weathered boards fracture at impacts and clear the opening on collapse. Moved obstructing furniture and a lamp. Checked both directions through six spans, guard routes, sound, reset and board physics. Sprint carry crosses the chest with mirrored primary shoulders, matching light and shadow direction. Chromium checks and byte-identical repack passed. In review, unpublished. Step 35 remains proposed. |
| [#52](https://github.com/0-ev3n0dd/night-shift/pull/52) / `d28123d` | Phase 4B, Step 34 released | GitHub Pages build and deployment succeeded. |
| `feature/scope-step35` | Phase 4B, Step 35 — Observation equipment | Added the 350 g Probe, insertion animation, pan controls and live inspection through closed doors. Floor-height rays, smoke and light constrain the simplified feed. Nearby guards can investigate. Checked kit persistence, belt mass, remaps, cancellation, optical limits and guard reactions. Unpublished. Next proposal is expanded medical equipment. |
| [#53](https://github.com/0-ev3n0dd/night-shift/pull/53) | Phase 4B, Step 35 — In-world inspection | Removed the inset. The closed door fades as the view shifts into the room. Checked native guard rendering in Chromium, pan, smoke, cover, outages and byte-identical repack. The lens affects visibility only. In review, unpublished. Step 36 remains proposed. |
| [#53](https://github.com/0-ev3n0dd/night-shift/pull/53) / `1274b42` | Phase 4B, Step 35 released | GitHub Pages confirmed deployment of in-world door inspection. |
| `feature/medical-step36` | Phase 4B, Step 36 — Expanded medical equipment | Two 180 g wraps stop bleeding in one second without healing. Added medical wheel choices, belt and hand visuals and guard resupply. Checked timing, interruption, weight, treatment, HUD, integration and four mission simulations. Wraps and medkits share the utility choice. Unpublished. Next proposal is non-lethal equipment. |
| [#54](https://github.com/0-ev3n0dd/night-shift/pull/54) | Phase 4B — Sprint arm layering | Both sleeves now cover overlapping gloves during sprint carry. Compared rendered poses and checked all six weapons, both shoulder settings, movement, retention, rig, treatment and byte-identical repack. Rendering only. Unpublished. Step 37 remains proposed. |
| [#54](https://github.com/0-ev3n0dd/night-shift/pull/54) / `468b4cf` | Phase 4B, Step 36 released | GitHub Pages confirmed expanded medical supplies and sprint layering. |
| `feature/restraints-step37` | Phase 4B, Step 37 — Non-lethal equipment | Three sets of cuffs, contextual restraint, interrupted attempts, disarm, belt weight and debrief. Checked 30/60/120 Hz, morale, Last Watch, inventory, interactions and mission simulations. Requires surrender or sufficient stun. Other non-lethal options remain in Phase 5. Unpublished. Next proposal is Step 38, saved presets. |
| [#55](https://github.com/0-ev3n0dd/night-shift/pull/55) / `268d4b0` | Phase 4B, Step 37 released | GitHub Pages confirmed the restraints release. |
| `feature/presets-step38` | Phase 4C, Step 38 — Saved loadouts | Four armory slots, copy from preview, save all and equip, cancel, and older kit import. Verified pointer and keyboard controls, refresh, storage failures, range cancellation, mission issue and four mission simulations. Local browser storage only. Unpublished. Next proposal is Step 39, interactive workbench. |
| [#56](https://github.com/0-ev3n0dd/night-shift/pull/56) / `4c46805` | Phase 4C, Step 38 released | GitHub Pages confirmed the saved presets release. |
| `feature/workbench-step39` | Phase 4C, Step 39 — Interactive workbench | Clickable muzzle, sight and grip indicators, temporary fitting previews, handling metrics and load balance. Checked all four primaries and two fixed sidearms at three viewport sizes, preset persistence, cancellation, integration, four missions and byte-identical repacking. Unpublished. Step 40 proposes weapon inspection. |
| [#57](https://github.com/0-ev3n0dd/night-shift/pull/57) / `e2af7f0` | Phase 4C, Step 39 released | GitHub Pages confirmed the interactive workbench release. |
| `feature/inspection-step40` | Phase 4C, Step 40 — Weapon inspection | Grip and receiver animation, current fittings and inventory controls. Checked six weapons at 30/60/144 Hz, interruption, paused reload, chamber preservation, remapping, wheel, HUD, mission simulations and byte-identical repack. Nearby obstacles can suppress the turn. Unpublished. Step 41 proposes attachment detail. |
| [#58](https://github.com/0-ev3n0dd/night-shift/pull/58) / `5566657` | Phase 4C, Step 40 released | GitHub Pages confirmed the weapon inspection release. |
| `feature/attachments-step41` | Phase 4C, Step 41 — Attachment model detail | Shared mounts for workbench markers and grip contact, projected optics and muzzle openings. Checked 108 primary combinations, both shoulders, guard poses, reloads, swaps, inspection, workbench, four missions and byte-identical repacking. Fine machining details appear in larger side views. Sidearm fittings remain fixed. Unpublished. Step 42 proposes physical kit preparation. |
| [#59](https://github.com/0-ev3n0dd/night-shift/pull/59) / `0167418` | Phase 4C, Step 41 released | GitHub Pages confirmed the attachment model release. |
| `feature/kit-prep-step42` | Phase 4C, Step 42 — Physical kit preparation | Pack or clear individual vest and belt reserves, preview equipment and weight, and save the arrangement per preset. Tested 256 layouts, reloads, vacant pocket recovery, all ten equipment previews, three viewport sizes, save and cancel. All 18 targeted suites, four mission simulations and byte-identical repacking passed. Pouches take a full magazine or six loose rounds. Utility quantities are fixed. Unpublished. Step 43 proposes civilian behavior and threat reactions. |
| [#60](https://github.com/0-ev3n0dd/night-shift/pull/60) / `f5e7e66` | Phase 4C, Step 42 released | GitHub Pages confirmed physical kit preparation. |
| `feature/civilians-step43` | Phase 5A, Step 43 — Civilian behavior and threat reactions | Four Paper Trail workers, local sight and hearing, flight, shelter, guard fire checks, camera visibility, replay and separate casualty reporting. Checked 50 randomized shifts, smoke, lost contact, blocked and breached routes, crossfire and resets. 28 targeted suites, four mission simulations and byte-identical repacking passed. Paper Trail only. Commands and conduct scoring remain open. Unpublished. Step 44 proposes civilian commands and compliance. |
| [#61](https://github.com/0-ev3n0dd/night-shift/pull/61) / `551ffc7` | Phase 5A, Step 43 released | GitHub Pages confirmed civilian behavior and threat reactions. A direct check of the public URL from the workspace returned HTTP 403. |
| `feature/compliance-step44` | Phase 5A, Step 44 — Civilian commands and compliance | The worker wheel remembers Stop or Take cover. Checked masking, guard investigation, panic, interrupted orders, blocked routes, raised hands and braking at 30, 60 and 144 Hz. All 19 targeted suites, four mission simulations and byte-identical repacking passed. Paper Trail only. Simulated calls with no recorded dialogue. Unpublished. Step 45 proposes civilian restraints. |
| [#62](https://github.com/0-ev3n0dd/night-shift/pull/62) / `b71c4a5` | Phase 5A, Step 44 released | GitHub Pages confirmed civilian commands and compliance. Direct verification of the public page from the workspace returned HTTP 403. |
| `feature/civilian-restraints-step45` | Phase 5A, Step 45 — Civilian restraints | Restrain compliant Paper Trail workers using the worker wheel or equipment shortcut. Shared cuffs, wrist and crouch poses, separate debrief counts and replay. Checked interruptions, depletion, timing at 30, 60 and 120 Hz, crossfire and reset. Fixed the startled worker pose during regression testing. All 22 targeted suites, four mission simulations and byte-identical repacking passed. Restrained workers stay in place until mission end. Unpublished. Step 46 proposes civilian escorting. |
| [#63](https://github.com/0-ev3n0dd/night-shift/pull/63) / `4223b75` | Phase 5A, Step 45 released | GitHub Pages confirmed civilian restraints. Direct verification of the public page from the workspace returned HTTP 403. |
| `feature/escorting-step46` | Phase 5A, Step 46 — Civilian escorting | Follow and Wait for compliant or restrained workers, local hearing, lost contact, panic, map indicators and safe counts. Tested solo and group passage at all nine exits, door closure, smoke, remapping, replay identity and resets. All 25 targeted suites, four mission simulations and byte-identical repacking passed. Optional Paper Trail rescue after retrieving the manifest. Workers cannot open doors. Unpublished. Step 47 proposes hostage rescue. |
| [#64](https://github.com/0-ev3n0dd/night-shift/pull/64) / `feature/escorting-step46` | Sprint carry refinement | The player carries weapons across the upper chest using the inspection projection, with grip and elbow placement, length, loaded mass and clearance around the stock and muzzle. Checked all six weapons in motion, 1,984 pose samples, 22 targeted suites, four mission simulations and byte-identical repacking. Original isometric player only. Unpublished. Step 47 remains next. |
| [#64](https://github.com/0-ev3n0dd/night-shift/pull/64) / `ff743ba` | Phase 5A, Step 46 released | GitHub Pages confirmed escorting and sprint carry. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/hostage-rescue-step47` | Phase 5A, Step 47 — Hostage rescue | Guarded supervisor in five possible rooms, interruptible release, Follow and Wait, group queuing, extraction recall, replay and separate outcomes. All 29 targeted suites, four mission simulations and byte-identical repacking passed. Checked 80 deployments and mixed groups at all nine exits at 30, 60 and 120 Hz. Optional in Paper Trail only, with no rank change. Unpublished. Step 48 proposes rules of engagement and conduct scoring. |
| [#65](https://github.com/0-ev3n0dd/night-shift/pull/65) / `5299abe` | Phase 5A, Step 47 released | GitHub Pages confirmed hostage rescue. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/conduct-step48` | Phase 5A, Step 48 — Rules of engagement and conduct scoring | Cyan reticle for protected people, separate conduct points, living surrender and rescue bonuses, per-person penalties and attribution for crossfire, shots in flight and blood loss. Passed 30 targeted Chromium suites, four mission simulations, debrief checks at four viewport sizes and byte-identical repacking. Conduct is per run. Rank, Ghost and saved records are unchanged. Unpublished. Step 49 proposes scheduled guard rounds. |
| [#66](https://github.com/0-ev3n0dd/night-shift/pull/66) / `9c0e1fa` | Phase 5A, Step 48 released | GitHub Pages confirmed rules of engagement and conduct scoring. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/guard-rounds-step49` | Phase 5B, Step 49 — Scheduled guard rounds and check-ins | Seven staggered patrols scan and report at physical stops. Interrupted rounds rejoin reachable stops. Security dispatches to the last confirmed point. Replay shows check-ins and overdue patrols. Passed 34 targeted Chromium suites, timing checks at 30, 60 and 120 Hz, four mission firefights and byte-identical repacking. Travel times are estimates and delays can trigger welfare checks. Awaiting release. Next proposed step is scheduled breaks and relief coverage. |
| [#67](https://github.com/0-ev3n0dd/night-shift/pull/67) / `b0c5425` | Phase 5B, Step 49 released | GitHub Pages confirmed scheduled guard rounds and check-ins. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/relief-step50` | Phase 5B, Step 50 — Scheduled breaks and relief coverage | One reserve walks to a checkpoint for two physical handoffs. The patroller rests nearby for 12 seconds and resumes the route. Tested timing at 30, 60 and 120 Hz, recall, lost coverage, casualties, blocked travel, replay and reset. Passed 35 Chromium suites, four mission firefights and byte-identical repacking. Only patrols take breaks. Alerts and unavailable reserves can defer them. Awaiting release. Next proposed step is supervisor inspections. |
| [#68](https://github.com/0-ev3n0dd/night-shift/pull/68) / `7ab2930` | Phase 5B, Step 50 released | GitHub Pages confirmed scheduled breaks and relief coverage. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/inspections-step51` | Phase 5B, Step 51 — Supervisor inspections | The most experienced patroller inspects reserve posts and announced checkpoints. Checks require physical arrival, local visibility and a working link for dispatch. Tested relief, missed reports, smoke, interrupted calls, local searches and replay. Passed 36 targeted Chromium suites, inspection timing at 30, 60 and 120 Hz, four mission firefights and byte-identical repacking. One supervisor per deployment. Unreachable visits can be skipped. Awaiting release. Next proposed step is shift changes. |
| [#69](https://github.com/0-ev3n0dd/night-shift/pull/69) / `5b5e108` | Phase 5B, Step 51 released | GitHub Pages confirmed supervisor inspections. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/shifts-step52` | Phase 5B, Step 52 — Shift changes | Staggered face-to-face transfers of Security and reserve duty, patrol deadlines based on the return walk, supervisor retargeting and recorded handovers. Passed 37 targeted Chromium suites, desk and reserve changes at 30, 60 and 120 Hz, four mission firefights and byte-identical repacking. All four outgoing operators reached their inherited routes. The supervisor remains on patrol. Alerts and blocked routes can postpone changes. Awaiting release. Next proposed step is freight handling and worker routines. |
| [#70](https://github.com/0-ev3n0dd/night-shift/pull/70) / `7f5b0d3` | Phase 5B, Step 52 released | GitHub Pages confirmed shift changes. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/freight-step53` | Phase 5B, Step 53 — Freight handling and worker routines | Four Paper Trail routes with loaded and empty totes, physical pickup, interruption recovery and replay markers. Passed 38 Chromium suites, freight cycles at 30, 60 and 120 Hz, four mission firefights and byte-identical repacking. Totes leave escape routes clear. A blocked route delays pickup. Awaiting release. Next, powered machinery. |
| [#71](https://github.com/0-ev3n0dd/night-shift/pull/71) / `ba4a62a` | Phase 5B, Step 53 released | GitHub Pages confirmed freight handling and worker routines. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/machinery-step54` | Phase 5B, Step 54 — Machinery operations and power dependencies | Eight Paper Trail cargo lifts respond to local breakers. Tested mid-cycle outages, standby, occupied decks, commands, single delivery credit, quiet footsteps and rendered stereo sound at the listener. Passed 42 Chromium suites, freight and lift checks at 30, 60 and 120 Hz, four mission firefights and byte-identical repacking. Existing pumps and fans retain their power rules. Awaiting release. Next, maintenance responses. |
| [#72](https://github.com/0-ev3n0dd/night-shift/pull/72) / `3fac710` | Phase 5B, Step 54 released | GitHub Pages confirmed powered freight lifts. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/maintenance-step55` | Phase 5B, Step 55 — Maintenance responses to outages | Paper Trail freight workers investigate local outages after guard priority. Tested eight lifts, interrupted visits, broken panels, obstructed routes, smoke, occupancy and replay. Three seeded missions restored all 12 interrupted circuits without duplicate visits. Passed 43 Chromium suites, four mission firefights and byte-identical repacking. Workers stay local and cannot repair damage. Awaiting release. Next, vehicle arrivals and departures. |
| [#73](https://github.com/0-ev3n0dd/night-shift/pull/73) / `9a6111d` | Phase 5B, Step 55 released | GitHub Pages confirmed maintenance responses. The workspace proxy returned HTTP 403 for the public game URL and blocked the live browser check. |
| `feature/vehicles-step56` | Phase 5B, Step 56 — Vehicle arrivals and departures | All four missions have scheduled truck visits, moving obstacles, temporary cover, spatial sound, map and replay tracking. Passed 50 Chromium suites. Verified both lanes at 30, 60 and 120 Hz, pedestrian and cargo stops, all nine entry and extraction zones, cover release, 80 randomized deployments, four seeded firefights and byte-identical repacking. One truck at a time follows a fixed lane and waits indefinitely for clearance. Cargo exchange is outside this step. Awaiting release. Next, facility lockdowns. |
| [#74](https://github.com/0-ev3n0dd/night-shift/pull/74) / `e8afba1` | Phase 5B, Step 56 released | GitHub Pages confirmed scheduled truck arrivals and departures. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/lockdowns-step57` | Phase 5B, Step 57 — Facility lockdowns | Staffed Security responds to confirmed contact with warnings, temporary powered locks, PA shelter and truck recall. Verified 36 lockdown layouts at 30, 60 and 120 Hz, all entrances, objective routes, civilian and guard access, manual override, interrupted warnings and replay. Passed 56 targeted Chromium suites after isolating a randomized worker collision in the environment test, plus four seeded firefights and byte-identical repacking. Up to two doors can lock across patrols and Security. Occupied or open thresholds are skipped. Awaiting release. Next proposed step is moving objectives. |
| [#75](https://github.com/0-ev3n0dd/night-shift/pull/75) / `0bd04cf` | Phase 5B, Step 57 released | GitHub Pages confirmed facility lockdowns. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/manifest-step58` | Phase 5C, Step 58 — Moving objectives | Paper Trail dispatches an existing patrol to carry the case. Verified ten quiet transfers, early pickup, delayed tracking at 30, 60 and 120 Hz, interruptions, power loss, lockdown, replay and extraction. A break conflict in testing led to reserving guards due for relief within a minute. Passed 57 targeted Chromium suites, 80 deployment checks, four seeded firefights and byte-identical repacking. One transfer per mission, with the original exit retained. Awaiting release. Next proposed step is optional intelligence. |
| [#76](https://github.com/0-ev3n0dd/night-shift/pull/76) / `7b9b80b` | Phase 5C, Step 58 released | GitHub Pages confirmed moving objectives. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/intel-step59` | Phase 5C, Step 59 — Optional intelligence | Verified access to the Dispatch order from all ten case starts, Security feed updates, power cuts, a destroyed desk, stale plans, and slip recovery through extraction with and without intel. Testing revealed a reach gap at the desk, now fixed. Paper Trail only. The plan can become outdated after leaving Security. Awaiting release. Next proposed step is mission complications. |
| [#77](https://github.com/0-ev3n0dd/night-shift/pull/77) / `e158f72` | Phase 5C, Step 59 released | GitHub Pages confirmed optional intelligence. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/complications-step60` | Phase 5C, Step 60 — Mission complications | Verified freight lock timing at 30, 60 and 120 Hz, all ten case starts, safe cancellation, power cuts, lockdown priority, replay and extraction with and without intel. Of 54 seeded deployments, 24 locked a crossing and 16 changed the planned transfer path. Only the first truck can trigger a lock in Paper Trail. Awaiting release. Next proposed step is changing conditions. |
| [#78](https://github.com/0-ev3n0dd/night-shift/pull/78) / `fafe713` | Phase 5C, Step 60 released | GitHub Pages confirmed mission complications. The workspace proxy returned HTTP 403 for the public game URL. |
| `feature/conditions-step61` | Phase 5C, Step 61 — Changing conditions | Verified directional rain, quiet and loud footsteps, open and destroyed entrances, power loss during transfer at 30, 60 and 120 Hz, recovery, replay and rendered audio. Visual review led to clipping rain streaks to the yard. One downpour per Paper Trail deployment. Sight lines stay unchanged. Human headphone tuning remains open. Awaiting release. Next proposed step is consequences lasting through extraction. |
| `feature/dock09-expansion` | Requested Dock 09 expansion after Step 61 | Expanded to 98 rooms across 19 buildings, 30 grouped breakers in six service rooms, a zoomable map, new objective sites, staff and freight. Checked all insertions, indoor and yard connectivity, power isolation, physical service visits, standby, camera feeds and map selection in Chromium. Tested 80 deployments, all 35 case starts and freight cycles at 30, 60 and 120 Hz. Larger rosters and travel times need balance testing on desktop hardware. Awaiting release. Continue with Step 62. |
| [#79](https://github.com/0-ev3n0dd/night-shift/pull/79) / `589681f` | Phase 5C, Step 61 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51854514624) succeeded for changing conditions. |
| [#80](https://github.com/0-ev3n0dd/night-shift/pull/80) / `873ab79` | Dock 09 expansion released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51854624118) succeeded. GitHub's copy of the deployed commit matched the local release byte for byte and passed the Chromium campus suite. The workspace proxy returned 403 on the public URL, so the public page itself remains unverified. |
| `feature/extraction-step62` / `375cd8b` | Phase 5C, Step 62 — Consequences lasting through extraction | Verified quiet and reported pickups, interrupted calls, lasting alarms, all nine exits across 30, 60 and 120 Hz, local hearing through doors and vents, rain masking, D1 recovery, console cuts, replay, audio and reset. Fixed a countdown rounding error. Checked the HUD and map at 1000 × 600. The 330-unit hearing range and eight-second cadence still need playtesting across full return routes. Awaiting release. Next proposed step is the 50-run balance review. |
| [#81](https://github.com/0-ev3n0dd/night-shift/pull/81) / `3924763` | Phase 5C, Step 62 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51860911676) succeeded. GitHub's copy of index.html matched the assessed release byte for byte. The public URL returned 403 through the workspace proxy. |
| [#82](https://github.com/0-ev3n0dd/night-shift/pull/82) / `dc94517` | Phase 5C, Step 63 — Replayability and balance | 50 automated runs at 30 Hz across nine entries, 25 starts and 18 buildings. 43 S-rank extractions, three deaths and four driver stalls. Checked the campus, matched fingerprints, viewer and eight diagnostic tag replays. Direct runs saw no case transfer or completed shift change. Rescues changed return routes most. The automated driver has map knowledge and strong aim. No gameplay tuning. Assessment in review on `test/replayability-step63`. Next proposed step is timing and rank calibration. |
| [#82](https://github.com/0-ev3n0dd/night-shift/pull/82) / `2172d63` | Phase 5C, Step 63 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51863004710) succeeded. The committed trials matched the local baseline byte for byte. The workspace proxy returned 403 on the public URL. |
| `feature/mission-step64` | Phase 5C, Step 64 — Mission timing, extraction pressure, rank calibration and secondary objectives | Tested briefing stability, objective interactions and deadlines, schedule offsets, speed-sensitive chirps, power restoration, rank boundaries, saved records and training resets. [25 direct replays and six assignment attempts](docs/step64.md) use the Step 63 driver. Twenty-one Chromium suites passed. Human balance and navigation stalls, including Inspectors on the new detour, remain open. Awaiting review and deployment. Next proposed step is human playtesting across operations. |
| [#83](https://github.com/0-ev3n0dd/night-shift/pull/83) / `713b369` | Phase 5C, Step 64 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51865698470) succeeded. GitHub’s copy of index.html matched the tested build byte for byte. The public URL returned 403 from this workspace. |
| `feature/playtests-step65` | Phase 5C, Step 65 — Objective balance and navigation, human sessions pending | [Five door rechecks and four matched pairs](docs/step65.md) in Chromium. All five stalled routes extracted. Four required backing out of the door swing. Checked task expiry, equipment eligibility, map markers, local reports and comparison. Collision and rank targets unchanged. Awaiting review. Next collect paired human runs and investigate remaining friction. |
| [#84](https://github.com/0-ev3n0dd/night-shift/pull/84) / `f00dee1` | Phase 5C, Step 65 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51899102999) succeeded. GitHub’s copies of index.html and playtest.html matched the tested files byte for byte. The public URL returned 403 from this workspace. |
| `feature/regression-step66` / `f83673f` | Phase 5C, Step 66 — Cross-system regression testing and performance optimization | [Comparison with Step 65](docs/step66.md) covers guard routes, flank choices, beams, sound, brass and deliveries. All 25 focused suites passed. All 240 snapshots and 13 route summaries matched. The median combined simulation time fell 47.7% in three pairs. The benchmark excludes rendering and audio output. Awaiting review and deployment. Next measure frame pacing and collect human playtest feedback. |
| [#85](https://github.com/0-ev3n0dd/night-shift/pull/85) / `63ceaae` | Phase 5C, Step 66 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51900745923) succeeded. The game at the deployed commit matched the tested build byte for byte. The public URL returned 403 from this workspace. |
| `feature/rendering-step67` / `a9ef243` | Phase 5C, Step 67 — Rendering performance and frame pacing | [Paired benchmark](docs/step67.md), 30 pixel comparisons and 13 focused suites passed their correctness checks. Visibility and shadow geometry matched. Firefight p95 fell, but rain p95 and median night vision intervals rose in headless Chromium. Updated the truck index check and added opt-in local timing. Awaiting review and deployment. Next validate on desktop hardware. |
| [#86](https://github.com/0-ev3n0dd/night-shift/pull/86) / `1a16275` | Phase 5C, Step 67 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51902225471) succeeded. Both files at the deployed commit matched the tested game and playtest launcher. The public URL returned 403 here. |
| `feature/pacing-step68` / `5fc1b01` | Phase 5C, Step 68 — Desktop validation and frame stutter | [Windowed comparison and offline checker](docs/step68.md). Reused rain geometry, night vision gradients and per-search cover checks. Matched 30 images, 28 cover searches and 240 simulation samples. Pooled p95 fell in all scenes. Median combat time rose slightly. Software rendering only. Awaiting review and deployment. Next validate on a physical GPU and test repeated deployments. |
| [#87](https://github.com/0-ev3n0dd/night-shift/pull/87) / `1ae36c9` | Phase 5C, Step 68 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51903670790) succeeded. Both HTML files at the deployed commit matched local copies. The public URL returned HTTP 403 from this workspace. |
| `feature/stability-step69` / `35b5edb` | Phase 5C, Step 69 — Full-mission stability and memory optimization | [Ten cycles](docs/step69.md) matched Step 68 replay data. Both full synthetic histories used 31–32% less live JS heap. Tracked mission objects released on all hub returns. Matched 13 routes and 240 firefight snapshots. Fourteen focused suites passed. Awaiting review and deployment. Next check frame pacing, graphics and audio memory on desktop. |
| [#88](https://github.com/0-ev3n0dd/night-shift/pull/88) / `f8ea2a9` | Phase 5C, Step 69 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51904885389) succeeded. Both HTML files at the deployed commit matched the tested copies. The public URL returned HTTP 403 from the workspace. |
| `feature/session-step70` / `1276994` | Phase 5C, Step 70 — Long-session frame pacing, graphics memory and audio stability | [Session measurements](docs/step70.md) cover windowed combat, extraction, replay and hub transitions. Verified audio recovery and 24 rapid deployments, 30 simulated minutes on the range, 30 gameplay images and three replay viewports. Software rendering only. Review and deployment pending. Next investigate stalls on a hardware-accelerated desktop. |
| [#89](https://github.com/0-ev3n0dd/night-shift/pull/89) / `e8a54e1` | Phase 5C, Step 70 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51907231090) succeeded. Both HTML files matched the tested release at the deployed commit. The public URL returned HTTP 403 from this workspace. |
| `feature/transition-step71` / `f26d68a` | Phase 5C, Step 71 — Hardware validation, renderer memory and transitions | [Windowed runs](docs/step71.md) measured a 238 to 32 ms median first hub interval in alternating pairs. Combat was mixed. Isolated map release freed 313 MiB of renderer RSS. Checked 42 identical frames, flashlight rays, audio recovery, retired objects, integration and offline export. In review. Physical GPU validation and mission entry stalls remain open for Step 72. |
| [#90](https://github.com/0-ev3n0dd/night-shift/pull/90) / `d391292` | Phase 5C, Step 71 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51915166312) succeeded. Both HTML files at the deployed commit matched the tested release. This workspace received HTTP 403 from the public URL. |
| `feature/loading-step72` / `30440a0` | Phase 5C, Step 72 — Mission-loading stalls, sustained combat performance and hardware validation | [Results](docs/step72.md) show the median wait for the first refresh fell from 160 to 80 ms across 16 pairs. Verified 240 simulation snapshots, 42 identical frames, guard behavior, power resets and offline export. Pooled rendered combat p95 rose from 295 to 348 ms on software. In review. Step 73 should isolate the first draw and sustained rendering costs on an accelerated desktop. |
| [#91](https://github.com/0-ev3n0dd/night-shift/pull/91) / `b7b193e` | Phase 5C, Step 72 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51920747563) succeeded. Both HTML files at the deployed commit matched the release. Direct public requests from this environment returned HTTP 403. |
| `feature/rendering-step73` / `be7a243` | Phase 5C, Step 73 — Cold starts, first-frame stalls and sustained combat rendering | [Eight fresh launches and two combat pairs](docs/step73.md) measured median menu completion of 4.46 → 1.32 s, prepared deployment of 280 → 179 ms and pooled combat p95 of 314 → 258 ms on software. Short Fuse regressed and startup hitches remain. Full floor, 42 frame comparisons, navigation, early entry, transitions, lighting, recovery and the offline report passed. In review. Next isolate architecture and startup stalls, then repeat on hardware. |
| [#92](https://github.com/0-ev3n0dd/night-shift/pull/92) / `f490d9f` | Phase 5C, Step 73 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51924120781) succeeded. Both HTML files fetched at the deployed commit matched the release. This environment received HTTP 403 when contacting the public URL. |
| `feature/architecture-step74` / `df6b9df` | Phase 5C, Step 74 — Architecture rendering and startup hitches | [Eight launches and two combat pairs](docs/step74.md) measured median longest menu gap of 743 → 615 ms, full-map readiness of 4.52 → 5.02 s and pooled combat p95 of 374 → 304 ms on software. Early entry, the full floor, 42 frames, 840 edge comparisons and the offline report passed. Physical GPU validation remains open. In review. Next isolate first allocation and deferred drawing. |
| [#93](https://github.com/0-ev3n0dd/night-shift/pull/93) / `eaf08bc` | Phase 5C, Step 74 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51981429807) succeeded. Both HTML files fetched at the deployed commit matched the release. The public URL returned HTTP 403 from this environment. |
| `feature/allocation-step75` / `c2257b9` | Phase 5C, Step 75 — First map allocation and rendering delays | [Sixteen launches and two combat pairs](docs/step75.md) measured median readiness of 4.07 → 3.64 s and pooled combat p95 of 244 → 198 ms on software. Longest menu gaps varied. The full floor, 42 frames, 840 edge checks, ordered navigation lists, early deployment and regression tests passed. In review. Next reduce first-draw stalls and validate on accelerated hardware. |
| [#94](https://github.com/0-ev3n0dd/night-shift/pull/94) / `0704e2f` | Phase 5C, Step 75 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51986475717) succeeded. The game and playtest files fetched from the merged commit matched the release. Public URL verification returned HTTP 403 from this environment. |
| `feature/first-draw-step76` / `83502f2` | Phase 5C, Step 76 — First-draw hitch reduction and accelerated rendering validation | [16 launches](docs/step76.md) measured a drop from 442 to 103 ms in the median longest menu interval. Map readiness was stable. First menu, prepared deployment and memory at readiness regressed. All floor pixels, 42 frames, fallback, early entry, replay, cameras and the offline check passed. SwiftShader failed the hardware gate as expected. In review. Step 77 targets worker timing, entry and memory with physical GPU checks still open. |
| [#95](https://github.com/0-ev3n0dd/night-shift/pull/95) / `6c08f38` | Phase 5C, Step 76 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51991161022) succeeded. Both game and playtest files fetched from the merged commit matched. The workspace proxy returned HTTP 403 for the public URL. |
| `feature/startup-step77` / `6d6e9e5` | Phase 5C, Step 77 — First menu frame, deployment latency and startup memory optimization | [Cold launch measurements](docs/step77.md) show a median first menu draw of 949 ms versus 1,454 ms and 18 MiB lower peak renderer memory at readiness. Median first deployment remained near 182 ms. Paper Trail setup improved in 11 of 12 focused pairs. Combat timing varied with order. Kept immediate worker launch. Verified neighbor order, cover choices, partition changes, full floor and 42 frames. In review. Hardware validation remains open. Step 78 targets the first live frame. |
| [#96](https://github.com/0-ev3n0dd/night-shift/pull/96) / `a00ec01` | Phase 5C, Step 77 released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/51993300796) succeeded. Both files fetched from the merged commit matched. The public site check returned HTTP 403 at the workspace proxy. |
| `feature/entry-step78` / `1ed05b7` | Phase 5C, Step 78 — First live frame and mission entry consistency | [64 deployments](docs/step78.md) measured cold median entry at 158 ms versus 205 ms, with 64 ms versus 62 ms in repeat tests. First images and seeded states matched at 36 mission and entry combinations. Selected drawing calls fell 5.4%. All 1,620 architecture checks and 42 rendering frames matched. Software rendering only. In review. Both sustained firefights were slower. Step 79 targets combat frame pacing and remaining first-use stalls. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) / `a84ea85` | Phase 5C, Step 79 — Combat frame pacing and first-use stalls | [Rotated 32 deployments and isolated architecture and lighting](docs/step79.md). First-use cost followed the starting slot across missions. Reduced view sector inputs by 74.5% across 434 test views. All 208,754 eye rays, 36 entry frames and 42 sampled frames matched. The first build ran faster in each sustained pair, leaving the combat risk unresolved. Software rendering only. In review with Step 78. Step 80 targets deferred rendering across refresh boundaries. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) | Phase 5C, Step 80 — Roof rendering and deferred canvas work | [Traces and paired checks](docs/step80.md) showed that omitting roof samples shifted work into the browser commit. Tightened the raised surface bounds. Checked 345,600 projections, 1,620 rendered edges, 36 entries and 42 sampled frames. Both combat medians improved, p95 was mixed. Software rendering only. In review. Step 81 investigates repeat setup and simulation stalls. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) | Phase 5C, Step 81 — Repeated deployment and guard simulation | [96 CPU pairs and 72 windowed deployments](docs/step81.md) matched on state. Median squad cost fell from 2.45 to 1.70 ms. Whole deployment medians increased slightly. All 36 images and 144 cumulative deployment pairs matched. In review. Step 82 targets longer sessions and stall reports. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) | Phase 5C, Step 82 — Long-session frame stall diagnostics | [Local reports](docs/step82.md) retain at most ten intervals. Verified download, reset, minute boundary, pause exclusion and compatibility. All 36 entries and 42 sampled images matched Step 77. Both combat p95 comparisons were slower on the branch. In review. Step 83 tests the new data on a real refresh clock. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) | Phase 5C, Step 83 — Real-time long-session validation | [90-second check](docs/step83.md) measured 1,166 intervals with 54 shots, 1,167 running audio frames and no stopped frames. Verified export, profile isolation and bounded data. Software only. In review. Step 84 compares repeated combat cycles. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) | Phase 5C, Step 84 — Repeated combat and release assessment | [Six matched pairs](docs/step84.md), 2,880 frames, replay and hub returns. Median interval fell from 82.60 to 80.72 ms, p95 rose from 122.95 to 124.80 ms. First cycles were consistently slower at p95. Hardware check rejected SwiftShader. In review. Step 85 needs an accelerated desktop and human feedback. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) | Phase 5C, Step 85 — Hardware and human playtest validation (partial) | [Local checks](docs/step85.md) compare rank targets, sprinting and returns, verify the desktop and separate first combat from repeats. Browser tests passed. A second 90-second software run held p95 at 100 ms with 1,174 intervals. The hardware check rejected SwiftShader. In review. Resume with accelerated comparisons and human route pairs. |
| [#97](https://github.com/0-ev3n0dd/night-shift/pull/97) / `7291f19` | Phase 5C, Steps 78–84 and initial Step 85 tools released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/52021518042) succeeded for the merged revision. The Cloud proxy denied the public URL and artifact download. The local tree matched the merge and all 13 scripted route results matched the baseline. |
| `feature/step85-first-combat` | Phase 5C, Step 85 — First combat and matched playtests (partial) | [Control and follow-up](docs/step85-followup.md) isolate night vision cost and cut post sight checks from 87,546 to 9,795. All 608 posts, 208 withdrawal results, 5,740 worker checks, 28 cover searches and 13 routes matched. Added comparison safeguards for kit, cameras and doors. In review. Accelerated comparison and human feedback remain open. |
| [#98](https://github.com/0-ev3n0dd/night-shift/pull/98) / `73ef460` | Phase 5C, Step 85 follow-up released | [Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/52043135978) succeeded. Game and launcher Git blobs matched the tested release. The Cloud proxy returned HTTP 403 on the public URL. The numbered roadmap ended at 85. Steps 86–88 continue Phase 5C pacing and navigation while physical GPU and human checks remain open. |
| `feature/step86-frame-pacing` | Phase 5C, Step 86 — Tactical map and security feed frame pacing | [Two software pairs](docs/step86.md) showed map and CCTV median intervals near 17 ms. Map interior, camera tiles, simulation states and the return to combat matched. A solid background replaces the faint world behind the borders. In review. Step 87 addresses map readability. |
| `feature/step86-frame-pacing` | Phase 5C, Step 87 — Facility overview and room-level navigation | [Map checks](docs/step87.md) found 19 building labels and all 98 rooms at four sizes. Stale intel stayed private. Human route review remains open. Branch only. Next is deployment and map control clarity. |
| `feature/step86-frame-pacing` | Phase 5C, Step 88 — Deployment and map control clarity | [Checks](docs/step88.md) passed for four missions and nine entries at five sizes. All 36 first frames and states matched the deployed game. Returning to the world still took 63–89 ms on software. Branch only. Next is separating frame samples by view. |
| `feature/step86-frame-pacing` | Phase 5C, Step 89 — Playtest timing by display and first frame back | [Verification](docs/step89.md) matched all 184 intervals by group, including 20 returns. A 90-second software run recorded 1,393 mission intervals with audio active. Branch only. Step 85 still needs a physical GPU and human routes. |
| [#99](https://github.com/0-ev3n0dd/night-shift/pull/99) / `80479e1` | Phase 5C, Steps 86–89 released | [Pages](https://github.com/0-ev3n0dd/night-shift/actions/runs/52060678526) reported success and both game and launcher matched the tested blobs. Direct readback returned HTTP 403 in Cloud. |
| `feature/step90-route-review` | Phase 5C, Step 90 — Local route recording | All eight scripted outcomes and times matched Step 65. Checked repeat, map use, older reports and a 51-minute synthetic path with tests/route_reports.py. Branch only. Next is a local route comparison. |
| `feature/step90-route-review` | Phase 5C, Step 91 — Interactive route comparison | [Four scripted pairs](docs/step91.md) loaded successfully. Checked the shared timeline, map and door markers, invalid input and legacy tables. Branch only. In-game replay follows. |
| `feature/step90-route-review` | Phase 5C, Step 92 — Replay navigation | [In-game review](docs/step92.md) verified on the Paper Trail detour and after history rollover. Replay switching matched pixels. Cleanup passed. Branch only. Next is a 50-route regression. |
| `feature/step90-route-review` | Phase 5C, Step 93 — Navigation regression | [50 pairs](docs/step93.md) matched the Step 89 simulation and candidate route reviews opened. The delayed Sorting loss repeated. No balance changes. Branch only. Next is preserving zoom when reviewing actors. |
| `feature/step90-route-review` | Phase 5C, Step 94 — Zoom continuity in replay | [Checks](docs/step94.md) covered cursor anchoring, dragging, view switches, all 36 entry frames and release of replay resources. The final build reproduced the [50-run log](docs/step93.csv) byte for byte. [PR #100](https://github.com/0-ev3n0dd/night-shift/pull/100) is open. Physical desktop and human validation remain open. |
| `feature/step90-route-review` · PR #100 | Door handling follow-up — Aim during controlled swings | Verified wheel and H input, focus, both leans, rifle and pistol alignment, flashlight, reticle, gap clearance and firing on the packed game in Chromium. Automated checks and a visual review at Receiving. Deployed in [PR #100](https://github.com/0-ev3n0dd/night-shift/pull/100) at `54ff249`. |
| `feature/step95-validation` · `a828922` | Phase 5C, Step 95 — Desktop and navigation validation | [Checks](docs/step95.md) covered four scripted pairs, five door approaches, six paired combat runs and display returns in Chromium. New tools in [PR #101](https://github.com/0-ev3n0dd/night-shift/pull/101). Physical GPU and human runs remain open. |
| [#101](https://github.com/0-ev3n0dd/night-shift/pull/101) · `780d0fa` | Step 95 deployed. Added the next five phases to the roadmap. | Pages confirmed the build. The published commit's game and launcher matched byte for byte and opened locally in Chromium. Public URL returned 403 from Cloud. Continue with Step 96. |
| `feature/phase6-character-rig` | Phase 6, Step 96 — Character model redesign and anatomical proportions | Checked 1,089 projected poses and reviewed a [character sheet](tests/character_sheet.py). Weapon, handling, sprint, medical, civilian and rig checks passed locally. Hardware costs still need measurement. Next is Step 97. |
| `feature/phase6-character-rig` | Phase 6, Step 97 — Procedural animation and joint placement | In Chromium the posture sweep and 200 synthetic reach cases passed. Checked reload and swap order, grip attachment, sprint, vault, treatment and probing. Extreme targets beyond shoulder travel are capped. No hardware validation. Next is Step 98. |
| `feature/phase6-character-rig` | Phase 6, Step 98 — Locomotion, foot planting and weight transfer | Rechecked world-space boot contact, toe direction and weight transfer from 30 to 144 Hz. Movement, sprint, casing, acoustic, vault, shadow and pose tests passed. Cadence and movement speeds retained. Next is Step 99. |
| `feature/phase6-character-rig` | Phase 6, Step 99 — Weapon handling and physical equipment animations | Tested gear settling at 60, 120, 144 and 240 Hz, guard magazine contact from eight angles in two stances, sprint, grips, reloads, kit distribution, treatment and restraints. Motion is visual and retains existing handling and controls. Next is Step 100. |
| `feature/phase6-character-rig` | Phase 6, Step 100 — Character customization and equipment visualization | Verified 120 previews, all four presets, storage fallback, cancellation and existing kit controls. [Comparison and frame costs](docs/step100.md) include slower night and firefight medians. Revisit these in Step 105. Next is Step 101. |
| `feature/phase6-character-rig` | Phase 6, Step 101 — Environmental textures, materials and asset detail | Matched full floor pixels and startup seed between worker and fallback, including refreshed puddles. Verified 1,620 face and 345,600 roof cases, ten mission cycles, acoustics, partitions and impacts. The new reusable crate sheet occupies 0.18 MiB. Next is Step 102. |
| `feature/phase6-character-rig` | Phase 6, Step 102 — Lighting, shadows and atmospheric effects | Verified beam falloff, three-light overlap, moving shadows, smoke, outages, ambient changes, night vision and stealth. Two cached beam images require about 0.42 MiB. Recheck frame costs under load in Step 105. Next is Step 103. |
| `feature/phase6-character-rig` | Phase 6, Step 103 — Ballistic impacts, destruction and particle effects | Verified material scatter, hinge-relative scars, cover destruction, ricochets and tracer timing. Tested the 512-particle transient cap separately from persistent physical fragments. Updated the ammo keyboard check for the new uniform row. Next is Step 104. |
| `feature/phase6-character-rig` | Phase 6, Step 104 — UI, menus and HUD redesign | Checked menu mouse and keyboard selection at three aspect ratios, all mission previews, HUD, bindings, controls, orders, map, kit and integration. Reviewed the menu, deployment briefing and combat HUD in Chromium. Next is Step 105. |
| `feature/phase6-character-rig` | Phase 6, Step 105 — Visual consistency and performance validation | Matched the full floor and 42 frames between worker and fallback. Compared 16 paired runs against Step 95. Night vision median gaps rose by 2.45 ms and p95 increased in all four scenes. See [measurements](docs/step105.md). Hardware and human route checks remain open. Next is Step 106. |
| `feature/phase7-tactical-depth` | Phase 7, Step 106 — Electronic locks, keycards and access permissions | Two existing mission locks use Terminal, Freight or Security readers. Search or restrain guards, then use Interact to release a matching latch. Tested 36 layouts, both sides, wrong cards, non-lethal recovery, interruptions, power, breaching, lockdown, mission reset and training. Checked the field manual and reader prompt in Chromium. Next is Step 107. |
| `feature/phase7-tactical-depth` | Phase 7, Step 107 — Movable furniture and improvised barricades | 24 marked work tables can move and lock upright. Verified handling at 30, 60 and 144 Hz, bullet height, objective clearance, collision and path updates, replay snapshots, worker parity, a completed replay and ten transition cycles. Wired and oversized desks stay fixed. Next is Step 108. |
| `feature/phase7-tactical-depth` | Phase 7, Step 108 — Advanced enemy coordination and tactical adaptation | One nearby teammate with independent knowledge can acknowledge a reload or move. Repeated fire makes exposed positions less attractive for six seconds. Verified handoff timing and cancellation, cover reselection, knowledge boundaries, reaction traits, radio, searches, medical decisions and morale. Next is Step 109. |
| `feature/phase7-tactical-depth` | Phase 7, Step 109 — Expanded stealth and infiltration methods | All twelve grille ends use Interact to amplify actual footsteps or voices or tap the metal. Local investigations follow the acoustic path. Verified both directions, audibility, cancellation, power loss, stereo returns, map mounts and no shared target or training carryover. Next is Step 110. |
| `feature/phase7-tactical-depth` | Phase 7, Step 110 — More dynamic mission planning and intelligence | Validated distances, known camera proximity, lock and footprint clearance and goal endpoints for 180 approaches across 20 plans. Hover, zoom, compact displays, selection, world state and mission entry checks passed. These estimates cannot anticipate future patrols or outages. Next is Step 111. |
| `feature/phase8-progression` | Phase 8, Step 111 — Persistent operator profiles | Three local profiles share device options and range standings. Operator 01 retains the original save keys. Checked profile isolation, legacy gear and records, mission results, session fallback, malformed saves, remaps, pause and hub integration. Historical totals cannot be inferred from old best scores. Next is Step 112. |
| `feature/phase8-progression` | Phase 8, Step 112 — Equipment purchasing and unlocking | Career operators receive 1,200 starting credits. Existing presets remain issued. Checked pricing, single checkout across drafts, duplicate items, denied purchases, cancellation, reload, switching, armory, equipment, controls and hub integration. Next is Step 113. |
| `feature/phase8-progression` | Phase 8, Step 113 — Mission rewards and operational expenses | Tested earnings, bonus eligibility, resupply, armor, conduct charges, failed runs, retry and replay deduplication, purchases, zero balance recovery, range isolation and persistence. Next is Step 114. |
| `feature/phase8-progression` | Phase 8, Step 114 — Persistent injuries and equipment loss | Verified serialized arm and leg injuries, stabilization and treatment, gradual recovery, one-item loss with free fallback across presets, retained weapons, clock failures, replay deduplication and unrestricted profile isolation. Next is Step 115. |
| `feature/phase8-progression` | Phase 8, Step 115 — Campaign progression and consequences | The briefing reflects earlier outcomes. Completed shifts, six recent results, rescue access, post intel and patrol timing persist. Packed Chromium campaign, aftercare, contracts, purchases, profiles, integration, conduct, orders, presets, packing, bindings, menu and replay route checks passed. Human economy testing remains open. Next is Step 116. |
| `feature/phase9-content` | Phase 9, Step 116 — New environments and facilities | Added Marine Rescue with Triage, VHF Control and Dive Bay. Fixed delayed check-ins, distant relief assignments, blocked swing clearance and alternate supervisor sightlines. Verified 101 rooms, 20 buildings, 31 feeds, 80 deployments, 180 entry routes, four map sizes, patrols, power, doors, worker versus fallback ground and 42 frames, plus a complete mission and replay. Earlier run times use different layouts. Human route tests remain open. Next is Step 117. |
| `feature/phase9-content` | Phase 9, Step 117 — Additional factions and enemy archetypes | Port Security, Quay Contracting and Harbor Response have distinct uniforms, scout, medic and marksman behaviors. Verified eight rosters, role effects, communication, welfare, morale, character and replay tests. Step 116 comparison matched 640 posts, 224 retreats and 5,936 worker samples. Human readability testing remains open. Next is Step 118. |
| `feature/phase9-content` | Phase 9, Step 118 — New weapons, attachments and equipment | Added the Finch sidearm, Prism optic and passive hearing protection while retaining previous equipment IDs. Verified armory, campaign purchases, save and reload, seven inspection animations, 144 attachment variants, hearing, mass, casings, rig, controls and packing. Finch uses the existing pistol sample with a pitch adjustment. Human balance review remains open. Next is Step 119. |
| `feature/phase9-content` | Phase 9, Step 119 — Narrative-driven operations | Verified both charge orders, backup cipher, alert suppression, interrupted transmission, post marking, three endings and save restoration. Chromium campaign, contracts, orders, conduct, menu, aftercare and integration checks passed. Final surrender and initial rescue were staged. Next is Step 120. |
| `feature/phase9-content` | Phase 9, Step 120 — Procedurally generated mission contracts | Checked 60 deterministic plans and staged retries, settlement and save restoration. Menu, story, campaign, orders, contracts, operators, presets, integration, entry planning, map navigation and mission tests passed. Reviewed the table, briefing and debrief in Chromium. Next is Step 121. |
| `feature/phase10-release` | Phase 10, Step 121 — Comprehensive balancing | Paper Trail saw 46 extractions in 50 automated runs. Six routes across the other missions repeated with identical outcomes after balancing. Last Watch had a death and a driver stall. Verified 200 plans, 12 pay cases, 180 approaches, mission, career, shop and order tests. Human difficulty checks open. |
| `feature/phase10-release` | Phase 10, Step 122 — Accessibility and settings | Checked hold and toggle focus, saved options, bad preferences, muted directional captions and distant speech. Bindings, menu, communication, hearing, acoustics, operator, HUD, integration and rendering checks passed. Reviewed the menu and caption in Chromium. Captions summarize guard speech only. |
| `feature/phase10-release` | Phase 10, Step 123 — Save management | Verified export, preview, reset, cancellation, undo, cross-slot import, file rejection, quota rollback and persistence. Found a late pointer lock could trap menu input. Fixed and tested rapid transitions and delayed deployments. Backups exclude live missions and shared preferences. |
| `feature/phase10-release` | Phase 10, Step 124 — Performance optimization | At 100% all 42 comparison frames matched Step 123. Reusing the stationary eye mask saves 481 ray casts. At 75% night vision fell from 49.55 to 33.88 ms per frame in cloud Chromium. Verified 16 paired simulations, 215,488 rays, 1,620 architecture edges, shadow, HUD, input, menu and session checks. Physical GPU and full-resolution slow frames remain open. |
| `feature/phase10-release` | Phase 10, Step 125 — Desktop packaging and distribution | Packaged the game from a094fda for four desktop targets plus standalone HTML. Repeated checksums matched and the Linux server passed real Chromium hub, backup and deployment checks. 29 final regression suites passed. Unsigned builds remain local. Native Windows and macOS launch, automatic browser launch, physical GPU and human routes are unverified. Step 95 remains deployed. |
| [#106](https://github.com/0-ev3n0dd/night-shift/pull/106) | Step 125 follow-up — save transfer | The extracted Linux launcher from ce65e3c imported a downloaded Operator 03 profile from an independent Chromium origin into Operator 02. The record matched after reload, including the witness lead. Continue native and human validation before a public release. |
| [#106](https://github.com/0-ev3n0dd/night-shift/pull/106) / `5efda32` | Steps 96–125 deployed to Pages | All five PRs merged in one release. Six preflight suites, packed byte comparisons, GitHub deployment and local Chromium startup passed. Direct public URL verification was blocked by HTTP 403. Desktop distribution remains separate. |
| `feature/phase11-paper-trail` | Phase 11 planning | Start with the existing Paper Trail loop and keep direct, courier, witness and contract paths viable. Step 126 begins with the briefing. |
| `feature/phase11-paper-trail` | Step 126 — Operation briefing and shipment identity | The [briefing](docs/step133/briefing.png) now prints the assigned rooms, earliest dispatch, seal and extraction in a freight document. Checked 36 plans and all four shifts with no random or live tracking changes. Order, menu, hostage, story, contract and moving case tests passed. |
| `feature/phase11-paper-trail` | Step 127 — Physical custody | Added a matching sealed prop, reach and clip animation for standing and crouched recovery and courier carry. Chromium custody, moving objectives, missions, anatomy, models, sprint, webbing, uniforms, extraction and replay passed. Seven interrupted pickups left exactly one case. Checked two poses visually, corner occlusion still needs playtesting. |
| `feature/phase11-paper-trail` | Step 128 — Witness rescue | Vale shares a planned destination marked ? on the map. A real order or tag fix takes precedence. The escort marker and extraction card reflect lost contact and actual departure eligibility. Witness, hostage, escorts, orders, optional intelligence and missions passed in Chromium. No new key or automatic rescue. |
| `feature/phase11-paper-trail` | Step 129 — Tag pursuit and stealth | Two consecutive direct polls can shift a single listener’s search along a clear aisle. The remembered point is still the heard position. Masking, vents, obstacles, stale samples, disabled security, the sleeve and outages break the chain. Pursuit, orders, extraction, hearing, awareness, optional intelligence, complications and replay passed. Balance effect pending Step 133. |
| `feature/phase11-paper-trail` | Step 130 — Environmental storytelling and extraction | Added inspection paint, torn seal, flush exit lights, pickup catches and reader feedback. Chromium handoff checked all nine exits, aborted holds and eight synthesized samples. Audio, custody, witness, orders and missions passed. Step 125 comparison retained simulation state across the renderer timing scenes. This short software run does not establish hardware performance. |
| `feature/phase11-paper-trail` | Step 131 — Debrief and replay | A [receipt](docs/step133/receipt.png) pairs the seal and recovery history with the existing witness outcome and pay. The route includes courier and rescue events. Updated the real replay fixture to require its two newly visible transfers. Chromium receipt, replay rollover, custody, witness, hostage, conduct, campaign, story, dispatch and moving objectives passed, including a direct rescue into Short Fuse and no second settlement. |
| `feature/phase11-paper-trail` | Step 132 — Retry and replanning | Retry keeps the job, entry, dispatch window, candidate stops and rain. Replan changes entry and gear. The mission table offers fresh layouts. Six retry scenarios, waybill, conditions, moving objectives, contracts, story, campaign and operators passed. Found an older 98-room playtest reader limit for Step 133. Guards still roll and career injuries and costs still apply. |
| `feature/phase11-paper-trail` | Step 133 — End-to-end acceptance | The [50-route sample](docs/step133/README.md) matched Step 121, including 46 extractions and four rescues. A separate service-road run earned Ghost in 71.47 seconds. Repaired 101-room report imports. Verified current and legacy reports, worker rendering, campaign handoff, all four package contents and Linux server mode. Native launch, accelerated GPU checks and human balance testing remain open. |
| [#107](https://github.com/0-ev3n0dd/night-shift/pull/107) | Paper Trail deployment and Short Fuse planning | Verified the packed build, receipt, retry and integration before merging. GitHub Pages built 225291f. Follow the seven Short Fuse milestones next. |
| `feature/short-fuse` | Step 134 — Mission briefing | Added a [paired briefing](docs/step140/briefing.png) with the accepted sites, shared deadline, field task, client terms and career consequence. Chromium covered 48 plans, all 13 pairs, three optional jobs and the menu, story, dispatch and waybill suites. No new inputs or saved state. |
| `feature/short-fuse` | Step 135 — Route planning | The [entry map](docs/step140/planning.png) accepts either pin and separates the approach from the timed leg. Tested 234 approaches and 26 crossings, including zoom, restricted doors and random state. Existing approaches and map navigation passed. Routes use the briefing grid and cannot predict live obstructions. |
| `feature/short-fuse` | Step 136 — Device art and character interaction | Twin field units with moving clips, countdown, safe state and a handheld reader. Chromium rendered 96 pose combinations without consuming randomness. Safe units persist after both disarms. Models, anatomy, custody, story and mission checks passed. [Pose sheet](docs/step140/reader.png) uses staged positions. |
| `feature/short-fuse` | Step 137 — Interrupted work | The reader remembers the midpoint on each unit independently. A timeout wins a simultaneous terminal update. Twelve interruption runs across both orders, tool speeds and 30/60/120 Hz passed alongside story, mission, orders and device checks. |
| `feature/short-fuse` | Step 138 — Pressure and feedback | The objective strip follows the actual remaining site with text warnings at 15 and 5 seconds. Added spatial device pulses, close-range latch sounds and receiver feedback. Eight cached buffers, early and live extensions, an exact timeout race, mission orders, audio and staged holds passed in Chromium. Human listening remains open. |
| `feature/short-fuse` | Step 139 — After-action review | The [unit log](docs/step140/report.png) records order, timing, margin and the career lead. Replay keeps exact events. Six retry paths, both chapter outcomes, receipt, campaign, story, replay, dispatch and mission regressions passed. Screenshots use staged gameplay. |
| `feature/short-fuse` | Step 140 — Acceptance | [Acceptance report and reproduction](docs/step140/README.md). Ran 52 continuous routes across all 13 pairs in both orders. Recorded 47 extractions, four combat losses and one driver stop. Three separate diagnostics demonstrated door recovery and a Staff Room first extraction. Passed 28 Chromium suites, archived viewer checks and Linux server mode. Human timing, native desktop and hardware checks remain open. PR #108 is in review. |
| `feature/mission-branches` | Branch planning | Planned four alternate paths using power, escort, access, restraint and communication systems. Short Fuse remains in review. |
| `feature/mission-branches` | Step 141 | Short Fuse now accepts a staged second unit through powered Security with clearance or tools. A dark first room suppresses its alarm. All 26 site orders survived an interrupted connection. Direct fallback, story, clock, orders and planning checks passed. |
| `feature/mission-branches` | Step 142 | Reading the paper order in Dispatch enables a witnessed filing at X. Only a live, following Vale inside the pad can sign. Interruptions, electronic copies, ruined records, witness loss, original recovery, career handoff, receipt, freight, escort and intelligence tests passed. |
| `feature/mission-branches` | Step 143 | A Terminal or Security card unlocks forwarding after five seconds of relay capture. Dispatch keeps sending during travel, redirects pulses, pauses on power loss and preserves local recovery. Tested missing credentials, outage, destruction, trace loss, chapter transition, orders and integration. |
| `feature/mission-branches` | Step 144 | A restrained supervisor can authenticate one stand-down at Security. A stolen Security card and duty roster give a weaker option. Delayed reception respects combat, morale and outages. Scripted cases saw 19 and 8 comply. Radio, guard, morale, restraints, shifts, relief, conduct and matched post checks passed. |
| `feature/mission-branches` | Step 145 | Added repeatable plans, live map guidance, bounded playtest events, matched route reports and an offline comparison. [Results and checks](docs/step145/README.md). Seven of ten scripted alternate attempts finished. The eight selected direct and branch reports reproduced byte for byte. Checked wheel cancellation, route failures, career, AI, mission and viewer behavior in Chromium. Human and physical hardware checks remain open. |
| `main` | Steps 134–145 | Released #108 and #109 at `e0ef9a4`. Packed check, branch controls, witness, integration, story and viewer passed. The combined Pages run superseded the first build. See release verification above. |
| `feature/phase12-paper-trail` | Steps 146 / 147 / 148 | Separated proofs from cargo. Added Dispatch and Security leads, focused observation, Admin export, Archive recovery and Clearance verification. Chromium checked real desk approaches, stale evidence, power interruptions, retry isolation, reports and original fallback. Human discovery still needs testing. |
| `feature/phase12-paper-trail` | Steps 149 | Added local worker countersignatures and supervisor interviews. Physical custody, co-operation, misconduct and the number of independent sources change what can be verified. Chromium passed both contacts, refusal, witness, control and stand-down checks. |
| `feature/phase12-paper-trail` | Steps 150 / 151 | Customs can redirect the real courier. Manual lockdown can force a drop. Connected exports under alert require verification and a lost signing worker reopens the case. Tested real pickup, lockdown release, interference, fallback, custody, changed conditions and mission complications. Full route timing and human assessment remain open. |
| `feature/phase12-paper-trail` | Steps 152 / 153 | Added a 60-second powered freight gate with continuous permission checks and X fallback. The actual exit is recorded. Audit traces and lockdowns bring patrols forward in Short Fuse. Corroborated intelligence can mark a post. Chromium passed rescue, gate expiry, outage, campaign, contract isolation and backup checks. No new save fields. |
| `feature/phase12-paper-trail` | Steps 154 | Recorded [50 matched scripted attempts](docs/step154/README.md) across five strategies. 42 extractions, six losses, one stalled return and one escort timeout. Verified offline playback, all 20 route pairings, 25 regression scripts and matched guard posts. Fixed and checked safe clerk handoff. Wired evidence stations stay fixed during Paper Trail. Ordinary table movement passed separately. Human comparisons remain open. PR #110 is separate from the deployed Step 145 release. |
| `feature/phase12-followups` | Step 155 | Short Fuse now has a Workshop electrician. Escort them to a synced reader and assign the station using the wheel. A four-second confirmation depends on safety and network availability. The existing deadline and actual completion order still control failure and radio evidence. Both orders, outages, panic, recall, loss, fallback, controls, clocks, civilian resets and reader stages passed in Chromium. Live human routes remain open. |
| `feature/phase12-followups` | Step 156 | Open Channel can arm a Security recorder before linking. The first ten seconds use the relay’s existing progress. Recovering the recording allows extraction and a saved cipher can identify the buyer despite a missed continuous trace. Both identities, lost feed, destroyed desk, local recovery, the existing packet route and career transitions passed. Human tuning remains open. |
| `feature/phase12-followups` | Step 157 | Last Watch adds up to two local appeals from different restrained guards. Door acoustics, distance, morale, conduct and carried evidence influence responses. Tested radio loss, combat refusal, physical range, cancellation, testimony, call limits and reset in Chromium. Fixed a no-task check after extraction and reran branch controls. Wider comparisons remain in Step 158. |
| `feature/phase12-followups` | Step 158 · partial | [Campaign results](docs/step158/README.md). Matched 50 route rows, seven of eight previous examples extracted, and all four staged chapter backups loaded in Step 145. Ten stability cycles passed. Twenty comparisons and keyboard launch passed from the packaged files. PR #111 remains in review with #110. Human and hardware checks remain open. |
| `main` | Phase 12 release | Merged #110 and #111 at `26863cb`. Pages succeeded. Game and viewer from the deployed commit matched the tested files and launched in Chromium. Direct access to the public URL returned HTTP 403 from Cloud. The four-chapter campaign and save compatibility checks against `e0ef9a4` passed. Continue Step 158 with human runs and hardware pacing checks. |
| `feature/dock09-investigation` | Steps 159–161 | Reopened Paper Trail after a player finished without encountering a decision. Hid the starting bay, separated custody from verification, added five shipment situations and an independent paper fallback. Blind pickup followed by an attempted exit was rejected on every situation. Entry changes and retries retained the accepted facts. |
| `feature/dock09-investigation` | Steps 162–165 | Connected worker and supervisor tips, truck records, contradictory paperwork, desk-initiated relocation, powered erasure, transmitter risk and diverted handoffs. Preserved receipts, replay decisions and career handoffs. New local reports separate the assigned and actual exits. |
| `feature/dock09-investigation` | Step 166 | Packed Chromium checks covered interrupted holds, evidence reachability across the 35 original rooms, decoys, relocation, weather, courier drops, alternate proofs, handoffs, control and map behavior, campaign isolation, contracts and backups against the live release. Corrected a missing Customs objective and kept room guidance after a tag fix. Staged checks do not establish human clarity. Compare matched starts next. Unreleased. |
| `feature/dock09-investigation` | Step 167 | [50 attempts](docs/step167/investigation.csv), 25 paired shifts and five entrances. 44 extractions and six losses. No stalls or timeouts. 21 pickups needed corroboration. Nine transmitter diversions and 18 lockdown diversions. [Four exported reports](docs/step167/runs/) reproduced the selected rows and opened in the local comparison viewer. |
| `feature/dock09-investigation` | Step 168 · partial | Updated the local playtest kit, comparison of planned and actual handoffs, and discovery questions. Tested keyboard launch, ZIP contents, current reports, historical imports and idle update cost. No human runs or physical hardware data yet. Preserve rank targets pending these checks. Unreleased. |
| `main` | Steps 159–167 and Step 168 playtest tools | Merged #113 and confirmed Pages at `091e957`. Game and viewer matched the tested files. All five situations, report comparisons and keyboard launch passed in Chromium. The cloud network blocked direct public verification with HTTP 403. Next, collect blind human runs and physical desktop timings. |
| `feature/paper-trail-discovery` | Step 168 · discovery and recovery | Added advisory map pins, changing work routes, seal identification by the original contact, regrouping after panic, physical breaker guidance and a diversion check for Vale. Local reports distinguish a clue, a retained pin, proof, movement and actual handoff. Chromium passed key rebinding, contact interruption, destroyed readers, diverted X with booked Y, five physical deliveries, campaign progression, transitions, combat, cross-system checks and the offline witness comparison. [110 scripted attempts](docs/step168/README.md#scripted-comparisons) cover the reference build and both witness strategies through development. The Receiving retest includes two navigation stalls. Blind human sessions and physical desktop timings remain open. Unreleased. |

For new entries include the branch, commit or PR, milestone, scope, checks, limitations, release state and next action.
