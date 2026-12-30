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

    def test_no_more_rows_than_the_page_editor_offers(self):
        """Its list of sensors ended at the 63rd of 81 rows (the owner,
        19/12/2026, display firmware 4.112): a row behind it cannot be put
        on a page."""
        self.assertLessEqual(len(_names()), 63)

    def test_the_converter_rows_read_the_converter_s_bytes(self):
        """Every row of 0x604 to 0x609 against canfuel's frames
        (docs/firmware/frames.md; test/test_txframes.c pins the same table
        from its side): CanID, start byte, length, signed, shift, mask --
        `(raw & mask) >> shift`, the mask first (docs/tri-format.md)."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = {c[9]: c for c in (l[:-1].split(";") for l in lines[1:] if l.strip())}
        want = {}
        for i, n in enumerate(("IdleHealth", "Knock1", "Knock2", "Knock3",
                               "Knock4", "Load", "Tire")):
            want[n] = ("0604", i, 1, 1, 0, "0000")
        for n, bit in (("Counting", 3), ("MisfValid", 4)):
            want[n] = ("0604", 7, 1, 1, bit, "%04X" % (1 << bit))
        # firmware 9.0: four digits, a word (test_learn_reads_four_digits_
        # each_1_or_2); 0x604 b6 from 6.0 to 8.0
        want["Learn"] = ("0609", 5, 2, 1, 0, "0000")
        for i in range(4):
            want["Rough%d" % (i + 1)] = ("0605", 2 * i, 2, 0, 0, "0000")
            want["Misf%d" % (i + 1)] = ("0606", i, 1, 1, 0, "0000")
        for i, n in enumerate(("PullRetard", "PullCyl", "DrvRetard", "DrvRetCyl", "Knocks")):
            want[n] = ("0607", i, 1, 1, 0, "0000")
        want["CylConfig"] = ("0607", 5, 2, 1, 0, "0000")    # a word, firmware 5.0
        want["Lambda"] = ("0608", 0, 2, 0, 0, "0000")
        for i, n in enumerate(("Front", "Rear", "Adapt1", "Adapt2", "Altitude")):
            want[n] = ("0608", 2 + i, 1, 1, 0, "0000")
        for i, n in ((0, "DrvIdleMin"), (1, "DrvHealth"), (2, "DrvMisfIdle"),
                     (3, "DrvMisf"), (4, "DrvWeakBy")):
            want[n] = ("0609", i, 1, 1, 0, "0000")
        want["DrvWeakCyl"] = ("0609", 7, 1, 1, 2, "001C")
        for name, (cid, start, length, uns, shift, mask) in want.items():
            r = rows[name]
            self.assertEqual((r[1], int(r[3]), int(r[4]), int(r[5]), int(r[6]), r[7]),
                             (cid, start, length, uns, shift, mask), name)
        conv = [n for n, r in rows.items() if r[1] in ("0604", "0605", "0606", "0607",
                                                       "0608", "0609", "060A")]
        self.assertEqual(sorted(conv), sorted(want))

    def test_every_figure_takes_the_wire_bias_off(self):
        """From converter firmware 3.0 every unsigned figure byte of 0x604 to
        0x60A is sent one up and "not known" is 0 (canfuel's src/config.h,
        WIRE_BIAS): the rows in tenths ten up. So each row's offset puts raw 0
        one step under the row's lowest reading, and a reading back on
        itself: raw x calc + offset, the display's own arithmetic. The signed
        16-bit rows carry no bias ("not known" is 0x8000, the lowest figure);
        IdleMin, the WeakCyl bits and the flags carry none either."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = {c[9]: c for c in (l[:-1].split(";") for l in lines[1:] if l.strip())}

        def shown(name, raw):
            r = rows[name]
            return raw * float(r[10]) + float(r[11])

        ones = ["IdleHealth", "Knock1", "Knock2", "Knock3", "Knock4", "Tire",
                "Load", "PullCyl", "DrvRetCyl", "Knocks", "DrvHealth", "CylConfig",
                "DrvMisf"] + \
               ["Misf%d" % i for i in range(1, 5)]
        for n in ones:
            self.assertAlmostEqual(shown(n, 1), 0.0, places=6, msg=n)
            self.assertAlmostEqual(shown(n, 0), -1.0, places=6, msg=n)
        for n in ("DrvMisfIdle",):                          # tenths, ten up
            self.assertAlmostEqual(shown(n, 10), 0.0, places=6, msg=n)
            self.assertAlmostEqual(shown(n, 25), 1.5, places=6, msg=n)
        for n in ("DrvWeakBy",):                              # 0.02 a step
            self.assertAlmostEqual(shown(n, 1), 0.0, places=6, msg=n)
            self.assertAlmostEqual(shown(n, 51), 1.0, places=6, msg=n)
        for n in ("PullRetard", "DrvRetard"):                # 0.75 degCA a step
            self.assertAlmostEqual(shown(n, 1), 0.0, places=6, msg=n)
            self.assertAlmostEqual(shown(n, 7), 4.5, places=6, msg=n)
        for n in ("Front", "Rear"):              # 0.005 x (v - 38) V, v one up
            self.assertAlmostEqual(shown(n, 1 + 38), 0.0, places=6, msg=n)
            self.assertAlmostEqual(shown(n, 1 + 138), 0.5, places=6, msg=n)
        for n in ("Adapt1", "Adapt2"):
            # The ECU's signed byte plus 128, one up: 100 x v / 128 %.
            self.assertAlmostEqual(shown(n, 1 + 128), 0.0, places=6, msg=n)
            self.assertAlmostEqual(shown(n, 1 + 128 - 6), -4.6875, places=6, msg=n)
        self.assertAlmostEqual(shown("Altitude", 1 + 128), 1.0, places=6)
        self.assertAlmostEqual(shown("Lambda", 0x8000 - 0x10000), -100.0, places=3)
        self.assertAlmostEqual(shown("Lambda", 3277), 10.0, places=2)
        self.assertAlmostEqual(shown("Rough1", 391), 3.91, places=6)
        for name in ("Counting", "MisfValid", "DrvIdleMin",
                     "DrvWeakCyl", "Rough1", "Lambda"):
            self.assertEqual(float(rows[name][11]), 0.0, name)

    def test_not_known_is_not_a_warning(self):
        """The display marks a figure at or under column 19 (Min) yellow (the
        owner's photographs, 19/12/2026: -1 against a Min of -1). "Not known"
        is raw 0, so Min sits under it. The adaptations keep -25, a limit of
        its own: theirs reads "not known" only without the ECU's frame."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = [l[:-1].split(";") for l in lines[1:] if l.strip()]
        seen = 0
        for r in rows:
            if (r[1] in ("0604", "0606", "0607", "0608", "0609", "060A")
                    and r[5] == "1" and float(r[11]) != 0 and "Adapt" not in r[9]):
                self.assertLess(float(r[18]), float(r[11]), r[9])
                seen += 1
        self.assertEqual(seen, 25)

    def test_the_hot_limits_are_a_colour_alone(self):
        """The owner's, 25/12/2026: the coolant yellow from 105 C, the oil
        from 110, and neither the display's lamp nor its pop-up (columns 24
        and 25) -- on these two or on any row; Fault alone keeps Pop, whose
        time is 0 in the display's own settings."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = {(c := l[:-1].split(";"))[9]: c for l in lines[1:] if l.strip()}
        self.assertEqual(float(rows["CLT"][19]), 105.0)
        self.assertEqual(float(rows["OilTemp"][19]), 110.0)
        self.assertEqual([n for n, c in rows.items() if float(c[24]) != 0], [])
        self.assertEqual([n for n, c in rows.items() if float(c[23]) != 0], ["Fault"])

    def test_cylconfig_reads_the_four_idle_bytes(self):
        """CylConfig (converter firmware 5.0) against canfuel's frames.md,
        *CylConfig*: 0x607 b5-6, a big-endian word, the number one up and
        "not known" 0 -- the table of the contract (aqyecu's
        docs/audit/engine-health/AQY-tel6-CylConfig.md; canfuel's
        test/test_cylconfig.c holds the same bytes from its side). Whole
        numbers, no warning at any of them, in the place Uptime had."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        cols = [l[:-1].split(";") for l in lines[1:] if l.strip()]
        rows = {c[9]: c for c in cols}
        r = rows["CylConfig"]
        self.assertEqual(cols.index(r) + 1, 32)                 # sensor 32
        self.assertNotIn("Uptime", rows)
        self.assertEqual((r[1], r[2], r[3], r[4], r[5], r[6], r[7]),
                         ("0607", "0", "5", "2", "1", "0", "0000"))

        def shown(b5, b6):
            return ((b5 << 8) | b6) * float(r[10]) + float(r[11])

        # firmware 6.0: a digit a cylinder, its step from set B, 5555 B
        for (b5, b6), number in (((0x15, 0xB4), 5555), ((0x1D, 0x70), 7535),
                                 ((0x19, 0x2D), 6444), ((0x06, 0x00), 1535),
                                 ((0x04, 0x58), 1111), ((0x26, 0xFC), 9979),
                                 ((0x27, 0x10), 9999), ((0x00, 0x00), -1)):
            self.assertEqual(shown(b5, b6), number)
        self.assertEqual(r[8], "0")                             # no decimals
        self.assertLess(float(r[18]), -1.0)                     # Min under "not known"
        self.assertGreater(float(r[19]), 9999.0)                # Max over the largest
        self.assertEqual((r[23], r[24], r[25]), ("0", "0", "0"))    # no Pop, no Blink
        # 0x603 is sent no more from 10.0: a row of it would read 0 for good
        self.assertEqual([n for n, c in rows.items() if c[1] == "0603"], [])

    def test_the_soft_tyre_and_the_knocks_by_cylinder(self):
        """Converter firmware 10.0 against canfuel's frames.md, *0x604*: b1 to
        b4 the pull's knocks by cylinder, b6 the soft tyre, 0 none and 1 to 4
        a wheel, each one up. Tire is yellow at any wheel, by its colour
        alone; no knock is, whatever its count."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        cols = [l[:-1].split(";") for l in lines[1:] if l.strip()]
        rows = {c[9]: c for c in cols}
        self.assertEqual([cols.index(rows[n]) + 1 for n in
                          ("Tire", "Knock1", "Knock2", "Knock3", "Knock4")],
                         [26, 34, 35, 36, 37])
        tire = rows["Tire"]
        self.assertLess(float(tire[18]), -1.0)      # "not learnt" is no warning
        self.assertTrue(0.0 < float(tire[19]) < 1.0)
        for n in ("Knock1", "Knock2", "Knock3", "Knock4", "Knocks"):
            self.assertGreaterEqual(float(rows[n][19]), 254.0, n)

    def test_learn_reads_four_digits_each_1_or_2(self):
        """Learn (converter firmware 9.0), 0x609 b5-6 in row 40: one number
        read as four digits, each 1 or 2 -- the thousands the crank wheel's
        band 1 learnt, the hundreds the idle's air learnt, the tens the ECU's
        idle trim running, the units the last tooth's law of the idle's spark
        in force -- a big-endian word sent one up, 0 "not known" (canfuel's
        frames.md, *Learn*; its test_cylconfig.c holds all sixteen and
        test_txframes.c pins 2222 as 2223 on the wire). In 8.0 it was three
        digits on 0x604 b6, whose byte 9.0 sends as 0."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        cols = [l[:-1].split(";") for l in lines[1:] if l.strip()]
        rows = {c[9]: c for c in cols}
        r = rows["Learn"]
        self.assertEqual(cols.index(r) + 1, 40)                 # sensor 40
        self.assertEqual((r[1], r[2], r[3], r[4], r[5], r[6], r[7]),
                         ("0609", "0", "5", "2", "1", "0", "0000"))

        def shown(b5, b6):
            return (b5 * 256 + b6) * float(r[10]) + float(r[11])

        for (b5, b6), number in (((0x08, 0xAF), 2222), ((0x08, 0xAE), 2221),
                                 ((0x08, 0x4B), 2122), ((0x04, 0x63), 1122),
                                 ((0x04, 0x58), 1111), ((0x00, 0x00), -1)):
            self.assertEqual(shown(b5, b6), number)
        self.assertEqual(r[8], "0")                             # no decimals
        self.assertLess(float(r[18]), -1.0)                     # Min under "not known"
        self.assertGreater(float(r[19]), 2222.0)                # Max over the largest
        self.assertEqual((r[23], r[24], r[25]), ("0", "0", "0"))    # no Pop, no Blink
        # its old byte is the soft tyre's from 10.0
        self.assertEqual([n for n, c in rows.items()
                          if c[1] == "0604" and int(c[3]) == 6], ["Tire"])

    def test_the_air_frame_rows(self):
        """0x60B (converter firmware 4.0) against canfuel's frames.md: the
        air a word at b0, the plate, the spark (inverted), the intake air
        (halved) a byte each, a fault's P-code a word at b5 (the number
        without its P, 0 the memory empty), the ECU's supply a byte at b7,
        every cell one up and "not known" 0. Each row reads the ECU's scale
        back (aqyecu's ecu/m59tel.py, SCALE2), and its Min sits under "not
        known"; Fault alone warns, at any code."""
        lines = (TRI / "S-AQY.TRI").read_text(encoding="utf-8-sig").splitlines()
        rows = {c[9]: c for c in (l[:-1].split(";") for l in lines[1:] if l.strip())}
        want = {"Air": (0, 2), "Plate": (2, 1), "Spark": (3, 1), "IAT": (4, 1),
                "Fault": (5, 2), "EcuVolt": (7, 1)}
        self.assertEqual(sorted(n for n, r in rows.items() if r[1] == "060B"),
                         sorted(want))
        for name, (start, length) in want.items():
            r = rows[name]
            self.assertEqual((r[2], int(r[3]), int(r[4]), r[5], r[6], r[7]),
                             ("0", start, length, "1", "0", "0000"), name)

        def shown(name, raw):
            r = rows[name]
            return raw * float(r[10]) + float(r[11])

        air_count = 0.06938                     # g/s a count, m59tel.SCALE2
        self.assertAlmostEqual(shown("Air", 1 + 1000), 1000 * air_count, places=4)
        self.assertAlmostEqual(shown("Plate", 1 + 50), 50 * 0.434, places=4)
        for v in (0, 40, 96, 120):              # 0.75 x (96 - v) degBTDC
            self.assertAlmostEqual(shown("Spark", 255 - v), 0.75 * (96 - v), places=4)
        for v in (64, 100, 150):                # 1.5 x ((v >> 1) - 32) degC
            self.assertAlmostEqual(shown("IAT", (v >> 1) + 1),
                                   1.5 * ((v >> 1) - 32), places=4)
        self.assertAlmostEqual(shown("Fault", 1 + 1240), 1240.0, places=6)  # P1240
        self.assertAlmostEqual(shown("Fault", 1 + 0), 0.0, places=6)        # empty
        self.assertAlmostEqual(shown("EcuVolt", 1 + 200), 14.0, places=4)   # 0.07 V a count
        for name in want:
            self.assertLess(float(rows[name][18]), shown(name, 0), name)
        self.assertEqual([n for n in want if rows[n][23] != "0"], ["Fault"])
        self.assertLess(float(rows["Fault"][19]), 1.0)                  # any code warns
        self.assertGreater(float(rows["Fault"][19]), 0.0)               # empty does not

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
        """Our own frames 0x600-0x60B use Format 0, the car's frames Format 1.

        MULTI-BYTE FIELDS ONLY. For a one-byte field there is no byte order to
        get wrong and the column says nothing, which is why every single-byte
        car channel in this file carries Format 0 -- CLT, OilTemp and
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
            if can_id in ("0600", "0601", "0602", "0604", "0605", "0606", "0607",
                          "0608", "0609", "060A", "060B"):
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
