"""Panorama 74. The school mark is the clear part of one sandblasted pane."""


def wx_rear_optics(etched, clear):
    # The polished face reflects the doors on both parts of the pane. Only
    # the back of the film spreads transmitted light. Width is a slope (m/m).
    window_optics(etched, film=((.485, .585, .615), .053, .535, .105))
    window_optics(clear, film=((.967, .986, .987), .036, .045, 0.))


def wx_rear_glass(typesetter, crest, school):
    from mathutils.geometry import delaunay_2d_cdt

    # Local coordinates are horizontal distance from the centre and elevation.
    # Divide the surface at each outline. A second pane behind the clear strokes
    # would frost the view again, and coplanar decals shimmer in the UE viewer.
    points = [(-1.1495, 1.005), (1.1495, 1.005), (1.1495, 3.146), (-1.1495, 3.146)]
    regions = [[0, 1, 2, 3]]
    groups = [0]

    def outlines(shapes, width, height, centre):
        xy = np.array([p for shape in shapes for path in shape for p in path])
        mid = (xy.max(0) + xy.min(0)) / 2
        scale = np.array([width, -height]) / np.ptp(xy, axis=0)
        for shape in shapes:
            group = groups[-1] + 1
            for path in shape:
                ring = []
                for p in path:
                    if not ring or p != ring[-1]:
                        ring.append(p)
                if ring[-1] == ring[0]:
                    ring.pop()
                if len(ring) < 3:
                    continue
                regions.append(list(range(len(points), len(points) + len(ring))))
                groups.append(group)
                points.extend(((np.asarray(ring) - mid) * scale + [0, centre]).tolist())

    outlines(crest, .577, .577, 2.388)
    outlines(school, 1.293, .314, 1.895)

    # Keep the previous English typesetting, but use its flat faces as a mask.
    font = bpy.data.curves.new("后厅校名轮廓", "FONT")
    font.body = "HOHAI UNIVERSITY"
    font.space_character = 1.23
    font.resolution_u = 4
    temp = bpy.data.objects.new(font.name, font)
    typesetter.collection.objects.link(temp)
    with bpy.context.temp_override(scene=typesetter, view_layer=typesetter.view_layers[0]):
        graph = bpy.context.evaluated_depsgraph_get()
        letters = bpy.data.meshes.new_from_object(temp.evaluated_get(graph), depsgraph=graph)
    xy = np.array([v.co[:2] for v in letters.vertices])
    xy = (xy - xy.min(0)) / np.ptp(xy, axis=0) - .5
    base = len(points)
    points.extend((xy * [1.255, .104] + [0, 1.611]).tolist())
    for poly in letters.polygons:
        regions.append([base + v for v in poly.vertices])
        groups.append(groups[-1] + 1)
    bpy.data.objects.remove(temp, do_unlink=True)
    bpy.data.curves.remove(font)
    bpy.data.meshes.remove(letters)

    edges = [(a, b) for ring in regions for a, b in zip(ring, ring[1:] + ring[:1])]
    vertices, _, triangles, *_ = delaunay_2d_cdt(
        [Vector(p) for p in points], edges, [], 0, .000008, False)
    # Classify each constrained triangle at its centre. The original paths have
    # touching subpaths, so CDT face provenance alone cannot identify the holes.
    centres = np.asarray(vertices)[triangles].mean(axis=1)
    mask = np.zeros(len(triangles), dtype=bool)
    current = np.zeros_like(mask)
    xy = np.asarray(points)
    for i in range(1, len(regions)):
        if groups[i] != groups[i - 1]:
            mask |= current
            current.fill(False)
        ring = xy[regions[i]]
        candidates = np.flatnonzero(((centres >= ring.min(0)) & (centres <= ring.max(0))).all(axis=1))
        x, z = centres[candidates].T
        for (x0, z0), (x1, z1) in zip(ring, np.roll(ring, -1, axis=0)):
            if z0 != z1:
                current[candidates] ^= ((z0 > z) != (z1 > z)) & (x < x0 + (z-z0)*(x1-x0)/(z1-z0))
    mask |= current
    mesh = bpy.data.meshes.new("为学后厅 · 磨砂与透明分区")
    mesh.from_pydata([(x, 0, z - 1.005) for x, z in vertices], [], triangles)
    for name in ("为学后厅 · 雾面玻璃", "为学后厅 · 校徽留白清玻"):
        mat(name, "ffffff")
        mesh.materials.append(M[name])
    wx_rear_optics(*mesh.materials)
    mesh.polygons.foreach_set("material_index", mask.astype(np.int32))
    uv = mesh.uv_layers.new(name="Survey UV")
    uv.data.foreach_set("uv", np.array([vertices[loop.vertex_index][:] for loop in mesh.loops],
                                      dtype=np.float32).ravel())
    mesh.update()
    panel = bpy.data.objects.new("为学后厅 · 磨砂玻璃与透明校徽校名", mesh)
    wx_core_collection.objects.link(panel)
    panel.matrix_world = W @ pose(21.385, -36.948, 1.005)
    panel["依据"] = "全景74，校徽轮廓保留清玻，双语校名参照同一工艺。"
    assert .01 < sum(p.area for p in mesh.polygons if p.material_index) < .42
    assert abs(sum(p.area for p in mesh.polygons) - 2.299 * 2.141) < .0001
    return panel
