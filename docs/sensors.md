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
| 4 | FuelNow | instantaneous consumption, l/100 km moving, l/h standing | 0x600 b0-1 | ❌ needs converter |
| 5 | FuelAvg | average consumption since the last fill | 0x600 b2-3 | ❌ needs converter |
| 6 | FuelTank | fuel in tank, damped | 0x600 b4-5 | ❌ needs converter |
| 7 | Range | range estimate, km | 0x600 b6-7 | ❌ needs converter |
| 8 | Torque | net torque, Nm, signed | 0x601 b2-3 | ❌ needs converter |
| 9 | Power | power, kW, offset | 0x601 b0 | ❌ needs converter |
| 10 | OilTemp | oil temperature | 0x420 b3 | ✅ yes |
| 11 | TankL | fuel in tank, raw from the car | 0x320 b2 mask 7F | ✅ yes |
| 12 | AccelG | lateral (cornering) acceleration | 0x5A0 b0 | ✅ yes |
| 13 | FuelCntRaw | raw fuel counter from the ECU | 0x480 b2-3 mask 7FFF | ✅ yes |
| 14 | VddConv | the 5 V rail as the converter sees it | 0x601 b6-7 | ❌ needs converter |
| 15 | DisplayVolt | display supply voltage (= car's 12 V) | MFD internal sensor | ✅ yes |
| 16 | DisplayTemp | the display's own temperature | MFD internal sensor | ✅ yes |
| 17 | Flow | fuel flow, l/h | 0x601 b4-5 | ❌ needs converter |
| 18 | TripFuel | fuel since the last fill | 0x602 b0-3 | ❌ needs converter |
| 19 | TripDist | distance since the last fill | 0x602 b4-7 | ❌ needs converter |
| 20 | CanRxErr | CAN receive error counter | 0x603 b0 | ❌ JP1 on the converter |
| 21 | CanTxErr | CAN transmit error counter | 0x603 b1 | ❌ JP1 on the converter |
| 22 | ComStat | CAN status bits | 0x603 b2 mask 3F | ❌ JP1 on the converter |
| 23 | CanOK | flag | 0x603 b3 mask 01 | ❌ JP1 on the converter |
| 24 | Silent | flag | 0x603 b3 mask 02 | ❌ JP1 on the converter |
| 25 | Unhealthy | flag | 0x603 b3 mask 04 | ❌ JP1 on the converter |
| 26 | DataLive | flag | 0x603 b3 mask 08 | ❌ JP1 on the converter |
| 27 | PersistOK | flag | 0x603 b3 mask 10 | ❌ JP1 on the converter |
| 28 | UnhealthyNow | flag | 0x603 b3 mask 20 | ❌ JP1 on the converter |
| 29 | ResetCause | why the PIC last reset | 0x603 b4 mask 1F | ❌ JP1 on the converter |
| 30 | TxRefused | frames the converter could not send | 0x603 b5 | ❌ JP1 on the converter |
| 31 | Uptime | time since power-up | 0x603 b6-7 | ❌ JP1 on the converter |
| 32 | IdleHealth | how evenly the engine idles | 0x604 b0 | ❌ needs converter |
| 33 | Misfires | estimate of the ECU's misfire counter, last minute of idle | 0x604 b1 | ❌ needs converter |
| 34 | IdleSec | idle graded this start | 0x604 b2 | ❌ needs converter |
| 35 | MisfAvg | misfires a minute over the start | 0x604 b3 | ❌ needs converter |
| 36 | StartCrank | crank time of the start | 0x604 b4 | ❌ needs converter |
| 37 | StartDip | rpm lost after first firing | 0x604 b5 | ❌ needs converter |
| 38 | StartClt | coolant at the start | 0x604 b6 | ❌ needs converter |
| 39 | IdleNow | flag | 0x604 b7 mask 01 | ❌ needs converter |
| 40 | StartSeen | flag | 0x604 b7 mask 02 | ❌ needs converter |
| 41 | HealthLive | flag | 0x604 b7 mask 04 | ❌ needs converter |
| 42 | Cyl1 | cylinder's deviation from the four's mean | 0x605 b0 | ❌ needs converter |
| 43 | Cyl2 | the same | 0x605 b1 | ❌ needs converter |
| 44 | Cyl3 | the same | 0x605 b2 | ❌ needs converter |
| 45 | Cyl4 | the same | 0x605 b3 | ❌ needs converter |
| 46 | CylWeak | the weakest cylinder | 0x605 b4 | ❌ needs converter |
| 47 | CylBlocks | cylinder figures this start | 0x605 b5 | ❌ needs converter |
| 48 | CylNamed | flag: the mark holds a name | 0x605 b7 mask 01 | ❌ needs converter |
| 49 | DrvIdleMin | this drive's warm idle, min | 0x606 b0-1 | ❌ needs converter |
| 50 | DrvHealth | its mean IdleHealth | 0x606 b2 | ❌ needs converter |
| 51 | DrvMisf | its misfires a minute | 0x606 b3 | ❌ needs converter |
| 52 | DrvWeak | the weakest cylinder's mean deviation | 0x606 b4 | ❌ needs converter |
| 53 | DrvWeakCyl | which cylinder | 0x606 b5 | ❌ needs converter |
| 54 | PrvIdleMin | the previous drive's warm idle, min | 0x607 b0-1 | ❌ needs converter |
| 55 | PrvHealth | its mean IdleHealth | 0x607 b2 | ❌ needs converter |
| 56 | PrvMisf | its misfires a minute | 0x607 b3 | ❌ needs converter |
| 57 | PrvWeak | the weakest cylinder's mean deviation | 0x607 b4 | ❌ needs converter |
| 58 | PrvWeakCyl | which cylinder | 0x607 b5 | ❌ needs converter |
| 59 | PrvStored | flag: a previous drive was found | 0x607 b7 mask 01 | ❌ needs converter |
| 60 | Pedal | accelerator pedal, % | 0x601 b1 | ❌ needs converter |
| 61 | PullRetard | knock control's retard in the last full-throttle pull | 0x605 b6 mask 0F | ❌ needs converter |
| 62 | DrvRetard | the largest of the drive | 0x605 b6 mask F0 | ❌ needs converter |
| 63 | DrvKnocks | how often it stepped in this drive | 0x606 b6 | ❌ needs converter |
| 64 | PrvKnocks | the same, previous drive | 0x607 b6 | ❌ needs converter |

Nine rows read the car's bus or the display itself and work with no
converter at all. Without one, the eleven rows of 0x600–0x602 read 0 and the
rows of 0x604–0x607 their "not known" (below; on converter firmware 3.0);
the twelve of 0x603 need the converter's JP1 as well. The rows are numbered
by their position in the file, which never changes (rows are only appended).
This file describes the rows that need more than a line; the frames
themselves, byte by byte, are `canfuel/docs/firmware/frames.md`.

> **Verified on hardware.** The file has been uploaded through oDSS and checked
> in the vehicle with the converter fitted. Every channel marked ✅ shows
> correct values, and so do the converter's (in the display: the TRI of
> firmware 2.0/2.1; rows 61–64 and the one "not known" go in with 3.0).

