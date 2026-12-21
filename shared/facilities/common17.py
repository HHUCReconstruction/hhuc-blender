import hashlib

random.seed(170526)


def make17(n, a, b, f=19, r=0.68, d=0.001, m=0):
    shade(n, a, b, r, f, d, m)
    return n


off17 = make17("北区 · 浅灰抹面", "b6b5ad", "e6e5de", 5, 0.74, 0.0013)
cement17 = make17("北区 · 阴角旧水泥", "797368", "aba79d", 9, 0.78, 0.0026)
dark17 = make17("北区 · 炭灰压顶", "363632", "625e57", 15, 0.73, 0.002)
tt17 = make17("南附楼 · 屋面方砖", "a39780", "d4c8ad", 21, 0.823, 0.0012)
sheet17 = make17("南附楼 · 蓝色金属挡雨板", "286486", "62a3cc", 3, 0.53, 0.0004, 0.25)
roof17 = make17("南附楼 · 红瓦漆", "8b3921", "b86750", 14, 0.55, 0.001, 0.17)
a17 = make17("附楼 · 旧铝合金", "747775", "cccac6", 9, 0.38, 0.0004, 0.57)
bw17 = make17("泳池 · 背水墙", "afb3b0", "e2e5df", 7, 0.77, 0.0011)
bd17 = make17("泳池 · 靛蓝围板", "243251", "42588b", 8, 0.54, 0.001, 0.11)
gr17 = make17("泳池 · 墨绿包塑铁丝", "152c29", "285344", 8, 0.494, 0.0004, 0.32)
gm = "校门 · 外露不锈钢"
burn = "校门 · 深色轮架"
bstr = "校门 · 路缘旧侧石"
paint = "校门 · 白线"
lampblue = "校门 · 蓝漆"


def pad17(x0, x1, y0, y1, z, m, deep=0.212):
    rect10(x0, x1, y0, y1, z - deep, deep, m)


def vertex17(ob):
    return inv @ ob.matrix_world


rmlist = []


def drop17(o):
    if o.name not in changed:
        changed.append(o.name)
        rmlist.append(o)


static17 = ["远景体量 · 宿舍与校道参照" + suffix for suffix in ["", ".001", ".002"]] + [
    "远景体量 · 住宅.018",
    "远景体量 · 住宅.019",
    "球场东北 · 水塔轮廓与环栏",
    "长廊 · 十片张拉膜、钢架和檐下吊灯",
]
for nm in static17:
    drop17(s.objects[nm])
for ob in list(s.objects):
    if ob.type != "MESH":
        continue
    x, y, z = inv @ ob.matrix_world.translation
    if ob.name.startswith(
        (
            "北区 · 行道树",
            "图书馆树群 · 馆前乔木",
            "图书馆树群 · 侧枝",
            "林带 · 补冠",
            "东区 · 乔木",
            "南界 · 林带",
            "为学 · tree_small",
            "为学 · jacaranda",
            "为学 · 绿篱",
            "为学 · 草甸",
            "复冠 · 南沿线",
            "树冠 ",
            "体育馆 · 林缘绿带",
            "组团 · 灌木",
            "小品 · 树下灌木",
        )
    ):
        if (
            (-138 < x < 5 and 183.48 < y < 249.91)
            or (-244 < x < -146 and -66.627 < y < -46.61)
            or (-243 < x < -213 and -53 < y < -29.74)
            or (-147.9 < x < 61 and -66.28 < y < -49.477)
        ):
            drop17(ob)
bpy.data.batch_remove(ids=rmlist)
# Isolate the original featureless gym wing, leaving the surrounding paths, flags and other geometry intact.
oo17 = s.objects["文体馆 · 附属用房、广场嵌带、旗杆与校道"]
bm = bmesh.new()
bm.from_mesh(oo17.data)
loc17 = vertex17(oo17)
victims = {
    v
    for v in bm.verts
    if (lambda p: -218.3 < p.x < -147.6 and -54.21 < p.y < -45.713 and p.z > 0.32)(loc17 @ v.co)
}
todo = list(victims)
while todo:
    v = todo.pop()
    for e in v.link_edges:
        b = e.other_vert(v)
        if b not in victims:
            victims.add(b)
            todo.append(b)
print("Old gym wing vertices", len(victims), len(bm.verts), flush=True)
assert 250 < len(victims) < len(bm.verts)
bmesh.ops.delete(bm, geom=list(victims), context="VERTS")
bm.to_mesh(oo17.data)
bm.free()
oo17.data.update()
changed.append(oo17.name)
# Cut a real opening in all overlapping ground skins. Interpolate their original UVs across the four new strips.
PX0, PX1, PY0, PY1 = -78.327, -55.353, 190.514, 235.71


