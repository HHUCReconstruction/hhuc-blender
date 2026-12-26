"""The UE exporter must preserve orientation on mirrored materials and thin returns."""
import runpy
import unittest
from pathlib import Path

try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "This export check requires Blender's NumPy")
class HoudeFrames(unittest.TestCase):
    def frames(self, points, uv, normals):
        fn = Path(__file__).resolve().parents[1] / "demo/unreal/houde_frames.py"
        return runpy.run_path(str(fn))["_frames"](
            np.asarray(points, float), np.asarray(uv, float), np.asarray(normals, float))

    def test_mirrored_wood_grain(self):
        xyz = [[(0,0,0), (2,0,0), (0,1,0)]] * 2
        uv = [[(0,0), (2,0), (0,1)], [(0,0), (-2,0), (0,1)]]
        t, b = self.frames(xyz, uv, [[(0,0,1)] * 3] * 2)
        np.testing.assert_allclose(t[:, :, 0], [[1]*3, [-1]*3])
        np.testing.assert_allclose(b[:, :, 1], np.ones((2,3)))

    def test_thin_edges_and_collapsed_uvs(self):
        xyz = [[(0,0,0), (3300,0,0), (0,0,.001)], [(0,0,0)]*3]
        normals = [[(0,-1,0)]*3, [(0,0,0)]*3]
        t, b = self.frames(xyz, [[(410,22)]*3]*2, normals)
        for v in (t, b):
            np.testing.assert_allclose(np.linalg.norm(v, axis=2), 1)
        np.testing.assert_allclose(np.sum(t*b, axis=2), 0)
        np.testing.assert_allclose(np.cross(t[0], b[0]), normals[0])
