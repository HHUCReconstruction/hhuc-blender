# Geometry audit in each physical wall's orthonormal tangent frame.
from mathutils.bvhtree import BVHTree


def get_wall(obj):
    ev = obj.evaluated_get(dg)
    mesh = ev.to_mesh()
    ps = [ev.matrix_world @ v.co for v in mesh.vertices]
    tree = BVHTree.FromPolygons(ps, [list(f.vertices) for f in mesh.polygons])
    ev.to_mesh_clear()
    return tree


def extents(ob, basis):
    ev = ob.evaluated_get(dg)
    m = ev.to_mesh()
    qty = len(m.vertices)
    vertices = np.empty(qty * 3, dtype=np.float32)
    m.vertices.foreach_get("co", vertices)
    ev.to_mesh_clear()
    tr = np.array(basis.inverted() @ ev.matrix_world, dtype=np.float64)
    local = vertices.reshape((-1, 3)) @ tr[:3, :3].T + tr[:3, 3]
    return local


def surface(ob, basis, tree):
    xyz = extents(ob, basis)
    lo, hi = xyz.min(0), xyz.max(0)
    probes = xyz[np.linspace(0, len(xyz) - 1, 15, dtype=int)]
    hits = []
    for x, y, z in probes:
        loc, n, idx, d = tree.ray_cast(
            basis @ Vector((x, -0.83, z)), basis.to_3x3() @ Vector((0, 1, 0)), 1.95
        )
        assert loc is not None, ("wall not found", ob.name, x, y, z)
        hits.append((basis.inverted() @ loc).y)
    return float(np.median(hits)), float(lo[1]), float(hi[1]), max(hits) - min(hits)


def cast_letter(ob, u, y0, org):
    title = ob.name.startswith("馆名 ")
    sig = ob.name.startswith("落款 ")
    idx = int(ob.name.split()[1]) + (18 if sig else -1 if title else 2)
    name = ob.name
    coll = ob.users_collection[0]
    source = ob.get("字形来源", "")
    with np.load(D / ("refs/cast%02d.npz" % idx)) as data:
        v = data["v"]
        lens = data["l"]
        ids = data["ids"]
        n = int(data["n"])
        nf = int(data["front"])
    # Retain the editable pen paths as data blocks, with no second visible set of letters.
    oldpath = ob.data
    oldpath.use_fake_user = True
    oldpath.name = "原迹曲线 · " + name
    bpy.data.objects.remove(ob, do_unlink=True)
    me = bpy.data.meshes.new(name + " · 圆鼓金属实体")
    me.vertices.add(len(v))
    me.vertices.foreach_set("co", v.ravel())
    me.loops.add(len(ids))
    me.loops.foreach_set("vertex_index", ids)
    me.polygons.add(len(lens))
    me.polygons.foreach_set("loop_start", np.r_[0, np.cumsum(lens[:-1])].astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(lens), dtype=bool))
    me.materials.append(M["英才 | 鎏金门额"])
    me.update(calc_edges=True)
    assert not me.validate(), name
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.matrix_world = (
        u @ pose(org.translation.x, y0, org.translation.z) @ Matrix.Rotation(pi / 2, 4, "X")
    )
    ob["字形来源"] = source
    ob["原迹曲线"] = oldpath.name
    ob["安装"] = "实心回边，背面嵌入瓷砖 0.75 mm"
    ob["金属表面"] = "与实验楼门额共用抛光金属材质"
    ob["露出墙面 mm"] = round(float(v[:, 2].max() * 1000), 2)
    ob["底板顶点数"] = n
    ob["正面面数"] = nf
    # Very slight fairing. An extra perimeter ring keeps the back flat after subdivision.
    sm = ob.modifiers.new("笔画圆润处理", "SMOOTH")
    sm.factor = 0.54
    sm.iterations = 2
    sub = ob.modifiers.new("抛光曲面", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 1
    return ob


def audit(correct):
    global dg
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    rows = {}
    changes = []
    fa = get_wall(s.objects["低窗墙 · 铁栅四组及信息屏"])
    mb = get_wall(s.objects["题词墙 · 圆角收边及监控支架"])
    for ob in list(s.objects):
        if ob.type != ("CURVE" if correct else "MESH") or not ob.name.startswith(
            ("校训 ", "馆名 ", "落款 ")
        ):
            continue
        title = ob.name.startswith("馆名 ")
        sig = ob.name.startswith("落款 ")
        u = FE if title else WE
        bvh = fa if title else mb
        y0, front, back, var = surface(ob, u, bvh)
        org = u.inverted() @ ob.matrix_world
        rows[ob.name] = dict(
            gap_mm=round((y0 - back) * 1000, 3),
            projection_mm=round((y0 - front) * 1000, 3),
            wall_variation_mm=round(1000 * var, 3),
        )
        if correct:
            changes.append((ob, u, y0, org))
    assert len(rows) == 21
    for par in changes:
        cast_letter(*par)
    return rows


initial = audit(True)
final = audit(False)
for d in [initial, final]:
    print("WALL OFFSETS", list(d.items())[:2], list(d.items())[-1], flush=True)
(D / "proof/relief.json").write_text(
    json.dumps(dict(before=initial, after=final), ensure_ascii=False, indent=2), encoding="utf8"
)
assert max(abs(v["gap_mm"] + 0.75) for v in final.values()) < 0.09
assert max(v["wall_variation_mm"] for v in final.values()) < 0.09
