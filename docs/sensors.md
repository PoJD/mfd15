# Sensors in S-AQY.TRI — full description

VW PQ34 with the AQY engine (2.0 l / 85 kW), powertrain CAN at 500 kbps.
*(Written for, and verified on, a CANchecked MFD15 Gen2 display.)*

---

## Overview

| # | Name in TRI | What it is | Source | Works without the converter? |
|---|---|---|---|---|
| 1 | RPM | engine speed | 0x280 b2-3 | ✅ yes |
| 2 | Speed | vehicle speed | 0x1A0 b2-3 | ✅ yes |
| 3 | CLT | coolant temperature | 0x288 b1 | ✅ yes |
| 4 | OilTemp | oil temperature | 0x420 b3 | ✅ yes |
| 5 | Adapt2 | adaptation 032.2, % | 0x608 b5 | ❌ converter and a `-tel2` ECU image |
| 6 | AccelG | lateral (cornering) acceleration | 0x5A0 b0 | ✅ yes |
| 7 | Altitude | altitude factor (006.4) | 0x608 b6 | ❌ converter and a `-tel2` ECU image |
| 8 | DisplayVolt | display supply voltage (= car's 12 V) | MFD internal sensor | ✅ yes |
| 9 | DisplayTemp | the display's own temperature | MFD internal sensor | ✅ yes |
| 10 | FuelNow | instantaneous consumption, l/100 km moving, l/h standing | 0x600 b0-1 | ❌ needs converter |
| 11 | FuelAvg | average consumption since the last fill | 0x600 b2-3 | ❌ needs converter |
| 12 | FuelTank | fuel in tank, damped | 0x600 b4-5 | ❌ needs converter |
| 13 | Range | range estimate, km | 0x600 b6-7 | ❌ needs converter |
| 14 | Power | power, kW, offset −64 | 0x601 b0 | ❌ needs converter |
| 15 | Pedal | accelerator pedal, % | 0x601 b1 | ❌ needs converter |
| 16 | Torque | net torque, Nm, signed | 0x601 b2-3 | ❌ needs converter |
| 17 | Flow | fuel flow, l/h | 0x601 b4-5 | ❌ needs converter |
| 18 | VddConv | the 5 V rail as the converter sees it | 0x601 b6-7 | ❌ needs converter |
| 19 | Air | the air mass, g/s (003.2, the MAF) | 0x60B b0-1 | ❌ converter 4.0 and a `-tel3` ECU image |
| 20 | TripDist | distance since the last fill | 0x602 b4-7 | ❌ needs converter |
| 21 | TankL | the fuel in the tank as the cluster sends it, whole litres | 0x320 b2 mask 7F | ✅ yes |
| 22 | FuelCntRaw | the ECU's fuel counter, µl | 0x480 b2-3 mask 7FFF | ✅ yes |
| 23 | TripFuel | fuel burnt since the last fill, l | 0x602 b0-3 | ❌ needs converter |
| 24 | Plate | throttle plate, ° (003.3) | 0x60B b2 | ❌ converter 4.0 and a `-tel3` ECU image |
| 25 | DrvIdleMin | this drive: warm idle, min | 0x609 b0 | ❌ needs converter |
| 26 | Tire | the soft tyre: 0 none, 1 front left (the driver's), 2 front right, 3 rear right, 4 rear left | 0x604 b6 | ❌ converter 10.0 |
| 27 | Spark | ignition advance, °BTDC (003.4) | 0x60B b3 | ❌ converter 4.0 and a `-tel3` ECU image |
| 28 | IAT | intake air temperature, °C (004.4) | 0x60B b4 | ❌ converter 4.0 and a `-tel3` ECU image |
| 29 | Fault | a fault's P-code without its P (P0300 is 300), each in turn; 0 the memory empty | 0x60B b5-6 | ❌ converter 4.0 and a `-tel3` ECU image |
| 30 | GearCalc | the gear, from RPM, Speed and the ratios in oDSS | MFD internal sensor | ✅ yes |
| 31 | EcuVolt | the supply voltage the ECU measures, V (004.2) | 0x60B b7 | ❌ converter 4.0 and a `-tel3` ECU image |
| 32 | CylConfig | which four idle fuel bytes the ECU uses, a digit a cylinder (1254) | 0x607 b5-6 | ❌ converter 5.0 and a `-tel6` ECU image |
| 33 | IdleHealth | how evenly the engine idles, 0x280 | 0x604 b0 | ❌ needs converter |
| 34 | Knock1 | cylinder 1's knocks in the pull running or the last one, as the ECU decided them | 0x604 b1 | ❌ converter 10.0 and ECU release 19 |
| 35 | Knock2 | cylinder 2's knocks in the pull running or the last one, as the ECU decided them | 0x604 b2 | ❌ converter 10.0 and ECU release 19 |
| 36 | Knock3 | cylinder 3's knocks in the pull running or the last one, as the ECU decided them | 0x604 b3 | ❌ converter 10.0 and ECU release 19 |
| 37 | Knock4 | cylinder 4's knocks in the pull running or the last one, as the ECU decided them | 0x604 b4 | ❌ converter 10.0 and ECU release 19 |
| 38 | Load | the ECU's load, % as VCDS shows it (4.0; the raw A6 before) | 0x604 b5 | ❌ converter 4.0 and a `-tel3` ECU image |
| 39 | DrvMisf | this drive: every misfire, the four cylinders together, idle and load (IdleNow until converter 7.0) | 0x609 b3 | ❌ converter 7.0 and a `-tel2` ECU image |
| 40 | Learn | four digits, each 1 or 2 (converter 9.0): the thousands crank wheel band 1 learnt, the hundreds the idle's air learnt, the tens the ECU trims its idle bytes, the units the last tooth's law of the idle's spark in force — 1111 to 2222 (three digits in 8.0, two from 6.0 to 7.5, on 0x604 b6; Band1 until 6.0) | 0x609 b5-6 | ❌ converter 9.0 and a `-tel9` image |
| 41 | Counting | flag: misfire detection on | 0x604 b7 mask 08 | ❌ converter and a `-tel2` ECU image |
| 42 | MisfValid | flag: both, a counting second | 0x604 b7 mask 10 | ❌ converter and a `-tel2` ECU image |
| 43 | Rough1 | cylinder 1's roughness (VCDS 202) | 0x605 b0-1 | ❌ converter and a `-tel2` ECU image |
| 44 | Rough2 | cylinder 2's roughness (VCDS 202) | 0x605 b2-3 | ❌ converter and a `-tel2` ECU image |
| 45 | Rough3 | cylinder 3's roughness (VCDS 202) | 0x605 b4-5 | ❌ converter and a `-tel2` ECU image |
| 46 | Rough4 | cylinder 4's roughness (VCDS 202) | 0x605 b6-7 | ❌ converter and a `-tel2` ECU image |
| 47 | Misf1 | cylinder 1's misfires, the last 60 s the ECU counted in, standing or moving | 0x606 b0 | ❌ converter and a `-tel2` ECU image |
| 48 | Misf2 | cylinder 2's misfires, the last 60 s the ECU counted in, standing or moving | 0x606 b1 | ❌ converter and a `-tel2` ECU image |
| 49 | Misf3 | cylinder 3's misfires, the last 60 s the ECU counted in, standing or moving | 0x606 b2 | ❌ converter and a `-tel2` ECU image |
| 50 | Misf4 | cylinder 4's misfires, the last 60 s the ECU counted in, standing or moving | 0x606 b3 | ❌ converter and a `-tel2` ECU image |
| 51 | DrvHealth | its mean IdleHealth | 0x609 b1 | ❌ needs converter |
| 52 | DrvMisfIdle | its misfires a minute of warm idle (named DrvMisf until converter 7.0) | 0x609 b2 | ❌ converter and a `-tel2` ECU image |
| 53 | DrvWeakCyl | its roughest cylinder | 0x609 b7 mask 1C | ❌ converter and a `-tel2` ECU image |
| 54 | DrvWeakBy | its roughest cylinder's excess | 0x609 b4 | ❌ converter and a `-tel2` ECU image |
| 55 | PullRetard | knock control's largest retard, last pull, °CA | 0x607 b0 | ❌ converter and a `-tel2` ECU image |
| 56 | PullCyl | on which cylinder | 0x607 b1 | ❌ converter and a `-tel2` ECU image |
| 57 | DrvRetard | the largest of the drive's pulls, °CA | 0x607 b2 | ❌ converter and a `-tel2` ECU image |
| 58 | DrvRetCyl | on which cylinder | 0x607 b3 | ❌ converter and a `-tel2` ECU image |
| 59 | Knocks | the knocks of all the drive's pulls, as the ECU decided them | 0x607 b4 | ❌ converter 10.0 and ECU release 19 |
| 60 | Lambda | lambda controller, % (033.1) | 0x608 b0-1 | ❌ converter and a `-tel2` ECU image |
| 61 | Front | front probe, V (033.2) | 0x608 b2 | ❌ converter and a `-tel2` ECU image |
| 62 | Rear | rear probe, V (036.1) | 0x608 b3 | ❌ converter and a `-tel2` ECU image |
| 63 | Adapt1 | adaptation 032.1, % | 0x608 b4 | ❌ converter and a `-tel2` ECU image |

Ten rows read the car's bus or the display itself and work with no
converter at all. Without one, the eleven rows of 0x600–0x602 read 0 and the
rows of 0x604–0x60B their "not known" (below); every row fed from the ECU's own frame 0x6B0
needs an ECU image that sends it (`-tel2`, aqyecu's `ecu/README.md`),
the six of 0x60B converter firmware 4.0 and an image that sends the second
frame 0x6B1 as well (`-tel3`), and CylConfig converter firmware 5.0 and an
image that sends the status 0x6B2 (`-tel6`). **The
rows were laid out anew with converter firmware 3.0** (19/12/2026): the
car's, the display's, then 0x600 to 0x60A in order (4.0 put six rows of
its own in the places of six, below). The numbers above are
the positions.

**63 rows, because the display offers no more** (the owner, 19/12/2026,
firmware 4.112): the file then had 81 and the page editor's list of sensors
ended at the 63rd, so the eighteen behind it could not be put on a page.
Seven of those were wanted there and **took the places of seven rows
dropped**, so every other row kept its position and the pages with it:
Adapt2 for TankL, Altitude for FuelCntRaw, DrvIdleMin for Silent (a silent
build transmits nothing, so it could never read 1), and DrvHealth, DrvMisf,
DrvWeakCyl and DrvWeakBy for DrvMisf1-4. The converter still sends what has
no row: 0x606 b4-7 and 0x604's IdleNow (until 7.0 also 0x609 b3, b5 and b6,
copies of Knocks, Adapt1 and Adapt2, and until 4.0 the whole of 0x60A). `git show f8ef7de:tri/S-AQY.TRI`
has their rows; a new one costs an old one.

**Converter firmware 4.0's file** (built 19/12/2026, on the display and in the car since 20/12/2026)
gives up seven rows no page showed for the ECU's second frame and the gear,
in their places: **Air** for TripFuel (19), **Plate** for CanOK (24),
**Spark** for DataLive (27), **IAT** for PersistOK (28), **Fault** for
UnhealthyNow (29), **GearCalc** for ResetCause (30) and **EcuVolt** for
TxRefused (31).
`docs/tri-proposal.md` has the reasoning and the pages that go with it;
`git show 6019491:tri/S-AQY.TRI` has the rows given up.

**Converter firmware 5.0's file** (written 20/12/2026; **on the display since
21/12/2026**, and CylConfig read in the car that night, *CylConfig* below; 4.0's is
`git show 55d3637:tri/S-AQY.TRI`) gives up one more row no page showed:
**CylConfig** for Uptime (32), which needed JP1 (*CylConfig*, below).

**Converter firmware 7.0's file** (written 23/12/2026, on the display since
the same day; 6.0's is `git show c1ea5fc:tri/S-AQY.TRI`) gives up one more row no
page showed: **DrvMisf** for IdleNow (39), and the row that had that name is
**DrvMisfIdle** (52), its place and its figure unchanged.

**Converter firmware 8.0's file** (written 25/12/2026, on the display
since the same day; 7.0's is `git show
c230796:tri/S-AQY.TRI`) gives up no row: **Learn** (40) reads three digits,
each 1 or 2, where it read two, and its Max is 223 for 12 (*CylConfig*,
below). The pages are 7.0's.

**Converter firmware 9.0's file** (written 25/12/2026, on the display
since the same day; 8.0's is `git show cb0fd07:tri/S-AQY.TRI`) gives up no row either:
**Learn** (40) reads four digits and **moves to 0x609 b5-6**, a word, for
they are over a byte; its Max is 2223 (*CylConfig*, below). The pages are
7.0's.

**Converter firmware 10.0's file** (written 30/12/2026, on the display since 31/12/2026;
9.0's is `git show 9692387:tri/S-AQY.TRI`) gives up eight rows: **Knock1 to
Knock4** (34–37) for IdleSec, MisfIdle, CylWeak and WeakBy, **Tire** (26) for
Unhealthy, and in the places of 0x603's other three (21–23), which the converter
sends no more, **TankL**, **FuelCntRaw** and **TripFuel**, which the display has
held before; no page shows those three. Pages 1 and 5 change (`docs/pages.md`,
*With converter firmware 10.0*).

This file describes the rows that need more than a line; the frames
themselves, byte by byte, are `canfuel/docs/firmware/frames.md`.

> **Verified on hardware up to firmware 2.1.** The TRI of 2.0/2.1 has been
> uploaded through oDSS and checked in the vehicle with the converter fitted.
> Every channel marked ✅ shows correct values, and so did the converter's.
> **This file is the TRI of firmware 3.0, uploaded 19/12/2026**: the
> file loads; its rows of 0x604 to 0x609 have been read with the engine
> stopped only. Front, Rear and Altitude show two
> decimals: three do not fit a tile. The cut to 63 rows is on the
> display, and Adapt2, Altitude and the Drv rows can be put on a page.
> **The file of firmware 4.0** (Air, Plate, Spark, IAT, Fault, GearCalc, EcuVolt;
> Lambda and Front at one decimal) is offline-validated only: it goes up
> with the converter's 4.0, once the `-tel3` image is verified in the
> car.

---

## RPM — engine speed

- **Source:** 0x280 (Motor 1) bytes 2–3, little endian
- **Formula:** `raw × 0.25` = rpm
- **Verified:** idle raw 0x0C76 = 3190 → 797 rpm; log 05 raw 11741 → 2935 rpm
- **Range:** 0–8000; exactly 0 with the engine off
- **Note:** the ECU sends 0x280 every ~10.5 ms, making it the fastest reliable
  "clock" on the bus. The converter firmware uses it for timing even though it
  has its own timer.

## Speed — vehicle speed

- **Source:** 0x1A0 (Motor 2) bytes 2–3, little endian
- **Formula:** `raw × 0.005` = km/h
- **Validity:** the value is valid **only when byte 1 == 0x40**. After the
  ignition is switched on the message runs an init ramp for ~0.4 s (raw falls
  464 → 0) during which byte 1 is 0x43. That has to be discarded, otherwise the
  converter would briefly see 2.3 km/h out of nowhere.

  > **Correction from phase 0.** Byte 1 is a bit field, not a single value.
  > 0x48 and 0x50 are equally valid states and 0x48 is in fact the majority in
  > `07_accel.txt`. The correct rule is `(b1 & 0x40) && !(b1 & 0x03)`. See
  > `canfuel/docs/firmware/can-decoding.md`.

- **Factor 0.005, not 0.01:** determined from the fact that the whole test
  drive was in first gear — max raw 3879 → 19.4 km/h at ~2560 rpm, which fits
  first gear. With a factor of 0.01 it would come out as 38.8 km/h, which first
  gear cannot do.
- **Cross-check:** 0x4A0 carries four wheel speeds as 16-bit LE, where
  `(raw >> 1) × 0.01` km/h and bit 0 is the direction of rotation. It agrees
  with 0x1A0 to within ±1 km/h.

## CLT — coolant temperature

- **Source:** 0x288 (Motor 3) byte 1
- **Formula:** `raw × 0.75 − 48` = °C
- **Yellow from 105 °C** (*the owner*, 25/12/2026; 110 before): over what the
  fan's cycle reaches, 100.5 °C, and over the highest of the 135 captures in
  aqyecu, 102.75. Pop and blink stay off.
- **Fault value:** 0xFF
  It would reach the display as 143 °C, a latched maximum like OilTemp's
  fault value, see #10. No log has ever shown 0x288 b1 sending it, warm or cold, engine
  running or not.
- **Verified:** a monotonic warm-up curve across all five logs,
  68 → 90 → 94.5 → 99 → 100.5 °C. Also confirmed by an external source
  (the OSM wiki on VW-CAN).
- **Note:** the same temperature also appears in 0x420 byte 4, but damped by
  the instrument cluster (slower rise so the needle does not jump). 0x288 is
  the better choice for the display.

## FuelNow — instantaneous consumption

- **Source:** converter frame 0x600 bytes 0–1, big endian
- **Formula:** `raw × 0.1` = l/100 km
- **How the converter computes it:** from the counter in 0x480 (µl) and the
  speed from 0x1A0. `l/100km = (µl/s ÷ metres/s) × 0.1`
- **Corner case:** below 5 km/h it sends 999 → the display shows 99.9. That is
  intentional, the same as OEM trip computers do.

  > **Correction from phase 0.** The threshold ended up at 4.0 km/h and below
  > it the channel switches to l/h rather than clamping. See
  > `canfuel/docs/firmware/frames.md`.

- **Smoothing:** a window of four quarters, 0.75–1 s, otherwise the number
  dances unreadably (`canfuel/src/config.h`).

## FuelAvg — average consumption

- **Source:** 0x600 bytes 2–3, big endian
- **Formula:** `raw × 0.1` = l/100 km
- **How the converter computes it:** as the ratio of two accumulators — total
  microlitres consumed ÷ total metres driven. **Not** as an average of
  instantaneous values; that would be mathematically wrong (standing at a red
  light with infinite instantaneous consumption would destroy the average).
- **Persistence:** the accumulators are written to EEPROM at most every 20 s
  and only on a change, circular buffer, 64 slots (`PERSIST_INTERVAL_MS`);
  never in the middle of a full-throttle pull (firmware 3.0).
- **Reset:** will hook into the cluster's trip reset if it turns out trip
  kilometres are broadcast on the bus. Otherwise a Can Switch from the MFD15.

  > **Superseded in phase 0.** The reset is now tied to refuelling, which needs
  > neither a sniff nor a licence. See `canfuel/docs/firmware/refuel-reset.md`.

## FuelTank — fuel in tank (damped)

- **Source:** 0x600 bytes 4–5, big endian
- **Formula:** `raw × 0.1` = litres
- **Difference from TankL (#11):** the same quantity, but run through a 128 s
  time constant in the converter. The float in the tank sloshes on every corner
  and every brake application; the raw value would jump around on the display.
  This is the channel that actually makes sense to show.

## Range — range estimate

- **Source:** 0x600 bytes 6–7, big endian
- **Formula:** `raw × 1` = km
- **How the converter computes it:** `litres remaining ÷ (rolling consumption
  over the last kilometres) × 100`, the rolling figure a first-order filter
  over completed kilometres with a time constant of sixteen — which is why
  the estimate behaves like a modern car's: after flooring it on the motorway
  it falls gradually rather than jumping. (Thirty 1 km slots were the first
  design and were not built: `canfuel/docs/firmware/frames.md`, *Range*.)
- **Corner case:** a device that has never driven opens at a conservative
  9 l/100 km; after that the filter is seeded from the stored trip average at
  every ignition-on and survives a refuelling.

## Torque

- **Source:** 0x601 bytes 2–3, big endian, **signed** (column 6 = 0)
- **Formula:** `raw` = Nm, whole units since 2/12/2026 (tenths before)
- **What it shows** (the converter's rule of 2/12/2026,
  `canfuel/docs/firmware/frames.md`, *The rule of 2/12/2026*): zero standing
  or cranking; the net torque while driving with the pedal pressed; with the
  pedal at rest only **engine braking, below zero**, faded out towards idle;
  filtered and updated about four times a second. Min −60: the drag line at
  the rev limit is about 55 Nm, the deepest braking it can show.
- **Why it goes through the converter and not straight from 0x280 b7:** the ECU
  sends **indicated** torque, i.e. what the combustion produces, not what
  reaches the wheels. Drag torque (friction, pumps, alternator) has to be
  subtracted, and it is not constant — it rises with engine speed. The
  converter models it linearly against rpm, fitted on the warm free-revving
  holds in neutral, idle asserted: `drag [Nm] = 9.66 + 0.00690 × rpm`
  (`canfuel/docs/firmware/frames.md`, *The drag line*).
- **Source scaling:** bytes 1, 4 and 7 of 0x280 carry three torque figures
  at ~0.39 % per bit — b7 the indicated torque the converter uses, b4 the
  map's torque at the four cylinders' mean spark, b1 the same at the spark of
  the cylinder just computed (`canfuel/docs/firmware/can-decoding.md`; b4 − b1
  is the knock control's retard, which the 0x607 rows read from the ECU's own frame since 3.0) — a percentage of
  a reference torque held in the ECU's calibration, not Nm. **1.06 Nm per bit**
  in the converter, measured: held full-throttle pulls put b7 on a plateau of
  185 at 2400 rpm and 191 at 5200, and with the drag subtracted in bytes the
  two factory ratings (170 Nm, 85 kW) agree on the scale to 0.6 %. Earlier
  versions derived it from "b7 = 255 is the rating plus drag" (0.67, 0.75,
  0.74), a premise the pulls refuted — the engine never gets near 255 — so
  they displayed about 30 % low. The signal is *indicated* torque either way:
  at 2940 rpm in neutral the crank makes nothing and the byte still reads 37.
  The numbers live in `canfuel/docs/firmware/frames.md`.
- **Realism:** the ECU (a Bosch Motronic M5.9.2) does not measure torque, it models it from air mass per
  stroke with corrections for ignition advance and lambda. The 100 % figure is
  a calibration constant in the ECU that an ordinary chip tune does not change.
  The numbers are therefore indicative, not dyno-grade.

## Power

- **Source:** 0x601 byte 0, unsigned with an offset
- **Formula:** `raw − 64` = kW (initOffset −64): 64 is zero, below it engine
  braking. Whole kW since 2/12/2026 (two bytes of tenths before); the byte it
  freed carries the pedal. Min −40: 55 Nm at the rev limit is about 37 kW.
- **Why through the converter:** `power = torque × rpm ÷ 9550`. The MFD15
  cannot compute it — per the manual, the math channels (MathChannel1-8) exist
  only on the MFD28/32 Gen2. The MFD15 does not have them, so the converter has
  to compute it and send the finished value.

## Pedal — the accelerator pedal (2/12/2026)

- **Source:** 0x601 byte 1, unsigned
- **Formula:** `raw` = per cent of the pedal's travel, 0–100
- **What it is:** 0x280 byte 5 as a share of its measured travel — 35 at rest
  on the throttle body fitted 2/10/2026, 218 on the full-throttle plateau.
  Its first step off rest is a 6 % jump, so the converter walks the shown
  value through 0–6 % slowly and follows fast above it: no 0 ↔ 6 flicker on a
  light foot, under a second of lag from rest to the floor.
  `canfuel/docs/firmware/frames.md`, *The pedal — 0x601 b1*.

## OilTemp — oil temperature

- **Source:** 0x420 (`Kombi_2`, the instrument cluster's) byte 3
- **Formula:** `raw − 60` = °C — the published layout of `Kombi_2` in
  commaai's opendbc `vw_pq.dbc`, `Oeltemperatur_4_1 : 24|8@1+ (1,-60)`, whose
  other fields match this car (`canfuel/docs/firmware/can-decoding.md`, *Resolved questions*, 10)
- **Yellow from 110 °C** (*the owner*, 25/12/2026; 115 from 15/10): not where the
  oil suffers — that is held to begin above about 115 (*general*) — but where he
  wants to see it, to ease off in time. Warm oil sits at 98–104 °C; of the 135
  captures in aqyecu four reach 110, the hottest 111 (`81`), for 1 to 4 % of the
  drive. Pop and blink stay off: the display's lamp and its pop-up disturb him,
  the figure in its colour does not.
- **Fault value:** 0xFF (in log 01, ignition on without the engine running, it
  is exactly 0xFF; in log 05 at 3000 rpm it reads 116 → 56 °C)
- **The fault value reaches the display as a maximum of 195 °C.**
  `0xFF − 60 = 195`, and the display latches it into its recorded maximum for
  OilTemp. It is not a temperature. **Nothing can filter it out here:** the
  display reads 0x420 b3 straight off the bus rather than through the
  converter, and the TRI format has no validity gate — columns 19/20 are
  warning limits, not a range the display will reject a value outside of
  (`tri-format.md`). So reset the min/max on the display once the engine is
  running, or read 195 for what it is. It does not happen at every
  ignition-on: `01_ign_only` carries 0xFF in all 20 frames of 0x420, while
  `08_ign_only_z1` reads 0x85 in the same state.
- **It is oil and not intake air.**
  Read in the order the coolant says the fixtures were recorded, 0x420 b3 is a
  warm-up curve lagging the coolant — 32 → 91 °C while the coolant goes
  68 → 99 °C — it is *highest* in `03_drive`, the one log with air actually
  moving through the engine, where an intake temperature would fall, and it
  reads 255 with the ignition on and the engine off, which a thermistor the ECU
  can read whenever it is awake would not. The table is in question 2 below and
  in `canfuel/docs/firmware/can-decoding.md` question 4; `canfuel/docs/firmware/refuted.md` B3 is
  the entry. `07_accel` on its own does not settle it — 16 s of acceleration is
  too short to separate the two.
- **Bytes 1 and 2 of 0x420** are, according to the source, ambient temperature
  `(raw−100)/2`; both read 0x00 here, so there is no ambient temperature sensor.

## TankL — fuel in tank (raw) — a row again from 10.0's file

- **Source:** 0x320 byte 2, mask 0x7F
- **Formula:** `raw & 0x7F` = litres directly, no conversion
- **Bit 0x80** = reserve lamp lit
- **Current data:** exactly 0x80 in every log, i.e. **0 litres with the reserve
  lamp on**. That matches the usage pattern — running it right down to disperse
  the original petrol, then topping up 5–6 l from a jerrycan.
- **What it is for in the TRI file:** a diagnostic/reference channel. Once the
  converter exists, FuelTank (#6) is what gets watched on the display. TankL
  shows what the car actually sends before the converter smooths it — useful
  when debugging and when verifying the value really is in litres (refuel a
  known amount and compare).

## AccelG — lateral acceleration

- **Source:** 0x5A0 (Bremse 2) byte 0
- **Formula:** `(raw − 127) ÷ 100` = G
- **It is lateral — cornering, not braking. Measured**, not assumed. Circling
  at full lock, 15–20 km/h:
  **+0.2 to +0.5 G turning left, the same magnitudes negative turning right**,
  while pulling away and braking move it only a few hundredths. The sign
  inversion is what settles it; neither a standing bias nor road camber
  reverses when you turn the other way.
- **Positive is a left turn**, consistent with ISO 8855 vehicle axes. Nothing
  needs inverting.
- **The scale checks out too**, which was a by-product of the same test. Full
  lock on a Beetle is a radius of about 5.5 m, and v²/r gives 0.20 G at
  12 km/h and 0.51 at 19 — exactly the range measured. So the ÷100 is right in
  magnitude, not merely in shape.
- Earlier data, now explained rather than puzzling: a stable 127–128 (= 0 G) at
  rest, 110–153 while driving, 118–119 after stopping. The offset after
  stopping is a permanent bias or road camber — it is not longitudinal tilt,
  because the axis is not longitudinal.
- **Historical note:** parking across a slope was the suggested test here for a
  long time. It works in principle and is a poor test — the deflection is
  sin(tilt), so a 6 % driveway gives 0.06 G against a 0.01 G resolution. The
  full derivation and the two flat-ground tests that replaced it are in
  `canfuel/docs/firmware/can-decoding.md` question 5.
- **Historical note:** this byte was previously mislabelled as tank level.
  That was wrong and has been corrected.

## FuelCntRaw — raw fuel counter — a row again from 10.0's file

- **Source:** 0x480 bytes 2–3, little endian, mask 0x7FFF
- **Yes, this is exactly what the ECU sends**, with no conversion.
- **Unit: 1 = 1 microlitre.** Not a guess — confirmed by an independent
  external source (the YBW forum, a VAG CAN reading project) and consistent
  with everything our own data shows.
- **Behaviour:** the counter only moves forwards, is **15-bit** (bit 15 must be
  masked away) and wraps at 32767. It **resets to zero** when the ignition is
  switched off — verified in log 01, where all 81 frames read exactly 0x0000.

  > **Correction from phase 0.** Two details are wrong here. Bit 15 is not
  > constant: it is zero from ignition on until the first wrap, then
  > permanently one. And the counter wraps at 32768, so the modulus is 32768,
  > not 32767. Neither affects the arithmetic, since the mask drops bit 15.
  > See `canfuel/docs/firmware/can-decoding.md`.

- **Measured flow rates:**
  - warm idle at 797 rpm → 310 µl/s = **1.12 l/h**
  - 2940 rpm unloaded (log 05) → 958 µl/s = **3.45 l/h**

  > **Phase 0 update.** The idle figure reproduces exactly, but only after
  > de-duplicating `02_idle_60s.txt`, which contains the recording twice. The
  > 2940 rpm figure measures 1005 µl/s rather than 958; the gap is in the
  > assumed frame period, not in the data.

- **Why you want it on the display:** it is the one channel that reveals the
  converter miscalculating. When FuelNow shows nonsense, a glance at whether
  this one is rising says immediately whether the problem is in the input or in
  the computation.
- **Firmware trap:** the delta is computed `(new − old) mod 32768`. After an
  engine start the counter begins at zero, so without restart detection the
  delta would jump nonsensically by tens of thousands of µl. Detection:
  `counter == 0 || rpm == 0` → reinitialise `prev`.

---

## "Not known" on 0x604 to 0x60B — one rule since converter firmware 3.0

**A figure under the row's possible range is "not known"**: −1 on the
counts, grades, seconds and cylinder numbers, −1.0 on the misfires a minute,
−0.02 on DrvWeakBy, −0.75 °CA on the retards, −0.195 V on the probes, about
−100.8 % on the adaptations, 0 on Altitude, −1 on CylConfig (a word, one
up as a word). The converter sends every
unsigned figure byte one up and "not known" as 0 (canfuel's `src/config.h`,
`WIRE_BIAS`; the tenths ten up), and each row's initOffset takes the bias
off again, so a reading shows as itself. **The signed rows** (Rough1–4,
Lambda) carry no bias: "not known" is 0x8000, −327.68 and −100 %. A quiet
bus is zero on the wire. IdleMin carries no bias (a duration is always
known); WeakCyl is 1–4 in the flags byte, 0 when not known; the flags are
flags. `tools/test_validate_tri.py` pins every offset.

**Min (column 19) sits under "not known" on these rows**, because the display
marks a figure at or under Min yellow: −1 against a Min of −1 was yellow on
the display (19/12/2026). Lambda, Rough1–4 and the adaptations keep their
limits: they read "not known" when the ECU's frame is missing (the previous
drive's adaptations also before a first drive is stored), and yellow is
right there.

## The ECU's own frame — what the rows of 0x604 to 0x60A read

From converter firmware 3.0 the converter reads **the engine ECU's own
frame 0x6B0**, which an ECU image whose recipe ends in `-tel2` sends with
the engine running (aqyecu's `ecu/README.md`, *The ECU's own figures on the
bus*): each cylinder's roughness evaluation (VCDS 202), its misfires, the
knock control's retard by cylinder, the lambda controller, both probes, the
adaptations 032.1/032.2, the altitude factor and the load axis. **On any
other image every row fed from it reads "not known"**; IdleHealth,
IdleNow and the drives' IdleMin and Health come from 0x280 and read as
before. canfuel's `docs/firmware/frames.md` has every byte and every rule;
the short version:

- **0x604, the idle**: IdleHealth (0–200, 100 = the engine before the
  repair; lower is calmer); **Knock1–Knock4** and **Tire** (10.0, *The knocks
  and the soft tyre*, below); **Load**, the ECU's load in VCDS's per cent (from the converter's 4.0,
  with a `-tel3` image: the cap it divides by is on the second frame; the
  raw `A6` before). Flags:
  Counting (misfire detection on), MisfValid (both: Misf1–4
  are being read); 0x604's Band1 bit (the crank wheel learnt) is read as
  **Learn**'s thousands since converter 9.0, from 0x609 b5-6 (its hundreds in
  8.0, its tens from 6.0 to 7.5, from 0x604 b6; *CylConfig*, below).
- **0x605, Rough1–Rough4**: each cylinder's roughness, the last second's
  mean, in the order 1–4 — **higher is rougher**; read at any speed.
- **0x606**: **Misf1–Misf4**, by cylinder over the last 60 seconds in which the
  ECU counted, standing or moving (at the idle alone to 9.1);
  **DrvMisf1–DrvMisf4**, by cylinder through the drive (every counting
  second, idle or not).
- **0x607**: **PullRetard / PullCyl**, the knock control's largest retard
  in the pull running or the last, and on which cylinder; **DrvRetard /
  DrvRetCyl**, the largest of the drive's pulls; **Knocks**, the knocks
  of all the drive's pulls as the ECU decided them (to 9.1 every rise of a
  cylinder's retard through the whole drive: the two are not compared). 0 °CA is a clean pull. A pull is
  the pedal on the floor for about a second.
- **0x608, ten a second**: **Lambda**, the controller's correction, %;
  **Front** and **Rear**, the probes, V; **Adapt1** and **Adapt2**, 032.1
  and 032.2, %; **Altitude**, 006.4, 1.0 at the reference.
- **0x609**, this drive: **IdleMin**, warm idle in minutes; **Health**,
  its mean IdleHealth; **MisfIdle**, the ECU's misfires a minute of warm idle
  (not known under a minute of it); **Misf** (7.0), the whole drive's
  count (below); **WeakBy** and
  **WeakCyl**, the roughest cylinder over its warm idle. **0x60A** carried the previous drive in the
  same layout until firmware 3.0 (no rows after the cut to 63); converter
  firmware 4.0 sends it no more.

### DrvMisf and DrvMisfIdle (converter firmware 7.0)

| Row | Counts | When | Reads |
|---|---|---|---|
| **DrvMisfIdle** (52) | the four cylinders together | warm idle alone (oil from 85 °C) | misfires **a minute**, one decimal; the figure drives are compared by |
| **DrvMisf** (39) | the four cylinders together | **the whole drive**, idle and load, cold and warm | a **count**, from nought at every ignition-on, stopping at 254 |
| Misf1–Misf4 | each cylinder | the last 60 s in which the ECU counted, standing or moving (10.0; of the idle alone before) | a count |

- **The name DrvMisf changed its meaning with 7.0** (the owner,
  23/12/2026): on photographs of the display before it, DrvMisf is what is
  DrvMisfIdle now. The two are never compared with each other.
- **Both count only while the ECU does** (Counting, and band 1 learnt,
  Learn's thousands at 2). DrvMisf reads −1 until the drive's first such second, and 0
  is a drive with no misfire.
- **DrvMisf grows with the drive's length**: a long drive and a short one
  are not comparable by it.

### The knocks and the soft tyre (converter firmware 10.0)

- **Knock1 to Knock4 are the pull's**: nought at the start of a full-throttle
  pull, counting through it, standing after it until the next. −1 until the
  ECU has run for two seconds, and with an ECU before release 19 for good. What
  the ECU counts is a knock its own knock control decided; a retard it only put
  back from its memory is none. **Knocks is the same through all the drive's
  pulls**, the four together.
- **Tire names the one tyre softer than it was learnt**, from the wheels'
  speeds; −1 not learnt, 0 none, 1 front left, 2 front right, 3 rear right,
  4 rear left. It takes about 19 km over 50 km/h to learn and about 10 to say.
  **A tyre blown harder than it was learnt shows as its neighbour on the
  axle**, the softer of the two. All four soft alike it cannot see: the gauge
  stays the measure.
- **After other tyres, other places or another pressure they are kept at, it is
  learnt anew**: the ignition on, the engine stopped, the accelerator held to
  the floor and the brake pressed three times; Tire goes to −1. canfuel's
  `frames.md`, *The tyres*.
- **Tire is yellow at any wheel** (its Max is 0.5), a colour and no pop-up.

What left with 3.0: Misfires, MisfAvg (the estimate from 0x280's dips),
StartCrank, StartDip, StartClt, StartSeen, HealthLive, Cyl1–Cyl4 (the stroke
share), CylBlocks, CylNamed, DrvWeak/PrvWeak, ComStat (now RxLost).

## The ECU's second frame — Air, Plate, Spark, IAT, Fault, EcuVolt (0x60B, firmware 4.0)

An ECU image whose recipe ends in `-tel3` sends a second frame, **0x6B1**,
right behind each 0x6B0 (aqyecu's `ecu/README.md`, *A second frame,
0x6B1*). It is paged by the low three bits of b0, so **a TRI row cannot read
it**: converter firmware 4.0 takes six cells by page and sends them in
**0x60B**, ten times a second, the last value received, no mean (canfuel's
`docs/firmware/frames.md`, *0x60B*). Every cell is one up and "not known" is
0, like 0x604 on; every row's Min sits under "not known".

| Row | Bytes | What | The row's arithmetic | "Not known" reads |
|---|---|---|---|---|
| **Air** | b0-1 | the air mass the MAF measures, g/s (003.2) | × 0.06938, − 0.06938 | −0.07 |
| **Plate** | b2 | the throttle plate, ° (003.3) | × 0.434, − 0.434 | −0.4 |
| **Spark** | b3 | the last cylinder's ignition advance, °BTDC (003.4) | × 0.75, − 119.25 (sent inverted) | −119 |
| **IAT** | b4 | the intake air, °C (004.4) | × 1.5, − 49.5 (sent halved) | −49.5 |
| **Fault** | b5-6 | a fault's P-code without its P, each record's in turn; 0 the memory empty | − 1 | −1 |
| **EcuVolt** | b7 | the supply voltage the ECU measures, V (004.2) | × 0.07, − 0.07 | −0.07 |

- **The spark goes out inverted** (255 − the ECU's byte) because the ECU's
  0.75 × (96 − v) falls as its byte rises and the display wants a positive
  multiplier; **the intake air halved** because its ECU step is v >> 1,
  which the TRI's shift cannot take after the bias.
- **EcuVolt is the ECU's own reading of its supply** (the owner,
  19/12/2026: on page 1 in DisplayVolt's place), behind its fuse and its
  wiring, where DisplayVolt is the display's plug B; one decimal, a Max of
  15.5 V. The two side by side say where a voltage drop is.
- **Fault says which fault, without VCDS** (the owner, 19/12/2026): every
  code this ECU can file is P0 or P1 and four digits, so the number is the
  code without its P — **300 is P0300, 1240 is P1240**, 0 the memory empty.
  With several records the converter shows each for about 3 s, then the
  next, and round (canfuel's `docs/firmware/frames.md`, *0x60B*); how many
  there are is read by watching them go round. aqyecu's
  `tools/faultwords.py 1240` puts a code into words.
- **Fault can warn** (Max 0.5, Pop on): at any code the display's warning
  pop-up comes up, wherever the row sits on the pages, if oDSS gives it a
  time (*Settings* → *Warnings* → *Popup duration*). **It is set to 0,
  off**: tried on 20/12/2026, it kept flashing and covered the bottom row
  of the page (the owner). The tile on page 7 shows the code.
  Firmware 4.0 as first cut sent the count of records here, one byte; the
  code replaced it before anything went into the car.
- **One decimal on what changes ten times a second**: Lambda and Front
  went to one (the owner, 19/12/2026: the second place is noise there), and
  Plate from none to one (the owner, 20/12/2026; a count is 0.434°).
  **Air keeps two** (the owner: at idle, about 3 g/s, the hundredths are
  what is read), and so do Rear and the adaptations, which hardly move
  through a drive or are read for a fine difference.
- **On an image without 0x6B1** (`-tel2`, or the converter's 3.0) all six
  read "not known"; without the converter they read 0 (no frame at all).

## CylConfig — which four idle bytes the ECU uses (0x607 b5-6, firmware 5.0)

An ECU image whose recipe ends in `-tel6` gives each cylinder its own
low-speed fuel factor byte and says which four it uses in a status frame,
**0x6B2**, every 160 ms, before the start and with the engine running
(aqyecu's `ecu/README.md`, *The idle's four bytes saved*). Converter
firmware 6.0 turns the four bytes into **one number of four digits,
cylinders 1, 2, 3, 4 from the left, each its step from set B** (128 / 128
/ 138 / 134), and sends it in 0x607 b5-6 (canfuel's
`docs/firmware/frames.md`, *CylConfig*).

| A cylinder's byte against B's | −4 | −3 | −2 | −1 | B | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|---|---|---|---|
| its digit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

- **5555 is set B**, the four the ECU image `-tel8` (release 4) bakes in as
  its own; its trim moves a byte a step at a time, never further than four
  from B, so every four it reaches has a number. 7535 is release 2's own
  (130 / 128 / 136 / 134); 1111 and 9999 the edges.
- **Converter 5.0's number was another**: 128 was 1 … 140 was 7, even
  bytes alone. **Read in the car on 21/12/2026: 1164**, set B, with
  converter 5.0 and a `-tel6` image — the same four that read 5555 from
  6.0 on.
- **−1 is "not known"**: no converter 5.0, no `-tel6` image, the ignition
  just on (the converter waits for two statuses that agree, a third of a
  second), the status gone for half a second — **or a byte more than four
  from B's**, which the ECU accepts (124 to 140) and the number cannot
  show. It is never rounded: aqyecu's `tools/ecufuel.py` reads the four
  bytes themselves.
- **It is a label, not a measurement.** The row: a big-endian word, × 1,
  − 1, no decimals; Min −2, under "not known", and Max 10000, over
  anything it can read, so the display never colours it; no Pop, no
  Blink. On a page, **Max and Highlight warnings off** for it (`README.md`,
  *Max and Highlight warnings*).
- **Learn beside it says what the ECU has learnt and what runs** (converter
  9.0; 0x609 b5-6, one number read as four digits, **each 1 or 2** — the
  owner, 25/12/2026: the ECU's own learning first, ours behind it):

  | Digit | 2 | 1 |
  |---|---|---|
  | thousands | the crank wheel's band 1 learnt | not yet: the misfire tiles stand at −1 |
  | hundreds | the idle's air learnt | the ECU written, its idle not learnt again |
  | tens | the ECU's idle trim running | held off: the brake's gesture, or the laptop |
  | units | the last tooth's law of the idle's spark in force | switched off: the parking brake's gesture, or an image before release 12 |

  **2222 is all four and the usual reading**; 2221 the law switched off;
  2122 or 1122 after a write of the ECU; −1 not known (no 0x6B4). A
  big-endian word, × 1, − 1, Min −2, Max 2223, over anything it can read.
  With the trim off (a SET, a SAVE, a FIX) CylConfig's four may still read
  5555. **The brake's three presses switch the third digit, the parking
  brake's three pulls the last**, the ignition on and the engine stopped,
  the parking brake about four seconds after the key (canfuel's
  `frames.md`, the three *0x6B8*).
- **The hundreds, the idle's air** (canfuel's `frames.md`, *The idle's air
  learnt*): the ECU's idle regulator (VCDS 055.2) within ±0.20 g/s of
  nought for 10 s at a warm standing idle with the A/C off is 2; 1 from a
  write of the ECU — its learnt air is reset by one, and it takes it back a
  step a warm stop — until then, and again only after a minute far under
  nought. **It reads 2 before the converter has seen such an idle**: with
  the engine stopped, cold, on a short drive, with the A/C on. A 1 is
  always measured; a 2 at the start of a drive may be the default.
- **In 8.0 Learn was three digits on 0x604 b6**, 111 to 222: the hundreds
  band 1, the tens the trim, the units the air; Max 223. **The digits
  changed places as well as number**: 212 was the trim off, 2212 is.
- **From 6.0 to 7.5 Learn was two digits**: the tens band 1, the units the
  trim — 0 neither, 1 the trim alone, 10 band 1 alone, 11 both; Max 12. A
  photograph of the display from then reads so.
- **Read in the car in 6.0's form on 22/12/2026** (the owner): CylConfig
  5555, Learn 11; the brake's gesture took Learn to 10 and, made again,
  back to 11. **In 8.0's form on 25/12/2026** (the owner): Learn 222; 9.0's
  checked the same day, the parking brake's gesture with it (the owner: "all ok
  and works"; the figures were not noted down). What the
  display draws for 9999 on a six-tile page is not seen yet.
- **Uptime had this place** (0x603 b6-7, with JP1; on no page).

**On page 3 from firmware 5.0's pages, in CylWeak's place** (the owner,
20/12/2026; `docs/pages.md`, *With converter firmware 5.0*).

## GearCalc — the gear, the display's own (firmware 4.0's file)

The display's internal channel 10, the official row verbatim from
`tri/reference/`: it works the gear out of RPM and Speed against a ratio for
each gear typed into oDSS, with no converter and no ECU image (manual
§6.1.6, Figures 16–18; §9.3 when it does not work). **Tried on 20/12/2026 as
the sixth tile of page 8, without RPM and Speed on the page: it read 0**, and
the owner gave the tile to PullRetard. With the two beside it, it is untried;
no page shows it now.

**What the display compares is rpm per km/h** — the manual's Figure 17
shows RPM 1517, Speed 12, *ratio* 126 — and **each gear is entered as its
own ratio**, not as a boundary between two: Figure 18's example falls gear
by gear (120, 67, 47, 34, 27, 22) with the unused seventh at 1.

### What to click in oDSS

1. **The hotspot on, `http://192.168.4.1`, *Configuration* → *Gears***
   (*Gear calculation from RPM/speed*). Enter, then *save*:

   | Gear | rpm per km/h | from km/h per 1,000 rpm |
   |---|---|---|
   | Gear1 | **139** | 7.2 (not measured: from the 1→2 boundary, 10.0, halfway to 2nd) |
   | Gear2 | **78** | 12.8 |
   | Gear3 | **50** | 19.9 |
   | Gear4 | **38** | 26.4 |
   | Gear5 | **31** | 32.5 |
   | Gear6 | **1** | unused (a five-speed box), as the manual's unused gear |
   | Gear7 | **1** | unused |

   The measured figures are aqyecu's `tools/tipinscan.py` (2nd to 5th, two
   seconds into a full-throttle reopening, on this car); 1st follows from
   its `GEAR_EDGES`.

