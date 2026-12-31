# A suggested page layout

The owner's eight pages for `tri/S-AQY.TRI` (display firmware 4.112; eight
pages of at most six sensors is all it has). The first table is firmware
3.0's; firmware 4.0's is below it (`git show 55d3637:tri/pages.json`), and
then firmware 5.0's, one tile on from it and on the display since
21/12/2026, and **7.0's, at the end, on the display since 23/12/2026**.
**`tri/pages.json` and `tri/S-AQY.TRI` are 10.0's, on the display since 31/12/2026**
(*With converter firmware 10.0*, at the end), for `tools/odss.py`
(`docs/odss-script.md`); before them it held 9.0's file with 7.0's pages
(`git show 9692387:tri/pages.json`). In the
tables before 7.0's **DrvMisf is what 7.0 calls DrvMisfIdle**.

Tiles are given left to right, top to bottom. **Max** names the tiles that
show their maximum in the corner.

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 1 | CLT, OilTemp, DisplayVolt, VddConv, RxLost, Unhealthy | all | the car's and the converter's state |
| 2 | FuelNow, FuelAvg, Flow, FuelTank, Range, TripDist | all | fuel |
| 3 | Rough1, Rough2, Rough3, Rough4, IdleHealth, CylWeak | all but CylWeak | the idle now: how rough each cylinder runs |
| 4 | Misf1, Misf2, Misf3, Misf4, MisfIdle, Learn | all but Learn | the idle now: each cylinder's misfires in the last 60 s of it |
| 5 | PullRetard, DrvRetard, PullCyl, DrvRetCyl, Knocks, Load | PullRetard, DrvRetard, PullCyl | the knock control |
| 6 | Front, Rear, Lambda, Altitude, Adapt1, Adapt2 | Front, Rear | the mixture |
| 7 | DrvHealth, DrvMisf, DrvIdleMin, DrvRetard, DrvWeakCyl, DrvWeakBy | none | this drive's summary |
| 8 | Pedal (a bar), Torque, Power | Torque, Power | driving |

- **RxLost and Unhealthy need JP1** on the converter; without it they read 0.
- **After a drive, pages 3, 4, 6 and 7 are the ones to photograph**, standing
  at a warm idle of at least a minute and before the ignition goes off: the
  drive's figures start again with the next one, and the previous drive has
  no rows. Page 5 as well after a full-throttle pull; page 7 if only one.
- **Page 4 at −1**: with Learn 0 or 1 the crank wheel is not learnt yet;
  with Learn 10 or 11 the ECU is not counting misfires at the moment, as
  with the engine stopped. **Learn** (converter 6.0, in Band1's place), two
  digits: the tens band 1 learnt, the units the ECU's idle trim running
  (`-tel8`) — 0, 1, 10, 11; the brake's gesture turns the units on and off (canfuel's `frames.md`, *0x6B8 …
  the ECU's trim switched by the brake*). **From converter 8.0 Learn is
  three digits, each 1 or 2** (*With converter firmware 8.0*, at the end):
  what was 0 or 1 is 11x and 12x, what was 10 or 11 is 21x and 22x; **from
  9.0 four** (*With converter firmware 9.0*).
- **Six tiles rather than four for figures with two decimals**: the four-tile
  page's larger digits run into the neighbouring tile (`-4.69`).
- After changing a page, upload the TRI file again if RPM or other rows go
  missing (`CLAUDE.md`, *The display loses its sensor definitions*).

## With converter firmware 4.0 (on the display since 20/12/2026)

The pages that go with firmware 4.0's file (`docs/tri-proposal.md`, agreed
by the owner on 19/12/2026), once the converter's 4.0 and an ECU image
ending in `-tel3` are in the car. Pages 2 to 5 do not change.

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 1 | CLT, OilTemp, **EcuVolt**, **IAT**, Unhealthy, RxLost | CLT, OilTemp, IAT | the car's and the converter's state; EcuVolt, the voltage the ECU measures, in DisplayVolt's place; VddConv and DisplayVolt leave the page, their rows stay |
| 6 | Front, Rear, Lambda, **Air**, Adapt1, Adapt2 | Front, Rear, Air | the mixture, what belongs together on one line; Air in Altitude's place |
| 7 | DrvHealth, DrvMisf, DrvIdleMin, DrvWeakCyl, DrvWeakBy, **Fault** | none | this drive's summary; Fault, the code each in turn, in the place of DrvRetard, which page 5 has |
| 8 | Torque, Power, **Air**, **Spark**, **Plate**, **PullRetard** | Air, Spark, Torque, Power | driving and the pulls; the Pedal bar given up for the six-tile view |

