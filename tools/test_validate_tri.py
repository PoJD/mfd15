#!/usr/bin/env python3
"""Tests for the TRI validator.

Besides checking the production file, these confirm the validator actually
catches things -- a validator that always says "ok" is worse than none.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from validate_tri import AQY_INTERNAL, AQY_ORDER, GEN2_INTERNAL, check, expand

REPO = Path(__file__).resolve().parent.parent
TRI = REPO / "tri"

HEADER = "info;1.0;0;0;0;0;0;0;0;0;0;0;-notes-;"
GOOD = "0000;0280;1;2;2;1;0;0000;0;RPM;0.25000000;0.00000000;0;0.00000000;0.00000000;0.00000000;1.00000000;0;-1.00;6500.00;255;0.00;0;0;0;0;"


def _names() -> list[str]:
    lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
    return [l[:-1].split(";")[9] for l in lines[1:] if l.strip()]


class TestRealFiles(unittest.TestCase):
    def test_production_file_is_clean(self):
        self.assertEqual(check(TRI / "S-AQY.TRI"), [])

    def test_reference_files_are_clean(self):
        for path in (TRI / "reference").glob("*.TRI"):
            self.assertEqual(check(path), [], path.name)

    def test_production_file_sensors_are_in_order(self):
        self.assertEqual(_names(), AQY_ORDER)

    def test_the_first_sixteen_positions_never_move(self):
        """A TRI file is addressed by position and the display is already
        configured against these sixteen. New sensors are APPENDED; inserting
        one silently repoints every gauge after it."""
        self.assertEqual(_names()[:16], [
            "RPM", "Speed", "CLT", "FuelNow", "FuelAvg", "FuelTank", "Range",
            "Torque", "Power", "OilTemp", "TankL", "AccelG", "FuelCntRaw",
            "VddConv", "DisplayVolt", "DisplayTemp",
        ])

    def test_the_knock_rows_are_two_nibbles_and_two_bytes(self):
        """Positions 61-64, appended with converter firmware 3.0: byte 6 of
        0x605 as two nibbles -- `(raw & mask) >> shift`, the mask first
        (docs/tri-format.md) -- and byte 6 of 0x606 and of 0x607 whole.
        canfuel's test/test_txframes.c pins the same offsets from its side."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = {c[9]: c for c in (l[:-1].split(";") for l in lines[1:] if l.strip())}
        want = {            # CanID, start byte, length, shift, mask
            "PullRetard": ("0605", "6", "1", "0", "000F"),
            "DrvRetard":  ("0605", "6", "1", "4", "00F0"),
            "DrvKnocks":  ("0606", "6", "1", "0", "0000"),
            "PrvKnocks":  ("0607", "6", "1", "0", "0000"),
        }
        for name, cols in want.items():
            r = rows[name]
            self.assertEqual((r[1], r[3], r[4], r[6], r[7]), cols, name)
            self.assertEqual((r[5], r[10], r[11]), ("1", "1.00000000", "-1.00000000"), name)
        self.assertEqual(_names()[60:], list(want))

    def test_every_figure_of_0x604_to_0x607_takes_the_wire_bias_off(self):
        """From converter firmware 3.0 every figure byte of 0x604-0x607 is
        sent one up and "not known" is 0 (canfuel's src/config.h, WIRE_BIAS):
        the rows in tenths ten up, StartCrank 31 units up. So each row's
        offset puts raw 0 on the row's lowest figure -- -1 where a reading
        cannot go below zero, -64.5 % on the deviations, -51 C on StartClt --
        and a reading back on itself. canfuel's test/test_txframes.c pins the
        same bias from its side. The flags and IdleMin carry none."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = {c[9]: c for c in (l[:-1].split(";") for l in lines[1:] if l.strip())}
        want = {            # name: (initCalc, initOffset)
            "IdleHealth": (1.0, -1.0), "Misfires": (1.0, -1.0),
            "IdleSec": (1.0, -1.0), "MisfAvg": (0.1, -1.0),
            "StartCrank": (0.032, -1.0), "StartDip": (1.0, -1.0),
            "StartClt": (1.0, -51.0),
            "CylWeak": (1.0, -1.0), "CylBlocks": (1.0, -1.0),
            "PullRetard": (1.0, -1.0), "DrvRetard": (1.0, -1.0),
            "DrvKnocks": (1.0, -1.0), "PrvKnocks": (1.0, -1.0),
        }
        for n in ("Cyl1", "Cyl2", "Cyl3", "Cyl4", "DrvWeak", "PrvWeak"):
            want[n] = (0.5, -64.5)
        for p in ("Drv", "Prv"):
            want[p + "Health"] = (1.0, -1.0)
            want[p + "Misf"] = (0.1, -1.0)
            want[p + "WeakCyl"] = (1.0, -1.0)
        for name, (calc, offset) in want.items():
            r = rows[name]
            self.assertAlmostEqual(float(r[10]), calc, places=6, msg=name)
            self.assertAlmostEqual(float(r[11]), offset, places=6, msg=name)
        # "Not known", raw 0, below any reading: StartCrank's 31 units are
        # 0.992 s, so a crank of nought reads -0.008 s, a quarter of a step.
        self.assertAlmostEqual(31 * 0.032 - 1.0, -0.008, places=6)
        for name in ("IdleNow", "StartSeen", "HealthLive", "CylNamed",
                     "PrvStored", "DrvIdleMin", "PrvIdleMin"):
            self.assertEqual(float(rows[name][11]), 0.0, name)

    def test_internal_gen2_lines_are_verbatim(self):
        """DisplayTemp verbatim; DisplayVolt verbatim but for its calibration."""
        text = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig")
        for sensor, line in AQY_INTERNAL.items():
            self.assertIn(line, text, sensor)

    def test_displayvolt_differs_from_the_official_row_only_in_column_17(self):
        """The calibration of 15/11/2026 changed the multiplier and nothing else."""
        official = GEN2_INTERNAL["DisplayVolt"].split(";")
        ours = AQY_INTERNAL["DisplayVolt"].split(";")
        diff = [i for i, (a, b) in enumerate(zip(official, ours)) if a != b]
        self.assertEqual(diff, [16])
        self.assertEqual((official[16], ours[16]), ("56", "27.30000000"))

    def test_the_official_files_still_carry_the_stock_displayvolt(self):
        for name in ("S-LINKG4X.TRI", "S-MAXX720.TRI"):
            text = (TRI / "reference" / name).read_text(encoding="utf-8-sig")
            self.assertIn(GEN2_INTERNAL["DisplayVolt"], text, name)

    def test_converter_channels_are_big_endian(self):
        """Our own frames 0x600-0x607 use Format 0, the car's frames Format 1.

        MULTI-BYTE FIELDS ONLY. For a one-byte field there is no byte order to
        get wrong and the column says nothing, which is why every single-byte
        car channel in this file carries Format 0 -- CLT, OilTemp, TankL and
        AccelG. Asserting a value there would be asserting a
        convention the file does not follow.
        """
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        for line in lines[1:]:
            if not line.strip():
                continue
            cols = line[:-1].split(";")
            can_id, fmt, length, name = cols[1].upper(), cols[2], cols[4], cols[9]
            if length == "1":
                continue
            if can_id in ("0600", "0601", "0602", "0603", "0604", "0605", "0606", "0607"):
                self.assertEqual(fmt, "0", f"{name} should be big endian")
            elif can_id in ("0280", "01A0", "0480"):
                self.assertEqual(fmt, "1", f"{name} should be little endian")


class TestGlobExpansion(unittest.TestCase):
    """PowerShell passes wildcards through untouched, so we expand them."""

    def test_expands_a_pattern(self):
        found = expand([str(TRI / "reference" / "*.TRI")])
        self.assertEqual(len(found), 2)
        self.assertTrue(all(p.suffix.upper() == ".TRI" for p in found))

    def test_plain_path_is_left_alone(self):
        found = expand([str(TRI / "S-AQY.TRI")])
        self.assertEqual(found, [TRI / "S-AQY.TRI"])

    def test_unmatched_pattern_is_reported_not_dropped(self):
        """A pattern matching nothing must still reach the "does not exist"
        message rather than silently validating zero files."""
        found = expand([str(TRI / "nope-*.TRI")])
        self.assertEqual(len(found), 1)
        self.assertFalse(found[0].exists())


class TestValidatorCatchesProblems(unittest.TestCase):
    def check_text(self, text: str, name: str = "test.TRI"):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / name
            path.write_text(text, encoding="utf-8")
            return check(path)

    def one(self, text, needle, name="test.TRI"):
        problems = self.check_text(text, name)
        self.assertTrue(any(needle in p for p in problems),
                        f"expected '{needle}', got {problems}")

    def test_accepts_a_minimal_valid_file(self):
        self.assertEqual(self.check_text(f"{HEADER}\n{GOOD}\n"), [])

    def test_missing_header(self):
        self.one(f"{GOOD}\n", "missing info; header")

    def test_missing_trailing_semicolon(self):
        self.one(f"{HEADER}\n{GOOD[:-1]}\n", "does not end with a semicolon")

    def test_wrong_column_count(self):
        self.one(f"{HEADER}\n{GOOD[:-1]};extra;\n", "columns instead of 26")

    def test_name_too_long(self):
        bad = GOOD.replace(";RPM;", ";ThisNameIsWayTooLong;")
        self.one(f"{HEADER}\n{bad}\n", "the maximum is 15")

    def test_sensor_named_zero(self):
        bad = GOOD.replace(";RPM;", ";0;")
        self.one(f"{HEADER}\n{bad}\n", "delete the first info; row")

    def test_bad_can_id(self):
        bad = GOOD.replace(";0280;", ";ZZZZ;")
        self.one(f"{HEADER}\n{bad}\n", "is not a valid CAN ID")

    def test_bad_format(self):
        bad = GOOD.replace(";0280;1;", ";0280;9;")
        self.one(f"{HEADER}\n{bad}\n", "Format '9'")

    def test_duplicate_names(self):
        self.one(f"{HEADER}\n{GOOD}\n{GOOD}\n", "duplicate sensor names")

    def test_placeholder_names_are_not_duplicates(self):
        empty = GOOD.replace(";RPM;", ";empty;")
        self.assertEqual(self.check_text(f"{HEADER}\n{empty}\n{empty}\n"), [])

    def test_aqy_order_is_enforced_only_for_the_production_file(self):
        text = HEADER + "\n" + GOOD + "\n"
        self.assertEqual(self.check_text(text, "S-OTHER.TRI"), [])
        self.one(text, "sensor order", name="S-AQY.TRI")

    def test_bom_is_tolerated(self):
        self.assertEqual(self.check_text(f"﻿{HEADER}\n{GOOD}\n"), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
