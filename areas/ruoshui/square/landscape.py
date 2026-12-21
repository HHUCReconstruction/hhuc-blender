# Replace the provisional back lawn and background grove with a connected plan.
random.seed(1317)
plan = json.loads((D / "refs" / "plan.json").read_text())
Pinv = P.inverted()
remove = []
for o in list(s.objects):
    if o.type != "MESH":
        continue
    p = Pinv @ o.location
    if (
        o.name.startswith(("tree_small_02", "jacaranda_tree", "shrub_02", "fern_02", "grass_medium_02"))
        and -45 < p.x < 52
        and -15 < p.y < 90
    ):
        if p.y > 4 or abs(p.x) > 17:
            remove.append(o)
    if o.name.startswith(("草甸 ·", "边缘草带")) and (
        (p.y > 29.6 and abs(p.x) > 9.7)
        or (p.y > 23 and abs(p.x) > (34 - p.y) * 0.96 + 7)
        or (p.y > 18 and abs(p.x) > 18)
    ):
        remove.append(o)
bpy.data.batch_remove(ids=remove)
T = P
group("15 | 若水广场 · 椭圆铺地与排水")
# Physical-sized brickwork with irregular colour, mortar and fine roughness
p = mat("园路 | 红灰交错路砖", "955e51", 0.76)
v = node("TexCoord", -1260, 0).outputs["Object"]
vec = node("VectorRotate", -1060, 300)
vec.rotation_type = "Z_AXIS"
vec.inputs["Angle"].default_value = 0.77
link(v, vec.inputs[0])
br = node("TexBrick", -850, 370)
link(vec.outputs[0], br.inputs[0])
br.offset = 0.5
for key, val in [
    ("Color1", rgb("ae7462")),
    ("Color2", rgb("754b3f")),
    ("Mortar", rgb("423a32")),
    ("Scale", 1.0),
    ("Mortar Size", 0.0035),
    ("Mortar Smooth", 0.002),
    ("Brick Width", 0.207),
    ("Row Height", 0.101),
]:
    br.inputs[key].default_value = val
br.inputs["Bias"].default_value = -0.025
r = noise(v, 3.6, -890, -183, 5)
fine = noise(v, 131, -810, -612, 3)
col = mult(br.outputs[0], ramp(r, "786658", "fffcef", -460, -60), 0.44, -200, 450)
link(mult(col, ramp(fine, "86847e", "ffffff", -404, -690), 0.45), p.inputs[0])
mortar = node("Bump", -390, -342)
mortar.invert = True
mortar.inputs["Distance"].default_value = 0.0045
mortar.inputs["Strength"].default_value = 0.63
link(br.outputs[1], mortar.inputs["Height"])
bump(p, fine, 0.0018, 0.46, mortar.outputs[0])
grain("收边 | 红砖", "6f4339", "9c6c5a", 0.78, 12)
grain("石材 | 嵌带", "393733", "595650", 0.68, 43)
grain("花岗石 | 灰白", "a49d90", "c8c3b7", 0.7, 52)
grain("花岗石 | 斑白", "79766f", "d2cabb", 0.58, 126)
p = mat("园路 | 深色卵石", "4d4a43", 0.62)
v = node("TexCoord", -1500, 0).outputs["Object"]
vor = node("TexVoronoi", -1050, 100)
vor.voronoi_dimensions = "2D"
vor.feature = "SMOOTH_F1"
vor.inputs["Scale"].default_value = 23
vor.inputs["Smoothness"].default_value = 0.055
link(v, vor.inputs[0])
cl = ramp(vor.outputs["Color"], "37372f", "9a8d77", -650, 342, 0.21, 0.79)
f = ramp(vor.outputs[0], "fffdf6", "302c27", -640, -126, 0.22, 0.58)
link(mult(cl, f, 0.85), p.inputs[0])
bump(p, f, 0.016, 0.75)
palette = {
    "red": ("园路 | 红灰交错路砖", 0.043),
    "black": ("园路 | 深色卵石", 0.042),
    "curb": ("收边 | 红砖", 0.061),
    "rim": ("石材 | 嵌带", 0.055),
    "court": ("花岗石 | 灰白", 0.048),
    "line": ("石材 | 嵌带", 0.049),
}
for ix, (k, fac) in enumerate(plan["faces"].items()):
    m, z = palette[k]
    for tri in fac:
        build(
            [
                (x, y, z + (0.00025 if k == "line" and abs(tri[1][0] - tri[0][0]) > 1 else 0))
                for x, y in tri
            ],
            [(0, 1, 2)],
            m,
        )
    b = flush(
        [
            "红砖园路 · 竹林与多处分岔",
            "卵石园路 · 绕树环道",
            "沿路红砖侧石",
            "椭圆广场 · 周圈",
            "浅色花岗石铺地",
            "深色分格与伸缩缝",
        ][ix]
    )
    if k != "line":
        import bmesh

        bm = bmesh.new()
        bm.from_mesh(b.data)
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.00005)
        bm.to_mesh(b.data)
        bm.free()
        sol = b.modifiers.new("铺装基层", "SOLIDIFY")
        sol.thickness = z + 0.009
