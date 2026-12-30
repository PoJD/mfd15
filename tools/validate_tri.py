#!/usr/bin/env python3
"""Validator for CANchecked MFD15 TRI files.

A TRI file has no build, so this is the only automatic check it can get. An
error in it otherwise only shows up on the display in the car -- typically as
the file not loading at all, or as a sensor named "0" appearing.

What is checked:
  - the info; header
  - 26 columns on every sensor row, including the trailing semicolon
  - sensor names no longer than 15 characters
  - a valid CAN ID (hex, or FFF for internal sensors)
  - Format, Length and sensor type within their allowed values
  - for S-AQY.TRI additionally the exact order of the sensors and the
    text of the two Gen2 internal rows (verbatim but for DisplayVolt's
    calibrated column 17)

Usage:
    python tools/validate_tri.py tri/S-AQY.TRI
    python tools/validate_tri.py tri/*.TRI tri/reference/*.TRI
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

COLUMNS = 26

COL_CANID = 1
COL_FORMAT = 2
COL_START = 3
COL_LENGTH = 4
COL_MASK = 7
COL_NAME = 9
COL_TYPE = 25

MAX_NAME = 15
VALID_FORMAT = {"0", "1", "2", "4"}
VALID_TYPE = {"0", "1", "2", "3", "4"}

# Official vendor files fill unused slots with a placeholder name. It repeats
# legitimately and must not be reported as a duplicate.
PLACEHOLDER_NAMES = {"empty", "-", ""}

# Sensor order in the production file. A TRI file is addressed by position,
# so reordering rows changes which sensor sits where in the display's pages.
# Laid out anew with converter firmware 3.0 (19/12/2026, the owner redraws
# the pages): the car's rows, the display's own, then the converter's frames
# 0x600 to 0x609 in order, each frame's fields in byte order -- but for
# seven that took the places of rows dropped when the file was cut to 63 the
# same day, so the rest kept their positions (docs/sensors.md, Overview). The
# display's page editor offers no sensor behind the 63rd, so a new row
# REPLACES one given up, in its place; never insert. Converter firmware 4.0
# did so with seven, 5.0 with one: CylConfig (0x607 b5-6) for Uptime; 6.0
# Learn (0x604 b6: the tens band 1 learnt, the units the ECU's trim) for
# Band1; 7.0 DrvMisf (0x609 b3, the whole drive's misfires) for IdleNow, the
# old DrvMisf renamed DrvMisfIdle. 8.0 replaces none: Learn reads three
# digits, each 1 or 2 (band 1, the trim, the idle's air), in the same row;
# nor does 9.0: four digits (band 1, the idle's air, the trim, the last
# tooth's law), a word, from 0x609 b5-6. 10.0 replaces eight: Knock1-4
# (0x604 b1-b4) for IdleSec, MisfIdle, CylWeak and WeakBy, Tire (0x604 b6)
# for Unhealthy, and in the places of 0x603's other three, which the
# converter sends no more, rows the display has held before: TankL,
# FuelCntRaw and TripFuel.
AQY_ORDER = [
    "RPM", "Speed", "CLT", "OilTemp", "Adapt2", "AccelG",
    "Altitude", "DisplayVolt", "DisplayTemp", "FuelNow", "FuelAvg", "FuelTank",
    "Range", "Power", "Pedal", "Torque", "Flow", "VddConv",
    "Air", "TripDist", "TankL", "FuelCntRaw", "TripFuel", "Plate",
    "DrvIdleMin", "Tire", "Spark", "IAT", "Fault", "GearCalc",
    "EcuVolt", "CylConfig", "IdleHealth", "Knock1", "Knock2", "Knock3",
    "Knock4", "Load", "DrvMisf", "Learn", "Counting", "MisfValid",
    "Rough1", "Rough2", "Rough3", "Rough4", "Misf1", "Misf2",
    "Misf3", "Misf4", "DrvHealth", "DrvMisfIdle", "DrvWeakCyl", "DrvWeakBy",
    "PullRetard", "PullCyl", "DrvRetard", "DrvRetCyl", "Knocks", "Lambda",
    "Front", "Rear", "Adapt1",
]

# Verified against the official Gen2 files. They write numbers in a shorter
# form than the other rows -- do not reformat.
GEN2_INTERNAL = {
    "DisplayVolt": "0;FFF;0;4;230;0;0;0;1;DisplayVolt;1;0;1;0;1023;0;56;1;10;16;255;0;0;0;0;0;",
    "DisplayTemp": "0;FFF;0;7;0;0;0;0;0;DisplayTemp;1;0;0;0;0;0;0;1;0;100;255;0;0;0;0;2;",
}

# S-AQY.TRI's DisplayVolt is the official row with ONE column changed:
# column 17, from 56 to 27.3 -- calibrated in the car on 15/11/2026 against a
# multimeter on the battery. Column 17 is a plain multiplier for every value
# but the official 56, which the display treats as its own default (about
# half what 56 would give as a multiplier). Measured: 54 -> 24.5 V, 55 -> 24.8
# and 57 -> 26.0 against 12.35-12.36 V, so 27.3 shows the battery: 12.4
# against 12.36 V (ignition on) and 13.7 against 13.7 (engine running). The
# stock 56 read about 4 % high. initCalc (column 11) is ignored for this
# sensor. See docs/sensors.md, "Voltage".
DISPLAYVOLT_COL = 16          # zero-based: column 17 of the table
DISPLAYVOLT_MULTIPLY = "27.30000000"


def _calibrated(row: str) -> str:
    cols = row.split(";")
    cols[DISPLAYVOLT_COL] = DISPLAYVOLT_MULTIPLY
    return ";".join(cols)


AQY_INTERNAL = dict(GEN2_INTERNAL)
AQY_INTERNAL["DisplayVolt"] = _calibrated(GEN2_INTERNAL["DisplayVolt"])
# The display's own gear (channel 10) from RPM, Speed and the ratios typed
# into oDSS, verbatim from tri/reference/ (converter firmware 4.0's file).
AQY_INTERNAL["GearCalc"] = "0;FFF;0;10;0;0;0;0;0;GearCalc;1;0;0;0;0;0;0;1;0;7;255;0;0;0;0;0;"


def check(path: Path) -> list[str]:
    problems: list[str] = []
    lines = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()

    if not lines:
        return [f"{path}: empty file"]

    if not lines[0].startswith("info;"):
        problems.append(f"{path}:1: missing info; header")

    names: list[str] = []

    for n, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue

        if not line.endswith(";"):
            problems.append(f"{path}:{n}: row does not end with a semicolon, the display skips it")
            continue

        cols = line[:-1].split(";")
        if len(cols) != COLUMNS:
            problems.append(f"{path}:{n}: {len(cols)} columns instead of {COLUMNS}")
            continue

        name = cols[COL_NAME]
        names.append(name)

        if name == "0":
            problems.append(f"{path}:{n}: sensor named '0' -- delete the first info; row")
        elif len(name) > MAX_NAME:
            problems.append(
                f"{path}:{n}: name '{name}' is {len(name)} characters, the maximum is {MAX_NAME}")

        can_id = cols[COL_CANID]
        if can_id.upper() != "FFF":
            try:
                int(can_id, 16)
            except ValueError:
                problems.append(f"{path}:{n}: '{can_id}' is not a valid CAN ID")

        if cols[COL_FORMAT] not in VALID_FORMAT:
            problems.append(
                f"{path}:{n}: Format '{cols[COL_FORMAT]}' outside {sorted(VALID_FORMAT)}")

        if cols[COL_TYPE] not in VALID_TYPE:
            problems.append(
                f"{path}:{n}: sensor type '{cols[COL_TYPE]}' outside {sorted(VALID_TYPE)}")

        # For internal sensors column 5 is damping, not length, so it is only
        # checked on sensors that read the bus.
        if can_id.upper() != "FFF" and cols[COL_LENGTH] not in {"1", "2", "4"}:
            problems.append(f"{path}:{n}: Length '{cols[COL_LENGTH]}' should be 1, 2 or 4")

        mask = cols[COL_MASK]
        if mask:
            try:
                int(mask, 16)
            except ValueError:
                problems.append(f"{path}:{n}: mask '{mask}' is not hex")

    real = [x for x in names if x not in PLACEHOLDER_NAMES]
    dupes = {x for x in real if real.count(x) > 1}
    if dupes:
        problems.append(f"{path}: duplicate sensor names: {sorted(dupes)}")

    if path.name.upper() == "S-AQY.TRI":
        if names != AQY_ORDER:
            problems.append(
                f"{path}: sensor order does not match the expected one.\n"
                f"    expected: {AQY_ORDER}\n"
                f"    found:    {names}")
        for sensor, expected in AQY_INTERNAL.items():
            if expected not in lines:
                problems.append(
                    f"{path}: internal sensor row {sensor} is not as expected.\n"
                    f"    expected: {expected}")

    return problems


def expand(patterns: list[str]) -> list[Path]:
    """Expand glob patterns ourselves.

    On Linux the shell has already done this, but PowerShell passes wildcards
    through to native commands untouched, so tri/reference/*.TRI would arrive
    here verbatim.
    """
    out: list[Path] = []
    for pattern in patterns:
        path = Path(pattern)
        if path.exists() or not any(ch in pattern for ch in "*?["):
            out.append(path)
            continue
        root = path.parent if path.parent != Path("") else Path(".")
        matches = sorted(root.glob(path.name))
        out.extend(matches if matches else [path])
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Check TRI files.")
    ap.add_argument("files", nargs="+")
    args = ap.parse_args(argv)

    all_problems: list[str] = []
    for path in expand(args.files):
        if not path.is_file():
            all_problems.append(f"{path}: file does not exist")
            continue
        problems = check(path)
        rows = path.read_text(encoding="utf-8-sig", errors="replace").splitlines()[1:]
        sensors = len([l for l in rows if l.strip()])
        status = "PROBLEMS" if problems else "ok"
        print(f"{path}  {sensors} sensors  {status}")
        all_problems.extend(problems)

    if all_problems:
        print()
        for p in all_problems:
            print(f"  {p}")
        print(f"\nfound {len(all_problems)} problems")
        return 1

    print("\nall files are fine")
    return 0


if __name__ == "__main__":
    sys.exit(main())