---

## 1. RPM — engine speed

- **Source:** 0x280 (Motor 1) bytes 2–3, little endian
- **Formula:** `raw × 0.25` = rpm
- **Verified:** idle raw 0x0C76 = 3190 → 797 rpm; log 05 raw 11741 → 2935 rpm
- **Range:** 0–8000; exactly 0 with the engine off
- **Note:** the ECU sends 0x280 every ~10.5 ms, making it the fastest reliable
  "clock" on the bus. The converter firmware uses it for timing even though it
  has its own timer.

## 2. Speed — vehicle speed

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

## 3. CLT — coolant temperature

- **Source:** 0x288 (Motor 3) byte 1
- **Formula:** `raw × 0.75 − 48` = °C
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

## 4. FuelNow — instantaneous consumption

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

## 5. FuelAvg — average consumption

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

## 6. FuelTank — fuel in tank (damped)

- **Source:** 0x600 bytes 4–5, big endian
- **Formula:** `raw × 0.1` = litres
- **Difference from TankL (#11):** the same quantity, but run through a 128 s
  time constant in the converter. The float in the tank sloshes on every corner
  and every brake application; the raw value would jump around on the display.
  This is the channel that actually makes sense to show.

## 7. Range — range estimate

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

## 8. Torque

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
  is what the knock rows 61–64 read) — a percentage of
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

