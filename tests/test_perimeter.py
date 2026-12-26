"""Survey checks independent of Blender and the local photograph archive."""
from pathlib import Path
import runpy
import unittest


ROUTE = runpy.run_path(str(Path(__file__).resolve().parents[1] / "areas/boundary/route.py"))


class PerimeterTests(unittest.TestCase):
    def test_continuity_and_entrances(self):
        runs = ROUTE["campus_route"]()
        ROUTE["check_route"](runs)
        for current, following in zip(runs, runs[1:] + runs[:1]):
            self.assertEqual(current["b"], following["a"])
        gates = [r["label"] for r in runs if r["kind"] == "gate"]
        self.assertCountEqual(gates, ["北门", "北二门", "东门", "西门"])
        # The southeast corner is an iron return. The solid southern run
        # starts where that return joins the wall behind Zhuoyue.
        start = next(i for i, r in enumerate(runs) if r["label"] == "卓越楼南墙")
        end = next(i for i, r in enumerate(runs) if r["label"] == "西南院墙")
        south = runs[start:end]
        self.assertTrue(all(r["kind"] in {"yard", "wall", "old", "join"} for r in south))
        shed = next(i for i, r in enumerate(south) if r["label"] == "驾校弧棚后墙")
        self.assertEqual([r["kind"] for r in south[shed-1:shed+2]], ["old", "yard", "old"])

    def test_no_fence_across_west_shops(self):
        runs = ROUTE["campus_route"]()
        stand = [r for r in runs if r["label"] == "西看台临街门面"]
        self.assertTrue(stand)
        self.assertTrue(all(r["kind"] == "front" and r["bays"] == 0 for r in stand))
        for r in runs:
            if max(r["a"][0], r["b"][0]) < -245:
                lo, hi = sorted((r["a"][1], r["b"][1]))
                if lo < 230 and hi > 101:
                    self.assertEqual(r["kind"], "front")