- **PullRetard took GearCalc's place on page 8** (the owner, 20/12/2026):
  GearCalc read 0 as the sixth tile, with neither RPM nor Speed on the page,
  and the gear is known without it. PullRetard, on page 5 as well, says how
  much of the spark the knock control took in the pull running or the last
  one. Not Pedal: this car's throttle is on a cable, so it says what Plate
  does. GearCalc's row and the ratios in oDSS stay (`docs/sensors.md`,
  *GearCalc*).
- **Fault shows the code in its tile**: 300 is P0300. The display's warning
  pop-up stays **off** (*General settings*, *Popup*, 0 s): tried on
  20/12/2026, it kept flashing and covered the bottom row, and the engine
  light says enough (the owner). The rest read "not known" until the
  converter's 4.0 and the `-tel3` image are both in.
- Upload the TRI file, set the pages, then **upload the TRI file once more**
  if RPM or others go missing.

## With converter firmware 5.0 — CylConfig on page 3 (on the display 21/12/2026)

**The owner's pages for firmware 5.0's file** (20/12/2026 night): 4.0's with
one tile changed (`git show 2d7f712:tri/pages.json`). They went up with 5.0's TRI
(`python tools/odss.py all`), together with the converter's 5.0.

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 3 | Rough1, Rough2, Rough3, Rough4, IdleHealth, **CylConfig** | all but CylConfig | the idle now: how rough each cylinder runs, and which four idle bytes the ECU uses for it |

- **CylConfig took CylWeak's place** (the owner's choice): on the idle's
  page, beside the four figures it is meant to move. The roughest cylinder
  is read off Rough1 to Rough4 on the same page, and the drive's is
  DrvWeakCyl on page 7. CylWeak's row stays in the file, on no page.
- **No Max and no Highlight on CylConfig**: it is a label, and a maximum of
  it means nothing (`docs/sensors.md`, *CylConfig*).
- What the tile shows: 2154 on the image's own four, −1 "not known" —
  which is all it reads until the converter's 5.0 and an ECU image ending
  in `-tel6` are both in.
- **Not page 8** (the owner, 20/12/2026 night): the tile was first laid
  out there in Air's place, as the specification it was built from
  proposed (aqyecu's `docs/audit/engine-health/AQY-tel6-CylConfig.md`,
  §3.3), in a file of its own beside the owner's pages. He did not want
  it there, and the file is gone
  (`git show 177b511:tri/pages-cylconfig.json`).
- Upload the TRI file, set the pages, then **upload the TRI file once more**
  if RPM or others go missing.

## With converter firmware 7.0 — DrvMisf on page 4 (on the display since 23/12/2026)

**The owner's pages for firmware 7.0's file** (23/12/2026), in
`tri/pages.json`: two tiles changed. They went up with 7.0's TRI
(`python tools/odss.py all`) the day the converter's 7.0 went into the car.

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 4 | Misf1, Misf2, Misf3, Misf4, **DrvMisf**, Learn | Misf1 to Misf4 | the misfires: each cylinder's in the last 60 s of idle, and every one of the whole drive |
| 7 | DrvHealth, **DrvMisfIdle**, DrvIdleMin, DrvWeakCyl, DrvWeakBy, Fault | none | this drive's summary, as before: DrvMisfIdle is the old DrvMisf under its new name |

- **DrvMisf took MisfIdle's place**: MisfIdle is Misf1 to Misf4 added up,
  and they stand beside it. Its row stays in the file, on no page.
- **DrvWeakBy stays on page 7**: aqyecu's `tools/displaylog.py` compares
  drives by it, off the photographs of that page.
- **No Max on DrvMisf**: it only ever rises through a drive.

## With converter firmware 8.0 — Learn's three digits (on the display since 25/12/2026)

