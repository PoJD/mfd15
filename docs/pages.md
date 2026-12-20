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

## With converter firmware 5.0 — a page for CylConfig, proposed

**Not the owner's pages: a layout ready to take**, for the time the idle's
four bytes are being tried (`docs/sensors.md`, *CylConfig*). `tri/pages.json`
is not changed by it. One tile moves:

| Page | Tiles | Max | What it is for |
|---|---|---|---|
| 8 | Torque, Power, **CylConfig**, Spark, Plate, PullRetard | Spark, Torque, Power | driving and the pulls; CylConfig in the place of Air, which page 6 has as well |

- **No Max and no Highlight on CylConfig**: it is a label, and a maximum of
  it means nothing.
- `tri/pages-cylconfig.json` is `tri/pages.json` with that one tile, and
  `python tools/odss.py pages --pages tri/pages-cylconfig.json` sets it
  (`all` with the TRI, which 5.0 needs anyway); without `--pages` the
  script sets the owner's pages back. `tools/test_odss.py` holds the two
  files to that one difference.
- What the tile shows: 2154 on the image's own four, −1 "not known".