for i, y in enumerate([35.48, 38.86, 42.24]):
    lim = 12.38 * sqrt(1 - ((abs(y - 38.86) + 0.11) / 7.56) ** 2)
    box(0, y, 0.049, lim * 2, 0.181, 0.004, "暗部")
    for dy in [-0.089, 0.089]:
        box(0, y + dy, 0.052, 2 * lim, 0.015, 0.009, "锈铁")
    for n in range(-int(lim / 0.049), int(lim / 0.049) + 1):
        box(n * 0.049, y, 0.052, 0.019, 0.165, 0.009, "铝窗")
flush("椭圆铺地 · 三排铸铁排水箅", 0.0015)
# The main east-west trunk, transverse pavement and side road stubs.
for x, y, w, d in [
    (-35.5, 30, 5.75, 104),
    (0, 83, 108, 6.3),
    (50, 31.5, 4.4, 101),
    (0, -19.2, 102, 5.61),
]:
    box(x, y, -0.055, w, d, 0.085, "铺地 | 刷面")
flush("外围人行道与校园路接头")
# A pale floral pebble motif in the centre of the woodland walk.
for q in range(21):
    x = R(-8.8, 14)
    y = 53.9 - 1.47 * sin(x * 0.22) + R(-0.44, 0.44)
    if any(hypot(x - i, y - j) < 1.28 for i, j, r in plan["islands"]):
        continue
    if q % 2:
        continue
    for j in range(9):
        a = tau * j / 9
        for k in range(4):
            r = 0.046 + k * 0.031
            cyl(x + r * cos(a), y + r * sin(a), 0.041, 0.016, 0.005, "石材 | 浅灰", 7)
flush("卵石路 · 浅色拼花")
# Stone geometry, matched to the front and landscape photographs, with a leaning face and uneven shoulder.
group("16 | 若水广场 · 题名石及配石")


def rockmat(n, a, b, c):
    p = mat(n, b, 0.73)
    v = node("TexCoord", -1566, 290).outputs["Object"]
    f = noise(v, 2.16, -1206, 470, 7)
    f2 = noise(v, 22, -1194, -32, 4)
    f3 = noise(v, 153, -1194, -534, 3)
    col = mult(
        ramp(f, b, c, -725, 480, 0.29, 0.7),
        ramp(f2, a, "fffcf4", -648, 152, 0.27, 0.61),
        0.48,
        -343,
        477,
    )
    link(mult(col, ramp(f3, "584440", "fff9eb", -643, -361, 0.33, 0.69), 0.62, -125, 544), p.inputs[0])
    g = bump(p, f, 0.105, 0.61)
    g = bump(p, f2, 0.009, 0.62, g)
    bump(p, f3, 0.0021, 0.7, g)


rockmat("花岗岩 | 赭色题名石", "684439", "876256", "be9780")
rockmat("花岗岩 | 园石", "55433b", "6b5243", "a48571")
stonePose = P @ pose(6.4, 46.5, -0.054, radians(-3))
B = stonePose @ Matrix.Rotation(-0.103, 4, "X")
T = B
res = 0.00538
shape = [
    (16, 178),
    (20, 133),
    (27, 100),
    (42, 79),
    (78, 57),
    (108, 46),
    (135, 45),
    (169, 54),
    (205, 65),
    (250, 68),
    (302, 79),
    (362, 82),
    (401, 88),
    (445, 103),
    (488, 122),
    (531, 145),
    (558, 176),
    (573, 208),
    (563, 238),
    (539, 274),
    (508, 294),
    (474, 322),
    (450, 349),
    (398, 357),
    (349, 366),
    (290, 374),
    (214, 363),
    (162, 359),
    (121, 351),
    (80, 348),
    (51, 341),
    (34, 321),
    (25, 286),
    (17, 230),
]
# Form a closed sculpted monolith around a flush face for the gold inscription.
center = np.array([283, 209])
profile = np.array(shape)
nn = len(shape)
pts = []
fs = []
for i, (radius, y) in enumerate(
    [
        (0.887, 0),
        (0.944, 0.062),
        (1.0, 0.226),
        (1.004, 0.356),
        (0.932, 0.672),
        (0.746, 0.937),
        (0.448, 1.08),
    ]
):
    for j, pix in enumerate(profile):
        u, v = center + (pix - center) * (radius + (R(-0.018, 0.018) if i > 0 else 0))
        pts.append(
            (
                (u - 290) * res + (R(-0.028, 0.028) if i > 1 else 0),
                y + (R(-0.027, 0.027) if i else 0),
                (353 - v) * res + (R(-0.026, 0.026) if i > 0 else 0),
            )
        )
    if i:
        for j in range(nn):
            a = (i - 1) * nn + j
            b = (i - 1) * nn + (j + 1) % nn
            fs.append((a, b, b + nn, a + nn))
fs.extend([tuple(reversed(range(nn))), tuple(range(6 * nn, 7 * nn))])
build(pts, fs, "花岗岩 | 赭色题名石")
o = flush("若水广场 · 不规则赭色主石")
for po in o.data.polygons:
    po.use_smooth = len(po.vertices) == 4
