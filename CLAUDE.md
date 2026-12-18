# mfd15 — CANchecked MFD15 Gen2 display and its TRI file

Display configuration for a VW PQ34 car with the AQY engine. There is no
build here, only the data file `tri/S-AQY.TRI`, which is uploaded to the
display through oDSS.

**oDSS is not a program anybody installs, and assuming otherwise wastes real
time.** It is CANchecked's *online display setup software*, served by the
display itself over a Wi-Fi hotspot and opened in a browser — the manual is
explicit: "the oDSS starts web-based without installation via the browser of
your device" (`docs/manual-mfd15-gen2.pdf` §4). The hotspot is **off by
default**, which is the part that sends people looking for a USB port. Network
`MFD15`, password `12345678`, address `http://192.168.4.1`, and two QR codes on
the display do both steps. There is also a desktop tool of a similar name in
circulation; it is not this, and it is not needed for anything here.

A separate repo because the TRI file changes at a different rate than the
firmware, and because it is the one part of the project somebody else with a
Beetle and an MFD15 might want — it is usable even without the converter (nine
rows read the car or the display; the other fifty-five then read zero or
"not known").

---

## What this repository holds

**`tri/S-AQY.TRI` is verified on a real display**, uploaded through oDSS and
checked in the vehicle with the converter fitted and transmitting. **The
display carries the TRI of firmware 2.0/2.1 (`06bbba3`); this tree is the
TRI of firmware 3.0** (rows 61–64 and the one "not known"), uploaded only
together with that firmware — canfuel's `docs/firmware/changelog.md`,
*Versions*, says which is in the car.

- All nine channels that read the car's bus directly show correct values.
- The eleven channels fed from 0x600, 0x601 and 0x602 (Pedal included, from
  2/12/2026) show correct values against the converter.
- The twelve channels fed from 0x603 read 0 unless the converter's `DBG_EN`
  jumper (JP1) is fitted, because that frame is not transmitted without it.
  Zero there is a missing jumper, not a fault.
- The ten channels fed from 0x604 were uploaded and read in the car:
  `IdleHealth` left "not known" once the idle had been graded (30 s then;
  about 5 s since firmware 2.1) and settled, `StartCrank` shows
  the start, and the rest read as expected.
  `Misfires` and `MisfAvg`, positions 33 and 35 since layout 2 (4/11/2026),
  were read in the car the same day after the converter was flashed and the
  file uploaded: plausible and consistent with each other. `Misfires`'
  display limit was lowered to 40 afterwards (`docs/sensors.md`), uploaded
  and read in the car on a cold start the same night.
- The file loaded without the "sensor named 0" problem, so the `info;` header
  row did not need deleting on this firmware.

**There is no oDSS version separate from the display's.** oDSS is served by the
display itself, so it ships inside the display firmware and the firmware
version is the only version there is — worth knowing before hunting for one, or
before being asked for one. **This file is verified against display firmware
4.112.**
- DisplayVolt is **calibrated**: column 17 of its row is 27.3, not the
  official 56, which read about 4 % high (15/11/2026, against a multimeter on
  the battery; `docs/sensors.md`, *Voltage*). 56 is the display's special
  default; any other value there is a plain multiplier.

Offline validation also passes: 64 sensors in the right order, both Gen2
internal rows verbatim, `tools/validate_tri.py` clean on this file and on both
reference files, all tests green.

### No work is outstanding here beyond the next upload

The TRI file is done for firmware 3.0, and waits to be uploaded with it. Do not change it speculatively — but it is no longer
frozen against the converter: every value `canfuel` transmits now has a row
here, and a new field in `canfuel/docs/firmware/frames.md` needs one adding in the same
breath.

**The project's plan lives in `canfuel/docs/firmware/install.md`** and step 2 — the one
this repository owns — is done once, and repeated with every major firmware
version. Nothing here tracks "what next"; that document
does, for all three repositories.

The one standing obligation is the coupling to the converter: the layout in
`canfuel/docs/firmware/frames.md` and the rows here have to move together. It runs in
both directions — a change on either side without a matching change on the
other breaks the display silently, with plausible but wrong numbers rather than
an error. All eight frames, 0x600 to 0x607, now have rows here, so the coupling
covers every field the converter transmits.

The useful check on the display is comparing FuelNow against FuelCntRaw:
FuelCntRaw is the raw ECU counter with no conversion, so if it rises while
FuelNow shows nonsense, the fault is in the converter's arithmetic rather than
in its input.

---

## Language

**Everything in this repository is written in English** — documentation,
scripts, comments, commit messages and file names. Conversation with the
maintainer may be in Czech; nothing written to disk ever is.