2. **On the page, the gear takes three sensors** (Figure 16): **Sensor A
   GearCalc, Sensor B RPM, Sensor C Speed** — B and C are what the
   calculation reads. The manual shows it on the single-value view; on a
   page of six tiles that means GearCalc, RPM and Speed in the first three.
   As the sixth tile with neither on the page it stayed at 0 (20/12/2026).

3. **Check while driving, the hotspot on**: the gear page then shows the
   *ratio* small beside the gear (Figure 17). In each gear, a steady
   cruise, read it; a figure that differs from the table by more than two
   or three goes into *Gears* instead. 1st is the one most likely to need
   it.

The TRI editor lists GearCalc among the internal sensors it can add for the
MFD28/32 only (manual §8.2, *TRI editor*); this file carries the row itself, so the editor
is not needed. If the display ignores it, that is the reason to suspect
first.

## Voltage — what was found and what to do about it

### There is no voltage on the CAN bus

Both logs were searched systematically: every byte of every ID, plus all 16-bit
combinations in both LE and BE, looking for a value that would jump by the
right ~15 % between "ignition only" (~12.2 V) and "3000 rpm" (~14.2 V) and
convert to a voltage under some sensible scaling.

**Nothing turned up.** Four bytes do have that ratio, but none of them can be it:

