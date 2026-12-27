# Night Shift

[Play Dock 09](https://0-ev3n0dd.github.io/night-shift/) · [Roadmap](ROADMAP.md) · [Development handoff](HANDOFF.md)

The game runs from `index.html` with embedded audio and artwork. GitHub Pages publishes the root of `main`. Use a separate branch for changes until you are ready to publish.

[Desktop playtest and build instructions](desktop/README.md) · [Current mission balance](docs/step121/README.md) · [Character comparison](docs/step100.md)

[Paper Trail evidence routes and playtest](docs/step154/README.md) · [Phase 12 comparison](docs/step154/paper.csv) · [Campaign field guide](docs/step158/README.md)

[Four mission branches and matched replays](docs/step145/README.md) · [Release PR](https://github.com/0-ev3n0dd/night-shift/pull/109)

[Short Fuse vertical slice](docs/step140/README.md) · [52 matched routes](docs/step140/README.md#scripted-routes)

[Paper Trail vertical slice](docs/step133/README.md) · [50-run comparison](docs/step133/paper.csv) · [Original assessment](docs/step63/README.md)

[Operator profiles, career rules and the armory](docs/step115.md) · [Finch, Prism and hearing protection](docs/step118.md)

[The Salvage List](docs/step119.md) links the four career deployments. [Field contracts](docs/step120.md) offer separate jobs and optional bonuses.

## Operator backups

Choose **Operators → Manage Operator** to export the active operator as a JSON file. Back up before moving between browsers or the desktop build. Each stores its own progress locally.

To transfer a career, activate Operator 02 or 03 on the destination first. Choose **Import backup**, compare the two records and confirm the destination. Operator 01 accepts unrestricted files only. A backup includes mission records, campaign and contract progress, injuries, purchases, uniforms and loadouts. Bindings, accessibility settings and range leaderboards stay on each device. Finish a mission before transferring. Live action and replays are temporary.

![Restore preview for an independent career](docs/step123.png)

**Reset operator** takes you to the same review screen. Escape cancels a preview. Undo is available until you leave save management. Keep a downloaded copy for longer-term recovery.

## Display performance

Keep **Render scale** at 100% for the sharpest image. If the game slows down in night vision or firefights, try 85% or 75% in Settings. This also softens text and the HUD. See [performance results](docs/step124.md).

## Accessibility

In **Settings**, choose hold or toggle for focus aim. The setting follows your assigned focus button. Pausing, changing weapons and opening the map drop focus. Hold remains the default.

![Settings and reticle preview](docs/step122.png)

Choose red, cyan, yellow or white and a reticle size of 100%, 125% or 150%. Larger strokes leave the accuracy gap unchanged. Customized reticles add a box on the hold-fire warning. Reduced motion and objective markers are independent.

**Guard captions** summarize nearby calls, with a left or right arrow when the sound is clearly off center. They work while muted. Walls, machinery, hearing impairment and ventilation affect which calls get through. The strip shows one call at a time and clears on pause. These captions cover guard speech only.

## Dock 09 port map

The west terminal occupies the northwest corner of a continuous 12,000 × 6,800 site. Cross the freight yards to reach the bonded warehouse, labs, motor pool, cold chain, refinery, shipyard and export terminal. Three guard shacks cover the inner roads. The nine yellow deployment markers are starting positions. Other exterior doors also work.

**Marine Rescue** sits between Gate 01 and Impound on the west edge. Triage and VHF Control connect to a Dive Bay with a powered equipment lift. Look for its breaker at South Grid. The annex can hold objectives and a captive, and two guards start their rounds here.

[View the in-game map at full resolution](docs/dock09.png)

The overview shows facility names, orange objectives and a blue side assignment. Zoom in for individual room names. Scroll over the [deployment map](docs/step88.png) to zoom toward a building. Pick an offscreen entry from the list or press its number to bring it into view at the same zoom. During a mission, hold **Tab** and scroll to zoom. Move the mouse to pan the enlarged map. Release **Tab** to return to the operator. The simulation keeps running.

### Find a breaker

Zoom in on the tactical map and match the code under a room to a gold electrical room. **E2** controls all five rooms of Warehouse B. **D1** cuts Security and Lockers together. Approach the labeled switch and tap **F** to operate it. The prompt names the loads before you switch.

| Bank | Location | Main loads |
| --- | --- | --- |
| G1–G3 | Generator | Standby supply, Admin, Dispatch, Cold Store and Pump Room |
| D1–D5 | Dock Power | Security, central and southern terminal rooms, Gate 01 |
| E1–E5 | East Power | Bonded, Customs, Warehouse B, Rail Depot, Fabrication, Gates 02 and 03 |
| N1–N6 | North Grid | Labs, Distribution and Port Authority |
| S1–S5 | South Grid | Impound, Cold Chain and Refinery |
| Q1–Q6 | Quay Grid | Motor Pool, Shipyard and Export Terminal |

## One interaction control

**Tap F** to use the action on the card. **Hold F** for 0.28 seconds when several actions are available. Point, scroll or use unbound Up and Down arrows, then **release F** to use the highlighted action. Right-click or press Escape to cancel. The game keeps running while you choose.

The wheel remembers your last confirmed choice for each context in this browser. If it is unavailable, the card shows a fallback. Your choice returns when it becomes available again. Changing the Interact or Focus binding also changes the wheel controls.

- At a door, the wheel surrounds the handle. Choose a door action or use the equipped tool. Tap F again to stop easing. Hold **Sprint** and tap **Interact** (default **Shift + F**) to kick a closed door even from a standstill. This leaves your saved choice intact. Barricades still require a detour.
- At a fallen guard, choose Search, Drag or a recovery action. Tap F again to stop a drag started from the wheel.
- At the security console, choose Feeds to watch and tap F to exit. Choose Cut to disable security.
- Away from objects, hold F for equipment, inspection, shoulder changes and reload options.
- In free practice, hold F to choose a drill, reset targets or open the armory.

When there is only one option, follow the card directly. Keep holding F for timed actions such as extraction when prompted.

The direct shortcuts below remain available. No new binding is required.

## Customize controls

Open **Settings → Keybindings** from the main menu or while paused. Select an action, then press a key or mouse button. Escape cancels. An input already in use swaps the two actions. Changes save automatically in this browser. **Restore Defaults** resets only the bindings.

Use the arrow keys and Enter to navigate the editor. Menu and replay shortcuts stay fixed. The controls below are the defaults.

## Operations deck

Choose **Enter Hub**. Walk with WASD, turn with the mouse or arrow keys, and hold Tab for the floor plan. Press F at the central mission table, the armory on the left, or the shooting range on the right. The armory saves your kit in this browser.

Walk north through the striped doorway in the right wing to practice. Walk back out to return to the hub. X swaps weapons and R reloads anywhere on the deck. Press F at the range entrance for the timed **Breakwater** course and leaderboards. Scroll to change practice drills, tap F to reset practice and press P to pause. [The handoff](HANDOFF.md#what-is-playable) explains cover practice, course scoring and local leaderboards.

### Saved loadouts

Open the armory in the hub or from the free practice wheel. Click a preset or press **1–4** while the armory is open. Your existing kit starts in **01**. Choose **+ Copy Kit** to fill an empty slot with the current preview. Each preset stores both weapons, muzzle, sight, grip, uniform, armor, equipment, primary ammunition and which pockets to fill.

- Hover over a uniform, armor or equipment choice to preview it on the operator. Select **Ranger**, **Slate**, **Sand** or **Night** in the Uniform row. These colors are cosmetic. The harness, patrol carrier and heavy plates reflect your armor choice.
- Use the arrow keys or click an option to edit. A gold dot marks a changed preset. Switching slots keeps your pending edits.
- **Save & Equip** or **Enter** saves all edited slots and equips the highlighted one for training and future deployments.
- **Cancel** or **Escape** discards all edits from this visit. In free practice your previous weapon and remaining ammunition stay intact.

Presets live in the current browser profile. If storage is unavailable, they last for this session. Items recovered in the field stay in that mission.

### Interactive workbench

In the armory, select a primary weapon. Click a dot on the weapon or its **Sight**, **Muzzle** or **Grip** label to cycle fittings. You can also use the arrow keys to edit the corresponding row. Sidearm fittings are fixed.

Look for the scope rings, reflex window, muzzle ports and grip texture in the side view. After equipping the weapon, hold the inventory key to inspect the same fittings in hand.

Hover over an option in the list to preview the model, load balance and weight difference in grams. Sight previews show magnification and the time to reach 90% focus. Grip previews show sway and recovery. Click to fit the part to the current preset. Moving away ends a hover preview, and saving ignores any part you only hovered over.

### Packing the vest and belt

Click any of the three vest pouches or two belt pouches below the weapon to leave it empty. Click the **+** in an empty pouch to refill it. Hovering shows how many rounds and grams would change. The totals above the pouches count spares only. Both weapons start loaded.

- Each vest pouch holds one primary magazine or six Forge shells. Magazine bands are teal for Standard, gold for Barrier and coral for Frangible.
- Each belt pouch holds one P-17 or Finch magazine, or six Rook rounds. Click the utility item to cycle equipment. Night vision mounts on the helmet.
- Empty pouches save weight and can take compatible recovered ammunition. Leave at least one spare for a weapon you plan to reload in practice.

**Save & Equip** saves the arrangement with the preset. **Cancel** discards the edits across all presets. Existing presets start with all five ammo pouches filled.

## Reading the HUD

The lower left shows HP beside a cross and armor beside a blue shield. The thin blue strip tracks the fraction of equipped armor left. Health fills the lower part of the bar, or the entire bar with light armor. The thin stamina line appears only during recovery or exertion.

The large number beside the weapon counts loaded rounds, including the chamber. The magazine icon counts nonempty spares in pockets. The Forge shows loose shells and the Rook shows loose cartridges. Hold **I** for individual magazines, the chamber and injury details.

## Managing ammunition

You start each mission with three spare primary magazines and two spare pistol magazines. The Forge carries 18 spare shells and the Rook carries 12 spare rounds instead. Training replenishes your supply.

Press **R** to insert the fullest available magazine. You keep the partial magazine and any chambered round. An MX-4 with a fresh 30-round magazine and a round already chambered shows **31**. Inspect to see each spare’s remaining rounds.

Hold **I** to inspect the weapon in your hands. In a mission, you can also hold **F** away from nearby interactions, choose **Inspect kit**, then tap **F** to finish. The operator turns the weapon to show its receiver and fittings. The weapon icon expands to show the current configuration, including the attachments on a recovered primary. Tight spaces limit the turn. The inventory stays available.

Release **I** to lower the weapon. Firing, aiming, sprinting or taking a hit interrupts the inspection. Reload and swap animations take priority while you monitor inventory. Inspection leaves the chamber, magazine and any paused reload unchanged.

The inventory shows your current load in kilograms, chamber status, spare counts, remaining equipment and dropped magazines. The three vest pockets hold primary magazines or six shells each. Two belt pockets hold pistol magazines or six revolver rounds each. A dash marks a vacant pocket. A magazine marked **0** still weighs something.

The armory shows the weight of a fresh kit. Firing, dropping magazines and spending equipment lighten your load. Recovery adds back the magazine and its remaining rounds. Weight affects sprint speed, exertion, recovery and equipment noise. Night vision stays on the helmet even when switched off.

With a detachable magazine, press **Y** to reload in 30% less time. The outgoing magazine falls to the floor with its remaining rounds. Its impact can alert nearby guards.

Press **F** within reach to recover a magazine for a compatible weapon with a free pocket, even when that weapon is holstered. At doors, objectives and stations, hold **I** and press **F** to prioritize recovery. At the range, F recovers a nearby magazine before resetting the drill. When you run out of spares in training, the next reload recycles the oldest matching drop.

Switching weapons pauses a reload. Switch back and press **R** to resume. With the magazine out, you can still fire a chambered round once. The Forge loads one shell at a time and the Rook tops up its cylinder.

## Recovering weapons

Fallen and surrendering guards leave their primary kits on the ground. Stand close with a clear path and hold **I** to compare the nearest kit with yours.

- **I + X** exchanges the whole primary kit, including its attachments, chamber, magazine and reserves. Your old kit stays on the floor. You keep your sidearm.
- **I + R** takes a compatible spare or trades your least loaded spare for a fuller one. The Forge takes only as many shells as fit. The weapon model and ammunition variant must match. Finish any paused reload before transferring spares.

Release **I** for normal swap and reload controls. Moving out of reach, taking a hit or firing interrupts the pickup. Field changes last for this mission. The next deployment uses your saved armory kit.

## Controlling bursts

Aim at the center of a plate and hold fire. The operator corrects the initial kick in both firing modes. Longer bursts spread around your aim point. Hold right mouse for a tighter group or pause between bursts to recover. The laser follows the muzzle throughout.

## Fallen guards

In a mission, **hold B** near a fallen guard and move away to drag them. Release B to drop them. Dragging costs stamina and makes noise. Toggle crouch with Ctrl for a slower, quieter pull. Use solid cover to hide a body from a patrol. A guard who has already seen it can still report where it was.

**Tap B** and wait for the search to finish. Each guard gives armor and intelligence only once. You can recover up to 10 points of damaged armor and mark another guard’s assigned post with **P** on the Tab map. The marker stays at that post when the guard moves. B still opens the range armory during practice.

## Movement and cover

Press **Z** to switch the primary weapon between shoulders. Hold focus near a corner and try the shoulder nearest the opening to expose less of your body. Drawing a sidearm preserves your primary shoulder choice. Change the key in **Settings → Keybindings**.

The operator builds speed when starting and brakes on release. Turning leaves a brief carry in the previous direction. Hold right mouse for slower steps, including in the hub. Walk into a tall wall to attach, move along it to a corner and hold focus to peek. Move away to detach. Sprinting bypasses automatic attachment.

When you sprint, you carry your weapon across your upper chest toward the support side. Longer, heavier rifles sit closer and slightly lower. Pistols stay in a compact two-handed grip. The carry angle adjusts for clearance around the stock and muzzle, and the barrel lifts near a wall. Hold focus to bring it back on target. A quick tap of Fire queues one shot until the weapon levels. Switching weapons or pausing cancels it. After a fast turn, watch the laser settle before firing. The Kite settles faster than the MX-4, and the Atlas takes the longest of the three.

To round a corner, keep moving along cover toward the edge. At a connected corner, tap **Space**. The operator pulls out of the peek, checks the path and follows the adjoining face. This works between two tall faces or two low faces. Release movement and tap Space to detach, or back away. Sprinting also breaks contact.

In a mission, face a shallow crate or desk up close and press **C** when **VAULT** appears. You can start from cover or while standing free. A blocked path keeps you in place. You cannot fire during the crossing, and guards can hear you land. You return to your previous stance on the other side.

To steady a primary weapon, stop while attached to cover and hold focus. The support hand settles on a low ledge or against a corner within reach. Movement, a reload, a shoulder change or loss of contact interrupts the bonus. Try the left crate and the outer edges of the right locker at the practice range. Sidearms stay unsupported.

Players and guards take longer strides as they pick up speed. Side steps follow the same rhythm as forward steps at a given speed. Each footfall lines up with a boot landing. Direction changes and braking shift belt pouches. The holster and slung weapon settle as you stop. Boots use the same positions for drawing and contact with loose casings.

## Stamina and kit weight

The armory previews a fresh kit. Hold **I** in the field to see the current weight on your vest, belt, primary, sidearm and helmet. **In transit** accounts for items between slots, including magazines during interrupted reloads, loose rounds in hand, a primed throw or a drawn dressing. You can watch the readout during these actions. Both weapons count even when holstered or slung.

A heavier vest or helmet adds to exertion and torso movement. A loaded belt swings and rattles more as you move. The gun in your hands turns a little more easily as you fire off its ammunition. Moving a magazine between pockets and the gun preserves the total. Dropping it lightens your kit by the weight of the magazine and its remaining rounds.

Sprinting brings up the stamina bar. Heavier kits tire faster and take longer to recover. As you tire, your sprint slows toward a jog and your breathing moves the sights. Walk to recover or stop for faster recovery. Focus helps steady the weapon while you catch your breath. Guards can hear your footsteps. The breathing cue is for you alone.

## Reading injuries

After a hit, hold **I** to see three injury bars above your health. Longer bars mean greater impairment. The most recent injury briefly lights up.

- **Arm** hits increase weapon sway and recoil. Focus and weapon support still help.
- **Torso** hits make sprints more tiring and slow recovery. Listen for strained breathing from wounded guards nearby.
- **Leg** hits slow movement, including crouched movement and sprinting.

Guards suffer the same types of impairment. An impact low on a standing guard can hit the torso when the guard crouches. The game estimates impact zones from height and lateral offset. Both arms share one bar, as do both legs.

## Stopping blood loss

Armor can briefly knock your aim off target and muffle nearby sounds. Only damage that gets through can cause bleeding. A hard hit or several hits in quick succession can start blood loss. Further wounds can speed it up. Below 35% health, injured players and guards move more slowly, reload more slowly and have more trouble aiming.

In **Armory → Equipment**, choose **Wrap ×2** (180 g each) or **Medkit ×2** (750 g each). Both use two belt slots. Hold **I** to see which slots are issued, found or empty. Tap **B** near a fallen guard to refill one empty slot with the matching supply from their unused aid packet. If both slots are full, you can return for the packet later. Guards who finished treating a teammate have already used theirs.

When **BLEEDING** appears beside HP, get to safety and stop moving. With supplies, hold **F** and release on the equipped treatment or manual pressure. Tap **F** to repeat the selected action when prompted, or tap again to cancel. If pressure is your only option, hold **F** until it finishes. Blood loss continues during treatment.

- **Hold T for 3.6 seconds** to apply pressure with any loadout. This stops bleeding and leaves your health unchanged. In training, T still cycles drills.
- **Hold G for 1 second** with a wrap to stop active bleeding. HP and existing injuries stay unchanged.
- **Hold G for 1.65 seconds** with a medkit equipped to stop bleeding and restore up to 40 HP. When you aren’t bleeding, tap G for immediate healing.
- Moving, firing, taking a hit or pausing interrupts bleeding treatment and preserves the packet. Releasing a direct shortcut early also cancels treatment.

Healing half your missing health cuts each injury in half. Guards can bleed out too. A teammate must finish first aid to stop the bleeding and restore health.

During treatment the operator slings the rifle or holsters the sidearm, then reaches for the most recent wound. Medkits show a dressing in hand. Applying pressure uses bare gloves. A quick heal spends a packet immediately. Interrupting the follow-up animation leaves both the healing and the weight change in place.

## Reading the guards

Listen for **“I need a medic!”** A wounded guard who has broken contact can request help and wait, crouched, at the reported position. A nearby handset can still reach a teammate during a repeater outage. A reply means a guard has accepted the request. They still have to reach the patient and complete first aid. The call provides the patient’s location only.

A serious injury can push an already stressed guard to break off earlier. Confident guards may keep fighting. Isolated guards facing the player at close range may surrender. A guard with an escape route can fall back to regroup.

Each shift mixes confidence, aggression and experience independently of equipment. Two guards carrying the same carbine can react differently. An experienced guard tends to steady their aim sooner. An aggressive guard may stay exposed for another burst while a cautious one heads for cover.

Close calls, hits and flash grenades build stress. A less confident guard can duck, interrupt a burst or hesitate before peeking again. A guard who stops shooting can still finish a radio call. Once incoming fire lets up, guards recover faster while sheltered.

## Morale and surrender

Near misses, injuries, flash grenades and finding a fallen teammate can shake a guard’s resolve. A guard who panics breaks off their attack and interrupts any unfinished call. Watch for **FALLING BACK** and **REGROUPING**. A retreating guard can return to the fight after reaching safety.

An isolated guard under close pressure may drop their weapon and raise both hands, especially if wounded or cornered. You need to be facing each other with a clear line of sight. There’s no extra key to press. A guard marked **SURRENDERED** stays out of combat for the rest of the mission and remains vulnerable to gunfire.

In **Last Watch**, surrendered guards count toward clearance. The map highlights the final two remaining threats. The debrief lists living surrenders, and the replay marks them with teal rings.

### Rules of engagement

**Hold fire when the reticle turns cyan.** Workers, the hostage and guards who surrender or are restrained are protected. Guards who panic, retreat or are briefly stunned can still return to combat. You can use cuffs to secure a stunned guard before they recover.

Every mission starts with **100 conduct points**. The debrief shows the changes on success or failure. Conduct is separate from mission rank, Ghost and saved records.

| Outcome | Points per person |
| --- | ---: |
| Guard surrendered and alive | +5 |
| Guard secured alive with cuffs | +10 |
| Worker evacuated | +5 |
| Hostage rescued | +20 |
| You wound a guard after surrender or restraint | −25 |
| Your fire kills a protected person | −50 |

Each person counts once. Securing a surrendered guard replaces the +5 with +10. Harming a protected guard forfeits their bonus. Multiple pellets or hits on the same person count as one violation. If the wound causes a fatal bleed, the penalty rises to −50 total. Points can rise above 100 or fall below zero.

Watch what lies beyond your target. You are responsible for your rounds after a ricochet or penetration. Guard crossfire, shots you fired before surrender and bleeding from earlier combat wounds carry no penalty. Hits on protected people give no accuracy credit.

### Restraints

Choose **Armory → Equipment → Cuffs ×3**. Each set weighs 90 g. Face a nearby surrendered guard or one who is still stunned for at least 0.9 seconds. A door breach can create a short opportunity. Walls and dense smoke block the interaction.

Tap **F** when **Restrain** is shown, or hold **F** and select it from the wheel. **G** also works with cuffs equipped. Stay still and facing the guard for 0.9 seconds. Movement, looking away, taking a hit, pausing or tapping **F** cancels the attempt and preserves the cuffs.

In **Paper Trail**, order a worker to **Stop** and wait for both hands to come up. Move within arm’s reach, hold **F** and choose **Restrain**, or press **G** with cuffs equipped. If the order is about to expire, repeat **Stop** first. Stay still for 0.9 seconds. If the worker panics or contact breaks, you keep the cuffs.

Guards and workers share the same three sets. A restrained worker crouches with their wrists together until told to follow. They can still be hit by stray rounds. The debrief counts living restrained workers separately from civilian casualties and guard clearance.

A **RESTRAINED** guard drops their weapon once and stays out of combat. Existing wounds and bleeding continue. The debrief counts living secured guards separately from those who surrendered without restraints. Securing a guard is optional for Last Watch.

## How guards search

A guard remembers up to eight places they finished checking for roughly 22–34 seconds, depending on experience. Follow-up searches favor unchecked ground. A fresh sound or glimpse can bring a guard back to a recently searched spot. Dense smoke, a stun or a blocked route can keep a guard from finishing a sweep.

A guard who sees a wounded teammate can call in the observed location and check the surrounding area. The teammate may have moved by the time help arrives. Interrupting the call keeps the discovery local. A later body discovery can still trigger a separate report.

Damaged equipment gives guards clues about where to look. A guard can check the lane a broken camera was watching or search approaches to a damaged fixture. A disabled console draws attention to the Security desk when someone sees it.

## Breaking contact

Guards pay closer attention to places where they recently heard footsteps, caught a glimpse of you, or found a body or damaged equipment. A second faint step can turn a moment of listening into a search. Break sight and relocate quietly. Doubling back past the same guard too soon makes you easier to recognize.

Thin smoke slows recognition by guards and cameras. Dense smoke blocks sight, but footsteps still carry. Try walking down the Generator aisle with the breaker on and off. Cutting power hides movement in the shadows while exposing the sound of your boots.

## Moving quietly

Nearby gunfire, kicked doors and flash grenades briefly muffle your hearing. Repeated shots build up the effect. Suppressors, distance and solid cover reduce it. Guards can miss quiet footsteps while their hearing recovers. A close flash takes about three seconds to clear.

Listen for short bursts of radio static when guards share a report. A confirmed sighting can bring up a two-note PA warning. Cutting power in your room or Security silences the speakers. Guards keep their radios. Both sounds fade as the search winds down.

Hold Tab and zoom in on the west terminal to find paired ventilation grilles V1–V6. Listen near a grille for muffled footsteps from the room at the other end. A guard who hears your footsteps through a duct may check the opening on their side.

In **Paper Trail**, a downpour crosses Dock 09 from the east or west. Hold **Tab** to see the moving blue rain band. Listen for rain building on the metal roofs over Transfer Hall, Sorting, Receiving, Workshop and Parts Store.

Time a crossing for when the rain reaches the guard. Rain masks footsteps most effectively in the yard. An open or broken exterior door lets rain noise into the adjoining room, even during a blackout. Guards can still hear a sprint up close, and you may miss their footsteps too. Sight lines stay the same.

Powered fans and machinery can hide quiet movement. Try walking between the pumps, then repeat with the G3 breaker in Generator off. Darkness makes you harder to see, but the silence makes you easier to hear. Standby lights leave the pumps off. The Generator room gets louder as backup power starts.

Holding the right mouse button while walking slows you down and softens each footfall. Crouching reduces the impact further. Sprinting with Shift makes your steps faster and louder. Metal grating carries more sound than carpet, and heavier armor adds gear noise. A nearby guard can turn or investigate without the whole squad learning your position.

Listen for equipment rattling just after each boot lands. Heavier loads and changes of pace make it louder. Standing water adds splashes and ripples where each foot lands. Try the puddle in front of Dock 09 in the South Yard, then cross the same spot crouched. Guards can investigate the noise without seeing you.

Stereo headphones help you locate footsteps and reloads. Nearby surfaces reflect footsteps, gunfire and impacts. Metal gives a brighter return than wood. Opening a door changes the direction of its reflection and lets more sound through. Muting the game with M leaves guard hearing unchanged.

## Moving shadows

Player and guard beams, room lamps, emergency lighting and exterior fixtures cast separate floor shadows. Watch the shape change as a guard turns, steps, leans, crouches or lowers a weapon to reload. Your flashlight also projects silhouettes onto nearby walls and doors. Another beam can illuminate a shadow. Night vision preserves the effect. A character's shadow alone does not hide you from guards.

## Night vision

Save **Armory → Equipment → Night vision**. In a mission, tap **G** to lower or raise the goggles. Lowering them switches your flashlight off. Press **L** to turn it back on manually. The goggles weigh 0.72 kg and occupy the slot used for grenades, decoys, lockpicks, wedges or medkits. They are reusable and stay raised in the hub and training areas.

The green image brightens dark rooms and dims the edges of your view. The bar below **NVG** shows available gain. If it falls and **GLARE** appears, turn away from the source or take cover while the image recovers. Guard beams, nearby lamps, restored mains power, your own flashlight and muzzle flashes can wash out detail. A suppressor reduces your muzzle flash. Reduced Motion softens glare and removes the extra flash response. Smoke and solid cover still obstruct sight.

## Under-door inspection

Save **Armory → Equipment → Probe**. The reusable 350 g camera occupies your utility slot. Stop close to either side of a closed door, hold **F**, select **Inspect gap** and release. The wheel remembers the choice. Locked doors work, while barricades, wedges and moving doors block insertion.

After 0.85 seconds, the closed door fades and the main view shifts toward the room beyond. Pan with the mouse or left and right arrows. Tap **F** again or move away to withdraw. Pressing Fire while inspecting puts the probe away without firing.

The operator stays on the original side. The mission continues and nearby guards can hear the insertion. The low camera cannot see through cover or dense smoke. Darkness shortens its range. Opening or breaking the door interrupts the feed.

## Quiet entry

Save **Armory → Equipment → Picks** to carry a reusable 120 g kit in the belt utility slot. On the map, **L** marks a mechanical lock. Stand still near the yellow keyhole on either side of the door. Tap **F** when the card says **Pick lock**, or hold **F** to select it from the wheel. The wheel remembers your choice separately from ordinary door actions.

Picking takes 2.4 seconds. Nearby guards can investigate the clicks. Tap **F** again or move to cancel. Interruptions reset progress. The door stays closed when unlocked, so you can listen, ease it open or leave it for later.

Powered alert locks (**A**) and barricades (**×**) cannot be picked. Cutting power to the affected room releases an alert lock. **Shift + F** still breaches either lock type. Barricades require a detour.

## Door wedges

Select **Armory → Equipment → Wedge ×2**. Each wedge weighs 180 g. Stop beside the latch of a fully closed, unlocked door. Hold **F**, select **Set wedge** and release to start placement (0.85 seconds), or hold **G** directly. A teal stop appears under the door and **W** marks it on the mission map. Hold **G** on the same side for 0.55 seconds to recover it, even with an empty belt. Release early or move to cancel.

The wedge blocks ordinary opening from either side. A guard who tries the door will look for a detour. The latch makes a small sound that nearby guards can investigate. If you return from the opposite side, hold **F** to kick through. Breaching or destroying the door costs you the wedge. Cutting power leaves it in place.

## Throwing equipment

Pick **Smoke ×2** in the armory to carry two smoke grenades. Tap G for a quick throw. Hold G to preview a throw, turn to aim and release G to throw. Hold right mouse for a shorter throw. Left mouse cancels the preview without firing. Flash grenades and decoys use the same controls. Medkits activate immediately when you are not bleeding.

The dotted arc shows the landing point and distance. For smoke, the outlined area estimates the full spread with the doors in their current positions. Smoke builds over about 1.5 seconds, then fades away by 9 seconds after ignition. Thick smoke interrupts guard and CCTV vision, including your own view through the camera feeds. It can hide a fallen guard from a patrol. Close silhouettes can still be visible. Shots and sound pass through, and a nearby guard may investigate the hiss. Smoke cannot undo a confirmed sighting or cancel a radio call.

## Guard awareness

With your flashlight off (L), distant guards need time to recognize you. Crouching, moving slowly and cutting the lights give you more time. A clear view at close range or with your flashlight on gives you away immediately.

- **Being watched** means you can still break sight and keep Ghost. A long glimpse may send a guard to investigate the last place they saw you.
- **Spotted / Radio** means the guard recognized you. Stun or stop the caller before the bar fills to interrupt the report. A confirmed sighting already costs Ghost. Gunshots, other guards and CCTV can still raise the alarm.
- **Position reported** means a guard transmitted your last visible position. Delivery takes additional time. Move out of sight to avoid updating it.

Patrols can also discover fallen guards and broken cameras, lights, monitors or breakers. They report the evidence location and can bring two nearby teammates to search. A discovery alone preserves Ghost. Review the replay to see where reports and interruptions happened.

## Disrupting squad radios

Hold Tab to check the Security repeater. With the link up, guards can send reports across Dock 09. Nearby guards can also reach one another directly. Distance, walls and closed doors limit that short-range connection.

Cut D1 in Dock Power to disable the repeater until power returns. The standby lights leave the repeater off. Shutting down the Security console also disables the repeater for the rest of the mission. The **Short range** warning means nearby guards can still get the call. They can also hear footsteps and gunfire.

A guard who misses an update keeps searching the last location they received. Restoring power allows fresh calls through. It won’t deliver missed reports. In the replay, gold lines show direct delivery and teal lines show repeater delivery. The counters track individual recipients, so one call can have several deliveries and misses.

## Listening to a room search

Listen for **“Check the far side”** and a reply of **“On it.”** The reply means a second guard has committed to a separate search position in the reported room. Interrupt the request or separate the pair before the reply and the second guard keeps their original assignment. **“Nothing here”** refers to the spot one guard just checked. Other parts of the room may still be under observation.

Headphones help locate the speaker. Walls muffle calls, and machinery can mask them. Nearby guards can coordinate during a radio outage if both already have the same report. Muting the game leaves guard behavior unchanged.

## Patrol checks and reinforcements

[Identify patrols and specialists by their equipment and helmets](docs/step117.md).

Dock 09 has 40 guards. Thirty-seven walk staggered rounds, two hold reserve posts and one staffs Security. Watch a patrol make a pass to learn the route. Guards stop to scan and check in with a short radio click. A disturbance or power cut can pull them away. Once clear, they try to finish the interrupted leg and skip stops they can no longer reach.

Patrol breaks start becoming available 36 seconds into a mission. Watch for a reserve walking up to a checkpoint. The two guards face each other before the patroller steps away for a 12-second break nearby. The reserve watches the next leg until the patroller walks back and takes over. Both can still spot you and hear disturbances.

Only one patrol can take a break at a time. Both reserves must be ready when a break is approved, leaving one free for dispatch. Alerts, radio outages and blocked approaches can delay or interrupt the exchange. Security excuses the break and expects a fresh report when the guard returns.

If a patrol misses a report by five seconds, Security can send the nearest available reserve to the last confirmed location. A completed contact or evidence call also updates the caller’s position. An overdue patrol alone preserves Ghost. The operator and repeater must be available for dispatch. During a blackout, rounds continue and nearby guards can still react to sounds.

Look for two pale chevrons on a guard’s helmet. The most experienced west terminal patroller doubles as the shift supervisor. On a quiet shift they leave their usual route to inspect a reserve post and a patrol checkpoint. They walk up, turn toward the site and wait for a clear view. Smoke can interrupt the check. Break coverage, authorized dispatches and newer radio reports can explain an empty spot.

An unexplained vacancy gives you a short window to interrupt the radio call. With a working link, Security can send a reserve to the empty post or to a missing patroller’s last confirmed location. If no one is free, the supervisor searches in person. A coverage gap alone preserves Ghost.

After 90 seconds, watch for a change of guard at Security or a reserve post. One patroller walks over from a checkpoint. The two face each other for a brief handover, then the outgoing guard takes over the patrol route. The incoming guard stays at the post. The same ten people keep their gear, injuries and memories. The supervisor stays on patrol duty.

Shift changes are staggered at least 48 seconds apart. Smoke can interrupt the exchange, and an alarm, a call for backup or a cut to Security power can delay the change. The guard already at the desk keeps responsibility until the replacement takes over.

In the replay, **CHECK-IN** and **OVERDUE** mark the last location Security heard from. **READY** and **AWAY** show reserve availability. **INBOUND**, **RELIEF** and **BREAK** identify a handoff in progress. **SUP** marks the supervisor. A line shows what they are inspecting and a brief label records the outcome. **ONCOMING** marks the incoming guard and **HANDOVER** marks the exchange. **DESK CHANGE** or **POST CHANGE** confirms the transfer.

A sighting or CCTV contact can also draw backup. A dispatched guard has to walk there and back. If both posts are empty, no fresh guards appear.

A guard who finds a wounded teammate can crouch beside them and provide first aid. The bar above the helper shows progress. Gunfire that suppresses either guard, smoke between them or a new threat can interrupt treatment. Each helper carries one use and each patient can receive aid once.

## Changing the environment

In a mission, hold right mouse and line up the reticle with a wall light, breaker, camera or security monitor. The weapon adjusts elevation when the device name appears. A nearer guard takes priority.

- Shoot a light to dim the room. Use an intact breaker at its service room to switch all rooms on its circuit together. Shooting the panel disables it for the mission. Restoring power leaves broken fixtures and disabled surveillance offline.
- A blackout starts the shared generator. After four seconds, one surviving fixture per affected room glows amber. Guards can see farther in this light than in a blackout. Cameras and locks receive no backup power. Switch off the **G1** breaker in the Generator room to isolate the supply, or shoot it to disable backup for the mission.
- A local patrol can walk to a switched-off breaker and turn it back on. A guard needs time and a clear path to the panel. Stuns interrupt the reset and damage makes it impossible.
- Switch your flashlight off with L to make yourself harder to spot. Guards turn on helmet lights in dim rooms and when looking into dark doorways. A beam can expose you to other guards with a clear view. Smoke, doors and tall cover block the beam. Your view gradually adjusts to darkness. Look for light under doors to judge the next room.
- Each monitor at Security controls one feed. Cutting power to Security takes down all feeds. Use F at the console to release electronic locks.
- Shoot a door window while standing to open a sightline in both directions. Crouch to hit the wood below it. Repeated hits can destroy ordinary doors and collapse wooden crates to low pallets. Barricades stay intact.
- Look for timber boards with bolted rails and a short yellow hazard stencil. Rounds lose speed and damage passing through timber and ordinary desks. Destroyed partitions open a route for you, guards and sound. Collapsed desks still leave a low obstacle. The Security console stays intact. Breaking things and stepping on shards can draw guards to the noise.
- In missions, grazing hits can ricochet once off metal or at a shallower angle off stone. Training disables ricochets and destruction.
- Choose **Primary ammo** in the armory. Standard is the default for existing kits. Barrier penetrates deeper with more recoil. Frangible breaks cover faster with less recoil, little penetration and no ricochets.

Damage lasts for the current deployment. The hub and training range stay intact.

## Choosing a route

The **ALT** line in the briefing and on the **Tab** map describes a second approach. Use **F** or the interaction wheel. These choices happen during play. If a route closes, the original objective remains available.

| Operation | Another way through | What can go wrong |
| --- | --- | --- |
| Paper Trail | Read the paper order at Dispatch. Bring Vale to X and file it together. | If you lose the witness, track down the case. |
| Short Fuse | Sync one unit halfway and disarm the other. Use a Security card or the tools to finish remotely at Security. | Cutting the first unit's power silences its alarm. The remote finish needs power at the desk and remaining unit. |
| Open Channel | Copy five seconds of data and use a Terminal or Security card at Dispatch. The upload can finish during your return. | Leaving breaks the voice trace. If the desk fails, return to the relay to resume. |
| Last Watch | Restrain the supervisor and call a stand-down at Security. A roster and Security card give a weaker alternative. | The repeater must stay online. Guards may refuse. Clear the remaining sectors. |

[Compare the routes](docs/step145/README.md#compare-the-same-plan) using recorded runs from all four operations. After a loss, retry the plan or change gear and entry with **Replan Mission**. Choose **All Missions** for a new plan outside a client contract.

## Planning a mission

Check the briefing before choosing an entrance. Paper Trail starts the case in one of 35 rooms and marks extraction with a teal X. Short Fuse changes charge pairs and Open Channel moves the relay. The plan stays the same while you compare entrances. In Paper Trail, **Retry Same Shift** keeps your entry and job after a loss. **Replan Mission** lets you change equipment and entry. Pick **All Missions** to release the old plan and roll a fresh job. Client contracts keep their assigned plan.

In **Short Fuse**, select **A** or **B** on the entry map. Mint traces the approach and amber shows the timed crossing. The plan is a suggestion. Hold **F** at either unit. Once the reader syncs halfway through the hold, you can step away and resume there. Each unit remembers its own progress.

Making one unit safe starts the shared 90-second clock. The HUD names the remaining room. Complete the override assignment for an extra 30 seconds if it is available. Get back to your entry after the second disarm. In chapter two of **The Salvage List**, start with B and extract to carry the radio log into **Open Channel**.

Check the unit log at debrief and press **Tab** in replay to review the route. **Retry Same Pair** keeps both sites, your assignment and entry after a loss. **Replan Mission** lets you try a new entry. Returning to **All Missions** releases a replayed plan. Client jobs stay fixed.

Every briefing offers two optional objectives. The blue **+** marks a task that changes the mission. Hold **F** there to take equipment, start a six-second link or plant a device. A link pauses if you leave the circle, lose sight of the terminal or change rooms. A planted device activates when you leave the circle. The second objective rewards a particular way of playing. **Tab** shows progress on both. Neither is required to finish.

| Operation | Possible site assignments | Possible field objectives |
| --- | --- | --- |
| Paper Trail | Silence the case tag, track the courier live or plant a cargo decoy | Read a transfer order, extract a worker or break two cameras |
| Short Fuse | Halve disarm time, extend the fuse by 30 seconds or suppress the first charge alarm | Start with B, finish within 45 seconds of the first disarm or cut Security first |
| Open Channel | Shorten the hold to 17 seconds, redirect relay pulses or jam them | Stay in range throughout, break two cameras or cut Security first |
| Last Watch | Reveal the last six threats, disable Security remotely or plant a radio decoy | Get two surrenders, restrain a guard with cuffs or break two cameras |

The briefing and **Tab** map show deadlines. Finish the dispatch trace before picking up the case, jam the detonator before the first disarm and prepare relay equipment before linking. A missed site assignment disappears from the map and can no longer earn rank credit. A new restraint challenge requires cuffs in the selected kit. The zoomed map points toward your position and known objectives beyond the edge of the view.

If a door says **Step clear of swing**, back up until the leaf passes. **Reverse** changes direction. A **Blocked door** can also be obstructed on the other side.

**S rank** requires at least 60 HP, finishing under the briefing time and one of the following achievements. Complete either optional objective, rescue the supervisor or finish unseen (Ghost). A win with either the health or time requirement earns A. Other wins earn B. Conduct remains a separate score.

[Dock 09 balance notes](docs/step121/README.md) cover the timed routes. Short Fuse and Open Channel allow extra time for distant objectives. In career play Last Watch pays double the Paper Trail base rate.

### Paper Trail

The [Phase 11 playtest](docs/step133/README.md) starts with a waybill. Find the case at the painted inspection bay or follow its transfer. Hold **F** to clip it to your kit. At **X**, hold **F** while the two floor strips light up. Check the seal on the receipt, then open **Replay** and press **Tab** to see the transfer and rescue events.

The briefing shows which shift is underway. Dispatch can start sooner, a shift handover can already be due or a priority truck can be reversing into the yard. The rank time accounts for the distance from the original case site to extraction. Getting the supervisor out adds a minute to that allowance.

To plan an interception in **Paper Trail**, look for the purple clipboard on the **Tab** map. Use **F** at the Dispatch desk to read the original transfer order. You can also hold **F** at the powered Security desk and select **View feeds** to check for delays or a new destination before pickup.

The dashed purple line shows the planned route. The time is the earliest dispatch can send a guard, measured from mission start. Once you leave Security, the plan can go stale. Both sources are optional and the case tag replaces the plan once linked.

In **Paper Trail**, a guard can move the manifest once during the mission. You can beat the guard to the case or follow the yellow **A** on their vest. If they’ve already left, walk up to the barcode slip at the original **A**. The operator reads it automatically. Spotting the moving case or visiting the powered Security desk after pickup also links the tag.

The ring around **A** on the map marks a moving signal. Out of sight, the battery tag updates every five seconds, even during a blackout. Interrupt the courier with a stun, a distraction that draws them away, or a lockdown and look for the case where they stopped. Hold **F** to take it once it’s on the ground. The original extraction point stays the same.

Watch for **Tag armed** on the objective line. A completed guard or CCTV sighting that reaches staffed Security arms the case alarm for the rest of the run, even after lockdown ends. Interrupting the radio call can keep it silent. You can still pick up the case and use the planned exit.

At a slow walk, the first double chirp comes five seconds after you start carrying an armed case and repeats every eight seconds. Sprinting makes it louder and can halve those intervals. The countdown updates as you change speed. A nearby guard can investigate the sound. After hearing two consecutive chirps directly, the same guard can search farther down a clear aisle. A missed poll, a sound heard only through a vent or a power interruption breaks the trail. Move away between chirps, put a closed door between you and a patrol, or time a crossing with the rain.

Check **Tab** for the tag’s power circuit. Switching off **D1** in Dock Power pauses the alarm. If maintenance restores power, you get at least three seconds of warning. Choose **Cut** at the Security console to silence the tag for the rest of the mission.

In **Paper Trail**, blue chevrons on the first truck mark a priority delivery. When it docks, two tones and flashing blue lights can warn that a freight door will lock in five seconds. Check **Tab** for a blue **!** at the crossing. Opening the door during the warning cancels the lock.

Blue stripes on the door and **II** on the map indicate a locked crossing. Follow another route or check the map for the release countdown. You can also breach with **Shift + F**, disable the Security console or cut power to Receiving, Security or either side of the door. The courier may detour, so a printed transfer order can be out of date. Extraction stays at the original **X**.

In the South Yard, listen for the reversing alarm and watch the marked bays. A truck backs in, parks for 16 seconds and pulls out. The next truck uses the other bay. Both drivers wait for people or obstructions to clear.

A parked truck gives you temporary cover. When the amber lights come back on, the operator releases cover and the truck is about to leave. You can track it on the map and in replay. The engine can mask quiet footsteps nearby.

In **Paper Trail**, look for 18 unarmed workers in yellow hard hats and reflective vests. The reticle turns cyan when a worker is in your line of fire. Workers may freeze, run for cover or crouch with their hands over their ears. Breaking sight gives them a chance to calm down, but gunfire, forced entry and decoys can still reach them through doorways and vents.

Watch the blue totes to anticipate foot traffic. One worker carries freight from Receiving to Sorting. Sixteen more runs move supplies in the terminal and outlying buildings. Workers collect full totes from gold-striped lifts, walk more slowly under load and return empties from pale-striped lifts. In replay, a gold center marks a loaded tote and a blue center marks an empty one.

An amber light sweeps across a running lift. Teal means idle, orange means waiting and a dark strip means the room has lost power. The motor can cover quiet footsteps nearby. Stepping onto the center of the hatch stops the mechanism and takes away that sound cover.

The two ends of the Receiving route use separate breakers. Cut power in Sorting and a worker can still bring a full tote from Receiving and put it down. The lift waits for local power, even under emergency lights. Restoring the circuit lets the lift finish where it stopped. A destroyed breaker keeps it offline for the rest of the mission.

A guard gets the first chance to restore power. If an outage lasts about seven seconds and no guard is working on it, an available freight worker on the same circuit can take over. Watch for a worker crouching beside a stalled lift and walking to the service room, sometimes across the yard. **M** marks the visit in replay.

A worker needs a clear view and time at the breaker. Dense smoke interrupts the check. Both workers and guards wait if someone is standing on a lift that would restart. You can interrupt a worker with the usual commands. Once the area is safe, they can try again. A damaged panel stays offline after inspection.

When workers spot danger or respond to a command, they put the tote down. You can move over it. Once the area quiets down, the worker can come back for it and finish the run. A closed door can delay that return.

Face a nearby worker with a clear line of sight. Tap **F** to ask them to **Stop** and raise their hands. Hold **F** to choose **Stop** or **Take cover** on the ring around the worker. Release to confirm. The next tap repeats your last choice for workers. Doors, guard interactions and other nearby tasks take priority.

Machinery or temporary hearing loss can drown out the call. Nearby guards may still hear it and investigate. A panicked worker may ignore **Stop**. If they cannot reach cover, they crouch and try again. Stop and Take cover last about ten seconds, and nearby gunfire can break compliance early.

### Rescuing the supervisor

**Rescuing Vale** is optional. When freed, she may mark a possible transfer destination with **?**. This tip does not complete the transfer order objective. A confirmed fix replaces her lead. Check the briefing for the holding room and look for the orange **H** on the map. The supervisor wears a white hard hat and an orange vest. A guard starts in that room and may leave on patrol.

Get close, face the supervisor and tap **F** to **Cut ties**. If several actions are available, hold **F** and choose **Cut ties**. Stay in reach for 1.2 seconds. Moving, turning away or taking fire can interrupt the release. Tap **F** again to cancel. Any kit can do it.

The supervisor follows as soon as the ties come off. Tap **F** to have them wait somewhere safe while you get the case. If gunfire makes them stop or you lose contact, return and call **Follow**. Check **Tab** for their orange marker and status. Open doors for them and lead them into the active teal **X** after collecting the case. If they are waiting near the exit, face them and choose **Follow** from the interaction wheel.

Stay in the zone until you see **Hostage safe**. Extracting alone leaves them behind. The debrief reports their fate separately from the 18 workers and guards. A successful rescue earns 20 conduct points.

### Escorting workers

In **Paper Trail**, order a worker to **Stop**. Once their hands are up, hold **F** and choose **Follow**. Cuffs are optional. Give the order to each worker you want to lead. Choose **Wait** to leave someone in place and **Follow** to call them back. For a restrained worker, tap **F** to switch between those two orders.

Open doors for the group and slow down at corners. Workers try to reach the last place they saw you. If they lose sight of you or cannot get through, they wait for another call. On **Tab**, a yellow-green chevron shows a follower’s heading and two bars mark a waiting worker. Nearby gunfire can send an unrestrained worker fleeing. Calm them with **Stop** once the panic passes. Restrained workers stay put under fire.

After collecting the case, lead followers into the teal **X**. Stay inside until the **Civilians safe** count updates, then extract as usual. Workers left waiting or outside the zone do not count as safe. Each optional worker rescue earns 5 conduct points.

Guards hold fire when a worker crosses their firing lane. Stray rounds from either side can still bring a worker down. The debrief lists civilian casualties separately. They give no hit or clearance credit. The conduct panel distinguishes your fire from guard fire.

Hold Q or E to lean left or right. Ctrl toggles crouch. Hold F to choose a door action, including Kick. Hold F at objectives and extraction.

To push through a door, crack it with **H**, release, then walk into the panel from the side it swings away from. Your body pushes it farther open. Crouch for a gentle nudge or sprint for more momentum. Someone standing behind the door can stop it. A fully shut door still needs an interaction.

A nearby guard who notices the door moving can step in and brace it. When **BRACED DOOR** appears, hold **F** to kick, stun the guard or back away and wait for them to release. A passing patrol may step clear instead. Seeing the door move alone gives guards no confirmed sighting of you.

Near an unlocked door, choose **Ease open** or **Ease shut** on the interaction wheel. Tap **F** to stop. You can also hold **H** and release to stop. Ease again to reverse direction, or choose **Open** to finish opening a partial door.

While opening or closing, hold **right mouse** to focus and use **Q** or **E** to lean. The laser shows when the muzzle clears the door. Firing releases the handle and leaves the door at its current angle. A narrow opening can let a shot through before you can fit through it. Guards can see through the same gap and hear more as it widens.

Patrols can turn back to close a door once the last guard is through. Guards and Security share a limit of two powered locks on interior doors.

### Facility lockdowns

A confirmed sighting from a guard or camera can trigger a lockdown at a staffed Security desk. Watch for amber lights and **!** on the live map. You have three seconds before Security tries to lock those doors. An open door or someone crossing the threshold can prevent the lock from engaging. Entrances stay usable.

Red beacons mean the lockdown is active. **A** marks a powered lock. Take another route, breach with **Shift + F** or cut power to either adjoining room. Interrupting the operator during the warning cancels it. Once the locks engage, cut power to Security or disable the console to end the lockdown early. Otherwise it lasts 24 seconds and fresh confirmed reports extend it.

Workers who hear the PA shelter unless reacting to danger or following orders. You can still command and escort them. Expect trucks to leave early and new arrivals to wait outside. Have another cover position in mind if you use a parked truck.

Hold Tab to check the map. Pick a yellow lock, breach it with Shift + F or detour around it. Red barricades always require a detour. A guard in Security can report you if you linger in a camera cone. At the southwest desk, hold V to watch the five feeds or choose Cut on the wheel to disable surveillance and release the locks.

## After-action replay

Review a mission from the debrief before returning to the hub or deploying again. Press **Space** to pause, use **← / →** to jump five seconds and **↑ / ↓** to change playback speed. Click the timeline to seek. **Esc** returns to the debrief.

Press **Tab** in replay for the [route and field log](docs/step92.md). Click the path or a log entry to pause at that moment. Scroll on the map to zoom, drag to pan and use **Page Up / Page Down** to step between events. Press **Tab** again to inspect the [same moment and area in the detailed replay](docs/step94.md). Both views share zoom and pan.

The recorder holds up to 7,200 samples. On long missions it drops the oldest 240 at a time, so the timeline may begin after 00:00. The hub clears mission history and debris. Your saved kit and records stay available.

## Optional playtest

Open [playtest.html](playtest.html) next to the game, or add `?playtest=1` to the game URL. Pause for a report or finish the mission and choose **Playtest**. Download the JSON before leaving, then use **Repeat plan** to try the other route. The launcher compares two files locally, including sprint duration, the rank time target and the return trip. It flags differences in starting equipment, cameras, hostage location and door restrictions. Older reports still open with a warning about missing data. See [matching runs and hardware validation](docs/step85-followup.md). [Session guide and automated results](docs/step65.md).

The optional report includes the operator’s in-game route, map checks, confirmed interactions and door stops. Position samples begin a quarter-second apart and get farther apart on long runs. The first 128 map checks retain a location and duration. The total count and time cover all checks. Reports stay local. Ordinary missions do not record this extra path.

Choose two new files to [compare the paths](docs/step91.md) at the same elapsed time. Jump to a map check, blocked door or completed objective to see where each operator was. Stops include interrupted manual swings and guard bracing.

For two successful extractions on the same plan and kit, choose **Compare return paths** to [start each route when extraction opens](docs/step95.png). The viewer fits both return paths and resets both clocks to zero. Turn it off to review the entire mission. Last Watch has no extraction.

Playtest reports separate [mission, tactical map and camera timings](docs/step89.md). The event list shows where the first frame back occurred and how long it took for up to 128 returns. The timing table counts all returns by source and includes them in the mission view. The night vision, rain and gunfire rows cover mission frames only. Lower values mean shorter waits between frames. Timing stays local and adds no gameplay overlay. The comparison shows the first minute of active play separately from later frames and reports the longest gap. Pauses are excluded. [Slow-frame details](docs/step82.md) include up to five intervals of 50 ms or more for each period. The local comparison shows the worst qualifying frame in each period, with time in simulation, scene drawing and the wait between callbacks.

For an [extended session check](docs/step70.md), keep the same window size and leave sound enabled. The report estimates memory for canvas pixels and decoded audio. It counts frames when the browser audio device was running or stopped. A running device can still have audible glitches. Describe those in the notes.

### Desktop frame check

The [desktop check](docs/step68.md#reproduce) runs a rain front, night vision and a ten-guard firefight automatically. Open the generated HTML, choose **Run check**, and keep its window focused. **Save results** downloads a local report. The test uses a temporary profile and leaves normal game saves alone.

The [90-second desktop check](docs/step83.md) runs a rainy firefight on the browser’s actual refresh clock. It compares the first minute with the last 30 seconds. Generate the offline file with `python tests/desktop_check.py --long-session Night-Shift-90s.html`. Gunfire plays at reduced volume. Your game saves are left untouched.

For the [combined check](docs/step95.md), use `python tests/desktop_check.py --displays Combat-and-displays.html`. It adds twenty returns from the tactical map and CCTV after combat. Save these results separately from playtest routes.

The [combat and hub check](docs/step71.md#offline-desktop-check) runs three firefights with sound, enters replay and returns to the hub. The report separates setup time from the wait for the first hub frame. The test plays gunfire at reduced volume. Keep the window focused and at the same size for all three runs.

The [mission and combat check](docs/step72.md#offline-check) times all four missions from **Deploy** through the next refresh, then runs 240 combat frames with rain, night vision and sound. Save the results to compare window sizes or desktop settings. The report includes [per-frame combat timings](docs/step74.md#architecture) for simulation, structure rendering, object clipping and refresh waits.

The [Step 75 profiling guide](docs/step75.md) covers fresh browser launches, initial floor allocation and renderer traces. The [Step 76 mission check](docs/step76.md#reproduce) records startup, including the longest menu interval and whether the worker delivered the floor. Each deployment includes [first-frame timings](docs/step78.md) for simulation, floor, architecture, lighting, weather, audio and the wait for the next refresh. The report does not verify hardware acceleration. [Step 77 results](docs/step77.md) separate first menu and map preparation from cold and repeated deployments.

The [Step 79 measurements](docs/step79.md) cover first-use costs across all four operations, the effect of lighting and architecture on combat, and checks for identical visibility and particle rendering.

## Continue development

Read [the current milestone](ROADMAP.md#resume-here) and [technical handoff](HANDOFF.md). Keep the checklist, progress log and next task current with each phase.

After packing, run `python tests/integration.py` for transitions and `python tests/cross_system.py` for guard navigation, lighting, debris and vehicle contacts. Use `python tests/firefight.py` for simulation timing across all four missions. These tests use Python Playwright and Chromium. See [Step 66](docs/step66.md) to compare against a previous build.

## Edit and preview in a browser

Use a development branch in the existing workspace. The helper needs Node.js 18 or newer and no packages.

1. Run `node dev.mjs edit` in the terminal. Open `night-shift.draft.html` and leave its three asset markers intact.
2. Run `node dev.mjs preview`. Use the private preview for port 8000. Keep the port private. Save edits and refresh the preview. Stop the server with Ctrl+C.
3. Run `node dev.mjs check` for a syntax check. Play a mission and check the changes in the preview. Try a door, a crouched peek, reticle zoom at near and far targets, firing and pause/resume.
4. Run `node dev.mjs pack` to write the draft back into `index.html` with artwork and sound. Review and commit `index.html`, then push your branch before switching computers. The draft stays in the workspace.
5. Open a pull request. Merge into `main` when ready. Check [deployment status](https://github.com/0-ev3n0dd/night-shift/actions) before refreshing the live game.

The draft is local to its workspace. If the underlying game changes after a pull or branch switch, move the old draft to a safe place before running `node dev.mjs edit` again. Reapply any uncommitted edits to the fresh draft.
