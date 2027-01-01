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


def check_seasons():
    """Check actual evaluated leaf faces in both resolution paths, including bare twigs."""
    scene = bpy.context.scene
    ctrl = scene.objects["HHUC · 环境控制"]
    original = ctrl["季节"]
    pools = set()
    for ob in scene.objects:
        if not ob.name.startswith(("若水路梧桐 · ", "西门阔叶 · ")) or not ob.name.endswith(" · 叶冠"):
            continue
        for node in ob.modifiers[0].node_group.nodes:
            if node.type != 'COLLECTION_INFO':
                continue
            pool = node.inputs["Collection"].default_value
            if ob.name.startswith("西门阔叶"):
                assert all('plane_phase' not in m for obj in pool.objects for m in obj.data.materials)
            else:
                pools.add(pool)
    assert len(pools) == 3 and all(len(p.objects) == 8 for p in pools)
    # Use a temporary scene so the unlinked instance sources can be inspected
    # independently of the viewport's low-resolution selection.
    probe = bpy.data.scenes.new("Plane seasonal check")
    objects = [obj for pool in pools for obj in pool.objects]
    for ob in objects + [ctrl]:
        probe.collection.objects.link(ob)
    window = bpy.context.window
    try:
        window.scene = probe
        for value in (0., .12, .42, 1., 2.08, 2.38, 2.68, 3., 3.82, 4., 1.):
            ctrl["季节"] = value
            ctrl.update_tag()
            bpy.context.view_layer.update()
            graph = bpy.context.evaluated_depsgraph_get()
            leaves = wood = 0
            for ob in objects:
                evaluated = ob.evaluated_get(graph).data
                counts = {}
                for data in (ob.data, evaluated):
                    ids = np.empty(len(data.polygons), dtype=np.int32)
                    data.polygons.foreach_get("material_index", ids)
                    counts[data] = np.bincount(ids, minlength=len(data.materials))
                for index, mat in enumerate(ob.data.materials):
                    n = counts[evaluated][index]
                    raw = counts[ob.data][index]
                    if "plane_phase" not in mat:
                        assert raw == n, (ob.name, value, mat.name)
                        wood += n
                        continue
                    if value in (0., 3., 3.82, 4.):
                        assert n == 0, (ob.name, value, n)
                    if .42 <= value <= 2.38:
                        assert n == raw, (ob.name, value, n)
                    leaves += n
                    tree = mat.node_tree.evaluated_get(graph)
                    factors = [node.inputs[0].default_value for node in tree.nodes if node.label == 'plane_autumn']
                    assert len(factors) == 2
                    if value == 2.38:
                        assert min(factors) > .6
                    if value <= 1.:
                        assert max(factors) == 0.
            if value == .42:
                full = leaves
            if value == .12:
                spring = leaves
            if value == 2.68:
                assert 0 < leaves < full and 0 < spring < full
            assert wood > 0
            print("AVENUE SEASON", value, "leaf faces", leaves, "twig faces", wood, flush=True)
    finally:
        window.scene = scene
        ctrl["季节"] = original
        ctrl.update_tag()
        bpy.data.scenes.remove(probe)
        bpy.context.view_layer.update()


check_seasons()
