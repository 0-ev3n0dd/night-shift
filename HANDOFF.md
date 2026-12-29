# Night Shift | Development handoff

**Start here.** [Play Dock 09](https://0-ev3n0dd.github.io/night-shift/) · [Repository](https://github.com/0-ev3n0dd/night-shift) · [Development guide](README.md) · [Deployments](https://github.com/0-ev3n0dd/night-shift/actions)

Night Shift is a playable single-player tactical shooter for desktop browsers. The current campaign has four operations on one connected industrial port map. Use the [development roadmap](ROADMAP.md) for the current milestone, priorities and progress log.

## Phase 12 reopened · Dock 09

Develop **Paper Trail** as the mission for Dock 09. Other missions and maps are on hold. See the [investigation guide](docs/step167/README.md) and [roadmap](ROADMAP.md). Earlier release notes below describe the previous build.

- [Step 168](docs/step168/README.md) is open for blind human sessions and physical desktop validation. Compare first findings, first retained pins, time to proof, actual handoffs and failed attempts. Keep timers and rank thresholds fixed until these sessions are available.
- Keep the map advisory. A work route shows scheduled pads. Only an escort can have a live W pin. After panic, use the last meeting point. The same worker must examine the physical case and survive until safety. Keep a paper countersignature separate from seal identification. Recheck the active X even when Vale signs.
- Run `python tests/dock09_discovery.py`, `python tests/dock09_relocation.py` and `python tests/phase12_kit.py` on a packed build. Compare the two recorded West Transfer runs in the offline witness viewer. For a fresh matched sample, use `tests/dock09_contacts.py`.
- Keep `layoutPlan` stable on retries. Never use its hidden site for briefing routes. The shift owns real freight and guard movement. The player gets records, sightings and dated snapshots.
- Keep `manifest.site.done` for physical recovery. Retain the deployment manifest for evidence interactions after pickup. Only `certifyCargo`, independent evidence routes or filing with Vale can authorize extraction. Preserve a reachable carbon copy if every desk is destroyed.
- Preserve the original X in the plan. A compromised handoff changes the active pad, clears the hold and records the new site. Do not reveal the handoff or carrier to guards for free.
- Use `python tests/dock09_inquiry.py` for staged state transitions. Keep the fixed seed series in `tests/dock09_trials.py` independent of outcomes. Separate the Step 154 examples from new human tests.

## Phase 12 · Follow-up operations

[Steps 155–158](docs/step158/README.md) shipped in [PR #111](https://github.com/0-ev3n0dd/night-shift/pull/111), based on #110. Keep the live technician on the shared fuse clock. Keep recorder capture on relay progress. Preserve separate credit for a decoded recording and a continuous live trace. Local appeals use the speaker’s position and room acoustics. Keep human validation separate from staged tests.

## Phase 12 · Paper Trail

[Steps 146–154](docs/step154/README.md) shipped in [PR #110](https://github.com/0-ev3n0dd/night-shift/pull/110). Use the physical target for cargo, the receipt for proof and the branch for deployment-local conditions. Preserve the case when another solution succeeds. A signing clerk who has already evacuated safely cannot invalidate proof. The planned exit stays immutable even when Y is used.

Compare all failed cases as well as wins. Repeat with other entry points before retuning. The helper in `desktop/paper_playtest.py` builds the interactive comparison, the offline game and the kit from tracked sources.

## Phase 11 · Mission branches

[Steps 141–145](docs/step145/README.md) shipped with Short Fuse in the [combined Pages deployment](https://github.com/0-ev3n0dd/night-shift/actions/runs/52127574743). Human comparison remains open.

Keep `stats.branch` local to a deployment. The advisory plan never commits a choice. Check location, power, inventory and physical presence on every interaction tick. The original route must still be available after an interrupted hold, a missing witness, a damaged console or a refused broadcast. Use one fuse and one upload clock. Check guard eligibility again on radio receipt.

The optional local report adds a short approach label and at most 24 decision events. Preserve historical inputs. Run the [branch checks](docs/step145/README.md#verification) and compare both orders before changing the deadline or rank criteria.

## Phase 11 · Short Fuse

[Steps 134–140](docs/step140/README.md) shipped in [PR #108](https://github.com/0-ev3n0dd/night-shift/pull/108). Paper Trail shipped on [Pages](https://github.com/0-ev3n0dd/night-shift/actions/runs/52117502181). Short Fuse still needs a human comparison.

Keep planning advisory. The selected first pin belongs to the rolled plan. A reader checkpoint, timestamps, timeout and replay events belong to the deployment. The actual first completed unit starts the clock and decides the log. Only a successful chapter extraction advances the lead. Keep field contracts and unrestricted play independent. A timer extension may apply once before expiry. Resolve a simultaneous timeout first.

Run the [acceptance checks](docs/step140/README.md#reproduce) before editing progression or timers. Preserve both route sets, including the door stop. Rotating the camera must leave the unit bases in place. Keep audio and graphics off the simulation random stream.

## Phase 11 · Paper Trail

[Steps 126–133](ROADMAP.md#phase-11--vertical-slice-production) are implemented in [PR #107](https://github.com/0-ev3n0dd/night-shift/pull/107). Start with the [acceptance results and open checks](docs/step133/README.md). The extra service-road run proved an unseen extraction on a selected layout. Keep it outside the original 50-run sample.

Keep the shift cache local to the plan. Fresh campaign layouts, new operators and hub visits must not inherit live evidence or escort data. Read the receipt only from the current run. Preserve the 98-room and 101-room playtest formats.

Keep mission index 0 available to unrestricted operators, career chapters and generated contracts. Distinguish an expected courier destination from a linked case location. Preserve seeded layouts and the gameplay random stream in visual changes. Only extraction can settle the career result.

## Phase 10 release preparation

[PR #106](https://github.com/0-ev3n0dd/night-shift/pull/106) closes the numbered implementation plan through Step 125. The original isometric game remains the source for both web and [desktop playtests](desktop/README.md). PRs #102 through #106 shipped together at `5efda32`. The current Phase 11 branch is separate. Follow [Resume here](ROADMAP.md#resume-here) for open validation. Keep packaged executables and local profiles outside source control.

[Performance measurements](docs/step124.md) include the full-resolution control. The sight cache stores a single path before fog. Keep the geometry comparison aligned with the inputs to horizontal eye rays when adding new obstacles.

[Balance results](docs/step121/README.md) · [Accessibility](README.md#accessibility) · [Backup guide](README.md#operator-backups)

Version 1 operator files are local. Limit uploads to 64 KiB. Keep import keys local, isolate career and unrestricted profiles, and validate service history, kits, stock, uniforms and recent assignments before preview. The storage journal rolls back write failures during an import. It does not protect against a process crash halfway through a write. Keep the downloaded backup. Run `tests/backups.py` for real Chromium download, import, cancellation, reset, rollback, undo and reload checks.

## Phase 9 content

Keep [story leads](docs/step119.md) and [field contracts](docs/step120.md) separate. Generate offers with their own random source. Preserve the numbered plan through retries and the ordinary mission preview through contract play. Check with `tests/story.py` and `tests/dispatch.py`.

See the [personnel guide](docs/step117.md) and [armory additions](docs/step118.md). Keep the first four arsenal indices for primary weapons. The Finch uses secondary index 2 and arsenal index 6. Ear protection occupies the helmet and shares the single utility slot with NVG. Run `tests/units.py` and `tests/armory_expansion.py` when changing roles, equipment or hearing.

Marine Rescue occupies the former container apron south of Gate 01. All three rooms share the sixth feeder in South Grid. Keep the west service lane and the two truck routes unobstructed. Run `tests/campus.py`, `tests/map_navigation.py`, `tests/rounds.py`, `tests/inspections.py`, `tests/relief.py`, `tests/shifts.py`, `tests/materials.py` and `tests/replay_route.py` after changing the floor plan. Old route logs describe the old map. The same site now rolls a different layout, staffing and mission length.

## Phase 8 operator careers

See [career rules and regression checks](docs/step115.md). Keep Operator 01 on the legacy save keys. The active profile owns progression, presets and route history. Only completed mission debriefs settle contracts. Shared settings and range records stay independent.

## Phase 7 tactical systems

See [entry estimates, guard coordination, card readers, work tables and grilles](docs/step110.md). Keep planning separate from live simulation. The preview uses the original walkable grid and the pending layout. A previous mission can still have altered the live grid while the next briefing is open.

## Phase 6 rendering and interface

See the [character comparison, tests and timings](docs/step100.md). The armory calls the live character painter with a separate pose and disposable feeds. Keep appearance in the preset envelope, outside the packed kit array. Paint calls should never advance the gait or change the live loadout. Use the [roadmap](ROADMAP.md#resume-here) for the next step.

See [the completed visual comparison and timing checks](docs/step105.md). Run the paired simulation comparison separately from the pixel checks when changing artwork.

## Step 95 validation

See [the results and reproduction steps](docs/step95.md). Run `tests/route_reports.py` before `tests/route_viewer.py` with the same output folder. The viewer still accepts version 90 paths. Version 95 adds first frames after tactical displays and labels for manual door interruptions. The optional `--displays` flag on `tests/desktop_check.py` exports a standalone combat and display check. The hardware protocol in `tests/desktop_validation.py` checks the renderer before collecting samples. Keep software diagnostics and scripted routes separate from physical desktop results and player feedback.

## Original project history

| Milestone | State |
| --- | --- |
| [8c4e533](https://github.com/0-ev3n0dd/night-shift/commit/8c4e53375e19036fc2168eb26422b7fc851c3403) | First public game commit. Includes the campaign, revised audio, cover and the second iteration of leaning. GitHub Pages deployed successfully and the public title screen was visually verified. |
| [c41ed9d](https://github.com/0-ev3n0dd/night-shift/commit/c41ed9de4b41461442d0e46eb4b90c64939bc80c) | Added `dev.mjs`, `README.md` and `.gitignore`. Game content stayed identical. This is the baseline immediately before this document. |

The reference Git blob for `index.html` is `f1e2c834b1d272fb08970f1d717c671a7d4236da`. This identifies the original game file at handoff, not a required hash for later versions. Follow the latest `main` when it advances.

## Creative direction and decisions

The original pitch combined real-time room clearing, direct control of one operator and the situational awareness of an overhead game. Door Kickers 2 and Ready or Not were references for tactical pacing. Modern Warfare was a reference for weapon sound and impact. Develop an original game with its own setting, weapons, artwork and audio.

- **Direct control comes first.** Move relative to aim. Turning rotates the world around the operator. Use the behind-the-operator isometric view. Focus pans downrange as the sightline opens, easing magnification to keep the operator and distant targets in view. The laser uses the visible reach after framing.
- **The laser tells the truth.** Movement, stance, focus and recoil affect the point of aim. A close wall or door can cut the laser short. Recoil moves the weapon and reticle independently of camera heading. Existing damage and breach effects can still shake the view.
- **Exposure has a cost.** Desks and wooden crates can be fired over while standing. Ducking behind one should break sight and intercept incoming rounds when the geometry permits. A lean must expose the operator to return fire. Closed doors, walls and tall fixtures must remain meaningful.
- **Sound is part of play.** A kick, shot or decoy should give guards a reason to move. One guard can investigate while others hold lanes or approach from a flank. Avoid a simultaneous rush to one point.
- **Readable before decorative.** Lighting, animation and sound should help a player understand exposure, material, distance, threat and weapon state. The ambition is commercial-quality polish. This build still needs content variety, real-device validation and playtesting.
- **Keep distribution simple.** The game is a standalone browser file with no service dependency. Preserve the existing Pages address, offline capability and player settings when changing the architecture.

## Continue development

Start with [Resume here](ROADMAP.md#resume-here). Check the working tree and current branch before editing. Update the roadmap alongside each phase change.

### Working loop

Node.js 18 or newer is sufficient for the helper. No package installation or Windows-specific scripts are needed. Run these inside the repository.

```sh
git status --short --branch
git rev-parse --short HEAD
node --version
node dev.mjs edit
node dev.mjs check
node dev.mjs preview
```

1. For changes, start a fresh branch from up-to-date `main` before editing. Inspect existing changes first. Protect any unfinished draft before changing branches.
2. Edit `night-shift.draft.html`. It contains the HTML, CSS and JavaScript with two placeholder comments replacing the embedded artwork and audio. Keep both comments intact. Opening this draft directly skips the assets. Preview through the helper instead.
3. The helper serves `/` and `/index.html` at `http://127.0.0.1:8000/`. Use the workspace browser or its private forwarded port. In Codespaces, use the Ports panel. A different port can be chosen with `PORT=8080 node dev.mjs preview`. Save and refresh the game. Stop the server with Ctrl+C.
4. `node dev.mjs check` checks the canvas marker, inline script structure and JavaScript parsing. It does not simulate the game. Test the relevant interactions in a browser. Record what was actually exercised.
5. Run the following before committing game changes. The packed file is the deliverable.

```sh
node dev.mjs check
node dev.mjs pack
node dev.mjs check
git status --short
git diff --stat
```

6. On a clean baseline, an edit/pack round trip should leave `git diff --exit-code -- index.html` empty. After intentional changes, review the relevant code and test the packed file from a fresh checkout or a static server without the draft. Commit `index.html` and only the intended supporting files. Push the branch and open a pull request. Review before merging. Merging into `main` publishes the root through Pages. Check the deployment result and open the public game.
7. The draft and temporary file are ignored. A draft alone will not follow you to another computer. If asset markers are stale, back up the draft outside the repository, generate a fresh one from the current game, and reapply unfinished changes. Never blindly overwrite newer work with an old local HTML export.

**Large file warning.** The packed game is about 11.6 MB. Two single lines hold most of it. Search the draft by function name. Avoid dumping, formatting or regenerating the full packed file in chat. The helper recognizes the exact `if(hero)hero.src='data:image/png;base64,` and `const audioBank=` line prefixes and one inline script. Update the helper and round-trip tests together if that format changes.

## What is playable

Choose **Enter Hub** to walk the operations deck. WASD moves relative to your view, Shift runs, and the mouse or arrow keys turn the camera. Click to recapture the mouse. Hold Tab for a plan. Walk to a station and press F. Follow the teal arrows west of the mission table to the workshop, or take the southern logistics route around the deck. X or 1/2 switches weapons, R reloads and Ctrl toggles crouch. Weapons stay on safe outside the firing lanes. Escape returns to the title screen. The campaign and mission shortcuts remain available.

- The **mission table** in the center previews the four operations on Dock 09. Pick an operation, difficulty and entry point. Deploy uses the equipped kit immediately.
- The **armory** through the left doorway holds four presets with eight kit choices and five ammo pockets each. Keys 1–4 select a slot. Enter saves all edits and equips the selected slot. Escape cancels all edits. If storage is unavailable, saved changes last for the session.
- The **shooting range** shares the hub map. Follow the orange arrows north through the striped doorway in the right wing. The HUD switches to practice automatically. Turn toward the targets to fire and walk south through the doorway to exit. Crossing the threshold preserves your weapon, ammo and practice stats. Press F at the range station for a shortcut to the line, Breakwater and local leaderboards. Training is separate from campaign records. P pauses and offers restart, range menu and hub options.
- **Free practice** uses your equipped weapons. T cycles precision, moving plates and reaction drills. F resets the drill and its stats. Press Space near the left crate for low cover or walk into the tall barrier on the right. Hold right mouse to rise or peek at a corner. B opens the armory and returns you to your position on the line.
- **Breakwater** starts the clock on movement or firing. Navigate five bays and crouch with Ctrl under the amber beam. Red plates retire as you pass each gate. Each missed red plate adds three seconds and each blue cross hit adds five. Cross the finish line to record a run. Paused time is excluded. Accuracy counts shots that hit at least one valid target, including multi-pellet shots only once.
- The browser stores the top ten for each of adjusted time, targets hit and accuracy under `nightshift.breakwater.v1`. Use left and right to switch rankings. If storage fails, scores remain available for this session.

A briefing leads to entry selection and deployment. Pause supports resume, replan, settings, manual and return to menu. Mission outcomes lead to a debrief, replay and retry or onward navigation. Direct selection allows replay in any order.

| Operation | Objective and completion | S-rank time limit |
| --- | --- | --- |
| 01 Paper Trail | Take the case before or after transfer, or file the Dispatch order with Vale at X. Hold F at the marked exit, chosen from the three entrances farthest from the starting room. | Under the briefing time, plus 60 s for a successful rescue |
| 02 Short Fuse | Disarm one of 13 pairs in either order. The first starts 90 seconds, or 120 with the override. Finish the second locally or remotely before expiry and extract at your entry. | Under the briefing target |
| 03 Open Channel | Hold the relay in its room within 205 units for 25 seconds, or 17 with a recovered key. Leaving pauses progress unless a powered Dispatch desk is forwarding the packet. An intact radio log suppresses the initial alert. Extract after completion. | Under the briefing target |
| 04 Last Watch | Clear 40 guards by defeat or surrender, including guards who accept a stand-down. The final two active threats appear on the tactical map. Completion waits for falls and raised hands. No extraction required. | Under 20:00 |

A win starts at B. Meeting the 60 HP threshold or beating the time limit earns A. S requires both plus either optional objective, a rescued supervisor or a Ghost clear. Ghost records a winning run without visual detection. Best rank, fastest time and a Ghost clear are tracked separately per operation and difficulty. Recruit, Operator and Veteran change incoming damage (12, 20, 32) and initial reaction delay. Health starts at 100.

Each plan closes seven interior doors, prioritizing routes near the objective. All rooms must remain connected without opening any of the seven. Use Shift + F to kick a locked door. A red × means a barricade that forces a detour. Hold Tab to check current access.

One of 40 guards monitors five sweeping cameras in Security. Sustained exposure for about 1.1 seconds costs Ghost and radios the three nearest available guards. Stunning the operator or drawing them away stops new reports. At the desk hold V for live tactical feeds. Time keeps running. Press F to shut down cameras and the radio repeater and release remaining locks. Barricades stay in place.

### Gameplay HUD

Use `weaponHUD` for missions, hub and range. `loaded` counts the chamber once. `reserveCount` excludes empty magazines and anything outside a pocket. Keep individual magazines, chamber details and injury breakdowns in inspection. `vitalsHUD` draws health and armor against their respective maximums. Only show a control prompt where the corresponding action can be used. `interactionHUD` sends bleeding to `traumaHUD` beside HP and suppresses the center card for pressure. The direct shortcut stays available without a second hint.

Run `python tests/hud.py` to check the six weapon feeds, armor strip, inspection and remapped pressure prompts, including priority at a door.

### Controls

The interaction card and wheel share `interactionList`. Add contextual equipment there and dispatch it in `useInteraction`. Future tools should reuse Interact and show a single available action directly. Keep controls for common combat actions accessible without opening the wheel.

Door wheels follow the visible lever on the rotating leaf. Keep the center open and the action label above the ring. The worker wheel follows the selected worker’s torso. Other wheels stay above the ammo display. Leave scene brightness unchanged. Use `wheelLayout` for both the drawing origin and pointer coordinates. Selection tracks a target and its displayed action. `using` remembers which held action owns the release, even when the operator moves. Keep that state clear on mode changes. Pointing uses relative movement under pointer lock. Scroll or unassigned Up and Down arrows cycle. Focus cancels the wheel. Outside a mission target, the wheel provides personal equipment choices. Existing shortcut codes remain compatible with saved profiles.

`beginUse` starts single actions directly. For multiple options, `updateUse` opens the wheel and `commitUse` rechecks the targets on release. Only a confirmed wheel choice updates the saved verb for that context. Tap Interact again to stop a sustained wheel action. Direct shortcuts retain their hold behavior.

Run `python tests/interactions.py` for wheel events, cancellation, overlapping targets, remapping, door and body holds, CCTV, recovery, range controls, and viewport sizes. Use `tests/bindings.py` and `tests/controls.py` to check direct controls.

Gameplay bindings live in `nightshift.bindings.1`. The input handlers translate physical codes to the original action codes. Use `bindLabel` for prompts. Ctrl and Shift each accept either side. Run `python tests/bindings.py` after packing to check swaps, cancellation, persistence, door timing and reset. The table lists defaults.

| Input | Action |
| --- | --- |
| WASD · Left Shift | Aim-relative movement and sprint. Sprint leaves cover and stands up. |
| Mouse · Left/Right arrows | Turn the operator and camera. Arrows provide a fallback. |
| Left mouse · Right mouse | Fire and focus. Hold focus to rise over attached low cover or peek near a corner. The lean adjusts to clear the sight line and weapon with a small margin for sway. Q and E override it. |
| Z | Switch primary shoulder. The firing hand stays on the grip. The sidearm uses the right side. |
| Ctrl · hold Q or E | Toggle crouch and lean left or right. |
| C | Vault a shallow crate or desk in a mission. Face the obstacle near the middle of its edge. |
| Space | Walk into tall cover to attach automatically. Space toggles cover, including desks and crates. Keep moving toward the corner and tap Space at the prompt to follow the next face. Tap Space without moving or back away to leave. |
| Hold I near a dropped weapon | X exchanges the primary and reserves. R takes compatible ammunition or trades spare magazines. |
| B in missions | Tap to search a fallen guard. Hold to drag and release to drop. Ctrl slows the pull and reduces noise. |
| Hold H | Ease an unlocked door. Release to stop, hold again to reverse. Choose Open to finish opening a partial door or walk into its opening face. |
| F · hold F | Tap for the saved action. Hold for 0.28 s with multiple options, select and release to confirm. A sole breach takes a 0.35 s hold. Sprint + Interact kicks a closed door immediately, including a breachable lock. |
| Hold F | Collect or link for 1.1 s, disarm for 2.6 s, extract for 1.25 s. Firing, reloading, weapon changes and opening the map interrupt interaction. |
| 1 / 2 · X · R · G | Select weapon, swap, reload, use equipment. |
| L · hold Tab | Flashlight, tactical map. |
| M · [ ] · minus / equals | Mute, volume, mouse sensitivity. |
| P / Escape | Pause. Losing focus or pointer lock also pauses play. |
| Replay | Space toggles playback. Left/right seek five seconds. Up/down adjust speed. Escape returns to the debrief. |

### Map, equipment and presentation

- Dock 09 is a 12,000 × 6,800 world with 101 rooms across 20 buildings. Entry order is Security, Cold dock, Receiving, Bonded west, Refinery, Distribution, Warehouse B, West Transfer and Export east. Press 1–9 during planning. Receiving is the default. The floor plans stay fixed. Each deployment changes access, camera positions and patrols. The table, briefing and entry screen share a pending plan until deployment. Local storage keeps the previous objective selection per operation to prevent immediate repeats.
- MX-4 is the balanced automatic carbine. Kite trades per-hit damage for rate and mobility. Forge fires eight pellets with an interruptible shell reload. Atlas is the slower, high-damage semi-auto. P-17, Finch and Rook are the pistol and heavy revolver. Swapping retains magazine state. Players and guards keep finite reserves within a mission. Training replenishes reserves as needed.
- X or 1/2 switches between the primary on the left sling and the right hip holster. The draw takes 0.88 seconds and the return takes 1.04 seconds. Both weapons retain their ammunition. Firing and reloading are unavailable until the switch finishes.
- The armory lists representative muzzle speeds for the fictional loadouts. The player and guards share the same ammunition profiles. Rounds use 36 world units per meter and lose velocity and damage when passing through glass or wood. The swept hit determines both the sound and debris. Run `python tests/impacts.py` for flight time, thin cover, materials, rotating doors, mark limits and range plates.
- The MX-4, Kite and Atlas use one tracer per five rounds, counted within each magazine for operators and guards. The visible streak is a short exposure of the actual path. Its fade has no collision or damage. Sidearms and shotgun pellets have no tracer effect.
- Player sway follows breathing and stride on both axes. After launch, `recoilImpulse` adds a brief upward kick that settles before the next shot and a random two-axis error centered on the aim point. Sustained fire increases the error and focus reduces it. The laser, projectile and plate marks share the same elevation. Run `python tests/recoil.py` to check shot placement, recovery and burst distributions for both automatic weapons.
- Primary attachments include standard muzzle, suppressor or brake, iron sights, reflex or scope, and standard, vertical or angled grip. These affect handling, sound range, zoom and recoil. Light, Patrol and Heavy armor give 0, 20 and 60 protection with different mobility. Pick two flashes, two medkits, three decoys, two smoke grenades or reusable night vision.
- The armory and held weapons share cached `weaponProfile` geometry. Keep the `sight`, `muzzle` and `grip` coordinates on their mounts. The workbench uses all three for its markers and the support hand follows the fitted grip. Reserve `trim` for larger side views. `heldWeapon` projects the optic and muzzle rims from the model axes.
- The Rook has a separate articulated cylinder. Guards carry fixed visual attachments from `guardKits` independent of the player kit. Run `python tests/models.py` to check attachment combinations, grip contact, arm layering and Rook visibility.
- Each shift shuffles 14 MX-4 carbines, eight Kite SMGs, eight Forge shotguns and eight Atlas rifles. Shoulder bands are red, amber, cream and blue respectively. Guard damage and burst cadence are tuned separately from player weapons. A rotating arrow indicates reloading. Guard reloads share the support-hand animation and sound cues with the player. Forge guards stay tucked for three shell cycles.
- Guards prefer cover at their weapon’s effective distance. They crouch and rise at low obstacles, lean where the shoulder sweep clears, or step out at deep corners. They reserve positions, interrupt bursts for teammates, and look for another firing position after three volleys. Cover search uses the last known contact.
- The visibility check samples the exposed head as well as shoulders during a crouch. Since aim has no vertical input, the laser and rounds descend toward a crouched guard only when the player already has the correct horizontal aim and a clear path. Check the Dispatch desk from (1100, 735) against a crouched guard at (1110, 455), then at (1110, 560) for concealment.
- Guards track visible movement with a delay and shorten bursts at longer distances. Near misses interrupt aim, increase spread and can send a guard back into cover. A single shot counts once per nearby guard, including buckshot. Short-range guards favor closer cover when a nearby ally engages the same contact.
- Animated operators, weapon handling, moving door leaves, brass, smoke, impact debris, rain, emergency lighting, clipped flashlight and visibility shading provide feedback. Audio includes stereo positioning, obstruction filtering, room responses, weapon and equipment sounds, ambient beds, cues and a procedural music layer.
- Settings include volume, music, sensitivity, objective guidance and reduced motion. The map remains useful with HUD markers disabled. The replay is a sampled tactical overview of the current run, not a video or a complete deterministic simulation.

## Code map and design constraints

Search these names in the draft. All runtime state lives in one script. There is no engine package, server-side game logic or project build system beyond the HTML helper.

| Area | Starting points | Important relationship |
| --- | --- | --- |
| World | `rooms`, `sector`, `partition`, `props`, `doors`, `entries`, `entryPoint` | The floor is baked onto a canvas. Navigation and extruded architecture are derived from geometry. Changing a room can affect sector IDs, objectives, AI, map labels, portals and sound. |
| Lifecycle | `mode`, `start`, `reset`, `frame`, `update`, `uiDraw` | The live loop caps elapsed time at 50 ms and subdivides into steps no larger than 1/120 s. Keep menu, pause, retry and pointer lock transitions consistent. Initial reset runs during script initialization. Watch declaration order. |
| Missions | `ops`, `planOps`, `tickOps`, `nearTask`, `finish` | The first three share extraction logic. A fuse loss must not also trigger a win. Relay progress uses the deployed target room. |
| Movement and cover | `move`, `findPlayerCover`, `slideCover`, `updatePosture`, `viewpoint`, `gunHeight` | Feet remain the movement anchor. Viewpoint shifts laterally up to 31 units. A damped spring and three clearance rays limit lean through geometry. `operator` projects the joints separately. |
| Visibility and shots | `ray`, `clearView`, `sightLine`, `contact`, `launch`, `advanceRounds` | Ground clearance and elevated sight are distinct. A desk is 38 units high, a crate 42, standing weapon 47 and fully crouched weapon 25. Shots travel at finite speed and segment intersections prevent skipping thin surfaces. |
| Aiming | `weaponMotion`, `bearing`, `barrel`, `buildGun`, `shoot` | Actual bearing adds sway and recoil to heading. Keep the laser endpoint, physical bullet path, muzzle obstruction and animation consistent. Player rounds are level. Enemy rounds can slope toward a crouched player. |
| Doors and light | `interact`, `orient`, `animateDoors`, `beamPath`, `lightFloor`, `lightFace` | The rotating door leaf must agree across collision, lighting, aiming, sound and AI. The beam samples silhouette corners to avoid light leaking through openings. |
| Guards | `rollSquad`, `prepareGuards`, `route`, `walkRoute`, `signal`, `assignTeam`, `teamTick`, `findCover`, `guardThink` | Navigation uses 20-unit cells. Hearing, shared reports and sight trigger scouting, anchoring, flanking, searching, watching and cover/peek states. Keep player cover lookup separate from guard cover lookup. |
| Camera and art | `pitch`, `scaleView`, `footLine`, `lift`, `scene`, `drawArchitecture`, `operator` | Canvas 2D with orthographic height projection. Isometric pitch is 1/√3. World forward is (sin a, −cos a). Test `frameAim` against nearby cover and distant targets when changing height or aim. |
| Sound | `footContact`, `hearStep`, `tickReload`, `updateAudio`, `beginAudio`, `mixer`, `impulseFor`, `playVoice`, `spatial`, `audioUnavailable`, `score` | Audio starts on user input. Embedded PCM is decoded and cached. Convolver impulses must match the output device rate. Reverb or device failure should leave simulation running. |
| Replay and saves | `capture`, `replayFrame`, `readProfile`, `persist`, `issueKit` | Replay samples about eight times per second with bounded history. Browser storage uses `nightshift.ops.1`, `nightshift.gear.v1` and `nightshift.volume`. Preserve existing schemas or migrate deliberately. |

**Persistence boundary.** Settings, loadout and results are local to the browser profile and origin. The file version, Pages and private previews can have different saves. Git pushes move source code, not player progress. Active missions and replays do not sync across devices.

## Outstanding issues and verification history

| Topic | Evidence at handoff | Next check |
| --- | --- | --- |
| Mission froze after starting | A player reported a freeze following the audio overhaul. Device-rate impulse resampling and fallback handling were added. Simulated audio tests passed at 44.1, 48 and 96 kHz and with unavailable audio or reverb. The original failure has not been conclusively reproduced and closed on the affected hardware. | Test from a fresh browser session with sound enabled, muted and after resume. Record browser, device, first error and whether the timer or just rendering stopped if it returns. |
| Low furniture blocked aim | Player screenshot showed a desk stopping the laser. The original full-height treatment was replaced with height-aware sight and rounds. Scripted standing, crouched and focus tests passed. | Verify across different ranges, angles and weapons. Compare what a guard can see with where a round can travel. |
| Lean looked disconnected | The revised pose was rendered in both directions and while crouching. Door and cover checks passed. No subsequent player acceptance of the new visual was recorded. | Check transition speed, foot sliding, vest rotation, muzzle clipping and apparent exposure during close-range movement. |
| Collision and visibility | Combat uses the shifted viewpoint as the center of a simplified player target. The visible model is articulated. Some ground-level queries intentionally use `clearView`. | Look for cases where visible body parts and hit registration disagree. Audit individual callers before changing ray defaults. This is a risk from code inspection, not a confirmed new bug. |
| Cloud workflow | Syntax and a byte-identical pack round trip passed locally. Preview routing was tested in process, including edited content and stale markers. A local sandbox blocked a loopback connection. | Verify an actual cloud preview in a new browser tab, mouse capture, audio activation and restart. |
| Scope and maintainability | All operations use one map. The previous Windows-only harnesses and rendered previews were not included in the repository. The guard regression suite covers weapons, cover, visibility and reloads. | Port the most valuable checks before major AI, rendering or level work. |

After packing, run `python tests/guards.py` with Python Playwright and Chromium installed. The test serves the packed HTML through a local browser route and uses an isolated profile.

Previous checks used a Node VM, a canvas implementation, scripted input and mocked audio. They covered all six weapons, attachment and armor effects, equipment, shotgun reload interruption, hinged doors from both sides, flashlight occlusion in both camera modes, and selected cover interactions. Campaign tests exercised success conditions, timeout, retry, pause, replay and routes from all nine entries to mission devices. They moved actors or set state directly for some scenarios. They do not establish that every mission has been completed naturally against live AI.

## Port layout and circuits

Run `python tests/campus.py` against the packed game. The west terminal keeps zone IDs 0–14. Use `sector`, `yard`, `entryNormal` and `entryInside` for location checks. Building boundaries must align to 20-unit cells. The 600 × 340 grid needs 32-bit route parents. `footprints` clips rain at each roof, while `indoorGroups` and `linkedInterior` protect indoor circulation when locks change. Check both indoor paths and actual yard routes to spawns, objectives, workers and power banks.

The inner buildings use explicit partitions. `district` constructs nine outer floor plans from rows of different widths. It places doors at shared wall spans and keeps the north side of electrical rooms clear. Check `fitOut`, `freightRuns`, `sitePool` and `patrolPools` after editing geometry. The nine selectable insertions are a subset of exterior doors.

Each room has its own lamps and references a shared physical breaker. `panel.house` locates the switch, `panel.zones` lists its loads and `panel.zone` identifies the first load. Advance one service ticket per breaker. Keep `unsafeRestart` checking all lifts on the feeder. The tactical and deployment maps use `mapView` for both zoom and hit testing.

## Reproducible smoke test

Run `python tests/shoulders.py` for mirrored cover, shoulder clearance, sight and shot alignment, weapon swaps and binding migration. `shoulderStep` advances before posture. Both `cornerPeek` and `weaponOrigin` use the signed `shoulderOffset`. Keep the head and incoming hit target at `viewpoint`. The model suite samples both shoulder positions.

Run `python tests/footwork.py` for planted support, reversals, pivots, cover and equipment settling. `motion` calls `updateFeet` once per simulation step. `bootPose` projects the ground anchors into body coordinates for rendering and casing contact. Tight pivots and peeks can adjust the final stance. One half cycle of `o.phase` represents one step. `stepRate` converts actual travel speed into steps per second. Use the same phase for footfalls, guard hearing, body motion and weapon sway. The boot locks to the ground during midstance. Outside that interval the animation limits leg reach to preserve game speed. Check timing at 1× playback.

Run `python tests/exertion.py` to compare armor loads on the same Receiving shuttle and verify collision, recovery, breath samples and vertical sight motion. `carriedMass` uses gameplay weights in kg for both loaded weapons and remaining equipment. `exertionStep` reads actual displacement after collision. Fatigue belongs to the operator and survives swaps and pauses. Breathing uses local audio without AI noise events.

Run `python tests/handling.py` for weighted turns, ready positions, muzzle clearance and delayed fire. `turnOperator` rotates the view immediately. `bearing` includes the lag shared by the weapon, laser and shots. `handlingStep` moves the muzzle between sprint, level and wall postures. Keep the queued shot separate from sustained automatic fire.

Run `python tests/sprint_carry.py` to check arm reach, grip contact, weapon projection and wall clearance. The player’s sprint and inspection poses share the rigid `carry` transform. `sprintPose` pivots around the firing hand and uses weapon length and loaded mass from `weaponGrams`, which also feeds `loadDistribution`. Sample both hands from the rotated weapon. Pass `clearBelt=false` to `swapElbow` only for sprinting so the elbows can bend in front of the vest. `gun.carryRoom` limits the pose near obstacles while `gun.ready` controls trigger timing.

Run `python tests/conduct.py` for Phase 5A, Step 48. In all four operations, `conductReport` computes the current run from the live roster, `evacuated` and `hostage.safe`. A secured guard replaces a voluntary surrender for scoring. A player violation removes that person's bonus. Use `conductPoints` for both scoring and the debrief. Keep rank, Ghost, records and range scores independent. Debrief rendering and replay must never add points.

`launch` snapshots surrendered guards in `yielded` using stable guard IDs. The roster exceeds 32 guards. Keep the snapshot and shooter through penetration and ricochets. `contact` allows stray guard fire to hit a surrendered teammate. That impact uses the guard weapon's remaining force in guard HP units. `recordHarm` stores each source's worst outcome per person, so a pellet group cannot multiply a penalty. The latest hit that increases bleeding sets `bleedSource`. Stabilization clears that source. A death from earlier combat wounds must not retroactively penalize surrender. Check the cyan reticle, point calculations, shots in flight, rescues and both debrief states when changing these paths.

Run `python tests/hostage.py` for Phase 5A, Step 47. Paper Trail reserves `layoutPlan.holding` separately from the case. Keep one existing patrol in that room at spawn and leave the Security operator staffed. The supervisor is the eighteenth civilian with a stable ID. `hostage` references the same actor even after extraction removes them from `civilians`. Only reset clears that reference.

`startRelease` uses the shared wrist interaction with `freeing` set. Recheck the captive, reach and visibility for the entire 1.2 seconds. The release never draws or spends cuffs. Completion starts Follow automatically. Nearby danger stops the supervisor, who waits for a new order. A waiting follower can be recalled from inside X through the wheel. Keep `hostage.safe` separate from `evacuated`, which counts ordinary workers. Track the supervisor in replay snapshots and check all four debrief outcomes.

Run `python tests/escorts.py` for Phase 5A, Step 46. Follow requires raised hands, a waiting escort or a restrained worker. Wait and Follow share the worker command hearing check. `escortStep` samples sight every 0.1 seconds within 360 world units and uses `workerPath` and `walkWorker` to approach the last visible position. A blocked route or lost sight for 2.5 seconds leaves the worker waiting. An immediate threat breaks an unrestrained escort or stops a restrained one.

`evacuateWorkers` requires the operator and living followers inside the active exit with clear paths to its center. It removes safe workers from `civilians` and increments `evacuated`. Use shift IDs to match workers across replay snapshots as the active list shrinks. Keep the original shift size in the debrief denominator. Worker outcomes never count as guard clearance.

Run `python tests/civilian_restraints.py` for Phase 5A, Step 45. The worker wheel offers `cuff` after hands are raised if the Stop order has enough time left. The equipment shortcut uses the same interaction list. `cuffTarget` still selects guards first. Keep `canCuff` tied to the original target throughout the action. Only completion spends a set.

`workerPose` blends wrist placement and crouch through cancellations. A restrained worker keeps the `restrained` task even when escorted, remains vulnerable to crossfire and yields space to passing actors. Keep that task out of guard surrender, weapon drops and hostile clearance. Replay records the task and the debrief counts only living restrained workers. Check both the existing guard and civilian suites when changing cuff behavior.

Run `python tests/commands.py` for Phase 5A, Step 44. `commandTarget` checks facing, distance and sight. Keep the same worker throughout a press. `currentOptions` cancels if the worker becomes unavailable or another interaction takes priority. Save the selected verb under the worker context only.

`commandWorker` shares one acoustic field between the worker and nearby guards. The command is simulated through hearing, the interaction prompt and poses, with no new voice recording. `workerStep` handles reaction time, braking, hands up and the ten-second timer. Take cover uses a snapshot of the threat or caller, checks solid cover at crouch height and retries when trapped. `alarmWorker` can interrupt an order before or after compliance. Keep civilian commands separate from guard surrender and restraint state.

Run `python tests/civilians.py` for Phase 5A, Step 43. Paper Trail calls `staffFloor` after posting the guards. `civilians` is separate from `enemies` and is cleared before every reset, including training. Workers start on each of 17 freight routes. Sight checks are staggered. Noise uses the acoustic field and remembers a duct outlet for vent arrivals. Workers rely on a snapshot of the last threat and never send radio reports.

`workerPath` searches a bounded set of reachable cells, checks the current door angle and favors cover at crouch height. `workerStep` rechecks the next cell and retries if a door or another actor blocks it. Workers share gait, boots, occlusion and shadows with the operator. Keep them out of guard equipment, targeting, hostile accuracy and search code. Both sides can hit a worker. The debrief reports casualties without changing rank, and replay snapshots store workers separately from squad members.

Run `python tests/packing.py` for Phase 4C, Step 42. The optional ninth kit value is a mask of empty pockets. Bits 0–2 belong to the vest and 3–4 to the belt. Omit it for a full rig. The legacy mirror keeps only the first eight values. Armory hit rows −4 and −5 toggle ammo and cycle the utility item respectively. Draw those targets before optional weapon mounts to keep hover indices stable.

`issueKit` passes each mask to `issueFeed`. Spare magazines keep their pocket indices and the original slot capacity remains available for recovery. For internal feeds, `looseOrder` lists packed pockets first and vacant ones last. The reload hand reaches for the last occupied pocket. Training replenishes loose rounds up to `practiceSupply` when exhausted. An empty reserve stays empty. Guard feeds default to full pockets.

Run `python tests/inspection.py` for Phase 4C, Step 40. The inventory hold and Inspect kit wheel action share `checkingMag`. `tickInspection` advances the lift and turn on simulation time. `operator` uses one grip transform for the current weapon, hands and sling with a clearance check at the grip and barrel. `weaponHUD` reads the actual equipped weapon, including recovered fittings. Inspection never advances the feed. Preserve monitoring during reloads, swaps and medical actions, and keep the Rook cylinder closed.

Run `python tests/workbench.py` for Phase 4C, Step 39. `drawWorkbench` uses the primary weapon profile and the armory side-view transform to position the three fittings. Each marker and label registers an armory hit area with row −3 and the fitting row as its option. `pickGear` sends clicks through `gearKey`. `benchPreview` reads the previous frame’s hover target before the area list is rebuilt, so keep fixed controls in a stable order before optional mounts. Hover previews pass a copy of the kit to `buildGun` and `loadDistribution`. Sidearms have no mount controls.

Run `python tests/presets.py` for Phase 4C, Step 38. `nightshift.presets.v1` stores four independently validated slots and the equipped index in one write. The first visit imports seven- or eight-item `nightshift.gear.v1` saves. Saving mirrors the equipped kit to the legacy key when possible. `openGear(true)` makes working copies for the armory. `selectPreset` copies the preview into empty slots. `closeArmory(false)` restores the kit without issuing gear or refreshing practice ammunition. Field weapon recovery must stay separate from presets.

Run `python tests/restraints.py` for Phase 4B, Step 37. Equipment index 9 issues three 90 g cuffs. `cuffTarget` looks for the closest eligible guard. `cuffStep` keeps the original target and checks remaining stun, range, facing, smoke and solid geometry before spending a set. The belt-to-hand transfer preserves total mass. `standDown` releases AI assignments before a stunned guard enters surrender. `crisis.secured` distinguishes restraints while preserving clearance, replay and guard availability rules. Keep `releasePrimary` idempotent for guards who already dropped their weapon.

Run `python tests/wraps.py` for Phase 4B, Step 36. Wraps use equipment index 8. Each weighs 180 g and stops bleeding after one second without restoring HP or reducing injury severity. A guard packet refills one slot of the selected type. Keep the medical choice beside pressure in `interactionList` so nearby objects cannot hide it. The wheel starts treatment on release. The direct equipment shortcut requires a continuous hold.

Run `python tests/medical_inventory.py`, `python tests/welfare.py` and the trauma and treatment scripts for Phase 4A, Step 31. `issueKit` creates two `p.medSlots` for medkits and wraps. Each slot references an issued or recovered packet. `spendPacket` checks identity and updates `charges`, which drives carried mass. A bleeding treatment reserves its packet in place until completion. `treatmentPose` controls when the hand takes over drawing it. Quick heals commit immediately. Pressure uses neither packet.

`restock` moves a fallen guard’s unused `aidPacket` into an empty slot after the search animation. Guard aid consumes that same supply on completion. Keep medical recovery separate from the once-only armor and intel rewards, so a full belt does not forfeit later recovery. A new deployment starts with fresh supplies.

Run `python tests/recovery.py` and `python tests/morale.py` for Phase 4A, Step 30. `releasePrimary` transfers the guard feed once after a fall or surrender. `groundKits` owns dropped primaries, including paused reloads. `recoveryStep` verifies reach and visibility before exchanging weapon references or moving reserves. `spareOffer` checks the weapon model, ammo variant, pocket capacity and reload state. Empty pockets accept spares. A full vest can trade a less loaded spare. The Forge caps loose shells at 18. Player weight and handling follow the recovered weapon. Armory previews use the saved kit. `issueKit` clears both drop lists.

Run `python tests/rig.py` and `python tests/retention.py` for Phase 4A, Step 29. A spare has a stable zero-based `pocket` on its weapon feed. A negative index means it is outside a pocket. During retention the outgoing magazine enters the spare list at removal and trades positions with the incoming magazine at 38%. Emergency draws free the pocket at 18% to allow immediate recovery after a swap. `stowDrop` fills the first vacancy. Loose ammunition occupies groups of six. `pocketPoint` positions the player's pouches and reload hand. The utility pouch follows charges and NVG stays mounted.

Run `python tests/distribution.py` for Phase 4A, Step 32. It checks every fully packed armory configuration against live issue, exercises movement and drawing, and follows individual transfers. `issueDistribution` uses the preset pocket selection and ignores ongoing actions. `loadDistribution` returns integer grams by location. `loadedDelta` adjusts the loaded weapon baseline for its actual feed. Count spare magazines once, using a negative pocket for transfers. Internal feeds keep drawn rounds in `f.loose` until seating, so subtract `job.looseHeld` from displayed pockets and add it to transit. A reserved dressing moves off the belt at the draw cue and returns on cancellation. The total in kilograms remains available through `carriedMass` and `issueMass`.

The standard patrol reference is 13.408 kg. Total mass drives sprint speed. Vest and helmet load affect exertion and torso lag, belt load affects movement and rattle, and the active feed adjusts turn inertia. These are gameplay weights. Magazine retention and recovery use automatic placement during missions. Guard pouches retain their existing appearance.

Run `python tests/retention.py` for Phase 4A, Step 28. Hold I for inspection, press R for retention or Y for a faster exchange and F for pickup. I + F prioritizes recovery at another interaction. Both new commands use the bindings migration. Guards still retain magazines. The Forge and Rook keep their standard reload.

`planLoad` stores the duration and drop decision on the reload job. `loadStage` moves the outgoing magazine into either spares or `droppedMags` at removal. Each drop stores the original weapon and magazine references. Include dropped rounds when checking conservation, exclude them from carried weight. `nearestMag` checks distance and a clear ground path. Training can recycle drops and `issueKit` clears them.

Run `python tests/magazines.py` for Phase 4A, Step 27. Each issued weapon owns a feed. Guards initialize theirs through `feedFor`. The `ammo` and `rounds` counters mirror loaded totals through `syncLoad`. Use `expend` in fixtures to preserve cartridge order. A nonzero chamber stores the round’s original magazine position for tracers. The Forge holds five in the tube and one chambered. The Rook has only its cylinder.

`planLoad` selects the fullest spare. `tickReload` advances `loadStage` through removal at 18%, insertion at 60% and chambering at 83%. The pending incoming magazine remains in the spare list until insertion. Count it once. Swapping pauses the job on the weapon. New deployments reissue ammunition.

Run `python tests/treatment.py` alongside the morale, search, radio, trauma and welfare scripts for Step 26. `careMotion` and `treatmentPose` use the dressing clock and existing weapon carry poses. Releasing treatment fades the pose over 0.2 seconds. Combat actions can take priority immediately. The quick non-bleeding medkit pose follows immediate consumption. Zones follow the most recent wound without left/right tracking.

`woundResolve` adjusts panic thresholds and surrender choices. `askForAid` starts an interruptible 0.96-second call after contact breaks. `sendMedicRequest` selects one available helper. `deliverRadio` rechecks reception before `respondToMedic` assigns the frozen location. The caller can wait nine seconds, with a 13-second retry interval. A medic lead must carry the medical flag so ordinary observers can retry interrupted evidence reports. The two new Flite clips use the same voices as the existing guard calls.

Run `python tests/trauma.py` for Phase 3C, Step 25. `plateShock` uses absorbed damage for transient player aim disturbance and hearing load. Guards retain their unarmored loadouts. `openWound` counts damage after armor in 0.2-second groups. Losing at least 12% of maximum HP opens a bleed. Torso wounds increase the rate, capped at two percentage points per second across regions. `bloodStep` carries fractional loss. `traumaStep` resolves death before player healing and mission success. Below 35% HP, `trauma` scales impairment until 12% HP.

Mission pressure reuses the range drill binding. `dressingStep` commits supplies only after 1.65 seconds for a medkit or stops bleeding without healing after 3.6 seconds of pressure. Pausing interrupts player treatment and freezes blood loss. Guard treatment still uses `aidStep`. Check remapped controls, interrupted treatment, a fresh wound after stabilization and hub isolation.

Run `python tests/injuries.py` and `python tests/welfare.py` for Step 24. `advanceRounds` applies the existing damage and armor calculation before calling `wound`. `impactZone` uses the projectile height at cylinder entry, vault lift, crouch and perpendicular distance from the leaning center. Below 57% of shoulder height counts as legs. Above that, offsets of at least 9 units up to shoulder height plus 4 count as arms. Other hits use torso effects, including high hits. Training targets keep their ring scoring.

`severity` caps effects at 40 player damage or 1.5 guard damage per region. `restoreHealth` reduces all regions proportionally only on completed healing. `mobility` scales player movement and guard routes. `guardBreathing` uses actual travel before motion deltas clear. `guardFire` adds vertical dispersion and checks for low cover before lowering aim. Arm effects feed player sway and recoil and guard spread and recoil. Injuries last until healed or reset. See Step 25 for bleeding and armor disorientation.

For Step 83 see the [90-second session](docs/step83.md). `tests/long_session.py` verifies a real JSON download from the offline export. Use the browser clock to test the minute boundary. Keep the fixed-delta comparisons in `tests/transitions.py` for cross-build checks. A standalone HTML report does not certify hardware acceleration.

For Step 84 use [the paired combat procedure](docs/step84.md). Run `tests/combat_report.py` with the baseline-first file first. Compare fresh cycles and repeats separately. Use `--require-hardware` on the browser runs for accelerated validation.

Step 85 [validation](docs/step85-followup.md) remains partial. Use `tests/desktop_validation.py` for a desktop run, `tests/guard_posts.py` to compare post decisions and `tests/optics_control.py` for a visual control. Keep controls confined to test pages. The Python runner includes driver details in its local copy. Browser reports omit that metadata. Version 85 captures the rolled layout and issued kit before deployment. Keep the original room order and first-winner tie handling in `sentryPost`.

For Step 81 see [deployment costs](docs/step81.md). Use `tests/deployment_cpu.py` to compare seeded patrols and first simulation ticks. Preserve the number and order of random draws. Patrol indices are scratch for one synchronous stop selection. The guard owns the result. Keep access restrictions out of the fixed connection lists.

For Step 80 see [roof rendering and deferred work](docs/step80.md). Keep vertical faces independent of roof rejection. Preserve clearance for decals, broken panels and equipment. Use `tests/architecture.py` to compare the projected bounds against polygon clipping. Use `tests/roof_trace.py` separately from untraced timings to distinguish work during the callback from deferred drawing.

For Step 79 see [combat pacing and first use](docs/step79.md). Run `tests/sight_effects.py` to check the player’s visibility against the entire collision list and verify effects that cross the viewport boundary. Keep the short rear reach separate from the forward sectors, and include the full tail when projecting a spark. For diagnosis, run `tests/first_use.py` to rotate mission order and `tests/roof_cost.py` to locate delayed canvas work. Keep both separate from uninstrumented pairs in `tests/transitions.py`.

For Step 78 see [first live frame and entry consistency](docs/step78.md). Run `tests/entry_frames.py --compare PATH` against a packed release for the first image and state at all 36 mission and entrance combinations. Keep screenshot readbacks and drawing counters outside timed runs. Both `tests/cold.py` and `tests/loading.py` use the same timers as the offline mission export. Only the first map blit belongs to the floor bucket. The architecture bucket owns the roof samples. Project raised fixtures and rotating leaves with the current camera transform and keep their lights and warning beacons inside the tested bounds.

For Step 77 see [first menu, deployment and memory](docs/step77.md). The startup grid uses immutable relative offsets in `NavCell.steps`. Hot paths read `cells[cell.i+offset]` directly. The `links` getter returns a snapshot of neighbor references for occasional lookups. Call `linkCell` after passability changes and rebuild the one-cell border to preserve diagonal movement rules. Never mutate shared exit patterns. Use `tests/startup_grid.py --compare PATH` to isolate the grid with both renderers paused and `tests/early_entry.py` to verify ordered neighbors. Check gameplay parity with `tests/cover_search.py --compare PATH` before interpreting cold or repeat timing.

For Step 76 see [first-draw and validation results](docs/step76.md). Keep the shared floor generator deterministic. Include new helpers and static inputs in `startGroundWorker`. The worker owns the initial draw and transfers the bitmap once. Consumers must draw from `map` without requesting a 2D context on the transferred surface. Run `tests/ground_worker.py` and `tests/early_entry.py` for normal delivery, failed transfer and missing worker support.

When changing puddles or artwork underneath them, pack the game first. Run `python tests/pool_atlas.py /tmp/pools.png` with a fresh path, then `node dev.mjs pack --pool-art /tmp/pools.png` and `node dev.mjs check`. The sheet stores antialiased pavement patches before shadows. The last patch extends into an unused cell. Check the new floor against the same build with the worker disabled and review intended changes against the previous release.

For Step 75 see [first map allocation and rendering delays](docs/step75.md). Compare cold runs on the same machine. `tests/cold.py` separates context acquisition, first fill, remainder of floor preparation and first menu draw. `tests/canvas_trace.py` runs a separate Chromium trace to locate renderer work inside and after callbacks. Do not combine traced and untraced timings. Preserve the immutable blocked-cell list, neighbor order and full-site pattern coordinates. Check gradient reuse with `tests/architecture.py --compare PATH --allocations`.

For Step 74 see [architecture and startup hitches](docs/step74.md). Project the height offset separately from the building footprint in `screenBounds`. Keep every foreground structure in the clipping list and update opacity before skipping drawing. Run `tests/architecture.py --compare PATH` to check edge pixels and compare drawing calls. Budget full-site blends by area as well as elapsed callback time. Keep the initial opaque fill in one draw and preserve the map canvas format. The cold test records both batch durations and gaps between menu callbacks. Only the latter includes work deferred between menu frames.

For Step 73 see [cold launches and combat timing](docs/step73.md). The mission floor generator owns its art stream. The game seed at grit generation preserves the old random sequence. Restore the active canvas after every batch and keep ordinary Deploy input on `requestStart` so preparation cannot consume mission time. Tests that disable animation frames should wait for `!groundJob` using timer polling before timing. Use `tests/early_entry.py` to test the opposite case. Keep pixel comparisons separate from timing and use `tests/transitions.py --compare PATH --frames 240 --stages` to isolate architecture work.

For Step 72 see [deployment and combat measurements](docs/step72.md). Use `tests/loading.py` for mission entry from a prepared briefing. Use `tests/transitions.py --frames 240` for longer rendered combat with audio and `tests/firefight.py --compare` for deterministic simulation comparisons. Keep output from a software renderer separate from GPU measurements.

`lampMounts` holds only the static coordinates and orientation found during boot. Any future change to the facility footprint, wall openings or breaker placement must also rebuild those mounts. Mission-specific cameras, lamps, panels and circuits always get new objects. The optional final `ray` parameter permits early exit for yes/no visibility checks. Leave it unset for projectile, shadow, distance and surface queries. The flank search assumes nonnegative travel, visibility and loadout costs.

For Step 71 see [the transition and memory comparison](docs/step71.md). Keep at most one parked hub floor. Only its seeded, static artwork survives the switch to a mission or the timed course. The course has a separate disposable floor. Always rebuild the annex, targets and collision objects. The visibility handler releases parked artwork when the tab is hidden. Include the parked surface when estimating canvas bytes.

The player flashlight shares one blocker list between its floor polygon and wall samples within a single draw. Keep the wall half-angle within the floor cone or rebuild the list for the wider angle. Check against full ray searches with `python tests/render_geometry.py`. Run the paired pixel checks after changing screen bounds, door details or fixture glow.

For Step 70 see [the windowed audio session and range stress tests](docs/step70.md). `replayGround` keeps one scaled background under a two-megapixel limit. Keep the original transform to preserve pixel alignment and discard the surface on replay exit, reset or viewport change. The full-resolution static map stays resident for the life of the tab.

Use `soundRandom` for voice variation and synthesized sound effects. The warm cache, volume setting and device state must never change patrols or shooting. `releaseMixer` clears the old clock deadlines before replacing a closed device. Offline contexts must still accept scheduling before rendering starts.

For Step 69 run [the stability comparison](docs/step69.md#reproduce) with a packed Step 68 baseline. Replay door arrays and individual pose rows may be shared across samples. Treat them as immutable. If adding a field, update the comparison and recorded tuple together. Seek to the last matching sample because the debrief can capture the final timestamp twice.

Keep the casing contact scratch lists bounded by the number of occupied tiles. Clear their actor references in `clearCases`. Drop the world indexes on `reset`, since a mid-mission brass clear can still use the current index. Measure canvas and audio memory separately from JavaScript heap.

For Step 68 see the [windowed benchmark](docs/step68.md). Run `python tests/pacing.py --compare PATH` in a focused desktop session with Chromium on the path. Keep the machine idle while timing. Confirm the reported graphics backend. `tests/cover_search.py` checks cover results and route choices separately from timing. Run `python tests/desktop_check.py OUTPUT.html` to produce a standalone local replay of the test scenes from the packed build. Keep that generated file outside the repo.

The rain mask depends on static building footprints. Rebuild it if the footprints become dynamic. Night vision gradients follow the canvas context and viewport size. The cover memo lasts for one guard search. The 338-unit low-cover bound includes the 295-unit search range and 42-unit clearance. Preserve the clearance when changing either radius.

For Phase 5C, Step 67, see [rendering results and commands](docs/step67.md). `tests/rendering.py` compares refresh intervals and exact RGBA samples against a prior packed file. `tests/render_geometry.py` checks visibility rays, door motion and block selection. The static block cache depends on fixed block centres, a 512-unit camera tile and the original 950-unit depth bound. Keep dynamic pieces and shadow masks current. Revisit `fanSolids` bounds if door size, beam widths or visibility angles change.

The playtest-only `frameLog` keeps six fixed histograms. `mode` resets its last timestamp to exclude pauses and `reset` discards the session. Report version 70 adds first-minute and later intervals, the unrounded longest gap before export, and a resource summary. Intervals are grouped by active wall time. [Version 82](docs/step82.md) adds up to five slow intervals per period. The comparison page accepts versions 65, 67, 70 and 82. Capture view context before the next update. Store only scalar values and keep timing hooks off during ordinary play. Device identifiers and audio recordings are excluded.

For Phase 5C, Step 65, run `python tests/playtest.py` and `python tests/playtest_routes.py /tmp/nightshift-65` in a fresh output directory. See [the session protocol](docs/step65.md). The game enables the in-memory report only for `?playtest=1`. The launcher reads selected reports locally and never sends feedback. Ordinary records still update. Repeating a plan reuses its objective sites, doors, cameras and entry. Actors and event times can change. A pause snapshot is incomplete. The door log groups consecutive contacts and caps the list at 40. Timing uses simulation seconds.

Keep navigation cues separate from collision. `playerBlocks` is sampled against the next door orientation before rolling the leaf back. The revised scripted driver backs up through normal movement. The map edge indicators use `missionMarkers()` including the last known manifest fix. Avoid using live courier coordinates for guidance. Site eligibility closes at the relevant primary action. A completed site retains its effect. Only offer a new arrest challenge when cuffs are equipped, preserving an existing briefing when comparing gear.

For Phase 5C, Step 64, run `python tests/mission_orders.py` and see the [timing comparison](docs/step64.md). `rollOrders` derives two assignments from the pending layout. Only deployment writes the last pair per operation to `nightshift.orders.<index>`. Preserve this separation when changing the entry screen or training. Keep the site out of the primary rooms, captive room and possible courier stops. A site task shares `nearTask` and the existing hold action. `jobStep` runs alongside the primary timers. Field credit is latched and a broken condition stays missed. The map and debrief read the same state.

Paper Trail uses four schedules. Short Fuse and Open Channel allow 150 seconds plus 15 for each started 1,500 units between primary sites and 15 for each started 2,400 units from the optional task to the nearest primary site. Open Channel has no inter-site distance. The Paper Trail time target is 90 seconds plus 15 for each started 1,800 units of straight-line distance from the starting room to the exit, plus 60 for a rescued supervisor. The target is fixed at planning except for the rescue bonus. It never fails a mission. Keep the saved record shape unchanged.

For Phase 5C, Step 63, see the [assessment](docs/step63/README.md) and [reproduction guide](docs/step63/method.md). The 50 automated deployments use the packed Step 62 release. Preserve these baseline files and use a new output directory for comparisons. Keep the four driver stalls distinct from combat losses. Check the indicated doors manually before changing collision. Repeat the scheduled event measurements on direct approaches and compare human runs before tuning rank.

Run `python tests/extraction.py` for Phase 5C, Step 62. Paper Trail latches `tagAlarm` in `requestLockdown` when the staffed desk receives a confirmed sighting. An interrupted call, evidence or a local sound cannot arm it. Repeated reports leave the timer alone. The state lives outside both the temporary lockdown and the courier's `manifest`, which disappears after pickup. A sighting during the return can still arm a quiet case.

`tagStep` runs on the live simulation clock after objective interaction. It calls `disturb` at a fixed copy of the carrier's position every eight seconds after a five-second warning at low speed. Between 115 and 235 units/s the timer accelerates up to 2× and the hearing radius grows from 330 to 480. The RFID sleeve suppresses current and future chirps. Preserve the acoustic route, including vent outlets, hearing loss and local masking. The sound never calls `signal`. Replay keeps the countdown and last audible event. D1 pauses polling, restoration allows at least three seconds of warning and the console cut clears it permanently for this run. The battery-powered location fix before pickup is independent. Keep the planned exit, rescue checks, Ghost and scoring rules unchanged.

Run `python tests/changing_conditions.py` for Phase 5C, Step 61. A live Paper Trail deployment schedules one downpour. `rainAt(x, at)` computes local intensity from the simulation clock, direction and speed. It rises over five seconds and fades over six. Each location gets 20–30 seconds of changing rain. Replanning and reset clear the schedule. Replay reconstructs the band at the cursor time.

`rainNoise` uses listener position, roof construction and the strongest exterior opening into the room. `rainSpill` accounts for the leaf angle and treats a destroyed exterior door as fully open. The rain loop pans toward that entrance. `listenerMask` combines rain with local machinery for quiet spatial audio and AI hearing. Keep these separate in `adjustBeds` so a blackout can silence equipment while rain continues. Preserve the direct acoustic distance for report routing.

Rain streaks use world positions and a clipped exterior region. Roof drips ripple only in existing indoor puddles. Neither effect generates a hearing event. The map places the weather under markers. The suite covers guard reactions, transfer interruptions, power loss, replay, rendering and offline audio levels. A human headphone mix check remains open.

Run `python tests/mission_complications.py` for Phase 5C, Step 60. Priority unload starts a priority delivery in the yard after checking clearance. Other Paper Trail schedules give the first delivery a 50% priority chance. Eligible doors include indoor crossings in the outer facilities. Only actual docking can trigger a freight lock. `warnFreightLock` tries a freight crossing on the planned case route, then the route from the original case site to the inside of the extraction door. The player’s location and intel do not select the route. Existing traffic checks can veto an occupied gate. Some deliveries have no safe crossing.

The five-second warning reserves one door. `freightLockStep` rechecks the same gate with `canSecure` before calling `latchPowered`. This invalidates affected patrol paths and preserves interior connectivity. `traffic.diversion` owns the lock until the truck leaves, at most eleven seconds after activation. Power loss at Receiving, Security or either side, a breach, a console cut or a security response can end it earlier. Only a confirmed security response can start an actual lockdown. Keep the blue markers and replay snapshot separate from lockdown and the case tag.

Run `python tests/optional_intelligence.py` for Phase 5C, Step 59. In Paper Trail, `scheduleManifest` prints a transfer order at deployment. The clipboard sits on the smaller Dispatch desk. Using the existing interaction reads it even during an outage. A ruined desk prevents reading, and the wheel rechecks availability on release.

Before pickup, viewing the powered Security feeds samples the current plan every two seconds. Leaving the console, opening the map or losing power stops updates. `transferLeg` chooses the first reachable powered stop for both the forecast and the courier. The forecast starts at the original case site. The guard chooses again at pickup, so the route may change.

Only the live map displays the saved plan. Keep `manifest.copy` separate from `missionMarkers()` and the physical target. Linking the battery tag clears the forecast. Skipping both sources leaves the original slip, pickup, exit and scoring intact.

Run `python tests/moving_objectives.py` for Phase 5C, Step 58. Only a live Paper Trail deployment schedules a manifest. `layoutPlan` retains the briefing site and extraction choice. `manifest.site` is the original `targets[0]` object throughout the mission. The player can hold F to take it whenever it is on the ground. The map and objective guide use `missionMarkers`, while replay records the actual position in each frame.

Dispatch begins checking at 18–30 seconds on Early shift, 1–3 on Courier due, 9–13 on Watch change and 4–7 on Priority unload. A staffed desk can assign a checked-in patrol with more than a minute before its break. The inspector, relief team and reserves stay on duty. The guard uses the normal door and navigation code, reaches the original site and chooses a reachable powered destination from four nearby rooms excluding the captive’s. If interrupted before pickup, dispatch can retry. After pickup, combat, stun, surrender, a new task, route failure, a lockdown or loss of power at Security, the courier or the destination ends the transfer with one recoverable case. No further transfer follows a delivery or drop.

A player who missed pickup can approach the original slip or the online Security console to link the battery tag. Direct observation updates the position immediately. Away from view the last fix holds for five seconds. Replanning, deployment and the training areas clear the transfer.

Run `python tests/lockdowns.py` for Phase 5B, Step 57. A completed sighting or camera report calls `requestLockdown` through the powered repeater. The operator must remain on duty through a three-second warning. Later contacts extend the 24-second hold without changing the doors. The lockdown stores the triggering order separately so unrelated reports cannot clear the locks or redirect them to new thresholds.

`lockdownTick` checks the selected interior doors again at activation. `canSecure` and `latchPowered` are shared with patrols. Keep the two-lock budget, lead route, occupancy checks and interior connectivity test. The door’s `secured` field references either a guard report or the lockdown. Cutting local power releases affected locks until a new assignment. Taking Security offline ends the lockdown. The map and replay distinguish warnings from latched doors.

`facilityBusy` suspends breaks, handovers and inspections. Workers in powered rooms leave their totes to shelter without receiving the player’s position. Threats, escorts and commands take precedence. Truck dispatch pauses at warning time. Active lockdown recalls inbound and parked trucks through normal braking, cover release and pedestrian checks. A blocked departure still waits. The hub and range clear lockdown state.

Run `python tests/vehicles.py` for Phase 5B, Step 56. All four missions share two marked lanes in the South Yard. The first truck starts backing in at six seconds. Each visit includes a 16-second stop, a short warning before departure and a 12-second gap after clearing the yard. A blocked lane delays the schedule. One truck runs at a time. There is no cargo exchange with indoor freight workers.

`trafficStep` checks the leading bumper against people, vault paths and obstacles. The truck can cross `yardBoundary` at the painted thresholds. Keep that collision boundary intact for pedestrians. The two parts in `solid` move together and use separate cab and box heights. Navigation checks `truckBlocks` without rebuilding the grid. The whole truck serves as one cover surface while parked. Release cover before departure and remove both parts on exit. Keep the two vehicle audio loops on the world bus and interpolate replay positions only within a single trip.

Run `python tests/maintenance.py` for Phase 5B, Step 55. Paper Trail’s 18 freight workers double as local maintenance staff. After 6.5 seconds, `offerMaintenance` can assign the nearest free worker in an affected room if no guard is still servicing this outage. Keep the guard visit in `job.guard` and the active worker in `job.technician`. A living guard whose service still references this job takes priority. A worker with a tote in hand, a threat, an order or an escort cannot accept.

`maintenanceStep` uses local civilian routes at the lift and `serviceWalk` to reach a remote breaker and return. Workers spend 1.5 seconds checking their lift when the tote is docked there, then approach within 32 units of the panel for a 1.8-second check. Loss of visibility or an occupied deck interrupts progress. Restoring power elsewhere cancels the visit. `endMaintenance` also releases the assignment on danger, orders, casualty, route failure or a timeout of 22 seconds plus travel allowance. Allow three seconds before reassignment. A destroyed panel ends the investigation once inspected and stays broken. Replay uses the recorded `liftCheck` and `panelCheck` tasks for the M marker.

Run `python tests/machinery.py` and `python tests/freight.py` for Phase 5B, Step 54. Each Paper Trail route has two recessed lifts and a single tote. `job.lift` belongs to the current pad in `job.bin`. A negative age staggers startup or gives the worker 0.65 seconds to withdraw their hands. Call `liftStep(dt)` after `powerStep(dt)` on the mission clock, independently of worker AI. This allows an unattended transfer to finish after the worker takes cover or leaves.

Each 2.8-second stroke uses the local breaker. A person within 12 units of the hatch center pauses it. Neither condition adds an obstacle. `liftPose` drives platform depth, shutters and the returning cargo. Only the completed return changes `job.loaded` and records an unload. Before the pickup midpoint, a power cut cancels the reach. Workers can always put a tote down or recover one abandoned off the deck.

`liftRunning` gates both the moving amber strip and the lift contribution to `machineField`. The existing stereo machinery loop, local hearing costs and quiet sound attenuation all use that field. Check the lift in Dispatch away from the ventilation fans to isolate its contribution. The existing fans and pumps retain their own electrical dependencies.

Run `python tests/freight.py` for Phase 5B, Step 53. Paper Trail assigns the 18 ordinary workers a pair of floor markings each in `freightRuns`. Each point gives the standing cell and facing in quarter turns. Keep the tote 17 units ahead of the worker and clear of door swings and objective sites. The Receiving run crosses into Sorting. The other runs stay local.

`freightStep` keeps the civilian task at `work` and reuses `workerPath` with an exact destination. A partial path cannot count as a delivery. A transfer takes 1.2 seconds and changes hands at the midpoint. Keep the current pad through the second half. `leaveFreight` interrupts handling on alarm, accepted orders and death. Keep `freightJobs` alive through evacuation so abandoned totes stay on the floor. Never add them to `solid`. Reset clears the jobs. Replay worker field 7 records 0 for free hands, 1 for an empty tote or 2 for a loaded tote.

Run `python tests/shifts.py` for Phase 5B, Step 52. `staffPosts` queues Security and the two reserves in `security.rota`. Starting at the scheduled handover time (normally 90 seconds), `offerShift` can send a patroller from a confirmed checkpoint to the first available post. The supervisor keeps inspection duty. Breaks and shifts cannot overlap. The scheduler favors nearby patrollers for ten seconds. A completed handover moves the new incumbent to the back of the queue and allows another shift after 48 seconds. A cancelled change can retry after 12 seconds.

`shiftDuty` uses the interior navigation mesh to reach a free spot beside the incumbent. Keep `shiftTick` after guard decisions and radio delivery so emergencies can preempt the exchange. Both guards need 1.2 seconds of continuous face-to-face contact. The outgoing operator keeps the monitor until the replacement is in range. The assignment includes the post or patrol, recorded map marker, timetable and roll call. Redirect any supervisor visit to the new owner. Keep personal equipment, injuries and observations with each guard.

`resumeRound` plans around the replacement before leaving the post. Use the actual planned walk to set the next reporting deadline. An interrupted approach leaves the old assignment intact. A casualty must still become overdue. Replay records each exchange without tracking later movements.

Run `python tests/inspections.py` for Phase 5B, Step 51. `staffPosts` assigns the most experienced patroller in the west terminal to `security.inspector`. A normal checkpoint check-in can start a tour at the scheduled time (normally 31 seconds) or later, with 85 seconds between starts. A scheduled break takes priority. `inspectionLeg` picks a stand-off point near a fixed reserve post or a planned checkpoint copied into `roll.next` at check-in. Inspectors favor different sites on successive tours. Preserve the original patrol index so `release` can resume the route.

`inspectDuty` verifies arrival, facing, sight and smoke transmission. Allow 0.6 seconds to verify staffing or 1.6 seconds to see a gap. The supervisor checks relief and dispatch authorizations and waits for a patrol deadline before starting a 1.2-second radio call. The desk checks for a newer report or an existing welfare dispatch. Keep coverage reports separate from combat orders and Ghost. An unavailable desk prevents dispatch. The supervisor searches locally if the desk is staffed but nobody is free. Active relief and the return windows of 45 seconds after relief and 65 seconds after dispatch excuse reserve absences. Physical return clears the allowance early.

Run `python tests/relief.py` for Phase 5B, Step 50. `staffPosts` sets the 35 patrols’ first break times 32 seconds apart, starting at the scheduled break time (normally 36 seconds). `offerBreak` runs on a physical checkpoint report. It needs two available reserves and a staffed desk. It picks a nearby rest point in the same room and checks an interior route to a separate handoff point. One reserve remains available for dispatch. The operator stays on the desk.

`reliefTick` checks both handoffs and bounds the time for each walk. `reliefDuty` uses the usual pathfinding, doors and collision rules. The 12 seconds of rest start at arrival. The next break becomes eligible after four minutes or after 24 seconds if interrupted. `changeTask` clears `rotating` so an investigation or combat assignment takes priority. `finishBreak` only redirects actors still on relief duty and restores the patrol’s deadline without changing its recorded position. A downed patroller must still be eligible for a welfare check. Keep replay positions copied and clear `relief` even on a hub reset.

Run `python tests/rounds.py` for Phase 5B, Step 49. After `postOperator`, `staffPosts` keeps two reserves and schedules 35 patrols on mission time. Each guard’s `round` stores pace, departure, expected arrival and next check. The guard’s `index` identifies the current stop or unfinished destination in `loop`. `patrolLeg` checks path endpoints and tries the remaining stops in order. If none is reachable it waits three seconds to retry. Keep the proximity and sight checks in `atCheckpoint` because `walkRoute` also returns true at the end of a partial path. `checkpointStop` allows a minimum 1.8-second scan and a 0.7-second delay before a routine report. `release` resumes the interrupted destination. A returning operator must reach a functioning desk before check-ins resume.

Run `python tests/welfare.py` for Phase 3B, Step 23. The desk keeps each patrol’s last confirmed point in `roll.at`, starting at muster. The next deadline uses scheduled departure, estimated travel and four seconds of slack. Completed evidence and contact calls also update the caller’s fix and give 20 seconds to report. Losing the desk suspends overdue checks, cancels pending dispatches and allows at least 20 seconds on reconnection. After five seconds overdue, `dispatchPost` queues the closest available reserve with a 650 ms radio delay. Contact requests have a 12-second cooldown. A welfare check follows ordinary investigation routes and can time out. Replay snapshots retain the reported point and reserve availability. Keep routine reports separate from `report`, discovery counts and Ghost.

`tryAid` links one healthy helper to a locally observed or reported casualty. `aidStep` checks both participants, approach collision and visibility, then requires 2.4 seconds at arm’s reach. Completion restores up to 0.6 of 2 HP and improves stress and morale. A broken attempt spends no supplies. Full injury localization belongs to Phase 3C.

Run `python tests/coordination.py` for Phase 3B, Step 22. A scout entering a scan uses `requestSweep` to choose one available responder on the same order. The direct acoustic path must be under 350 units including masking. After 1.18 seconds `finishSweepCall` rechecks both guards and the destination. A successful pair reserves separate goals and shares completed spots within earshot. Individual `checked` histories stay private. The planner checks the highest scoring far position and skips the handoff if the route is unsuitable.

`speakGuard` uses the existing world mixer. Fourteen embedded mono PCM clips at 16 kHz use FFmpeg Flite voices rms and awb, filtered and compressed offline. The voice cutoff is 740 units. Playback has no effect on AI decisions. Keep audio additions in the existing bank so the draft stays small.

Run `python tests/radio.py` for Phase 3B, Step 21. `transmit` snapshots the sender and observation. It selects up to five recipients for contact, three for CCTV and two for evidence. Direct calls require less than 360 units from the sender and under 440 units of acoustic travel. CCTV always uses the powered Security repeater. `deliverRadio` checks the link and recipient again, rejects outdated information, and stores per-guard receipts. Silence, pause and volume settings do not control delivery.

Only guards with the same order participate in `assignTeam`. Read the receiving guard’s order when replanning. A new global report cannot replace an isolated guard’s memory. Unrefreshed orders expire after 17 seconds outside visual contact. Physical sounds and the Open Channel objective signal retain their own propagation. The fixed handset thresholds approximate indoor reception. Replay links use recorded endpoints and counters count recipient attempts, including skipped stale messages.

Run `python tests/search.py` for Phase 3A, Step 20. Each guard owns a bounded `checked` list. `rememberSweep` requires arrival near the goal, a completed scan and at least one second of useful visibility. `searchArea` filters nearby checked positions, and `reopenSearch` allows fresh evidence to override a previous check. Snapshots use simulation time and never follow moving actors.

`inspectScene` checks living wounded guards separately from bodies. The wound notice is distinct from the body's report flag. Each witness reacts once to the wound, even if a call is interrupted and retried. A completed evidence call carries the observed location and a lead to `duties`. Wounded guards cannot be assigned to respond to their own injury. `investigateLead` chooses stand-off positions. Follow-up checks favor the last camera angle or room approaches. Combat reports retain priority. Medical assistance and treatment remain later steps.

Run `python tests/morale.py` for Phase 3A, Step 19. `falter` depletes morale independently of immediate stress. `moraleStep` requires a recent personal sighting to start panic. It interrupts calls, clears duties and copies the last confirmed position. `withdrawal` searches at most 460 same-room navigation cells and favors cover. `crisisStep` resolves surrender, withdrawal or regrouping. A blocked guard without a visible threat can regroup in place. The guard scans before resuming patrol.

`available` excludes guards in crisis from new responses. Surrendered guards retain HP and remain hittable. Their primary kit becomes recoverable as their hands rise. Use `cleared` for counts, preserve the animation delay in `tickOps`, and keep surrendered guards separate from searchable bodies. The replay records crisis states and marks living surrenders. The debrief counts those still alive. Restraints and commands remain Phase 5 work.

Run `python tests/traits.py` for Phase 3A, Step 18. `prepareGuards` shuffles three independent sets of ranks per deployment. Guard traits stay fixed until reset. `reactionDelay` runs after visual confirmation. Experience affects flinch, tracking and settling time. Confidence and experience buffer stress. Aggression influences `wantsCover`, the interval between volleys and time spent behind cover. Existing difficulty, friendly-fire checks and weapon burst limits still apply.

`pressureGuard` feeds the immediate flinch and slower `addStress` response. Near misses share the existing projectile group check. A fresh sighting and a nearby flash can also add stress. `recoverStress` runs on simulation time. Hesitation breaks aim and temporarily disqualifies a guard from supporting a push. It has a cooldown and leaves movement and confirmed radio calls available. Keep these responses independent of guard memory and squad reports. The matched tests override traits and timing jitter only inside the test page.

Run `python tests/stealth.py` for Phase 2C, Step 17. `visualClarity` checks a height-aware ray and samples the wall-clipped smoke plume. `visualContrast` combines motion, crouch and actual lighting for both guards and CCTV. Cameras use the clearest active feed. Evidence checks also account for smoke, distance, light and patrol beams.

Each guard retains one observed position per clue type. `noteClue` stores copies, including the receiving grille for duct sounds. `attention` fades with time and distance within the room. Sound lasts three seconds, a lost glimpse four and evidence nine. Together they can raise recognition speed by up to 85% while the player is visible. Keep those estimates separate from confirmed visual contact, guard tasks and shared radio reports. The outage tests isolate visual recognition before a patrol beam reaches the player, then check the beam separately.

Run `python tests/hearing.py` for Phase 2B, Step 16. `exposeEars` adds a bounded dose per listener for shots, kicks and flashes. A height-aware ray checks obstructions. `hearingStep` recovers on simulation time even when muted. The world low-pass filter leaves UI and music alone. Guard hearing adds a temporary distance penalty in `acousticField.path` alongside machinery masking. Radio reports bypass that penalty.

Two looping mono buffers in `alertLoop` synthesize squelch and PA chimes without touching gameplay randomness. Shared reports raise radio activity. Confirmed contact or a camera alarm can raise the PA with local and Security power intact. The loops convey facility state and have no AI side effects. Recheck `tests/ventilation.py` when changing the mix or hearing costs.

Run `python tests/ventilation.py` for Phase 2B, Step 15. Six bidirectional pairs in `ducts` link sound only. `ductPath` accepts one hop with less than 410 units of combined travel outside the duct. `ventMix` adds a delayed bandpass signal panned from the local opening. `acousticField(origin).path(listener, radius)` compares the duct and door routes, then adds local masking. Keep the callable field for ordinary report distances. Footsteps and impacts lead guards to the strongest route. A shot audible only via a duct gives a local clue. Muting audio has no effect on AI.

`machineField` combines nearby powered plant props and grille fans in the listener's room. It controls the machinery loop, quiet world sounds and guard hearing. Standby increases generator noise over four seconds. Emergency lamps do not restore local machinery. Check V1 with the Dispatch breaker off, then compare powered and unpowered footsteps near the pumps. Human headphone tuning is still pending.

Run `python tests/acoustics.py` for Phase 2B, Step 14. `pools` defines patches of shallow water. `poolPath` and `poolAt` share the same ellipses. `footContact` transforms the landing boot into world space. Water keeps the base surface sound and adds a splash. Gear noise follows pace, equipment mass and gait sway. `caseSample` caches four synthesized variations per sound. `hearStep` receives a single combined noise event for the player's landing, even with muted audio. The existing portal costs determine which guards notice it.

`earlyReturns` mirrors the source across nearby faces, checks both path segments and selects up to two strong, spatially distinct returns. `reflections` applies the extra delay, material filter, attenuation and listener-relative pan. This is a first-reflection approximation sampled at sound onset. Direct voices keep tracking the listener. Guards use their existing hearing model independently of the Web Audio mix. Test the South Yard approach to Receiving with the door open and closed.

Run `python tests/shadows.py` for Phase 2, Step 13. `shadowActors` builds a visible roster once per scene. `castShadows` checks each source separately and excludes its owner. `cutSilhouette` projects the boots, stance, lean, helmet and weapon into the current floor light clip. Apply each silhouette as a separate subtraction so intersecting shadows stay dark. Save and restore the clip per source to preserve illumination from other lights. `lightFloor` also passes projected guard positions on the weapon origin to `lightFace` for walls and doors. The night vision pass follows lighting.

These are approximate silhouettes of living actors. Floor projections cover weapon and helmet lights, mains and standby lamps, and exterior fixtures. Wall projections use the player beam. These masks affect rendering only. AI line of sight, detection and exposure continue to use the simulation's own queries.

Run `python tests/night_vision.py` for Phase 2, Step 12. Equipment index 4 uses the existing equipment binding and saved kit format. Its one unit stays in the carried mass calculation. `issueKit` resets goggles and glare. Lowering the goggles switches the lamp off and raising them leaves the lamp alone. They are mission-only.

`visualDarkness` and `intensify` affect rendering, leaving `darkness`, guard perception and visibility checks intact. The phosphor pass runs before reticle and UI drawing. `exposureStep` combines ambient light, local fixtures, facing guard beams and the player's light. Guard beams already include falloff. `lightFacing` uses infinite range for those beams to avoid a second distance penalty. Muzzle exposure is applied once per cartridge. Reduced Motion removes this impulse and halves the glare overlay.

Run `python tests/outages.py` for Phase 2, Step 11. `powerStep` advances a shared four-second standby startup on simulation time. Breaker G1 in Generator (zone 4) controls its supply. Removing demand or isolating the generator stops it. `emergencyLamp` selects the first surviving lamp in each affected room. Its amber pool accompanies a room-wide darkness value of 0.68. `powered` continues to represent mains supply for cameras and lock controls. Only intact switched panels can be reset.

Each outage can dispatch one guard. `dispatchOutage` checks affected rooms and the service room for an available guard after 1.25 seconds. A witness knows the panel location. Other guards still use ordinary hearing and evidence checks. `checkBreaker` requires a clear approach within 40 world units, facing the panel and a 1.3-second inspection. Stun resets progress, a task change cancels service, and route failure or a timeout leaves the circuit down. An interrupted guard visit can leave the job to a Paper Trail worker. Both roles check for dense smoke and occupied lifts before a reset. Destroyed panels can still trigger the normal evidence report.

Run `python tests/lighting.py` for Phase 2, Step 10. `lightingStep` ramps guard lamps, updates visual adaptation and samples illumination at the operator. A lit player is easier for any observer with a clear sightline to recognize. No position is broadcast by the light itself. `beamIntensity` and `beamPath` use the same horizontal reach, angle, guard posture, smoke and door geometry. Guard vision also checks the slope to the target. `patrolLights` masks beams to the player's visible floor and clips each beam against visible actors. Light under a door is a visual cue only.

Intact panels use `off` for reversible power loss and `broken` for permanent damage. The interact binding prioritizes objectives, the console and nearby doors. Restoring power does not repair damage, reassign a camera operator or undo a console shutdown. Mission reset clears both flags and adaptation. The lighting tests sample canvas pixels through changing door angles and verify perception, cover, smoke, camera connectivity and resets.

Run `python tests/integration.py` for Step 9. It exercises the armory, walking across the range threshold, resetting targets, course restart, deployment, turning while crouched, sidearm draw, pause, replay and hub return in one session. The casing grid uses 128-unit cells with padded bounds and the full swing of each door. Replace `solid` on layout changes or call `indexCaseWorld()` if editing bounds in place. The narrow collision tests still use live door angles and cover heights.

For Step 66, run `python tests/cross_system.py` on the packed game. The guard searches share a synchronous FIFO and parent array. Never nest these searches or hold their scratch storage across updates. The flank bounds depend on a maximum 20-unit move per axis, a 73-step limit and a minimum cost of 17 per step. Keep the independent traversal in the test in sync with intended rule changes. Doors keep fixed portal centres even while their leaves move. Trucks enter after the static casing index can be built, so check the current truck parts every tick.

Use `python tests/firefight.py --compare /path/to/release.html --runs 3` on an idle machine. It compares sampled simulation state before alternating the two builds for timing. See [Step 66](docs/step66.md) for reproduction steps and the expanded port measurements. The historical Step 9 numbers below used a smaller map.

Run `python tests/firefight.py` on an idle machine for a warm-up and four seeded 12-second firefights at 120 Hz. Add `--profile` separately to sample Chromium CPU hotspots. The test raises player health to keep each encounter running. It measures elapsed simulation time without rendering or audio. Compare repeated runs on the same machine. Timings vary with scheduling and garbage collection.

| Median of three runs in ms | Step 8 | Step 9 |
| --- | ---: | ---: |
| Paper Trail | 455.7 | 385.4 |
| Short Fuse | 355.1 | 270.0 |
| Open Channel | 330.0 | 270.5 |
| Last Watch | 342.3 | 272.1 |
| Combined run | 1494.6 | 1250.4 |

The combined figure takes the median of the three run totals. Shot counts and ending player health matched for each mission. Individual batches can still spike, including a 37.2 ms 95th percentile for 24 ticks in a separate Short Fuse run.

Run `python tests/ballistics.py` for Step 8. Seven-slot kits default to Standard primary ammunition. Sidearms and guards use Standard. `softCover` excludes the Security desk and sealed doors. `strikeCover` accounts for path length and material. Desks retain a low base. Timber panels leave the collision and render lists on collapse. `refreshPanelRoute` updates local navigation and sound paths on collapse and reset. Run `python tests/partitions.py` for both directions through all eight openings. `rebound` reflects the velocity at the entry face once, reduces energy and restarts the tracer at contact. Training skips rebounds.

Run `python tests/bodies.py` for Step 7. `nearbyBody` checks reach and clearance. `bodyStep` handles search timing and rewards. `pullBody` moves the original guard with a short tether and collision checks. `inspectScene` sees the current location, while `beginCall` snapshots the sighting. Patrol post markers use the guard’s fixed home position.

Run `python tests/secure_routes.py` for patrol traffic and dynamic locks. `closeBehind` checks crossing direction and occupancy before using the regular hinge animation. `assignLock` sends at most two supporting guards to reachable interior latches. `canSecure` checks connectivity at selection and again before locking. `releaseLocks` tracks report and circuit state independently of the mission’s original restrictions. Live maps use current door access, while the briefing retains the initial plan.

Run `python tests/door_guards.py` for contested doors. `contestDoor` selects a nearby observer or a guard with recent evidence across the panel. `respondAtDoor` handles approach, contact and withdrawal while preserving the guard’s underlying task. `doorHeld` requires physical contact before resistance starts. The player sees the prompt after encountering resistance. Check both hinge orientations and the kick response when changing animation timing.

Run `python tests/door_push.py` for player contact, hinge clearance, coasting, obstructions and grip recovery. `pressDoor` reads attempted movement before collision. `coastDoor` advances the swing with friction and checks actors and vaults. An H grip takes back control and cancels momentum. Guard navigation waits for the swing to settle.

Run `python tests/probe.py` for Phase 4B, Step 35. The Probe uses equipment index 7 and the existing Interact wheel. `startProbe` anchors the lens just beyond the leaf. `probeStep` handles insertion, local noise and cancellation. `probeFootprint` extends the main visibility mask with low rays from the lens. `probeSees` checks cover, light and smoke before rendering guards with their usual models and shadows. Only the inspected leaf fades and drops out of the guard clipping mask. `frameAim` eases the camera toward the lens direction. Keep this visual reveal separate from aiming, collision and guard perception.

Run `python tests/lockpicks.py` for Phase 4B, Step 34. Equipment index 6 is a reusable belt kit. Mechanical mission locks use `access === 'lock'` without a security assignment. Powered locks carry `secured` and `lockGate`. Keep their release logic separate. Picking shares latch reach and side checks with wedges. Only completion clears local access. Both intermediate clicks and the final latch use local hearing. Recheck ordinary door controls, guard locks, wedges and the wheel after changes.

Run `python tests/wedges.py` for Phase 4B, Step 33. Wedges use equipment index 5. The hold uses the existing equipment binding. `wedgeProblem` validates the closed leaf, side, reach and line of sight. `wedgeStep` commits one charge only on completion. During recovery, `wedgeLifted` moves weight onto the operator while the door stays blocked until completion. Cancellation restores the previous state. The door owns the wedge independently of powered locks. A kick, destruction or mission reset clears it.

Each wedge remembers which guards have tried it. Route and flank planning pass the guard into `blocked` so an unfamiliar stop does not give away the player. An individual guard can reroute but cannot remove a wedge. The live map shows W. Mission planning omits placed equipment.

Run `python tests/interactions.py` for aiming during wheel and shortcut door swings. The support hand reaches for the handle while `blocksAim` lets manual swings retain the normal weapon pose, reticle, light and lean. Firing releases the handle before the shot.

Run `python tests/doors.py` for controlled swings at Receiving and West Transfer. `gripDoor`, `easeDoor` and `releaseDoor` share `orient` and `doorObstructed` with normal door interactions. Use the signed `d.turn` for geometry and sound. A stationary partial door keeps `d.open` false so guards can finish opening it. During normal automatic swings `d.open` represents the target state.

Run `python tests/vault.py` for the South Yard crate, Dispatch desk, landing sounds, blocked paths and control migration. `vaultPlan` selects the obstacle. `beginVault` checks clearance before releasing cover. During `advanceVault`, moving doors and guards respect the reserved path. The hub and training areas keep their existing boundaries.

Run `python tests/support.py` for ledge and corner contact, both shoulders, interruptions and a matched pair of 18-shot groups at the range. `supportContact` checks the actual fore-end position against a surface, including individual crates on a shared ledge. `supportStep` blends the support hand pose and stability bonus. Keep `weaponOrigin` independent of the hand adjustment. Support changes sway and recoil only.

Run `python tests/corners.py` for outside and inside turns, low cover, blocked routes, cancellation, both shoulders and a remapped two-corner South Yard route. `connectedCorner` selects a perpendicular face of the same cover class. `startCorner` checks the route. `advanceCorner` waits for the lean to retract, rechecks collision at every step and transfers attachment. The original strafe input is ignored for detachment until it changes.

Run `python tests/movement.py` to check movement in Paper Trail, the hub, practice lanes and Breakwater. `movePlayer` integrates world velocity and removes blocked components. `slideCover` uses intended direction for attachment and release. Keep footfalls and sway driven by actual travel. The visual weight shift moves the hips, vest and shoulders independently of the firing ray. The test simulates frame intervals and does not measure rendering performance.

Run `python tests/smoke.py` for equipment input, smoke, CCTV, hearing, ballistics, replay and resets. `throwPlan` sets the same landing point for the guide and initial flight. Canisters stop at the first obstacle, including low cover. `tickSmoke` rebuilds a radial footprint at shoulder height as doors move. `smokeLimit` integrates density along optical paths. Keep physical ray tests independent of smoke. The footprint approximates spread with straight rays and does not simulate airflow around corners.

Run `python tests/awareness.py` for distant recognition, lost contact, radio interruptions, visual evidence and replay. `recognize` uses the existing line of sight and adjusts recognition time for movement, posture, difficulty and darkness. `inspectScene` staggers checks for fallen guards and damaged fixtures. `radioTick` resolves transmissions after guards update. Keep Ghost tied to confirmed sightings and CCTV alarms. Local hearing and evidence searches can happen without a sighting. The debrief counts guard transmissions separately from CCTV.

Run `python tests/environment.py` for penetration across simulation steps, window sightlines, door and crate damage, guard hearing, lighting, surveillance and resets. `installFixtures` builds the room circuits after layout selection. `fixtureAim` assists elevation during focus. `ray` checks both faces of a door window and reports slab thickness. `strikeCover` charges the projectile once per object. A destroyed door leaves the solid list while a collapsed crate keeps its footprint for navigation. Breakable panes use the door hinge frame for both rendering and collision. Training skips mission fixtures and damage.

Run `python tests/casings.py` to check ejection, moving door contacts, impacts between cases, boot interactions, settling, pump and revolver timing, and rendered sound. The simulation retains up to 144 cases and fragments combined, recycling settled ones first. Movement and impacts use the spatial audio mixer. Resetting the drill clears the floor.

Run `python tests/audio.py` for movement inputs, local hearing, door and low-cover acoustics, reload cues and stereo rendering at 44.1, 48 and 96 kHz. Run `python tests/models.py` for arm layering on both operators and guards.

Run `python tests/missions.py` with Python Playwright and Chromium to check 80 deployments on the packed build, including indoor routes, objectives, extraction, camera alerts and access controls.

1. **Cold start.** Open the preview, enter the hub, open the mission table, choose Paper Trail and Receiving, then deploy with the saved kit. Confirm title artwork, input, timer, movement, firing, sound and reload. Pause with P, resume and exit pointer lock. Check focus loss never leaves firing stuck.
2. **Doorway.** At the south Receiving entrance near (1600, 1960), keep the door shut. Verify light, sight and rounds stop. Open it, move to the right jamb around (1652, 1998), face roughly north and lean left with Q. Compare standing, crouched and focus peeks. Repeat from the opposite side with E. A physical door leaf may still obstruct a sightline.
3. **Desk.** In Dispatch use the desk spanning x=1000–1172 and y=578–644. The historical test placed the player at (1100, 661), facing north, with a guard at (1100, 455). Standing should allow sight and fire. Attach with Space, duck and verify protection. Hold right mouse to rise, release to hide. Repeat behind a crate near (1415, 1834). Scripted fixtures are useful because patrols vary.
4. **Squad.** Try a quiet opening, then compare a kick, unsuppressed shot and decoy in fresh runs. Watch the replay. Look for a mix of investigation, held lanes and alternate approaches where routes exist. Test several seeds or runs before judging behavior.
5. **Objectives.** Extract the case, test both charge orders and a timeout, leave and return to the relay zone, then clear the final operation. Verify replay, retry with current kit, replan and a browser refresh after a win. Check records on two difficulties.
6. **Release.** Confirm the intended pack is committed and the draft is absent. After Pages completes, open the live URL in a fresh tab and repeat the basic deployment check. Do not report a live pass based solely on a successful build.

## What to report at the next handoff

Update [ROADMAP.md](ROADMAP.md) with the branch and commit, changed behavior, tests actually run, failures or unverified assumptions, preview or pull request link, and whether Pages changed. Keep proposed work distinct from implemented behavior. Leave a specific next action so a new cloud workspace can resume without the original chat or PC.