Sensor names inside the TRI file are the exception: they are fixed identifiers
the display renders, not prose, and must not be renamed.

---

## The TRI format

26 columns separated by semicolons, one line per sensor. Every line must end
with a semicolon.

| # | Column | Note |
|---|---|---|
| 1 | Header | 0000 = no protocol |
| 2 | CanID | hex without a prefix; `FFF` = internal sensor |
| 3 | Format | 0 = big endian, 1 = little, 2 = VEMS, 4 = IEEE float |
| 4 | Start byte | channel number for internal sensors |
| 5 | Length | 1/2/4; for AIN this is damping 0–249 |
| 6 | unsigned | |
| 7 | shift Bit | |
| 8 | CAN mask | hex, e.g. `007F` |
| 9 | decimal places | |
| 10 | name | 15 characters max |
| 11 | initCalc | multiplier |
| 12 | initOffset | |
| 13 | Mappertype | |
| 14–17 | MapperInfo1–4 | |
| 18 | AIN active | |
| 19 | Min | |
| 20 | Max | |
| 21 | RefSensor | 255 = none |
| 22 | RefValue | |
| 23 | — | unused |
| 24 | Pop | |
| 25 | Blink | |
| 26 | sensor type | 0 none, 1 pressure, 2 temperature, 3 speed, 4 air/fuel ratio |

### Gen2 internal sensors

Channels in column 4: 0–3 = AN1–4, 4 = DisplayVolt, 7 = DisplayTemp,
10 = GearCalc, 11 = FlexFuel.

These two rows come **verbatim** from the official files and use a shorter
number format than the other rows. **S-AQY.TRI changes one column**:
DisplayVolt's column 17 is `27.30000000`, not 56, the calibration of
15/11/2026 (`tools/validate_tri.py` holds both). The official rows:

```
0;FFF;0;4;230;0;0;0;1;DisplayVolt;1;0;1;0;1023;0;56;1;10;16;255;0;0;0;0;0;
0;FFF;0;7;0;0;0;0;0;DisplayTemp;1;0;0;0;0;0;0;1;0;100;255;0;0;0;0;2;
```

---

## S-AQY.TRI — 64 sensors, do not reorder the rows

```
RPM, Speed, CLT, FuelNow, FuelAvg, FuelTank, Range, Torque, Power,
OilTemp, TankL, AccelG, FuelCntRaw, VddConv, DisplayVolt, DisplayTemp,
Flow, TripFuel, TripDist,
CanRxErr, CanTxErr, ComStat,
CanOK, Silent, Unhealthy, DataLive, PersistOK, UnhealthyNow,
ResetCause, TxRefused, Uptime,
IdleHealth, Misfires, IdleSec, MisfAvg, StartCrank, StartDip,
StartClt, IdleNow, StartSeen, HealthLive,
Cyl1, Cyl2, Cyl3, Cyl4, CylWeak, CylBlocks, CylNamed,
DrvIdleMin, DrvHealth, DrvMisf, DrvWeak, DrvWeakCyl,
PrvIdleMin, PrvHealth, PrvMisf, PrvWeak, PrvWeakCyl, PrvStored,
Pedal,
PullRetard, DrvRetard, DrvKnocks, PrvKnocks
```

**APPEND, NEVER INSERT.** A TRI file is addressed by position and the display
is already configured against the rows it has. Everything after
`DisplayTemp` was appended for exactly that reason, and the two Gen2 internal
rows being in the middle of the file rather than at the end is a consequence of
it, not an error — `S-LINKG4X.TRI` has its internal rows in the middle too.
`test_the_first_sixteen_positions_never_move` holds this.

**The ten rows after `Uptime` read frame 0x604, the engine-health frame**,
which is NOT behind the jumper: it is for a closed dashboard. "Not known" is
never zero: **from converter firmware 3.0 every figure row of 0x604 to 0x607
reads a figure under its possible range** — −1, −1.0, −1.00 s, −64.5 % on
the deviations, −51 °C on StartClt — because the converter sends every
figure one up and "not known" as 0, and each row's initOffset takes the one
off (`docs/sensors.md`; `test_every_figure_of_0x604_to_0x607_takes_the_wire_bias_off`
pins it). This file and firmware 3.0 go in together. 255 was "not known"
before 3.0; `canfuel/docs/firmware/frames.md` has
the layout. **Since layout 2 (4/11/2026) positions 33 and 35 are `Misfires`
and `MisfAvg`** — the converter's estimate of the ECU's misfire counter at a
standing idle, over the last minute and averaged over the start. They took
the places of `IdleRough` and the never-published `StartHealth`, so the
positions, and every page built on them, stay where they were; a page that
showed one of the old two shows the new one in its place.