| Byte | ign → rev | Why it is not voltage |
|---|---|---|
| 0x050 b2, b3 | 112 → 128 | 16 unique values in steps of 16 = a rolling counter/checksum |
| 0x320 b0 | 64 → 69 | door bit mask |
| 0x5A0 b0 | 119 → 128 | lateral acceleration (AccelG) |

That also makes sense theoretically: on the PQ34 the instrument cluster
measures battery voltage for itself and does not broadcast it on the powertrain
CAN. It is available through diagnostics (VCDS measuring blocks), not by broadcast.

**One caveat for honesty:** 0x520 appeared only 1–2 times per log, so a very
slow frame carrying voltage cannot be ruled out with total certainty. But all
its bytes are identical between logs apart from a counter, which makes it unlikely.

### Solution for 12 V: the display's internal sensor

The MFD15 is powered from the car through connector B, so **its own supply
voltage is the voltage you want.** The internal `displayVolt` sensor measures
it directly. The fact that the DSS will not connect to the display does not
matter — editing the TRI offline to add an internal sensor is enough. The only
problem is that the correct scaling for Gen2 is unknown (Gen1 used 0–1023 →
0–53 V, which is different hardware).

> **Calibrated 15/11/2026: column 17 of the `DisplayVolt` row is 27.3, not
> the official 56.** The official row is the nominal setting for the series and
> read about 4 % high on this unit; the manual gives no accuracy for
> `displayVolt` and does not say what columns 14–17 mean for it. Found in the
> car, against a multimeter on the battery's terminals read at the same moment
> (the owner):
>
> | column 17 | MFD | battery | |
> |---|---|---|---|
> | 56 (official) | 12.9 / 14.0 / 13.7 V | 12.41 / 13.57 / 13.50 V | ignition on / running / running with main beam |
> | 54 | 24.5 V | not measured | |
> | 55 | 24.8 V | 12.36 V | ignition on |
> | 57 | 26.0 V | 12.35 V | ignition on |
> | **27.3** | **12.4 / 13.7 V** | **12.36 / 13.7 V** | ignition on / running |
> | 27.3 | 11.7 V | 12.12 V | ignition on, main beam on, settled |
>
> - **Column 17 is a multiplier for every value but 56**: MFD ≈ battery ×
>   column 17 ÷ 27.3 at 54, 55 and 57. **56 is treated otherwise** — it reads
>   about half what 56 would give as a multiplier; the display's own default,
>   as far as can be told. So 56 cannot be nudged to 54 or 57 (that doubles
>   the reading); the fix is the multiplier itself, written like the other
>   rows' decimals (`27.30000000`), which the display reads.
> - **Column 11, initCalc, is ignored for this sensor**: 0.966 there read
>   13.0 against 12.48 V, the official row's 4 % unchanged.
> - **It is calibrated to the battery, not to connector B**, so the wiring's
>   drop is in the constant at these currents; with main beam the display's
>   own supply sags a few tenths more than the battery, and the reading shows
>   that sag — 0.4 V with main beam and the engine stopped (11.7 against
>   12.12 V), the wiring's loss, not the display's.
>
> *Until 15/11/2026 this said "no calibration needed"*, on ~12.5 V and ~14 V
> looking plausible; no meter had been held beside it.

