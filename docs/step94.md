# Step 94 — Inspect a route in the detailed replay

![A recorded Paper Trail detour at Documents in the detailed replay](step94.png)

Zoom toward the door or room you want to inspect with the mouse wheel. Drag the enlarged map to pan. Press **Tab** to switch between the [route view](step92.md) and the detailed replay. Both views share the same time, pause state, speed, zoom and area of the facility. The map uses more screen space when the field log is hidden.

Click the enlarged actor view to pause or play. Dragging it leaves playback unchanged. In route view, clicking the path pauses at the nearest recorded sample. Seeking to an event with the log, timeline or keyboard centers the operator when zoomed. If the operator leaves the viewport during playback, the replay recenters. The limits of the recording still apply.

## Rendering and checks

The fit view retains its existing floor cache. Enlarged views sample the visible crop from the original floor, so the browser does not allocate a five-times-larger replay canvas. Room labels can move below the center of the room to avoid people and markers. Very brief events between samples and overlaps in crowded rooms remain possible.

- `python tests/replay_route.py` checks the zoom anchor, dragging without pausing, switching between views with the same time and position, seeks, repeated samples and cleanup.
- `python tests/session_recovery.py` compares cached and direct replay pixels at 1280 × 720, 999 × 613 and 2048 × 1400. All channels matched. The browser released all 73 tracked objects after repeated transitions.
- `python tests/entry_frames.py --compare ../step89.html` checks all 36 entry combinations. The final game matched the deployed game on first frames and state.
- `python tests/tactical_views.py --compare ../step89.html` checks the mission map, security cameras, simulation, fades and the return to the world. The sampled pixels and states matched.

The final game `200c6a852a58` repeated the [50-run comparison](step93.md) against the same release. The output CSV matched the Step 93 log byte for byte. The packaged examples loaded into the launcher and the comparison reported the 79.14-second difference between the two Paper Trail runs.

## Next evidence

Use the [matched playtest](step65.md#human-playtest) and [physical desktop protocol](step85-followup.md#reproduce) with the same build. For a blocked doorway, note the location and what the operator attempted, then inspect the approach in the replay. Compare whether a direct and a secondary objective run share a return path. Scripted routes cannot establish how often people become lost or feel rushed.
