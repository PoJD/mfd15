#!/usr/bin/env python3
"""Tests for odss.py's own logic; the display's page is not in this repo."""

from __future__ import annotations

import copy
import json
import unittest

from odss import PAGES, VIEWS, check_layout, differences, tri_names

LAYOUT = json.loads(PAGES.read_text(encoding="utf-8"))


def _state(layout: dict) -> dict:
    return {
        "pages": [{"view": VIEWS[p["view"]],
                   "tiles": [{"name": t, "max": t in p["max"], "highlight": t in p["highlight"]}
                             for t in p["tiles"]]} for p in layout["pages"]],
        "gears": [str(g) for g in layout["gears"]],
    }


class TestLayout(unittest.TestCase):
    def test_pages_json_fits_the_tri(self):
        self.assertEqual(check_layout(LAYOUT, tri_names()), [])

    def test_a_sensor_the_tri_lacks_is_caught(self):
        bad = copy.deepcopy(LAYOUT)
        bad["pages"][0]["tiles"][0] = "TripFuel"
        self.assertIn("page 1: TripFuel is not in the TRI", check_layout(bad, tri_names()))

    def test_a_ratio_over_a_byte_is_caught(self):
        bad = copy.deepcopy(LAYOUT)
        bad["gears"][0] = 300
        self.assertEqual(len(check_layout(bad, tri_names())), 1)

    def test_cylconfig_is_on_the_idle_s_page_in_cylweak_s_place(self):
        """The owner's pages for converter firmware 5.0 (docs/pages.md, *With
        converter firmware 5.0*; 20/12/2026): CylConfig is page 3's sixth
        tile, where CylWeak was, with neither Max nor Highlight -- a label,
        not a measurement. CylWeak keeps its row and is on no page, and no
        other page holds CylConfig."""
        page = LAYOUT["pages"][2]
        self.assertEqual(page["tiles"], ["Rough1", "Rough2", "Rough3", "Rough4",
                                         "IdleHealth", "CylConfig"])
        self.assertNotIn("CylConfig", page["max"] + page["highlight"])
        tiles = [t for p in LAYOUT["pages"] for t in p["tiles"]]
        self.assertEqual(tiles.count("CylConfig"), 1)
        self.assertNotIn("CylWeak", tiles)
        self.assertIn("CylWeak", tri_names())
        # against a display that still holds firmware 4.0's pages: one tile
        before = copy.deepcopy(LAYOUT)
        before["pages"][2]["tiles"][5] = "CylWeak"
        self.assertEqual(differences(LAYOUT, _state(before)),
                         ["page 3 tile 6: CylWeak, wanted CylConfig"])


class TestDifferences(unittest.TestCase):
    def test_the_same_is_no_difference(self):
        self.assertEqual(differences(LAYOUT, _state(LAYOUT)), [])

    def test_each_kind_is_reported(self):
        state = _state(LAYOUT)
        state["pages"][0]["tiles"][1]["name"] = "RPM"
        state["pages"][1]["tiles"][0]["max"] = False
        state["pages"][7]["view"] = 5
        state["gears"][0] = "255"
        self.assertEqual(len(differences(LAYOUT, state)), 4)


if __name__ == "__main__":
    unittest.main()
