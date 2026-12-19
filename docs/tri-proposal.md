# Proposal: the next TRI and pages (after firmware 3.0)

**Agreed by the owner on 19/12/2026 and built** in this repository and in
canfuel (converter firmware 4.0), on `main` since the `-tel3` image went into
the car the same evening, neither flashed nor uploaded yet: the rows below are in `tri/S-AQY.TRI`,
the pages in `docs/pages.md`, *With converter firmware 4.0*. "Today" below
is the file of firmware 3.0, as it stood when this was written.
Written 19/12/2026 at the owner's request: the file is at the display's limit
of 63 rows, but about a third of the rows are on no page. This lists every row
as it stands, what the display's pages can be, and a re-allocation that brings
in the air mass (MAF) and a few more figures of the ECU's second frame.

## 1. What the display offers for a page

oDSS, *Pages* (manual §6.1.4, Figure 14): **eight pages**, each one of **seven
predefined views**, or hidden. A view takes one to six sensors:

| view | sensors | notes |
|---|---|---|
| needle gauge | 1 | needle colour settable |
| two stacked | 2 | A over B |
| one large figure | 1 | |
| four tiles | 4 | A B / C D |
| six tiles | 6 | A B / C D / E F — the densest |
| three with a bar | 3 | the page 8 now (Pedal as a bar) |
| arc gauge | 1 | |

Per sensor: **Show max** (the maximum in the tile's corner; reset by the
button). Beside the pages: min/max **warnings** with a pop-up and the LED
(per row in the TRI: Min, Max, Pop, Blink — and a RefSensor to arm a warning
only above an RPM, say), the **gear page** (below), the shift light (RPM),
and — with the paid licence — the **live log of every sensor in the file**,
on a page or not. So a row off every page is not dead weight if it is logged;
but the converter's diagnostic rows are not used that way.

**Gear.** The display has its own gear indicator: the internal row
`GearCalc` (channel 10, the official row verbatim in `tri/reference/`:
`0;FFF;0;10;0;0;0;0;0;GearCalc;1;0;0;0;0;0;0;1;0;7;255;0;0;0;0;0;`) from RPM
and Speed and the ratios typed into oDSS *Gears* (`docs/sensors.md`,
*GearCalc*, has the values and the clicks: each gear's own ratio, as the
manual's example shows, not the boundaries below; the display shows the
current ratio, rpm per km/h, while Wi-Fi is on). aqyecu already reads the gear
that way for the knock (`tipinscan.GEAR_EDGES`: 1→2 at 10.0, 2→3 16.3, 3→4
23.15, 4→5 29.45 km/h per 1,000 rpm, i.e. about **100, 61, 43, 34 rpm per
km/h** between the gears); oDSS wants each gear's own ratio, which the
manual's Figure 18 settles (139, 78, 50, 38, 31 here). **It costs one row
and no firmware.**

## 2. Every row today (63)

On page = where it sits now. *Keep* = stays as it is.