**Recalibrating, for another display or after a firmware update:** set
column 17 to any value but 56 (55, say), upload, and read the MFD and a
multimeter at the same moment, ignition on; then column 17 = that value ×
meter ÷ shown, written with eight decimals. Check once with the engine
running. *This replaced, on 15/11/2026, a two-point procedure through
initCalc and initOffset, which the display ignores for this sensor.*

**Fallback if the internal sensor does not work:** the MFD15 Gen2 has six
analogue inputs. Use a divider from 12 V into AIN1 and column 18 (AIN active)
in the TRI file. This does not need the Can Switching licence — that one is
only for *transmitting*.

### Solution for 5 V: let the converter measure it itself

This is a good idea and costs zero components. The catch is that a PIC cannot
measure its own supply the ordinary way — the ADC measures against VDD, so it
would always see full scale on VDD.

It is worked around the other way round: **the PIC18F25K80 has a built-in fixed
voltage reference (FVR) of 1.024 V that the ADC can read as an input channel.**
So you measure the FVR against VDD and work backwards:

```
VDD = 1.024 × 4096 / ADC_result
```

> **Correction.** This said `1.024 × 1023 / ADC_result` while it was an idea;
> the K80's A/D is twelve bits, so the firmware divides into 4096
> (`canfuel/src/config.h`, `VDD_NUMERATOR_C`, calibrated per unit).

