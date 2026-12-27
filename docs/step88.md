# Step 88 — Choosing an entry

[Deployment view](step88.png) · [Frame timings](step88.csv)

The deployment map now names the primary site and side assignment above the plan. On Paper Trail a short line separates an overlapping exit symbol from a numbered approach. Short Fuse and Open Channel return through the chosen entrance. Last Watch omits extraction. Zooming and choosing an offscreen entry by number or list brings it into view at the same scale. The deployment footer uses the current sprint and interact bindings for a breach.

The live map gives objective, transfer, field and radio text separate space. The lower prompt changes from zoom to pan while enlarged. The operator remains vulnerable. No additional inputs or overlays were added.

## Verification

`python tests/map_controls.py` exercises all nine choices for every operation at 640 × 480, 768 × 390, 860 × 510, 1280 × 720 and 1920 × 1080. It checks hit testing, selection outside the viewport, remapped keys, map release and spacing with an active tag and lockdown. `python tests/map_navigation.py` covers room names and circuit codes up to 2560 × 1440.

Two fresh pairs used the [Step 86 setup](step86.md) with `--map-changed`. Map artwork intentionally differs. The checks matched sampled CCTV tiles, first world frames on return, simulated state and opacity. Packed game hashes were `9f8497bf08af` and `60da3d324092`. Each cell below gives release → candidate in milliseconds.

| Display | Median, release first | Median, candidate first | p95, release first | p95, candidate first |
| --- | ---: | ---: | ---: | ---: |
| Map | 63.15 → 16.50 | 60.90 → 16.70 | 123.5 → 31.6 | 106.4 → 25.0 |
| Zoom | 56.90 → 16.70 | 58.85 → 16.50 | 67.2 → 18.3 | 81.9 → 19.1 |
| CCTV | 64.65 → 16.70 | 68.50 → 16.50 | 84.9 → 17.3 | 98.4 → 20.8 |

SwiftShader does not predict physical GPU timings. The four first world frames after closing either display took 62.9–88.6 ms. The short initial world segment was noisy and slower in the second pair. The measurements support a gain while viewing the displays only. The next check separates those frames and the first frame back from normal mission timing in optional reports.