p = mat("碑文 | 描金", "efc06c", 0.38, 0.52)
p.inputs["Coat Weight"].default_value = 0.2
for n, paths in json.loads((D / "refs" / "rock.json").read_text(encoding="utf8")).items():
    metalGlyph(
        "石刻 · " + n,
        paths,
        B,
        res,
        353 * res,
        -290 * res,
        0.0017,
        0.0011,
        0.00034,
        "碑文 | 描金",
        "石碑正面近照 · 金色笔画轮廓",
    )
T = stonePose
component("landscape_blob")
blob(-2.03, 0.45, 0.016, 0.55, 0.48, 0.56, "花岗岩 | 园石")
blob(1.78, 0.24, -0.025, 0.798, 0.68, 0.739, "花岗岩 | 园石", 20)
blob(-1.59, 0.31, 0.04, 0.16, 0.1, 0.11, "花岗岩 | 园石", 10, 5)
b = flush("题名石 · 左右两块配石")
for po in b.data.polygons:
    po.use_smooth = True
T = P
# Cast aggregate benches with one continuous curved end at each side.
group("17 | 林下 · 坐凳、地灯与庭院灯")


def bench(x, y, angle):
    global T
    T = P @ pose(x, y, 0.006, angle)
    box(0, 0, 0.369, 1.68, 0.433, 0.081, "花岗石 | 斑白")
    for a in (-1, 1):
        box(a * 0.79, 0, 0.017, 0.088, 0.411, 0.353, "花岗石 | 斑白")
        for j in range(9):
            ps = []
            for t in [j * pi / 18, (j + 1) * pi / 18]:
                for dx, dz in [(0.31, 0.356), (0.235, 0.283)]:
                    ps.append((a * (0.84 + dx * sin(t)), 0.094 + dz * cos(t)))
            pp = [(p, u, h) for u in [-0.216, 0.216] for p, h in ps]
            build(
                pp,
                [(0, 1, 3, 2), (4, 6, 7, 5), (0, 2, 6, 4), (1, 5, 7, 3), (0, 4, 5, 1), (2, 3, 7, 6)],
                "花岗石 | 斑白",
            )
        box(a * 1.112, 0, -0.008, 0.075, 0.432, 0.104, "花岗石 | 斑白")
    T = P


for x, y, rot in [
    (9.9, 50.94, 0.06),
    (12.7, 54.03, -0.03),
    (-0.42, 52.88, -0.23),
    (-7.4, 56.58, 0.46),
    (-9.65, 51.65, 0.38),
    (8.2, 64.51, 0.15),
    (20, 56.74, 0.85),
    (23.1, 46.39, 0.61),
    (-14.8, 61.5, 1.24),
    (-17.05, 47.46, 1.37),
    (-12.28, 47.79, 0.07),
    (18.26, 30.71, -0.9),
    (31.21, 45.9, -0.5),
    (2.22, 49.07, -1.27),
]:
    bench(x, y, rot)
flush("林下休憩 · 弧脚水磨石长凳", 0.006)
mat("灯杆 | 旧黑漆", "323632", 0.52, 0.38)
for x, y in [
    (9.83, 50.52),
    (13.2, 54.7),
    (-5.9, 52.13),
    (-15.22, 57.07),
    (13, 66.43),
    (21.87, 50.07),
    (9.5, 47.5),
    (-9.1, 47.66),
    (29.55, 42.53),
    (-21.52, 61.63),
]:
    cyl(x, y, 0, 0.055, 2.81, "灯杆 | 旧黑漆", 12)
    cyl(x, y, 0, 0.092, 0.46, "灯杆 | 旧黑漆", 12)
    cyl(x, y, 2.76, 0.15, 0.115, "灯杆 | 旧黑漆", 12)
    box(x, y, 2.875, 0.366, 0.29, 0.12, "灯杆 | 旧黑漆")
    box(x, y - 0.147, 2.89, 0.297, 0.009, 0.062, "灯罩")
for x, y in [
    (12.4, 33.3),
    (17.7, 27.36),
    (22.14, 20.37),
    (25.91, 14.49),
    (30.2, 9.25),
    (-12.1, 33.14),
    (-17.3, 28.91),
    (-22.17, 21.70),
    (-27, 18.29),
    (-29.78, 8.48),
    (-29.23, -3.1),
    (30.34, -0.54),
]:
    cyl(x, y, 0.004, 0.076, 2.62, "灯杆 | 旧黑漆", 16)
    cyl(x, y, 2.62, 0.077, 1.13, "灯罩", 16)
    cyl(x, y, 3.75, 0.083, 0.065, "灯杆 | 旧黑漆", 16)
for x, y in [(16.82, 34.03), (27.91, 45.66), (-18.64, 42.25)]:
    box(x, y, 0.04, 0.54, 0.41, 0.692, "深灰包边")
    box(x, y, 0.707, 0.26, 0.36, 0.241, "灯杆 | 旧黑漆")
    box(x, y, 0.93, 0.615, 0.54, 0.062, "深灰包边")
flush("草坪路灯 · 林间投光灯及果皮箱", 0.005)
