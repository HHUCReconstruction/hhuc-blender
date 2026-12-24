import copy
import importlib.util
import unittest

from tools.references.align import example, solve
from tools.references.multiview import joint, sample


@unittest.skipUnless(importlib.util.find_spec("scipy"), "optional SciPy")
class Camera(unittest.TestCase):
    def test_independent_validation(self):
        data = example()
        good = solve(data)
        self.assertEqual(good["status"], "preview_only")
        self.assertLess(good["holdout"]["max_px"], 0.01)
        self.assertFalse(good["geometry_verified"])
        data["holdout"][0]["uv"][0] += 80
        bad = solve(data)
        self.assertEqual(bad["camera"], good["camera"])
        self.assertIn("holdout_error", bad["reasons"])

    def test_reject_leak(self):
        data = example()
        data["holdout"][0] = data["fit"][0]
        self.assertRaises(ValueError, solve, data)


@unittest.skipUnless(importlib.util.find_spec("scipy"), "requires scipy")
class MultiView(unittest.TestCase):
    def test_exact(self):
        data = sample()
        original = copy.deepcopy(data)
        r = joint(data)
        self.assertEqual(data, original)
        self.assertTrue(r["advisory_only"])
        self.assertFalse(r["geometry_verified"])
        self.assertEqual(r["status"], "preview_only")
        self.assertAlmostEqual(r["views"][1]["candidate"][0], 1, places=5)

    def test_held_out(self):
        data = sample()
        before = joint(data)
        data["views"][1]["holdout"][1]["uv"][0] += 80
        after = joint(data)
        self.assertEqual(
            after["views"][1]["candidate"], before["views"][1]["candidate"]
        )
        self.assertEqual(after["views"][1]["worst_holdout_id"], "7")
        self.assertIn("synthetic-B:holdout_error", after["warnings"])

    def test_coupled(self):
        data = sample()
        data["views"][1]["fit"][1]["uv"][0] += 8
        r = joint(data)
        self.assertGreater(abs(r["views"][0]["candidate"][0]), 0.00001)

    def test_duplicate_pose(self):
        data = sample()
        data["views"][1] = dict(data["views"][0], source="copy")
        self.assertIn("weak_parallax", joint(data)["warnings"])

    def test_leakage(self):
        a, b = sample()["views"]
        b["fit"][0], b["holdout"][0] = b["holdout"][0], b["fit"][0]
        with self.assertRaisesRegex(ValueError, "leakage"):
            joint({"views": [a, b]})

    def test_no_overlap(self):
        data = sample()
        for row in data["views"][1]["fit"]:
            row["xyz"][0] += 1
            row["id"] += "b"
        r = joint(data)
        self.assertIn("insufficient_shared_points", r["warnings"])
        self.assertNotIn("candidate", r["views"][0])