**The pages are 7.0's; `tri/pages.json` is unchanged.** The TRI of 8.0
(25/12/2026) changes what one tile reads, page 4's sixth:

- **Learn is three digits, each 1 or 2** (the owner, 24/12/2026): the
  hundreds the crank wheel's band 1 (2 learnt), the tens the ECU's idle
  trim (2 running; the brake's gesture switches it), the units the idle's
  air (2 learnt: the ECU's idle regulator at nought at a warm standing
  idle). **222 is everything learnt and running**; 221 after a write of the
  ECU until its idle has learnt; with 1xx the misfire tiles beside it stand
  at −1. −1 is "not known", without the ECU's frames.
- **It went up with the converter's 8.0**, the two together, and only the
  definitions changed: `python tools/odss.py tri`. 8.0 with 7.0's file
  sends 111 to 222 into a row whose Max is 12, and what the display draws
  then is not known; this file with a converter before 8.0 reads 0, 1, 10
  or 11.
- **Max and Highlight warnings stay off** for the tile, as for CylConfig.

## With converter firmware 9.0 — Learn's four digits (on the display since 25/12/2026)

**The pages are 7.0's; `tri/pages.json` is unchanged.** The TRI of 9.0
(25/12/2026) changes what one tile reads, page 4's sixth:

- **Learn is four digits, each 1 or 2** (the owner, 25/12/2026): the
  thousands the crank wheel's band 1 (2 learnt), the hundreds the idle's
  air (2 learnt), the tens the ECU's idle trim (2 running; the brake's
  gesture switches it), the units the last tooth's law of the idle's spark
  (2 in force; the parking brake's gesture switches it, canfuel's
  `frames.md`, *0x6B8 … the parking brake*). **2222 is all four**; 2221 the
  law switched off; 2122 or 1122 after a write of the ECU until it has
  learnt; with 1xxx the misfire tiles beside it stand at −1. −1 is "not
  known", without the ECU's frames.
- **It went up with the converter's 9.0**, the two together, and only the
  definitions changed: `python tools/odss.py tri`. **One without the other
  reads −1** in this tile and nothing else is touched: Learn moved from
  0x604 b6 to 0x609 b5-6, and each version sends the other's place as 0.
- **Four digits on a six-tile page**: CylConfig has stood so on page 3 since
  5.0.
- **With the same file CLT turns yellow at 105 °C and OilTemp at 110** (the
  owner, 25/12/2026; 110 and 115 before), on page 1, whose tiles have
  Highlight on already. No lamp and no pop-up.
- **Max and Highlight warnings stay off** for the tile, as for CylConfig.

## With converter firmware 10.0 — the knocks by cylinder and the soft tyre (on the display since 31/12/2026)

**The owner's pages for firmware 10.0's file** (30/12/2026), in
`tri/pages.json`: pages 1 and 5 change, the rest are 7.0's. They went up with
10.0's TRI (`python tools/odss.py all`) the day the converter's 10.0 was flashed,
31/12/2026, and the owner found everything in order; the knocks he confirms once
more on a drive.

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 1 | CLT, OilTemp, EcuVolt, IAT, **Tire**, **Knocks** | CLT, OilTemp, IAT | the car's state; the soft tyre, 0 when there is none; the knocks of all the drive's pulls |
| 5 | **Knock1, Knock2, Knock3, Knock4**, DrvRetard, DrvRetCyl | Knock1 to Knock4 | the knock control: the pull's knocks by cylinder, and the drive's largest retard with the cylinder it was on |

- **Tire and Knocks took the places of Unhealthy and RxLost**, which came from
  0x603; the converter sends that frame no more.
- **PullRetard stays on page 8**, where the pulls are watched; PullCyl and Load
  leave page 5 and keep their rows.
- **Max on Knock1 to Knock4** is the worst pull's of the drive, beside the
  last pull's.
- **Tire turns yellow at any wheel**, Highlight on; no pop-up.
- **Page 4's Misf1 to Misf4 count while moving too**: the same tiles, no longer
  the idle's alone.
- **One without the other is wrong and does not look it**: 9.1 with this file
  shows the idle's seconds and misfires as knocks, 10.0 with 9.0's file the
  knocks as those.