**The seven rows after `HealthLive` read frame 0x605, the cylinder frame**
(22/11/2026), also not behind the jumper: Cyl1–Cyl4 as `raw × 0.5 − 64.5`
(− 64 before firmware 3.0), per cent of a stroke from the four's mean, "not
known" −64.5; CylWeak 1–4; CylBlocks; CylNamed, bit 0 of byte 7. **Uploaded and read in the
car 22/11/2026** (`README.md`, *Status*; `CylBlocks` was on no page then).
**Since firmware 2.1 (18/12/2026)** the cylinders are named by the
camshaft's mark, a figure comes at every idling stroke standing or
crawling, CylBlocks counts figures and CylNamed says the mark holds a name
now — the rows did not move;
`canfuel/docs/firmware/frames.md` has the layout and what the values mean.

**The eleven rows after `CylNamed` read 0x606 and 0x607**, this drive's and
the previous drive's warm idles, one layout for both: IdleMin (two bytes,
seconds shown as minutes), Health, Misf (× 0.1), Weak (`× 0.5 − 64.5`),
WeakCyl, and on 0x607 PrvStored (bit 0 of byte 7). **Uploaded and read in the
car 22/11/2026**: 0x607 showed the previous drive after a power-up. The two
`WeakCyl` rows and `PrvStored` were on no page then.

**Which TRI goes with which firmware version** is in
`canfuel/docs/firmware/changelog.md`, *Versions*: a table of versions and
commits, no git tags. A new firmware MAJOR is a TRI change, and its commit
here goes into that table.

