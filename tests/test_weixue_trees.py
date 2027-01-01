"""The tree inventory can be checked without loading Blender."""
import runpy
import unittest
from pathlib import Path

REG = runpy.run_path(str(Path(__file__).resolve().parents[1] / "areas/weixue/photo/tree_register.py"))


class WeixueRegisterTest(unittest.TestCase):
    def test_roots_and_legacy_aliases(self):
        rows = [t for group in REG["WX_GROUPS"].values() for t in group]
        numbers = {t[0] for t in rows}
        aliases = REG["WX_OTHER_ROOTS"]
        self.assertEqual(len(rows),len(numbers))
        self.assertEqual(len(numbers-set(aliases)),129)
        self.assertEqual(len(aliases),len(set(aliases.values())))
        self.assertTrue(set(aliases)<=numbers)
        self.assertNotIn(22,numbers)  # The island has a separate surveyed skeleton.
        self.assertEqual(sum(n.startswith("复冠 ·") for n in aliases.values()),3)

    def test_dimensions(self):
        for place, group in REG["WX_GROUPS"].items():
            for i, habit, height, rx, ry, fork, dx, dy, angle in group:
                with self.subTest(place=place, tree=i):
                    self.assertIn(habit, ("P","D","E"))
                    self.assertTrue(0 < fork < height)
                    self.assertTrue(abs(dx) < rx and abs(dy) < ry)
                    self.assertTrue(0 <= angle < 360)
                    if 106 <= i <= 115:
                        self.assertLess(ry+abs(dy),3.6)
                    if i in (46,48,49,50):
                        self.assertLess(height,{46:10.5,48:4.17,49:6.65,50:10.21}[i])
