vec = json.loads(rd(official_dir / "paths.json"))
websrc = "https://www.hhu.edu.cn/_upload/tpl/05/df/1503/template1503/images/logo.svg"
sha16 = hashlib.sha256((official_dir / "hhu.svg").read_bytes()).hexdigest()
assert sha16 == "2f68a99aa0d7be9686fd645047b0d413c1519daef76ba724c7c39df319cd95e9"


def glyph16(n, xf, ps, h, depth, bevel, mt=gold16, letter=None, ww=None):
    cu = bpy.data.curves.new(n, "CURVE" if not letter else "FONT")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.resolution_u = 9
    if letter:
        cu.font = basefont
        cu.body = letter
        cu.align_x = "CENTER"
        cu.align_y = "CENTER"
    else:
        for pts in ps:
            p = cu.splines.new("POLY")
            p.points.add(len(pts) - 1)
            for v, (x, y) in zip(p.points, pts):
                v.co = (x, -y, 0, 1)
            p.use_cyclic_u = True
    cu.extrude = 0.34 if not letter else 0.031
    cu.bevel_depth = 0
    cu.materials.append(M[mt])
    tmp = bpy.data.objects.new(n, cu)
    collection.objects.link(tmp)
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg), depsgraph=dg)
    bpy.data.objects.remove(tmp, do_unlink=True)
    bpy.data.curves.remove(cu)
    co = np.empty((len(me.vertices), 3), "f")
    me.vertices.foreach_get("co", co.ravel())
    a = co.min(0)
    b = co.max(0)
    w = ww or (b[0] - a[0]) * h / (b[1] - a[1])
    co = (co - (a + b) / 2) / (b - a) * [w, h, depth]
    co[:, 2] += depth / 2
    me.vertices.foreach_set("co", co.astype("f").ravel())
    me.update()
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=0.000023)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bm.to_mesh(me)
    bm.free()
    me.update()
    me.materials.append(M[brong])
    me.polygons.foreach_set(
        "material_index", np.array([int(p.normal.z < 0.53) for p in me.polygons], "i")
    )
    ob = assign13(n, me, xf @ Matrix.Rotation(pi / 2, 4, "X"))
    q = ob.modifiers.new("钛金包边", "BEVEL")
    q.width = bevel
    q.segments = 3
    q.use_clamp_overlap = False
    q.limit_method = "ANGLE"
    q.angle_limit = 0.84
    q.harden_normals = True
    return ob