| # | Row | Source | On page | |
|---|---|---|---|---|
| 1 | RPM | 0x280 | — | keep (shift light, gear) |
| 2 | Speed | 0x1A0 | — | keep (gear) |
| 3 | CLT | 0x288 | 1 | keep |
| 4 | OilTemp | 0x420 | 1 | keep |
| 5 | Adapt2 | 0x608 | 6 | keep |
| 6 | AccelG | 0x5A0 | — | keep (cheap, the car's own) |
| 7 | Altitude | 0x608 | 6 | keep, **off page 6** (≈1.0 all the time) |
| 8 | DisplayVolt | internal | 1 | keep, verbatim |
| 9 | DisplayTemp | internal | — | keep, verbatim |
| 10–13 | FuelNow, FuelAvg, FuelTank, Range | 0x600 | 2 | keep |
| 14–18 | Power, Pedal, Torque, Flow, VddConv | 0x601 | 8, 8, 8, 2, 1 | keep |
| 19 | TripFuel | 0x602 | — | **replace** |
| 20 | TripDist | 0x602 | 2 | keep |
| 21–23 | CanRxErr, CanTxErr, RxLost | 0x603 (JP1) | —, —, 1 | keep |
| 24 | CanOK | 0x603 (JP1) | — | **replace** |
| 25 | DrvIdleMin | 0x609 | 7 | keep |
| 26 | Unhealthy | 0x603 (JP1) | 1 | keep |
| 27 | DataLive | 0x603 (JP1) | — | **replace** |
| 28 | PersistOK | 0x603 (JP1) | — | **replace** |
| 29 | UnhealthyNow | 0x603 (JP1) | — | **replace** |
| 30 | ResetCause | 0x603 (JP1) | — | **replace** |
| 31 | TxRefused | 0x603 (JP1) | — | reserve |
| 32 | Uptime | 0x603 (JP1) | — | reserve |
| 33 | IdleHealth | 0x604 | 3 | keep |
| 34 | IdleSec | 0x604 | — | reserve |
| 35 | MisfIdle | 0x604 | 4 | keep |
| 36 | CylWeak | 0x604 | 3 | keep |
| 37 | WeakBy | 0x604 | — | reserve |
| 38 | Load | 0x604 | 5 | keep |
| 39 | IdleNow | 0x604 | — | reserve |
| 40 | Band1 | 0x604 | 4 | keep |
| 41 | Counting | 0x604 | — | keep (says why Misf reads −1) |
| 42 | MisfValid | 0x604 | — | reserve |
| 43–46 | Rough1–4 | 0x605 | 3 | keep |
| 47–50 | Misf1–4 | 0x606 | 4 | keep |
| 51–54 | DrvHealth, DrvMisf, DrvWeakCyl, DrvWeakBy | 0x609 | 7 | keep |
| 55–59 | PullRetard, PullCyl, DrvRetard, DrvRetCyl, Knocks | 0x607 | 5 (DrvRetard also 7) | keep |
| 60–63 | Lambda, Front, Rear, Adapt1 | 0x608 | 6 | keep |

(The numbers are `docs/sensors.md`'s; 19 rows are on no page: 1, 2, 6, 9, 19,
21, 22, 24, 27–32, 34, 37, 39, 41, 42.)

**Not carried by any row** though the converter sends it (dropped to reach
63; `git show f8ef7de:tri/S-AQY.TRI`): 0x606 b4–7 (DrvMisf by cylinder),
0x609 b3, b5, b6, and the whole of 0x60A, the previous drive's summary.

## 3. What is new, and what it needs

**The ECU's second frame 0x6B1** (`…-tel3`, aqyecu `ecu/README.md`, *A second
frame, 0x6B1*) carries, beside figures VCDS also shows, the **air mass
(003.2)**, the throttle plate (003.3), the ignition byte (003.4), the intake
air (004.4), the idle regulator and learnt idle air (055.2/.3), the four knock
sensors' levels (026), the lambda loops' states, the venting and the
readiness — and **the number of records in the fault memory**.
**Neither of the two needed things exists yet:** the `tel3` image is built
but not written to the car, and **the converter drops 0x6B1 in hardware**
(firmware 3.0 reads 0x6B0 alone). **The display cannot read 0x6B1 itself**
either: the frame is paged by the low three bits of b0, so b1–b7 mean
different things from one frame to the next, and a TRI row has no way to pick
a page.

So the air needs **converter firmware 4.0** (a TRI change, so a MAJOR): it
reads 0x6B1 and sends what the display wants in a frame of its own,
**0x60B**, ten times a second like 0x600, 0x601 and 0x608 — the converter's
transmit slot went from 25 to 20 ms for it (the owner, 19/12/2026), and
0x60A, the previous drive, and its EEPROM record went to pay for it in
program memory. canfuel's `docs/firmware/frames.md`, *0x60B*, has the
layout; this file is only the display's side of it.

| New row | What | Unit / scale at the source | Range for the tile |
|---|---|---|---|
| **Air** | the MAF's air mass, 003.2 | about 0.069 g/s a count, a word | 0–150 g/s |
| **Plate** | throttle plate, 003.3 | 0.434° a count | 0–100 ° |
| **Spark** | ignition advance, 003.4 | 0.75° × (96 − v), °BTDC | −5–50 ° |
| **IAT** | intake air temperature, 004.4 | 1.5 °C × ((v>>1) − 32) | −20–80 °C |
| **Faults** | records in the fault memory | 0–30 | 0–30 (a warning at ≥ 1) |
| **Gear** | the display's own GearCalc | internal, no firmware | 0–7 |

