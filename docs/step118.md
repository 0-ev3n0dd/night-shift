# Armory additions

The new items are ready in the hub armory. All three are available immediately for Operator 01. Career operators can buy them separately or together for 700 credits.

| Item | Cost | In play |
| --- | ---: | --- |
| Finch | 240 | A compact sidearm with a short slide, a 12-round magazine and two belt spares. It is lighter than the P-17 and reloads faster, with more kick and fewer rounds. |
| Prism | 280 | A fixed optic for all four primary weapons. Focus reaches 1.34×. The reflex sight comes up faster and the scope offers greater magnification. |
| Ear pro | 180 | A passive headset. Reduces temporary hearing impairment from loud sounds by 65%. It occupies the equipment slot and adds 310 grams at the helmet. Guards still hear the same noise. |

![Finch and the two spare magazines in the armory](step118.png)

The Finch uses a higher-pitched variant of the existing pistol report. The armory and field views share its tan slide, short grip and magazine base. The numbered preset choices for all previous equipment are unchanged.

For regression checks, run `tests/armory_expansion.py`, `tests/inspection.py`, `tests/models.py`, `tests/workbench.py`, `tests/packing.py` and `tests/hearing.py` with Python and Playwright in Chromium.