Zero external components, zero pins. (Worth confirming in the datasheet when we
write the firmware — the principle is solid, but the register names for the K80
series should be verified rather than recalled.)

**Added to the frames like this:** 0x601 has bytes 6–7 free, so `VddConv` goes
there as `raw × 0.01` = V. Range 4.50–5.50 V, two decimal places on the display.

**And yes, there is CPU capacity to spare.** A PIC18F25K80 at 16 MHz manages
4 million instructions per second. The whole computation — two divisions for
consumption, one multiplication for power, a few rolling averages — is on the
order of thousands of instructions per 100 ms frame. Utilisation will be a few
percent. *(As built, RAM turned out roomy and program memory the tight
resource: canfuel's `README.md` carries the generated figures.)*

---

## What was once still to verify — all closed

None of these blocked the TRI file. They were questions about the signals
themselves and belonged to the `canfuel` work; all are closed.

1. ~~**Trip reset on the cluster**~~ — **retired.**
   `06_trip_reset.txt` has been analysed since: all eight bytes of the 0x5D8
   candidate are constant for the whole 135 s, and a sweep of every byte of all
   fourteen broadcast identifiers turns up nothing that grows and falls. The
   average is reset on refuelling instead. Whether trip kilometres are
   broadcast at all is still unproven — the recording only covers 124.6 m,
   which is one tick of a 0.1 km counter.
2. ~~**Is 0x420 b3 oil or IAT?**~~ — **closed: it is oil.** Reading
   all seven fixtures in the order the coolant says they were recorded shows a
   warm-up curve that lags the coolant (32 → 91 °C), peaks on the one log with
   air actually moving through the engine, and reads 255 with the engine off.
   An intake sensor does none of those.
3. ~~**AccelG: longitudinal or lateral?**~~ — **closed: lateral.**
   Measured by circling at full lock; see #12 above and
   `canfuel/docs/firmware/can-decoding.md` question 5.
4. ~~**0x288 b5 and b6**~~ — **closed 10/11/2026: b6 is injection time, b5
   the idle speed target** (`canfuel/docs/firmware/can-decoding.md`
   question 3).
5. ~~**Drag torque calibration**~~ — **closed.** First a line through two
   idling points (`19.52 + 0.00028 × rpm`); now fitted on four warm
   free-revving holds, `drag [Nm] = 9.66 + 0.00690 × rpm`, on oil at
   101–106 °C (question 7; see *8. Torque*).

**`canfuel/docs/firmware/can-decoding.md` is the authority for this list** — it carries
the full version with how each one closed. **No question is open there**
since 21/11/2026; the 0x480 period, 0x288 b5/b6, the torque byte's scale
(1.06 Nm/bit) and the fixture timestamps are all resolved.