## 9. Power

- **Source:** 0x601 byte 0, unsigned with an offset
- **Formula:** `raw − 64` = kW (initOffset −64): 64 is zero, below it engine
  braking. Whole kW since 2/12/2026 (two bytes of tenths before); the byte it
  freed carries the pedal. Min −40: 55 Nm at the rev limit is about 37 kW.
- **Why through the converter:** `power = torque × rpm ÷ 9550`. The MFD15
  cannot compute it — per the manual, the math channels (MathChannel1-8) exist
  only on the MFD28/32 Gen2. The MFD15 does not have them, so the converter has
  to compute it and send the finished value.

## Pedal — the accelerator pedal (row 60, appended 2/12/2026)

- **Source:** 0x601 byte 1, unsigned
- **Formula:** `raw` = per cent of the pedal's travel, 0–100
- **What it is:** 0x280 byte 5 as a share of its measured travel — 35 at rest
  on the throttle body fitted 2/10/2026, 218 on the full-throttle plateau.
  Its first step off rest is a 6 % jump, so the converter walks the shown
  value through 0–6 % slowly and follows fast above it: no 0 ↔ 6 flicker on a
  light foot, under a second of lag from rest to the floor.
  `canfuel/docs/firmware/frames.md`, *The pedal — 0x601 b1*.

## 10. OilTemp — oil temperature