def excavation(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    xf = vertex17(o)
    ix = xf.inverted()
    hit = 0
    for face in list(bm.faces):
        vs = list(face.verts)
        q = [xf @ v.co for v in vs]
        if len(q) != 4 or max(p.z for p in q) - min(p.z for p in q) > 0.005:
            continue
        if (
            min(p.x for p in q) > PX0
            or max(p.x for p in q) < PX1
            or min(p.y for p in q) > PY0
            or max(p.y for p in q) < PY1
        ):
            continue
        cx = (PX0 + PX1) * 0.5
        cy = (PY0 + PY1) * 0.5
        z = q[0].z
        uv = bm.loops.layers.uv.active
        holes = [bm.verts.new(ix @ vv(PX0 if p.x < cx else PX1, PY0 if p.y < cy else PY1, z)) for p in q]
        for i in range(4):
            j = (i + 1) % 4
            f = bm.faces.new([vs[i], vs[j], holes[j], holes[i]])
            f.material_index = face.material_index
            if uv:
                for lp in f.loops:
                    lp.copy_from_face_interp(face)
        bm.faces.remove(face)
        hit += 1
    if hit:
        bm.to_mesh(o.data)
        o.data.update()
        changed.append(o.name)
    bm.free()
    print("Pool excavation", o.name, hit, flush=True)


for nm in ["外缘草地", "校道与楼群外缘", "活动中心 · 林荫路、门前网格线与长廊下的排水井"]:
    excavation(s.objects[nm])


def finish14(mm, title, smooth=True, xf=None):
    if mm.v:
        return assign13(title, mm.mesh(title, smooth), W if xf is None else xf)


def meta17(n, src, bev=0.003):
    o = flush(n, bev)
    if o:
        o["影像依据"] = src
    return o


def window17(x, y, z, w, h, n=3, mat0=metal, guard=False, level=0.755, glass=None):
    box(x, y - 0.026, z - 0.031, w + 0.102, 0.074, h + 0.075, dark17)
    band(x, y - 0.074, z, w, h, n, mat0, glass, level, 0.073, 0.041)
    frame(x, y - 0.099, z - 0.034, w + 0.067, h + 0.072, 0.047, 0.084, mat0)
    box(x, y - 0.117, z - 0.082, w + 0.213, 0.288, 0.076, bstr)
    if guard:
        for j in np.arange(-w * 0.5 + 0.013, w * 0.5, 0.163):
            box(x + j, y - 0.257, z, 0.016, 0.017, h, gm)
        for zz in [z + 0.144, z + h * 0.62, z + h - 0.064]:
            box(x, y - 0.25, zz, w + 0.011, 0.031, 0.024, gm)


def top17(x, y, z, w, d, mt=off17, lid=tt17, high=0.416):
    box(x, y, z - 0.076, w + 0.144, d + 0.144, 0.153, lid)
    for k in [-1, 1]:
        box(x, y + k * (d * 0.5 - 0.055), z, w, 0.164, high, mt)
        box(x + k * (w * 0.5 - 0.055), y, z, 0.164, d, high, mt)
        box(x, y + k * (d * 0.5 - 0.055), z + high, w + 0.124, 0.267, 0.06, cement17)
        box(x + k * (w * 0.5 - 0.055), y, z + high, 0.267, d + 0.132, 0.06, cement17)
    for j in np.arange(-w / 2 + 3.1, w / 2 - 0.3, 3.1):
        box(x + j, y, z + 0.075, 0.04, d - 0.154, 0.014, dark17)
    for j in np.arange(-d / 2 + 3.111, d / 2 - 0.3, 3.111):
        box(x, y + j, z + 0.075, w - 0.134, 0.044, 0.014, dark17)


def gutter17(x, y, h, z=0.122):
    cyl(x, y, z, 0.054, h - z, alu, 10)
    for k in np.arange(z + 0.536, h, 2.1):
        cyl(x, y, k, 0.067, 0.039, gm, 12)
    rod((x, y, z), (x, y - 0.122, z - 0.074), 0.054, alu, 9)


def arc17(x, y, z, w, rise, depth, mt):
    for j in range(28):
        a = pi * j / 28
        b = pi * (j + 1) / 28
        pts = [
            (x + w * 0.5 * cos(a), y, z + rise * sin(a)),
            (x + w * 0.5 * cos(b), y, z + rise * sin(b)),
            (x + w * 0.5 * cos(b), y, z - 0.033),
            (x + w * 0.5 * cos(a), y, z - 0.033),
        ]
        build(
            pts + [(u, y + depth, v) for u, _, v in pts],
            [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)],
            mt,
        )


def track17(x, y, z, w, d, mt, angle=0):
    global T
    op = T
    T = T @ pose(x, y, z, angle)
    box(0, 0, -0.087, w, d, 0.089, mt)
    for j in np.arange(-w / 2 + 0.082, w / 2, 0.207):
        box(j, 0, -0.006, 0.035, d + 0.022, 0.042, mt)
    for k in [-1, 1]:
        box(0, k * d / 2, -0.119, w + 0.055, 0.076, 0.124, alu)
    T = op


def col17(n):
    return bpy.data.collections.get(n)


T = W
