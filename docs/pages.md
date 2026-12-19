# A suggested page layout

The owner's eight pages for `tri/S-AQY.TRI` with converter firmware 3.0, read
off the display on 19/12/2026 (display firmware 4.112; eight pages of at most
six sensors is all it has). A suggestion: the pages are the display's own
setting, made in oDSS under *Pages*, and no file here carries them.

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
