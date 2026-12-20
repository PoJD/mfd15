# A suggested page layout

The owner's eight pages for `tri/S-AQY.TRI` (display firmware 4.112; eight
pages of at most six sensors is all it has). The first table is firmware
3.0's; **firmware 4.0's, on the display since 20/12/2026, is below it**, and
`tri/pages.json` holds it for `tools/odss.py` (`docs/odss-script.md`).

Tiles are given left to right, top to bottom. **Max** names the tiles that
show their maximum in the corner.

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 1 | CLT, OilTemp, DisplayVolt, VddConv, RxLost, Unhealthy | all | the car's and the converter's state |
| 2 | FuelNow, FuelAvg, Flow, FuelTank, Range, TripDist | all | fuel |
| 3 | Rough1, Rough2, Rough3, Rough4, IdleHealth, CylWeak | all but CylWeak | the idle now: how rough each cylinder runs |
| 4 | Misf1, Misf2, Misf3, Misf4, MisfIdle, Band1 | all but Band1 | the idle now: each cylinder's misfires in the last 60 s of it |
| 5 | PullRetard, DrvRetard, PullCyl, DrvRetCyl, Knocks, Load | PullRetard, DrvRetard, PullCyl | the knock control |
| 6 | Front, Rear, Lambda, Altitude, Adapt1, Adapt2 | Front, Rear | the mixture |
| 7 | DrvHealth, DrvMisf, DrvIdleMin, DrvRetard, DrvWeakCyl, DrvWeakBy | none | this drive's summary |
| 8 | Pedal (a bar), Torque, Power | Torque, Power | driving |

- **RxLost and Unhealthy need JP1** on the converter; without it they read 0.
- **After a drive, pages 3, 4, 6 and 7 are the ones to photograph**, standing
  at a warm idle of at least a minute and before the ignition goes off: the
  drive's figures start again with the next one, and the previous drive has
  no rows. Page 5 as well after a full-throttle pull; page 7 if only one.
- **Page 4 at −1**: with Band1 0 the crank wheel is not learnt yet; with
  Band1 1 the ECU is not counting misfires at the moment, as with the engine
  stopped.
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
| 8 | Torque, Power, **Air**, **Spark**, **Plate**, **GearCalc** | Air, Spark, Torque, Power | driving and the pulls, in the gear; the Pedal bar given up for the six-tile view |

- **GearCalc needs each gear's ratio typed into oDSS** (*Configuration* →
  *Gears*: 139, 78, 50, 38, 31, then 1 and 1) **and RPM and Speed on the
  same page** as its sensors B and C (manual Figure 16). Whether it finds
  them as the sixth tile is not known; if it stays at 0, page 8 becomes
  GearCalc, RPM, Speed and three of the rest. `docs/sensors.md`,
  *GearCalc*, has every click. It works with no converter.
- **Fault pops up** at any code, for 3 s: the display's own *General settings*,
  *Popup*, has to be on for it (it was off until 20/12/2026), and Fault is the
  only row with a pop-up. Whether the pop-up shows the code is not yet seen;
  the tile does: 300 is P0300. The rest read "not known" until the
  converter's 4.0 and the `-tel3` image are both in.
- Upload the TRI file, set the pages, then **upload the TRI file once more**
  if RPM or others go missing.