- **Source:** 0x420 (`Kombi_2`, the instrument cluster's) byte 3
- **Formula:** `raw − 60` = °C — the published layout of `Kombi_2` in
  commaai's opendbc `vw_pq.dbc`, `Oeltemperatur_4_1 : 24|8@1+ (1,-60)`, whose
  other fields match this car (`canfuel/docs/firmware/can-decoding.md`, *Resolved questions*, 10)
- **Display limit 115 °C** (*owner's decision*, 15/10/2026): warm oil sits
  at 98–104 °C and the hottest recorded is 107 (`canfuel` fixtures `16`, `17`);
  above about 115 °C oil is generally held to start to suffer (*general*), so
  the limit marks that rather than leaving room for it. Pop and blink stay off.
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

## 11. TankL — fuel in tank (raw)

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

## 12. AccelG — lateral acceleration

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

## 13. FuelCntRaw — raw fuel counter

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

## "Not known" on 0x604 to 0x607 — one rule since converter firmware 3.0

**A figure under the row's possible range is "not known"**: −1 on every row
that cannot go below zero (−1.0 on the rows in tenths, −1.00 s on
StartCrank), −64.5 % on the deviations (Cyl1–Cyl4, DrvWeak, PrvWeak), −51 °C
on StartClt. The converter sends every figure byte of these frames one up and
"not known" as 0 (canfuel's `src/config.h`, `WIRE_BIAS`; the rows in tenths
ten up, StartCrank 31 units up), and each row's initOffset takes the bias off
again, so a reading shows as itself and raw 0 lands on the row's lowest
figure. A quiet bus is zero on the wire and reads "not known" on every row
here. The flags and IdleMin carry no bias. **This file and firmware 3.0 go
in together**: on firmware 2.1 every row of these frames reads one low and
"not known" as 254 (24.5 on the tenths, 7.16 s on StartCrank, 63.0 % on the
deviations, 204 °C on StartClt). Until 3.0 the rule was 255 on most rows,
+63.5 on the deviations and 15 on the nibbles; `tools/test_validate_tri.py`
pins every offset.

The formulas below are written on the reading, as the display computes it:
`raw − 1`, `raw × 0.1 − 1`, `raw × 0.5 − 64.5` and so on.

## 0x604 — engine health: IdleHealth, Misfires, IdleSec, MisfAvg, StartCrank, StartDip, StartClt, and three flags

- **Source:** 0x604, one byte per field, big endian like every converter
  frame. **Transmitted always**, not only with JP1 — unlike 0x603.
- **What it is:** a trend instrument for the engine, from engine speed and a
  clock alone. It grades how steadily the engine idles and records how it
  started, so that plugs or an injector going off can be seen over months. It
  is not a fault detector and never says what is wrong.
- **−1 means "not known"** (the rule above), never zero; the whole frame reads
  "not known" while the bus is quiet. A zero grade would be a perfectly smooth
  engine.

| Row | Byte | Formula | Meaning |
|---|---|---|---|
| IdleHealth | 0 | `raw − 1` | 0–200, 100 = the engine before the repair; −1 until 128 steps (about 5 s) of settled idle have been graded this start (30 s before firmware 2.1) |
| Misfires | 1 | `raw − 1` | dips of 20 rpm and more in the last 60 s of settled idle — an estimate of the ECU's misfire counter (VCDS 014) at a standing idle; **0 = 014 most likely did not count in that minute**. Holds while driving; −1 = no idle yet this start. *Layout 2*, was IdleRough |
| IdleSec | 2 | `raw − 1` = s | settled idle graded this start, up to 254 |
| MisfAvg | 3 | `raw × 0.1 − 1` = per minute | the start's dips per minute of settled idle, up to 24.5; −1.0 is "not known". *Layout 2*, was StartHealth (never published) |
| StartCrank | 4 | `raw × 0.032 − 1` = s | crank to first firing (400 rpm), 8 ms low, up to 7.16; −1.00 is "not known" |
| StartDip | 5 | `raw − 1` = rpm | speed lost straight after first firing |
| StartClt | 6 | `raw − 51` = °C | coolant at first firing; −51 is "not known" |
| IdleNow | 7 bit 0 | `(raw & 1) >> 0` | settled idle right now |
| StartSeen | 7 bit 1 | `(raw & 2) >> 1` | this start was watched from a standstill |
| HealthLive | 7 bit 2 | `(raw & 4) >> 2` | the converter is receiving the bus |

- **Read IdleHealth at the same oil temperature each time** — the grade is not
  monotonic through a warm-up, so a comparison across temperatures says
  nothing. `canfuel/docs/firmware/frames.md` has the arithmetic, the anchor and why the
  index has not yet been validated against a healthy engine.
- **Misfires display limit 40** (*owner's decision*, 4/11/2026; it was 255):
  at 255 a reading of 5–11 barely moved the bar. Over every timestamped
  capture of the car (aqyecu's corpus) the minute never went above 36 except
  while an injector was deliberately unplugged (`31`, `41`, `43`: 107–126). The
  limit only scales the bar: a reading above it still shows its own number
  (the converter sends up to 254, and the limits are not a range the display
  rejects values outside of, `tri-format.md`), and "not known" reads −1
  (255 before firmware 3.0). Pop and blink stay off.

## 0x605 — each cylinder's share: Cyl1–Cyl4, CylWeak, CylBlocks, CylNamed

- **Source:** 0x605, one byte per field, from converter firmware of
  22/11/2026 on. **Transmitted always**, like 0x604. Uploaded and read in
  the car on 22/11/2026 (firmware 1.2).
- **What it is:** at idle, how much each cylinder gives against the four's
  mean, in per cent of one power stroke — the reading aqyecu's
  [`tools/cylscan.py`](https://github.com/PoJD/aqyecu/blob/main/tools/cylscan.py)
  makes from a capture (cylinder 3's deficit and its swell, aqyecu's
  [`docs/engine-health/open.md`](https://github.com/PoJD/aqyecu/blob/main/docs/engine-health/open.md)
  S1), made live.
- **Since firmware 2.1 (18/12/2026)**: the cylinders are **named by the
  camshaft's mark** — the ECU sends 0x280's two frames after cylinder 4's
  stroke late, and the converter finds that slot — and a figure comes at
  **every idling stroke**, the pedal at rest and engine speed at or under
  1150 rpm, standing or crawling in a queue: the first about 2.5 s into an
  idle, then one about every 2.5 s, a running mean that settles over about
  20 s and is held until the next figure or the next start. Without a name
  from the mark no figure is made, so a figure is never under a guessed
  name. **Figures before 18/12/2026 are not comparable**: they were one
  block of 512 strokes of a standing idle each, named on the assumption that
  the strongest cylinder was cylinder 2.

| Row | Byte | Formula | Meaning |
|---|---|---|---|
| Cyl1–Cyl4 | 0–3 | `raw × 0.5 − 64.5` = % | the cylinder's deviation from the four's mean; minus is weaker. −64.5 is "not known" |
| CylWeak | 4 | `raw − 1` | the weakest cylinder, 1–4; −1 = no figure yet |
| CylBlocks | 5 | `raw − 1` | figures made this start (blocks before 2.1), up to 254, which a drive reaches; 0 = nothing yet this start |
| CylNamed | 7 bit 0 | `(raw & 1) >> 0` | the camshaft's mark holds a name now (before 2.1: the naming was clear in the last block) |

- **Limits −40 to +40** on the four cylinder rows: a decision so a bar shows
  the −10 to −25 % of cylinder 3 visibly. Pop and blink off.

## 0x606 and 0x607 — the drive's warm idles: Drv* and Prv*

- **Source:** 0x606 (this drive, live) and 0x607 (the previous drive, from
  the converter's EEPROM), one layout, converter firmware of 22/11/2026 on.
  **Transmitted always.** Uploaded and read in the car on 22/11/2026.
- **What it is:** a handful of numbers per drive, to report and to compare
  drives by, over the drive's warm idle with the oil at 85 °C or more:
  IdleMin, Health and Misf over the settled standing idle, Weak and WeakCyl
  over every warm figure of 0x605, the crawling ones included (firmware 2.1
  on). A drive is one ignition cycle. The EEPROM is written at most every
  five minutes, so the last minutes of a drive may be missing from 0x607.

| Row | Byte | Formula | Meaning |
|---|---|---|---|
| DrvIdleMin / PrvIdleMin | 0–1 | `raw ÷ 60` = min | warm idle of the drive (no bias: always known) |
| DrvHealth / PrvHealth | 2 | `raw − 1` | mean IdleHealth over the warm idle; −1 = not known |
| DrvMisf / PrvMisf | 3 | `raw × 0.1 − 1` = per minute | the misfire estimate per minute of warm idle, up to 24.5; −1.0 = not known |
| DrvWeak / PrvWeak | 4 | `raw × 0.5 − 64.5` = % | the weakest cylinder's mean deviation (0x605); −64.5 = not known |
| DrvWeakCyl / PrvWeakCyl | 5 | `raw − 1` | the cylinder that was weakest most often; −1 = not known |
| PrvStored | 0x607 byte 7 bit 0 | `(raw & 1) >> 0` | a previous drive was found in the EEPROM |

## The knock control's retard through a pull: PullRetard, DrvRetard, DrvKnocks, PrvKnocks (rows 61–64, appended 18/12/2026)

- **Source:** byte 6 of 0x605 (two nibbles) and byte 6 of 0x606 and 0x607,
  converter firmware 3.0 on. **Transmitted always.** Appended, **not yet
  uploaded**.
- **What it is:** an approximation of VCDS block 020 from the bus alone —
  whether the ECU's knock control took spark back in a full-throttle pull,
  how much, and how often in the drive. A pull is the pedal on the floor
  for a second; no cylinder is named. What it can and cannot see is
  `canfuel/docs/firmware/frames.md`, *The knock control's retard through a
  pull*.
- **How to read it: 0 is a clean pull, any other figure is spark taken
  back.** `PullRetard` keeps the last pull's figure until the next pull.

| Row | Byte | Formula | Meaning |
|---|---|---|---|
| PullRetard | 0x605 byte 6, low nibble | `((raw & 0x0F) >> 0) − 1` | the largest retard of the pull now running or the last one, in bits of the ECU's torque byte (about a degree each at 4,700–5,900 rpm on the ECU images of 17/12/2026); 14 = 14 or more; **−1 = not known** (no pull read yet this drive) |
| DrvRetard | 0x605 byte 6, high nibble | `((raw & 0xF0) >> 4) − 1` | the largest of the drive; −1 = not known |
| DrvKnocks | 0x606 byte 6 | `raw − 1` | how many times in this drive a retard appeared or grew; a floor, up to 254; −1 = not known |
| PrvKnocks | 0x607 byte 6 | `raw − 1` | the previous drive's, from the converter's EEPROM; −1 = not known |

- **Limits 14 and 254**, the fields' whole range; pop and blink off. The
  mask is applied before the shift (`docs/tri-format.md`), the same way as
  the flag rows; `S-LINKG4X.TRI`'s `CruiseStatus` is the official precedent
  for a high nibble (shift 4, mask F0).
- **On firmware 2.1 and earlier** byte 6 of all three frames is 255, so the
  rows read 14, 14, 254 and 254 — this file goes in with firmware 3.0.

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
