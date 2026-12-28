"""Finish a surveyed block without depending on the order of other areas."""
component("geometry")
component("east_palette")
component("site_palette")
component("facade")
C = {c.name: c for c in bpy.data.collections}
M = {m.name: m for m in bpy.data.materials}


def survey_batch(label, source, bevel=0, replace=False, floor_space=None):
    if replace:
        old = s.objects[label]
        mesh = old.data
        assert mesh.users == 1
        bpy.data.objects.remove(old, do_unlink=True)
        bpy.data.meshes.remove(mesh)
    assert label not in s.objects and verts, label
    obj = flush(label, bevel)
    obj["影像依据"] = source
    if floor_space is not None:
        # Planar courses in local metres, independent of the campus rotation.
        xf = floor_space.inverted() @ Matrix.Translation(obj.location)
        mesh = obj.data
        uv = mesh.uv_layers.active.data
        for face in mesh.polygons:
            if abs(face.normal.z) < .999:
                continue
            for li, vi in zip(face.loop_indices, face.vertices):
                p = xf @ mesh.vertices[vi].co
                uv[li].uv = (p.x, p.y)
        mesh.update()
    return obj


def survey_remove(label, base, predicate):
    """Select entire connected parts by surveyed bounds, never by polygon order."""
    obj = s.objects[label]
    mesh = obj.data
    assert mesh.users == 1
    xf = base.inverted() @ obj.matrix_world
    bm = bmesh.new()
    bm.from_mesh(mesh)
    discard = []
    for start in bm.verts:
        if start.tag:
            continue
        stack, part = [start], []
        while stack:
            v = stack.pop()
            if v.tag:
                continue
            v.tag = True
            part.append(v)
            stack.extend(e.other_vert(v) for e in v.link_edges if not e.other_vert(v).tag)
        if not start.link_faces:
            continue
        pts = np.array([xf @ v.co for v in part])
        lo, hi = pts.min(0), pts.max(0)
        name = mesh.materials[start.link_faces[0].material_index].name
        if predicate(name, *((lo + hi) * .5), *(hi - lo)):
            discard.extend(part)
    assert discard, label
    bmesh.ops.delete(bm, geom=discard, context="VERTS")
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return obj


def survey_light(name, xf, xyz, day, night, size, colour):
    lamp = bpy.data.lights.new(name, "AREA")
    lamp.shape = "DISK"
    lamp.size = size
    lamp.energy = day
    lamp.color = colour
    ob = bpy.data.objects.new(name, lamp)
    collection.objects.link(ob)
    ob.matrix_world = xf @ pose(*xyz)
    ob.visible_glossy = False
    ob["灯组"] = name.split(" · ")[0]
    driver = lamp.driver_add("energy").driver
    h = driver.variables.new()
    h.name = "h"
    h.targets[0].id = s.objects["HHUC · 环境控制"]
    h.targets[0].data_path = '["当地时间"]'
    driver.expression = f"{day}+({night-day})*min(1,max(0,abs(h-12)-5))"


def survey_caption(text, xf, width, height, material, depth=.003):
    """Bake lettering into its fitting. The plate faces local -Y."""
    global T
    base = T
    curve = bpy.data.curves.new("牌面字形", "FONT")
    curve.font = next(f for f in bpy.data.fonts if f.name.startswith("SimHei"))
    curve.body = text
    curve.resolution_u = 4
    curve.extrude = .01
    obj = bpy.data.objects.new(curve.name, curve)
    collection.objects.link(obj)
    bpy.context.view_layer.update()
    ob = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = ob.to_mesh()
    pts = np.array([v.co[:] for v in mesh.vertices])
    pts -= (pts.min(0) + pts.max(0)) / 2
    pts *= np.array([width, height, depth]) / np.ptp(pts, axis=0)
    T = xf @ Matrix.Rotation(pi / 2, 4, "X")
    build(pts, [tuple(f.vertices) for f in mesh.polygons], material)
    ob.to_mesh_clear()
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.curves.remove(curve)
    T = base
