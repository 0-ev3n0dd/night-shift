# Mission branches · Steps 141–145

Each mission has a second way to make progress on its main objective. The decision happens in the field. Check **ALT** in the briefing and on the **Tab** map. Use the existing interact key, **F** by default. When more than one action is available, hold to choose from the wheel. A tap repeats the last selection in that context.

## Decisions in the field

### Paper Trail · Who can verify the shipment?

Read the paper transfer order at **Dispatch** and release Vale at H, in either order. Keep her following, get both of you inside X and hold to file the order together for two seconds. This can save a trip across the port. It also makes the witness essential to this route. A CCTV snapshot tells you where the case might go but cannot substitute for the document.

- If Vale stops or steps outside the pad, signing stops. Bring her back to try again.
- If she dies or the order is destroyed before collection, follow the courier or recover the original. A collected order survives a later desk loss.
- The receipt distinguishes a signed order from a physical recovery. The original stays in the world. Vale's successful extraction grants her Security card for the next chapter.

### Short Fuse · Where should the clock start?

[The map](remote.png) shows a remote option once a unit is staged, its counterpart is safe and the desk has a working link. Sync one unit halfway and release. Disarm the other to start the shared clock. Now choose between returning to the first unit and confirming it for two seconds at **Security**. Remote confirmation requires a Security card or the recovered tools.

- Breaker codes for A and B appear on the map. Cutting power at the unit you finish first suppresses its alert. Cutting the desk or the remaining unit's feed blocks remote confirmation. A repair can reopen it.
- The timed unit still works locally during an outage. A remote interruption leaves its midpoint intact. The 90-second timer keeps running. The optional override still adds 30 seconds once.
- Only completed disarms count for order. Syncing A and finishing B first preserves the log in chapter two if you extract. The log suppresses the first relay alert in Open Channel.

### Open Channel · Stay for the voice or carry the packet?

Hold the relay for five seconds to copy a packet. Search or restrain a guard for a **Terminal** or **Security** card, then forward the packet from powered **Dispatch** for 2.4 seconds. The desk continues the same upload while you move toward X. The exit opens only after the transfer finishes.

- Dispatch becomes the source of the repeat alerts. A mirror or scrambler still redirects or silences them.
- An outage pauses unattended progress. Restoring power resumes it. After desk destruction, return to the relay and complete the remaining time. The desk and relay never advance the clock twice.
- Leaving the relay breaks an uninterrupted voice trace. In chapter three, staying to identify the buyer reveals the supervisor's starting post in Last Watch.

### Last Watch · Who will obey the order?

[Bring restraints](stand-down.png). Secure the supervisor with double chevrons alive, then issue a stand-down from **Security**. Alternatively, if your assignment provides the duty roster, combine it with a Security card to issue a weaker order. Combining a captured supervisor with the roster improves compliance.

- Guards respond individually after a delay. Confidence in the order depends on its source. Resistance depends on morale, aggression and experience. Guards under fire, stunned, treating someone or in active contact can ignore the call.
- Keep the repeater powered. Cutting it during the broadcast stops pending deliveries. Guards who already complied stay down. The order can be sent once.
- Clear the remaining threats. Surrender and conduct rules still apply. The roster alone cannot replace a living supervisor for the campaign's arrest outcome.

## Compare the same plan

[View the comparison layout](comparison.png). Open a local copy of [playtest.html](../../playtest.html) and select the two reports for a row together. The examples use scripted movement, doors, firefights and interactions at 30 simulation ticks per second. Each pair shares its initial deployment, entry, kit and assignment. They are selected demonstrations of successful alternate routes. They cannot establish human difficulty or the fastest approach.

| Mission and seed | Direct report | Alternate report | What changed |
| --- | --- | --- | --- |
| Paper Trail 75336 | [140.53 s, A](runs/0-direct.json) | [36.90 s, S](runs/0-branch.json) | Filing with Vale avoided the long case route. The operator fired 37 rounds instead of six. |
| Short Fuse 76095 | [50.93 s, A](runs/1-direct.json) | [67.17 s, A](runs/1-branch.json) | The tools detour allowed B first and a remote finish at A. The operator returned with 12 HP. |
| Open Channel 77115 | [59.30 s, A](runs/2-direct.json) | [54.97 s, A](runs/2-branch.json) | Dispatch finished transmitting during the return. |
| Last Watch 78051 | [Blood loss at 154.27 s](runs/3-direct.json) | [312.33 s, S](runs/3-branch.json) | A roster broadcast persuaded nine guards. The remaining sectors still needed clearing. |

The initial ten alternate runs included three losses. On seed 75033 the operator died before reaching Vale. Seeds 78049 and 78065 ended in combat after seven and four guards complied. The other seven runs finished. The four pairs above were drawn from those successes and rerun with their direct counterparts.

## Verification

Use Python with Playwright and Chromium on the path. Run from the repository root.

```sh
node dev.mjs check --packed
for check in branch_witness branch_fuse branch_packet branch_watch branch_controls branch_viewer
do
  python "tests/$check.py" || exit 1
done
python tests/branch_routes.py /tmp/night-shift-pairs
diff -qr docs/step145/runs /tmp/night-shift-pairs
python desktop/branch_playtest.py /tmp/night-shift-review
```

The focused checks cover all 26 Short Fuse orders with an interrupted link, evidence loss, manual relay fallback, authority and message timing, rebindings, wheel cancellation, fresh and repeated plans, and report validation. Guard post, retreat and worker queries matched the Step 140 build. Historical viewer inputs and mission, campaign, contract, equipment, interaction, AI, rendering and navigation regressions were also checked. The archive was extracted and served on loopback in Chromium. The route study, eight report imports in pairs, mission selector, pin selection and live map were exercised.

## Human checks still open

Use **Repeat plan** in the playtest report to compare routes with the same entry and kit. Keep unsuccessful attempts. Record whether the ALT line was clear before choosing a route, whether interruptions made sense and whether one route felt mandatory. Test the choice between protecting the radio log and a shorter crossing, the cost of breaking the trace, and how many guards should accept the weaker order. Test performance and audio on physical desktops before adjusting balance.
