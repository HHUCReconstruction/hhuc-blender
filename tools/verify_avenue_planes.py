"""Check Ruoshui Avenue's tree slots, geometry nodes and low forks in Blender."""

import sys
from pathlib import Path

import bpy
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD


def check_trees():
    scene = bpy.context.scene
    inverse = WORLD.inverted()
    # Values in campus metres. The fork heights are modelling estimates.
    curb = {9: 2.22, 11: 2.15, 12: 2.28, 38: 2.28}
    n = 0
    for i in range(1, 66):
        row = "南排" if i <= 32 else "北排"
        prefix = f"若水路梧桐 · {row} {i:03} · "
        trunk = scene.objects[prefix + "枝干"]
        crown = scene.objects[prefix + "叶冠"]
        assert crown.parent == trunk, prefix
        assert np.allclose(trunk.matrix_world, crown.matrix_world, atol=0.0001, rtol=0), prefix
        if i in (24, 25, 51):
            assert "行道树编号" not in trunk, prefix
            continue
        assert trunk["行道树编号"] == i, prefix
        graph = crown.modifiers[0].node_group
        switch, = (node for node in graph.nodes if node.type == "SWITCH")
        library = switch.inputs["False"].links[0].from_node.inputs["Collection"].default_value
        assert len(library.objects) == 8 and "五月枝叶" in library.name, prefix
        assert len(crown.data.vertices) * 240 == crown["叶片数"], prefix
        n += len(crown.data.vertices)
        if i not in curb:
            continue
        xf = np.array(inverse @ trunk.matrix_world)
        xyz = np.empty((len(trunk.data.vertices), 3), dtype=np.float32)
        trunk.data.vertices.foreach_get("co", xyz.ravel())
        x, y, z = (xyz @ xf[:3, :3].T + xf[:3, 3]).T
        # Same carriageway edges and slab height as avenues/land.py.
        over_road = np.abs(y - 63 + (x - 159) * 0.0165) < 6.49
        height = z[over_road].min() - 0.149
        print("FORK", i, round(float(height), 3), flush=True)
        assert abs(height - curb[i]) < 0.06, (prefix, height)
    print("RUOSHUI VERIFIED", n, "sprays on 62 updated plane trees", flush=True)


check_trees()