Wanted later, if the owner asks for them, each needs one more row: the idle
regulator (055.2), the learnt idle air (055.3), the knock sensors' level, the
ECU's running time.

## 4. The proposed rows

**Replace in place, nothing inserted or moved** (`CLAUDE.md`: a TRI file is
addressed by position, and the pages with it; so every other row keeps its
place and pages 2–5 and 7 are not touched):

| Slot | Today | Becomes |
|---|---|---|
| 19 | TripFuel | **Air** |
| 24 | CanOK | **Plate** |
| 27 | DataLive | **Spark** |
| 28 | PersistOK | **IAT** |
| 29 | UnhealthyNow | **Faults** |
| 30 | ResetCause | **Gear** (internal `GearCalc`, verbatim) |

Rows 31, 32, 34, 37, 39 and 42 (TxRefused, Uptime, IdleSec, WeakBy, IdleNow,
MisfValid) stay as the **reserve** — and the first was taken the same day:
**EcuVolt**, the ECU's own supply voltage from 0x6B1's page 1 (004.2), in
TxRefused's place (31), for page 1 in DisplayVolt's (the owner, 19/12/2026).
The reserve is then five rows, on no page, and the next wanted figure
takes a slot of them instead of an old one. (Deleting them would shift every
row behind and scramble the pages.) 63 rows stay 63.

## 5. The proposed pages

Six-tile views unless said. **Bold** is new on the page.

| Page | Tiles | Max | For |
|---|---|---|---|
| 1 | CLT, OilTemp, **IAT**, **EcuVolt** (added later the same day, in DisplayVolt's place), Unhealthy, RxLost | CLT, OilTemp, IAT | the car's and the converter's state (VddConv leaves the page; the row stays) |
| 2 | FuelNow, FuelAvg, Flow, FuelTank, Range, TripDist | all | fuel — as now |
| 3 | Rough1–4, IdleHealth, CylWeak | as now | the idle: roughness — as now |
| 4 | Misf1–4, MisfIdle, Band1 | as now | the idle: misfires — as now |
| 5 | PullRetard, DrvRetard, PullCyl, DrvRetCyl, Knocks, Load | as now | the knock control — as now |
| 6 | Lambda, Front, Rear, Adapt1, Adapt2, **Air** | Front, Rear, Air | the mixture: **Air replaces Altitude** — the air mass against the lambda adaptation, the question the MAF swap raised |
| 7 | DrvHealth, DrvMisf, DrvIdleMin, DrvWeakCyl, DrvWeakBy, **Faults** | none | this drive's summary; **Faults replaces the DrvRetard that page 5 already has** — photographed after the drive, the fault count goes with it |
| 8 | **Air**, **Plate**, **Spark**, Torque, Power, **Gear** | Air, Spark, Torque, Power | driving and the pulls: the air, the plate and the ignition against the torque, in the gear — the knock by gear and the throttle model on one page |

Notes:

- **Page 8 gives up the Pedal bar** (the three-with-a-bar view), which the
  six-tile view cannot show. The Pedal row stays (the converter's torque rule
  reads the pedal itself, not the row); put it back as a bar by choosing the
  three-with-a-bar view with Air, Torque and Pedal if the bar is missed more
  than Plate, Spark and Gear.
- **Air is on two pages** on purpose: 6 for the mixture, 8 for the pull.
- **Faults ≥ 1 as a warning** (Max 0.5, Pop on): the display says it when the
  engine files a fault, without the laptop. The row's range is the one thing
  to get right before the upload.
- **Until firmware 4.0 and the `tel3` image are in the car** Air, Plate, Spark,
  IAT and Faults read 0 (no frame at all, as the rows of any missing
  converter do): the file can go up first, Gear works at once.
- After the upload, **put the pages in again, then upload the TRI file once
  more** if RPM or others vanish (`CLAUDE.md`, *The display loses its sensor
  definitions*).
