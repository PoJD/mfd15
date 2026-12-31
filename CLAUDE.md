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
Beetle and an MFD15 might want — it is usable even without the converter (ten
rows read the car or the display; the other fifty-three then read zero or
"not known").

---

## What this repository holds

**`tri/S-AQY.TRI` is verified on a real display**, uploaded through oDSS and
checked in the vehicle with the converter fitted and transmitting. **The
display carries the file and the pages of firmware 10.0**, this tree's, uploaded on 31/12/2026 by
`tools/odss.py` and read back — canfuel's `docs/firmware/changelog.md`,
*Versions*, says which firmware is in the car. The rows of 0x60B (Air, Plate,
Spark, IAT, Fault, EcuVolt) and GearCalc are not yet checked against a
running engine.

**Firmware 5.0's file** (written 20/12/2026) has **CylConfig** (0x607
b5-6) in row 32, where Uptime was; read back from the display after the
upload (63 sensors, the pages as in `tri/pages.json`) and **read in the
car the same night: 1164** (128 / 128 / 138 / 134), so the `-tel6` image's
status reaches the display. CylConfig is page 3's sixth
tile, where CylWeak was (the owner, 20/12/2026 night; `docs/pages.md`,
*With converter firmware 5.0*). 4.0's are `git show 55d3637:tri/S-AQY.TRI`
and `git show 55d3637:tri/pages.json`.

**Firmware 6.0's file** (written 21/12/2026, uploaded 22/12/2026 and read
back: 63 sensors, the pages as in `tri/pages.json`; **read in
the car the same day: CylConfig 5555, Learn 11**, to 10 and back by the
brake's gesture): CylConfig
read as each cylinder's step from set B (5555 is B; Max 10000, over 9999),
and **Learn in Band1's row 40** — 0x604 b6, × 1, − 1, two digits: the
tens band 1 learnt, the units the ECU's idle trim running (0, 1, 10, 11);
page 4's sixth tile
(`docs/sensors.md`, *CylConfig*).

**Firmware 7.0's file** (written and uploaded 23/12/2026, read back: 63
sensors, the pages as in `tri/pages.json`): **DrvMisf is a new figure**, 0x609 b3,
the whole drive's misfires, the four cylinders together, in IdleNow's row
39 and on page 4 where MisfIdle was; **what was DrvMisf until then is
DrvMisfIdle**, the same misfires a minute of warm idle (0x609 b2) in the
same row and place on page 7. **One name, two meanings across versions**:
a DrvMisf photographed before 7.0 is today's DrvMisfIdle
(`docs/sensors.md`, *DrvMisf and DrvMisfIdle*). 6.0's files are
`git show c1ea5fc:tri/S-AQY.TRI` and `git show c1ea5fc:tri/pages.json`.

**Firmware 8.0's file** (written and uploaded 25/12/2026, read back: 63
sensors, the pages as they were): **Learn reads three
digits, each 1 or 2** (the owner, 24/12/2026: "111-222") in the same row
40 — the hundreds band 1 learnt, the tens the ECU's idle trim running, the
units **the idle's air learnt**, which the converter reads from the ECU's
0x6B6 page 2 from 8.0 on; 222 all three, −1 not known. One column of one
row changed: its Max, 223 for 12 (`docs/sensors.md`, *CylConfig*). 7.0's
file is `git show c230796:tri/S-AQY.TRI`; `tri/pages.json` is unchanged.

