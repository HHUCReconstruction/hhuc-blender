"""若水路二球悬铃木。几何输入按 data19 的树号索引，局部原点为树脚。"""

import numpy as np


def plane_mesh19(data, key, name, materials):
    # Integer deltas in 1/50 mm. Loop indices are relative to the previous loop.
    xyz = np.cumsum(data[key + "_xyz"], axis=0, dtype=np.int32) / 50000.0
    loops = np.cumsum(data[key + "_loops"], dtype=np.int32)
    sizes = data[key + "_sizes"]
    slots = data[key + "_slots"]
    assert len(sizes) == len(slots) and int(sizes.sum()) == len(loops)
    assert sizes.min() >= 3 and loops.min() == 0 and loops.max() < len(xyz)
    assert slots.max() < len(materials)
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(xyz))
    me.vertices.foreach_set("co", xyz.astype(np.float32).ravel())
    me.loops.add(len(loops))
    me.loops.foreach_set("vertex_index", loops)
    me.polygons.add(len(sizes))
    me.polygons.foreach_set("loop_start", np.cumsum(sizes, dtype=np.int32) - sizes)
    for material in materials:
        me.materials.append(M[material])
    me.polygons.foreach_set("material_index", slots.astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(slots), dtype=bool))
    me.update(calc_edges=True)
    if me.validate():
        raise ValueError("Invalid plane tree mesh: " + name)
    return me


def plane_assets19(preview, trees):
    # data19 numbers the two rows consecutively, starting on the south side.
    # Fail if an insertion or reordering would silently reassign the fitted trees.
    rows = [row[1:3] for row in trees if row[0] == "E"]
    if (len(rows) != 65 or any(row[0] != "E" for row in trees[:65])
            or [side for side, x in rows] != [-1] * 32 + [1] * 33 or rows != sorted(rows)):
        raise ValueError("Check the Ruoshui plane tree station mapping against data19")

    # Keep the west gate and the three sparse junction stations on the original
    # scaffold and leaf libraries. Do not draw from the shared random stream.
    title = "若水路 · 二球悬铃木"
    full = bpy.data.collections.new(title + " 五月枝叶")
    with np.load(D / "plane_leaves.npz", allow_pickle=False) as data:
        for index in range(8):
            name = title + " 叶簇 %02d" % index
            me = plane_mesh19(data, str(index), name, [tw19, *leaves19])
            assign13(name, me, Matrix.Identity(4), full)
    graph = instance13(title + " · 五月枝梢", full, preview)
    models = {}
    for part, numbers in (
        ("south", range(1, 17)),
        ("north", range(33, 48)),
        ("east", [i for i in (*range(17, 33), *range(48, 66)) if i not in (24, 25, 51)]),
    ):
        with np.load(D / ("plane_" + part + ".npz"), allow_pickle=False) as data:
            for number in numbers:
                key = "%03d" % number
                name = title + " " + key
                wood = plane_mesh19(data, key, name + " · 枝干", [barks[0], saw, tw19])
                pts = data[key + "_tips"]
                assert pts.shape[1] == 10 and np.isfinite(pts).all()
                assert pts[:, 6:9].min() > 0 and np.isin(pts[:, 9], np.arange(8)).all()
                tips = pointset(name + " · 叶冠", [(p[:3], p[3:6], p[6:9], int(p[9])) for p in pts])
                models[number] = (wood, tips, len(pts), part != "east")
    return graph, models
