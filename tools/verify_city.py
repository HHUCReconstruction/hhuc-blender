"""Blender regression checks for the landmark, streets and outlying districts."""

import json
from pathlib import Path

import bpy
import numpy as np


def verify_city():
    plan = json.loads(
        (
            Path(__file__).resolve().parents[1] / "areas/boundary/inputs/city_plan.json"
        ).read_text("utf8")
    )
    group = bpy.data.collections["215 | 校外街区与常州现代传媒中心"]
    assert len(group.objects) == 17
    tower = []
    for o in group.objects:
        assert o["map_source"] == plan["source"]
        m = o.data
        assert m.uv_layers.active and len(m.polygons) and all(m.materials)
        coords = np.empty((len(m.vertices), 3), np.float32)
        m.vertices.foreach_get("co", coords.ravel())
        assert np.isfinite(coords).all()
        if o.name.startswith("校外 · 传媒中心"):
            tower.append(
                (
                    o.name,
                    round(float(coords[:, 2].max() + o.matrix_world.translation.z), 2),
                )
            )
    assert len(tower) == 3 and sorted(z for _, z in tower) == [83.65, 263, 333]
    loop = np.array(plan["media"]["563529050"])
    x, y = loop.mean(0)
    assert (
        -578 < x < -564
        and -517 < y < -500
        and np.allclose(np.ptp(loop, axis=0), 52, atol=2)
    )
    assert len(plan["buildings"]) == 896 and len(plan["media"]) == 8
    # Georeferencing or winding regressions show up as negative areas or
    # overlaid campus streets. Also test the asphalt levels at gate continuations.
    t = np.array(plan["road"])
    a, b, c = t.transpose(1, 0, 2)
    cross = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (
        c[:, 0] - a[:, 0]
    )
    assert np.all(cross > 0)
    px, py = t.mean(axis=1).T
    assert not ((-254 < px) & (px < 454) & (-69 < py) & (py < 260)).any()
    assert not ((454.1 < px) & (px < 479.1) & (-99.46 < py) & (py < 259.52)).any()
    assert not ((-319 < px) & (px < 457) & (260.34 < py) & (py < 283.30)).any()
    print("CITY VERIFIED", len(t), len(plan["buildings"]), tower, flush=True)


if __name__ == "__main__":
    verify_city()
