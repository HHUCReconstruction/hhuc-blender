"""Exercise the actual tour's seasonal controls without launching Unreal."""
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class ScalarSlot(dict):
    def set_scalar_parameter_value(self, name, value):
        self[name] = value


class SquareTreesTest(unittest.TestCase):
    def setUp(self):
        with patch.dict(sys.modules, {"unreal": object()}):
            tour = runpy.run_path(str(ROOT / "demo/unreal/roam/hhuc_roam.py"))
        self.seasons = tour["SquareSeasons"](None)
        self.slots = self.seasons.overrides
        for habit in "PDMCEKL":
            for stage in ("0123" if habit in "KL" else "01"):
                self.slots[habit + stage] = ScalarSlot()

    def test_tree_register(self):
        rows = runpy.run_path(str(ROOT / "areas/ruoshui/photo/square_register.py"))["RS_REGISTER"]
        self.assertEqual(len(rows), 128)
        self.assertEqual(len({r[0] for r in rows}), len(rows))
        self.assertEqual(len({r[1] for r in rows}), len(rows))
        for i, name, north, west, kind, h, radius, fork, dn, dw, angle, refs in rows:
            self.assertGreater(h, fork)
            self.assertGreater(radius, 0)
            self.assertGreaterEqual(len(refs.split()), 2)
            if kind in "KL":
                self.assertIn("99", refs.split())
                self.assertIn("97", refs.split())
                self.assertGreater(north, 0)
                self.assertLess(west, 0)

    def test_flower_seasons(self):
        slots = self.seasons.herbs
        slots.update((k+'0', ScalarSlot()) for k in "AVHTPG")
        for value, expected in ((0., "VHG"), (1., "TG"), (1.7, "PG"), (2.08, "PAG"),
                                (2.38, "AG"), (3., ""), (4., "VHG")):
            self.seasons.apply(value)
            visible = {k[0] for k, mi in slots.items() if mi['FlowerCoverage'] > .255}
            self.assertEqual(visible, set(expected))

    def test_year(self):
        def active(value):
            self.assertEqual(self.seasons.apply(value), 18)
            return {k for k, values in self.slots.items() if values["LeafCoverage"] > .255}

        summer = active(1.)
        self.assertEqual(len(summer), 14)
        self.assertEqual(active(1.70) - summer, {"K2", "L2"})
        self.assertEqual(active(2.08) - summer, {"K3", "L3"})
        active(2.4)
        self.assertGreater(self.slots["M0"]["LeafTurn"], self.slots["M1"]["LeafTurn"])
        self.assertEqual(active(3.), {"E0", "E1", "C0", "C1"})
        self.assertEqual(active(4.), active(0.))
        self.assertEqual(active(1.), summer)
        self.assertEqual(self.slots["P1"]["LeafTurn"], 0.)
