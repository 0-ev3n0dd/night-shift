# Phase 6 · Character pass

![Matched player, guard and civilian poses in Steps 95 and 100](step100.png)

The two rows use the same equipment and camera in Chromium. The frame keeps the shoulder plane used for firing. The helmet sits on the spine through reloads and swaps. The leg solver uses camera depth to place knees. The arm solver follows contact points and limits reach when an interaction is too far away. Boots retain position and yaw during the planted part of each stride. A damped response drives belt and sling motion during turns.

## Armory

![Slate uniform with heavy armor and night vision](step100-armory.png)

Each of the four existing presets can store a uniform. The armor selection changes the harness, carrier and shoulder coverage. Appearance does not affect detection, protection, mass or ammunition. Previous saves default to Ranger. Save and Cancel apply to both gear and uniform.

## Verification

Run from the repository root against the packed game with Chromium and Python Playwright.

```sh
node dev.mjs check
python tests/character_sheet.py /tmp/poses.png
python tests/anatomy.py
python tests/models.py
python tests/sprint_carry.py
python tests/footwork.py
python tests/webbing.py
python tests/uniforms.py
python tests/presets.py
python tests/packing.py
python tests/workbench.py
python tests/integration.py
```

The anatomy sweep covers 1,089 views and poses plus 200 reach cases. The uniform check renders 120 combinations of clothes, protection and equipment and checks that previewing leaves the issued inventory intact. The movement checks cover boots and balance at 30, 60, 120 and 144 Hz. Existing arm-order and grip tests remain in place.

## Short rendering comparison

Local headless Chromium, 1280 × 720, using `tests/rendering.py`'s `measure` function on Step 95 and Step 100. Two pairs of 24 measured frames per scene with alternating order. Scene state matched each time. The table gives the median of the two runs in milliseconds. Lower is faster.

| Scene | Step 95 frame interval | Step 100 frame interval | Step 95 callback | Step 100 callback |
| --- | ---: | ---: | ---: | ---: |
| Yard | 44.00 | 43.17 | 34.77 | 33.88 |
| Rain | 46.83 | 48.05 | 34.38 | 35.15 |
| Night vision | 47.75 | 50.30 | 29.70 | 31.83 |
| Firefight | 70.23 | 74.05 | 52.42 | 54.12 |

The short run showed higher costs in night vision and firefights. Frame intervals varied widely between runs, particularly in rain. Repeat longer samples and profile visible actor costs in Step 105. Hardware-accelerated desktop validation and matched human route tests remain open.
