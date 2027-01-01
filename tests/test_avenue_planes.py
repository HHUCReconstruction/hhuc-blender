"""Check the editable Ruoshui tree assets without loading the entire campus."""

import unittest
from zipfile import ZipFile

from tools.layout import ROOT

try:
    import numpy as np
except ImportError:
    np = None


INPUTS = ROOT / "areas/avenues/inputs"
STATIONS = {
    "south": set(range(1, 17)),
    "north": set(range(33, 48)),
    "east": (set(range(17, 33)) | set(range(48, 66))) - {24, 25, 51},
}


class PlaneTreeTests(unittest.TestCase):
    def test_station_ids(self):
        for part, stations in STATIONS.items():
            with self.subTest(part=part), ZipFile(INPUTS / f"plane_{part}.npz") as archive:
                self.assertEqual(
                    set(archive.namelist()),
                    {f"{i:03}_{field}.npy" for i in stations
                     for field in ("xyz", "loops", "sizes", "slots", "tips")},
                )

    @unittest.skipUnless(np is not None, "requires NumPy")
    def test_mesh_and_spray_indices(self):
        for part in (*STATIONS, "leaves"):
            leaf = part == "leaves"
            keys = range(8) if leaf else sorted(STATIONS[part])
            with np.load(INPUTS / f"plane_{part}.npz", allow_pickle=False) as data:
                for i in keys:
                    key = str(i) if leaf else f"{i:03}"
                    with self.subTest(part=part, key=key):
                        xyz = np.cumsum(data[key + "_xyz"], axis=0) / 50000
                        loops = np.cumsum(data[key + "_loops"])
                        sizes = data[key + "_sizes"]
                        slots = data[key + "_slots"]
                        self.assertEqual(len(sizes), len(slots))
                        self.assertEqual(sizes.sum(), len(loops))
                        self.assertGreaterEqual(sizes.min(), 3)
                        self.assertEqual(loops.min(), 0)
                        self.assertEqual(loops.max(), len(xyz) - 1)
                        self.assertLess(slots.max(), 9 if leaf else 3)
                        if leaf:
                            continue
                        tips = data[key + "_tips"]
                        self.assertEqual(tips.shape[1], 10)
                        self.assertTrue(np.isfinite(tips).all())
                        self.assertGreater(tips[:, 6:9].min(), 0)
                        self.assertTrue(np.isin(tips[:, 9], range(8)).all())
                        self.assertLess(xyz[:, 2].min(), 0.1)
                        self.assertGreater(xyz[:, 2].max(), 5)
