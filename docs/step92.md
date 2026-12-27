# Step 92 — Reviewing a mission route

![Paper Trail route paused near East Power](step92.png)

During an after-action replay, press **Tab** to see the route. Mint shows the path already taken. The muted line shows the remaining path in the recording. The ring represents the operator. Yellow lines at doors follow the recorded door angles. Use the wheel to zoom toward a room and drag to pan.

Click a point on the path to pause there. At an exact overlap, the nearest recorded time to the current playhead wins. The timeline and **Page Up** or **Page Down** let you revisit the same spot at another time. On wide screens, the field log is also clickable. Scroll over it to find earlier or later events. Press **Tab** again to inspect that moment with the guards, workers, radio reports and moving freight visible.

## Scope and limitations

The route uses existing replay samples, including the operator's lean. It adds a single set of status flags per sample for map use, door stops, detection, side and primary objectives, and extraction. First shot and damage come from recorded ammo use and health. The view builds its path and event list on demand and releases them on exit. Normal play does not produce a route file or require the playtest launcher.

The 7,200-sample limit is unchanged. When older history has rolled off, the log starts at the earliest remaining frame. A brief interaction entirely between samples may be missed. Damage from bleeding is included in health drops. The log groups repeated damage within two seconds and repeated door stops within 0.75 seconds. It cannot determine why a player opened the map.

## Verification

`python tests/replay_route.py` uses an actual scripted Paper Trail detour and checks image equality after switching back, seeking by path, log and timeline, wheel zoom, dragging, keyboard access, window resizing, history rollover, one-frame playback and hub cleanup. `python tests/session_recovery.py` verified replay ground caching at three window sizes and release of all 73 tracked objects after repeated transitions.