**0x601 changed layout on 2/12/2026** (the converter's torque rule): Torque
(position 8) is whole Nm and **signed**, column 6 = 0 — below zero is engine
braking; Power (position 9) is one byte, whole kW with initOffset −64; byte 1
is the new **`Pedal`, appended as position 60**, 0–100 %. The positions of
Torque and Power did not move, so every page showing them still does.
**The old rows read the new frame as nonsense, and the other way round**: the
file and the converter's firmware of 2/12/2026 (2.0) were uploaded and
flashed together, as every major version since is.

**The four rows after `Pedal`, positions 61–64, are the knock control's
retard through a full-throttle pull** (18/12/2026, converter firmware 3.0):
`PullRetard` and `DrvRetard` are the two nibbles of 0x605 byte 6 (mask 000F;
shift 4, mask 00F0) — the largest retard of the last pull and of the drive,
in bits of the ECU's torque byte, **0 a clean pull and −1 "not known"**;
`DrvKnocks` and `PrvKnocks` are byte 6 of 0x606 and of 0x607, how many times
a retard appeared or grew in this drive and in the previous one, −1 "not
known". `canfuel/docs/firmware/frames.md`, *The knock control's retard
through a pull*, has what they mean. **Not uploaded yet**: this file and
firmware 3.0 go in together — on firmware 2.1 every row of 0x604 to 0x607
would read one low.

**The twelve rows before the 0x604 rows read frame 0x603, which the converter transmits
only while its `DBG_EN` jumper is fitted.** They read zero without it, and that is
the design rather than a fault. The point of having them is that "is the CAN
side healthy" can be answered on the display instead of with a laptop and a
USBtin.

**Single bits are `shift = n`, `mask = 1 << n`** — the mask is applied first
and the shift second. That is not the obvious reading and it is settled by the
official reference files; the evidence is in `docs/tri-format.md`.

**Big endian for our own frames.** Channels from the converter (0x600–0x607)
use Format 0; channels from the car (0x280, 0x1A0, 0x480) use Format 1. The car
sends little endian, we send big endian — deliberately, so the two cannot be
confused.

---

## Validation

```
python -m unittest discover -s tools -p "test_*.py"
python tools/validate_tri.py tri/S-AQY.TRI
```

`tools/validate_tri.py` checks column counts, name lengths, CAN IDs and, for
S-AQY.TRI, the exact sensor order and the verbatim internal rows. It is the
only automatic check a file with no build can have.

---

## ⚠ Operating oDSS puts errors on the CAN bus

**Observed in the vehicle, with the converter fitted:** uploading a TRI file,
and changing the display's configuration, each produced a burst of CAN errors.
The converter's `LED_CAN` blinked for a few seconds, its latched `UNHEALTHY`
flag came on, and it stayed on until the next power-up. The error counters
walked back to zero on their own straight afterwards and nothing was lost.

Three things follow, in order of how much they are worth:

- **Do not diagnose the converter for it.** `UNHEALTHY` set with the error
  counters at zero, after somebody has been in oDSS, is very probably this.
  Power-cycle before reading that flag as a verdict on anything.
- **It cannot happen while driving.** oDSS needs the display's Wi-Fi hotspot
  and the hotspot is off by default, so this belongs to setup and to nothing
  else.
- **What the display actually does is NOT established** — whether it transmits
  malformed frames, resets its own CAN controller, or floods the bus while it
  reads or writes its configuration. Only the correlation is known, taken by
  watching the converter's 0x603 diagnostic frame while operating oDSS. **If
  this is ever raised with CANchecked, raise the correlation and not a
  mechanism.** A capture with `canfuel/tools/usbtin_capture.py` across an
  upload would say what actually goes onto the wire, and nobody has run one.

`canfuel/docs/firmware/frames.md` carries the same note where somebody debugging the
converter will meet it.

---

## ⚠ The display loses its sensor definitions when pages are changed

**Observed repeatedly, and it is not this file.** Changing which values a page
shows sometimes leaves the display without its sensor definitions: the
configuration of the *other* pages is scrambled with it, and **RPM disappearing
is the reliable tell** — it is the first row in the file and the first thing
missed.

**The fix is to upload the TRI file again**, and it works every time.

**So do that as a matter of course after changing pages.** Re-uploading takes a
minute and costs nothing; diagnosing it from scratch each time costs an
afternoon, and the failure is quiet — a page that reads zero looks like a dead
sensor, not like a lost definition.

Two things make it clear the fault is in the display rather than here:

- It happened the same way with **CANchecked's own TRI file**, not just
  `S-AQY.TRI`.
- It happened the same way **with no converter fitted at all**, when six
  channels were reading zero because nothing was sending them.

**What is NOT established is the mechanism.** Whether the display rewrites its
sensor table when it saves a page layout, loses an index into it, or drops the
table entirely — no idea. Only the correlation is known: change a page, and
sometimes the definitions go. Keep that distinction if this is ever raised with
CANchecked; it is the second such finding, alongside the CAN error burst above,
and both are correlations rather than mechanisms.

It is at least *consistent* with the display addressing sensors by position,
which is why rows here are appended and never inserted — but that is a reason
to stay careful, not evidence about the cause.

---

## When the file does not load

If the TRI file does not load, or a sensor named "0" appears, delete the first
`info;1.0;...` line and upload it again. It is a known quirk of some display
firmware versions; it did not occur on 4.112.

---

## Checking after upload

The main evidence that the file loaded correctly is **DisplayVolt showing a
realistic ~12–14 V**. Beyond that, RPM, Speed, CLT, OilTemp, TankL, AccelG and
FuelCntRaw should all be live.

`FuelCntRaw` is the raw counter from the ECU with no conversion. It is the one
channel that reveals the converter miscalculating — when FuelNow shows
nonsense, a glance at whether this one is rising says immediately whether the
problem is in the input or in the computation.

---

## Two inaccuracies in `docs/sensors.md`

The file is otherwise valid and detailed, but two claims in it do not match
what the data showed (verified in the `canfuel` repo, `docs/firmware/can-decoding.md`).
Both are flagged inline in `sensors.md` as corrections:

1. **"bit 15 of the counter is constantly 1"** — it is not. It is zero from
   ignition on until the first wrap, then permanently one. This does not affect
   the arithmetic, since the 0x7FFF mask drops it.
2. **"the counter wraps at 32767"** — it wraps at 32768, so the modulus is 32768.

The original measurement text is kept; the corrections sit alongside it.

---

## Related repositories

Three siblings sit next to this one, with separate toolchains and separate GitHub
remotes under `PoJD/`. The directory above them is deliberately not a git repo,
so always run git inside one of the three.

- `canfuel` — the firmware that fills frames 0x600–0x607
- `kicad` — the converter board
- `aqyecu` — the development car's own engine (since 17/12/2026): the idle
  investigation the rows of 0x604 to 0x607 serve, the recorded drives,
  `tools/cylscan.py`, and `tools/displaylog.py`, which reads the display's
  photographed summaries. Not needed for a device.

**`canfuel/docs/firmware/refuted.md` collects the refuted hypotheses of all three
repositories.** The two inaccuracies above are entries B7 and B8 there, and the
byte once mislabelled as tank level is B2. It is one file rather than three so
that a plausible idea somebody is about to have again can be found from any of
them. When something here is settled *against*, add it there and keep the
detail here.

Installed on the development machine: git, gcc, make, Python 3.11. This repo
needs none of them beyond Python.