**Firmware 9.0's file** (written and uploaded 25/12/2026, read back: 63
sensors, the pages as they were):
**Learn reads four digits, each 1 or 2** (the owner, the same day), in the
same row 40 and on the same tile, but **from 0x609 b5-6, a word** — the
thousands band 1 learnt, the hundreds the idle's air learnt, the tens the
ECU's idle trim running, the units the last tooth's law of the idle's spark
in force, which the parking brake's gesture switches; 2222 is all four, −1
not known (`docs/sensors.md`, *CylConfig*). One without the other reads −1
there and nothing else is touched. 8.0's file is `git show
cb0fd07:tri/S-AQY.TRI`; `tri/pages.json` is unchanged.

**Firmware 10.0's file** (written 30/12/2026, uploaded 31/12/2026, read back: 63 sensors and the pages): eight rows
change in their places — **Knock1 to Knock4** (0x604 b1–b4, the pull's knocks by
cylinder as the ECU decided them), **Tire** (0x604 b6, the soft tyre), and TankL,
FuelCntRaw and TripFuel where 0x603's rows were, which the converter sends no
more. **Knocks and Misf1–4 mean something else than before**
(`docs/sensors.md`, *The knocks and the soft tyre*); pages 1 and 5 change
(`docs/pages.md`). 9.0's files are `git show 9692387:tri/S-AQY.TRI` and
`git show 9692387:tri/pages.json`.

- All the channels that read the car's bus directly show correct values.
- The eleven channels fed from 0x600, 0x601 and 0x602 (Pedal included, from
  2/12/2026) show correct values against the converter.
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
4.112**, which `tri/display.json` records; `python tools/odss.py version`
asks CANchecked for a newer one and `update` installs it, paranoid by
design (`docs/odss-script.md`, *The display's firmware*). **Firmware 5.x
goes by USB only and drops oDSS and the Wi-Fi for a phone app** — the
script refuses it; that step is the owner's decision.
- DisplayVolt is **calibrated**: column 17 of its row is 27.3, not the
  official 56, which read about 4 % high (15/11/2026, against a multimeter on
  the battery; `docs/sensors.md`, *Voltage*). 56 is the display's special
  default; any other value there is a plain multiplier.

Offline validation also passes: 63 sensors in the right order, the Gen2
internal rows verbatim, `tools/validate_tri.py` clean on this file and on both
reference files, all tests green.

### No work is outstanding here

The TRI file is written for firmware 10.0, 63 rows (30/12/2026), and the
display holds it since 31/12/2026; `docs/pages.md` has the owner's pages. Do not change it speculatively — but it is no longer
frozen against the converter: a new field in
`canfuel/docs/firmware/frames.md` that is wanted on the display needs a row in the
same breath, in the place of one given up (63 is the limit, below).

**The TRI and the pages go up by script**: `python tools/odss.py all`
(`docs/odss-script.md`; the pages and gears are in `tri/pages.json`). The
display's buttons are the owner's: its Wi-Fi is off after every TRI upload.

**The project's plan lives in `canfuel/docs/firmware/install.md`** and step 2 — the one
this repository owns — is done once, and repeated with every major firmware
version. Nothing here tracks "what next"; that document
does, for all three repositories.

The one standing obligation is the coupling to the converter: the layout in
`canfuel/docs/firmware/frames.md` and the rows here have to move together. It runs in
both directions — a change on either side without a matching change on the
other breaks the display silently, with plausible but wrong numbers rather than
an error. Every frame has rows here (0x60A, which converter 4.0 sends no
more, had none after the cut to 63); `docs/sensors.md` (*Overview*)
names the fields that have none.

When FuelNow shows nonsense, the raw ECU counter says where the fault is: if
0x480 b2-3 rises in a USBtin capture, it is in the converter's arithmetic
rather than in its input. (FuelCntRaw showed it on the display until
19/12/2026.)

---

## Language

**Everything in this repository is written in English** — documentation,
scripts, comments, commit messages and file names. Conversation with the
maintainer may be in Czech; nothing written to disk ever is.

**Cylinders are named and listed 1, 2, 3, 4** (*the maintainer*,
22/12/2026) — in every message to him, every analysis, table and figure
and in what a tool prints. **The firing order, 1-3-4-2, does not change and
is written only where it is the subject**, and then it is said. The display's own rows and CylConfig's digits already stand so.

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

These rows come **verbatim** from the official files (GearCalc in 4.0's
file only) and use a shorter
number format than the other rows. **S-AQY.TRI changes one column**:
DisplayVolt's column 17 is `27.30000000`, not 56, the calibration of
15/11/2026 (`tools/validate_tri.py` holds both). The official rows:

```
0;FFF;0;4;230;0;0;0;1;DisplayVolt;1;0;1;0;1023;0;56;1;10;16;255;0;0;0;0;0;
0;FFF;0;7;0;0;0;0;0;DisplayTemp;1;0;0;0;0;0;0;1;0;100;255;0;0;0;0;2;
0;FFF;0;10;0;0;0;0;0;GearCalc;1;0;0;0;0;0;0;1;0;7;255;0;0;0;0;0;
```

GearCalc works the gear out of RPM and Speed against the ratios typed into
oDSS (*Gears*); `docs/sensors.md`, *GearCalc*, has this car's.

---

## S-AQY.TRI — 63 sensors, do not reorder the rows

```
RPM, Speed, CLT, OilTemp, Adapt2, AccelG, Altitude,
DisplayVolt, DisplayTemp, FuelNow, FuelAvg, FuelTank, Range, Power,
Pedal, Torque, Flow, VddConv, Air, TripDist, TankL,
FuelCntRaw, TripFuel, Plate, DrvIdleMin, Tire, Spark, IAT,
Fault, GearCalc, EcuVolt, CylConfig, IdleHealth, Knock1, Knock2,
Knock3, Knock4, Load, DrvMisf, Learn, Counting, MisfValid,
Rough1, Rough2, Rough3, Rough4, Misf1, Misf2, Misf3,
Misf4, DrvHealth, DrvMisfIdle, DrvWeakCyl, DrvWeakBy, PullRetard, PullCyl,
DrvRetard, DrvRetCyl, Knocks, Lambda, Front, Rear, Adapt1
```

**Within a firmware version, never insert; replace in place.** A TRI file is
addressed by position and the display is configured against the rows it
has. **Firmware 3.0 (19/12/2026) laid the file out anew**, in the order of
the sources, at the owner's word: the pages are redrawn after its upload.
**63 rows is the limit**: a file of 81 loads, but the page editor's list of
sensors ended at the 63rd (the owner, 19/12/2026), so a new row replaces one
given up, in its place (`docs/sensors.md`, *Overview*); firmware 4.0 did so
with seven, 5.0 with one (CylConfig for Uptime), 7.0 with one (DrvMisf for IdleNow), 10.0 with eight. The three internal rows (DisplayVolt, DisplayTemp, GearCalc) stay
verbatim wherever they sit, DisplayVolt but for its calibration. `tools/validate_tri.py`'s `AQY_ORDER`
holds the order.

**0x604 to 0x60B are not behind the jumper**: they are for a closed
dashboard, and since firmware 3.0 they read mostly **the engine ECU's own
frame 0x6B0**, which an ECU image ending in `-tel2` sends; on any other
image those rows read "not known". **"Not known" is never zero**: the
converter sends every unsigned figure one up and "not known" as 0, each
row's initOffset takes the one off, so "not known" reads a figure under the
row's range (−1 on most); the signed words (Rough, Lambda) send 0x8000 for
it (`docs/sensors.md`, *Not known*;
`test_every_figure_takes_the_wire_bias_off` pins it). 0x604 is the idle,
from 10.0 with the pull's knocks by cylinder and the soft tyre,
0x605 each cylinder's roughness (VCDS 202), 0x606 the misfires by
cylinder, 0x607 the knock control through a pull — and **CylConfig**
(5.0), which four idle fuel bytes the ECU says it uses, a digit a cylinder,
from the status 0x6B2 an image ending in `-tel6` sends (`docs/sensors.md`,
*CylConfig*) — 0x608 lambda, the probes
and 032 ten times a second, 0x609 this drive's warm idles; 0x60A, the
previous drive's, has no rows (and is gone with 4.0). **0x60B** (4.0) is the
ECU's second frame 0x6B1, which an image ending in `-tel3` sends and which
the display cannot read itself (it is paged): Air, Plate, Spark, IAT,
Fault (a fault's P-code without its P, each in turn) and EcuVolt (the
supply the ECU measures), ten times a second.
`canfuel/docs/firmware/frames.md` has every layout and what the values mean.

**Which TRI goes with which firmware version** is in
`canfuel/docs/firmware/changelog.md`, *Versions*: a table of versions and
commits, no git tags. A new firmware MAJOR is a TRI change, and its commit
here goes into that table; the file and the firmware are uploaded and
flashed together.

**0x601** (2/12/2026, the converter's torque rule): Torque is whole Nm and
**signed**, column 6 = 0 — below zero is engine braking; Power is one byte,
whole kW with initOffset −64; `Pedal` is byte 1, 0–100 %.

**0x603, the converter's diagnostic frame, has no rows from 10.0 on**: the
converter sends it no more, and its health is read off its LEDs with the
`DBG_EN` jumper fitted (canfuel's `install.md`).

**Single bits are `shift = n`, `mask = 1 << n`** — the mask is applied first
and the shift second. That is not the obvious reading and it is settled by the
official reference files; the evidence is in `docs/tri-format.md`.

**Big endian for our own frames.** Channels from the converter (0x600–0x60B)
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
which is why rows here are never inserted — but that is a reason
to stay careful, not evidence about the cause.

---

## When the file does not load

If the TRI file does not load, or a sensor named "0" appears, delete the first
`info;1.0;...` line and upload it again. It is a known quirk of some display
firmware versions; it did not occur on 4.112.

---

## Checking after upload

The main evidence that the file loaded correctly is **DisplayVolt showing a
realistic ~12–14 V**. Beyond that, RPM, Speed, CLT, OilTemp and AccelG should
all be live.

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

- `canfuel` — the firmware that fills frames 0x600–0x60B
- `kicad` — the converter board
- `aqyecu` — the development car's own engine (since 17/12/2026): the idle
  investigation the rows of 0x604 to 0x60A serve, the recorded drives,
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
