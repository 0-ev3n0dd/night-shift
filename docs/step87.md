# Step 87 — Navigating Dock 09

The fit view groups 98 rooms into 19 buildings. It highlights known primary sites in orange and the active side assignment in blue. The two dedicated power buildings keep their gold labels. Numbered approaches give way to an overlapping extraction marker during play. Building names move around important markers and can drop out where there is no free space. The geometry, mission generation and printed plan are unchanged.

Zooming far enough to read room text switches to individual names, circuits and vent connections. The renderer skips offscreen rooms, walls and doors. A room name near the edge disappears together instead of being cut in half. The visible case location comes from the briefing or the last known fix, including when the courier has already moved on.

## Checks

Run `python tests/map_navigation.py` on the packed build. The fixed Paper Trail fixture showed all 19 names at 860 × 510, 1280 × 720, 1920 × 1080 and 2560 × 1440. The test pans to every room at 5× for its name and breaker, checks all nine planned exits, and compares rendered pixels after moving the hidden case twice. A new fix changed the image. Hidden movement alone left it identical.

These checks cover one layout and objective combination. They cannot establish whether a new player can find an unfamiliar site under pressure. The next step covers deployment controls, legends and compact layouts.
