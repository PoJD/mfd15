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

    def test_the_proposed_cylconfig_page_is_one_tile_from_the_owner_s(self):
        """tri/pages-cylconfig.json (docs/pages.md, *With converter firmware
        5.0*; set with --pages) fits the TRI and is pages.json but for page
        8's third tile: CylConfig where Air is, with neither Max nor
        Highlight. The owner's pages do not hold CylConfig."""
        proposed = json.loads((PAGES.parent / "pages-cylconfig.json")
                              .read_text(encoding="utf-8"))
        self.assertEqual(check_layout(proposed, tri_names()), [])
        # against a display that holds the owner's pages: the tile, and
        # the Max that Air has there
        self.assertEqual(differences(proposed, _state(LAYOUT)),
                         ["page 8 tile 3: Air, wanted CylConfig",
                          "page 8 CylConfig: max is True"])
        self.assertEqual(proposed["gears"], LAYOUT["gears"])
        self.assertEqual(proposed["pages"][:7], LAYOUT["pages"][:7])
        page = proposed["pages"][7]
        self.assertEqual(page["tiles"].index("CylConfig"), 2)
        self.assertNotIn("CylConfig", page["max"] + page["highlight"])
        self.assertNotIn("CylConfig", [t for p in LAYOUT["pages"] for t in p["tiles"]])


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
