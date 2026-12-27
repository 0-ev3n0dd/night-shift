# Playing a career

Open **Operators** on the home screen. Operator 01 keeps the original save keys and full armory. Operators 02 and 03 each start with 1,200 credits, issued equipment and independent records. All three share controls, settings and range scores. The browser keeps profiles locally. A different browser, origin or standalone file may use separate storage. With storage blocked, progress lasts for one session.

## Before deployment

Pick weapons and equipment as usual. The armory totals each new item once across all four presets. **Buy & Equip** commits the order. Cancel discards the drafts. When an order is over budget, remove an item or cancel. There is no purchase prompt during missions.

![Career armory showing a Kite and night vision in one order](step115.png)

## What follows you home

- A completed operation pays its base rate. Clean conduct allows bonuses for stealth, optional work, rescues and arrests. Each run charges for ammunition, consumables, armor damage and conduct violations. The balance stops at zero.
- The worst injury can reduce starting health by up to 18 HP and affect handling. Treatment before extraction reduces the carryover. Each mission starts with bleeding stabilized. The hub and range stay safe.
- Going down costs at most one purchased tool, muzzle device, sight or grip, in that order. Every affected preset receives the issued replacement. Core weapons remain available.
- Follow **Continue** through Paper Trail, Short Fuse, Open Channel and Last Watch. Beating another mission earns credits without moving the campaign. Failure leaves the current lead intact.
- Undetected wins with clean conduct delay the next patrol departure by two seconds. Detection or violations advance it by one. Completing either optional task marks one guard post on the next map. Saving the supervisor provides a Security card for Short Fuse. The briefing lists active effects.
- Winning Last Watch in sequence closes the shift. Start another with the same kit, balance and health consequences. The service record shows completed shifts and six recent results. Each number identifies the operation, followed by + for success or − for failure. Lifetime totals start when the profile system is installed. Legacy best times and ranks are preserved.

## Verification

Run the packed build checks with Python and Playwright in Chromium.

```sh
python tests/operators.py
python tests/purchases.py
python tests/contracts.py
python tests/aftercare.py
python tests/campaign.py
```

These checks simulate outcomes. The starting budget, prices and patrol timing remain tuning choices for human playtests.
