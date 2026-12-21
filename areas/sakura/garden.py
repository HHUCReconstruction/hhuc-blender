random.seed(677491)
group("153 | 醉花樱 · 环坛、景石与低灯")
T = G13
hedged = "醉花樱 · 修剪常绿"
shade(hedged, "112912", "384e18", 0.938, 27, 0.0025)
heath = "醉花樱 · 红叶灌木"
shade(heath, "47241b", "985f2b", 0.827, 20, 0.0022)
bronze13 = "醉花樱 · 仿铜铸铁"
shade(bronze13, "382e29", "6b4d3d", 0.515, 3, 0.001, 0.339)
ben13 = "醉花樱 · 浅灰磨石"
shade(ben13, "aca69e", "e3e1d6", 0.669, 31, 0.001)
capstone13 = "醉花樱 · 山石"
p = shade(capstone13, "4a4442", "88796c", 0.789, 5, 0.003)
cyl(0, 0, 0.064, 5.974, 0.118, soil, 120)


def trimming(name, r1, r2, base, top, material, seg=158):
    mm = Mesh13()
    rows = []
    r = (r2 - r1) * 0.5
    for i in range(seg):
        a = i * tau / seg
        u = R(-0.023, 0.025)
        v = R(-0.017, 0.016)
        rows.append(
            [
                xy(a, rr + u, zz + v)
                for rr, zz in [
                    (r1 + 0.09, base),
                    (r1, base + 0.109),
                    (r1 + 0.018, top - 0.153),
                    (r1 + 0.122, top - 0.038),
                    (r1 + r, top),
                    (r2 - 0.16, top - 0.034),
                    (r2 - 0.022, top - 0.11),
                    (r2, base + 0.105),
                    (r2 - 0.085, base),
                ]
            ]
        )
    for j, row in enumerate(rows):
        b = rows[(j + 1) % seg]
        for k in range(len(row) - 1):
            mm.polygon([row[k], row[k + 1], b[k + 1], b[k]], material)
    assign13(name, mm.mesh(name))


trimming("醉花樱 · 外圈常绿篱", 4.292, 5.863, 0.192, 0.763, hedged)
trimming("醉花樱 · 内圈红叶", 0.837, 3.918, 0.184, 0.889, heath, 120)
# Leaf tips soften the cut hedge without rounding it into a sphere.
leaf13 = ["醉花樱 · 绿篱叶尖%d" % k for k in range(5)]
for n, co in zip(leaf13, ["294723", "48632c", "254924", "506d31", "707827"]):
    mat(n, co, 0.62)
for z0, z1, r1, r2, palette, ct in [
    (0.183, 0.765, 4.292, 5.862, leaf13, 21500),
    (0.2, 0.896, 0.832, 3.923, [heath, "海苑 · 陶板", greens[2], greens[1]], 10200),
]:
    mm = Mesh13()
    for j in range(ct):
        a = R(0, tau)
        rad = R(r1 + 0.067, r2 - 0.074)
        h = z1 + R(-0.098, 0.004)
        if j % 4 == 1:
            rad = r2 - 0.046 + R(-0.053, 0.079)
            h = R(z0 + 0.04, z1 - 0.153)
        if j % 8 == 3:
            rad = r1 + 0.032
            h = R(z0 + 0.083, z1 - 0.167)
        o = xy(a, rad, h)
        for kk in range(3):
            v = xy(R(0, tau), R(0.24, 0.987), R(0.1, 0.893))
            blade13(mm, o, v, R(0.046, 0.117), R(0.013, 0.028), choice(palette))
    assign13("醉花樱 · 绿篱叶层", mm.mesh("醉花樱 · 绿篱枝叶"))
for i in range(76):
    a = i * tau / 76
    bush(4.033 * cos(a), 4.033 * sin(a), R(0.603, 0.89), R(0.594, 0.829), 0.174)


def boul13(x, y, w, d, h, ang, z=0.079):
    global T
    T = G13 @ pose(x, y, z, ang)
    tmp = []
    for j, (rad, dz) in enumerate(
        [
            (0.721, -0.15),
            (0.979, 0.067),
            (0.992, 0.284),
            (0.85, 0.65),
            (0.63, 0.844),
            (0.301, 0.965),
            (0.081, 1.017),
        ]
    ):
        row = []
        for a in np.linspace(0, tau, 19, endpoint=False):
            rr = R(0.895, 1.08) * rad * (1 + 0.116 * sin(3 * a + 0.5) + 0.097 * cos(5 * a))
            row.append(
                (
                    w * (cos(a) * rr * 0.54 + dz * 0.112),
                    d * sin(a) * rr * 0.536,
                    h * (dz + R(-0.064, 0.055) + sin(a) * rad * 0.069),
                )
            )
        tmp.append(row)
    ob = rings("醉花樱 · 林下天然石", tmp, capstone13, True, 0)
    sub = ob.modifiers.new("磨圆石棱", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 2
    T = G13


for x, y, w, d, h, a, z in [
    (-7.732, -3.914, 0.715, 0.587, 0.475, 1.879, 0.068),
    (7.134, -4.007, 0.746, 0.657, 0.362, 0.177, 0.07),
    (16.671, -10.115, 0.81, 0.53, 0.346, 0.44, 0.066),
    (-5.917, 7.056, 0.71, 0.547, 0.331, 0.465, 0.073),
    (-2.436, -17.457, 1.164, 0.88, 0.477, 0.516, 0.058),
    (17.783, 1.937, 0.691, 0.528, 0.281, 0.545, 0.06),
]:
    boul13(x, y, w, d, h, a, z)


def low13(x, y):
    global T
    T = G13 @ pose(x, y, 0.078, R(0, pi))
    box(0, 0, -0.018, 0.242, 0.243, 0.064, curb)
    cyl(0, 0, 0.041, 0.092, 0.294, bronze13, 12)
    cyl(0, 0, 0.311, 0.111, 0.057, bronze13, 12)
    cyl(0, 0, 0.362, 0.096, 0.231, lampglass, 12)
    cyl(0, 0, 0.584, 0.116, 0.052, bronze13, 12)
    for a in np.arange(0, tau - 0.01, pi / 3):
        cyl(cos(a) * 0.1, sin(a) * 0.1, 0.359, 0.012, 0.228, bronze13, 6)
    rod((0, 0, 0.631), (0, 0, 0.687), 0.139, bronze13, 12, 0.037)
    T = G13


for a in [-167, -118, -76, -13, 48, 108, 150]:
    low13(7.479 * cos(radians(a)), 7.479 * sin(radians(a)))
for x, y in [
    (-18.95, 11.24),
    (-19.796, 0.51),
    (-14.384, -13.048),
    (-4.642, -18.94),
    (6.7, -18.907),
    (16.816, -14.277),
    (19.642, 1.274),
    (18.489, 13.748),
    (8.336, 20.242),
    (-6.95, 20.402),
    (-13.818, 19.171),
]:
    low13(x, y)
flush("醉花樱 · 铜色草坪灯与棱形灯帽", 0.003)
group("154 | 醉花樱 · 石凳、树牌和分类箱")


def seat13(x, y, ang):
    global T
    T = G13 @ pose(x, y, 0.078, ang)
    for xx in [-0.626, 0.626]:
        box(xx, 0.003, -0.016, 0.168, 0.409, 0.392, curb)
        thick((xx, 0.165, 0.354), (xx, 0.343, 0.543), 0.079, 0.114, curb)
        thick((xx, 0.343, 0.532), (xx, 0.415, 0.875), 0.076, 0.114, curb)
    box(0, -0.041, 0.366, 1.814, 0.513, 0.087, ben13)
    for dz in np.arange(0.387, 0.436, 0.012):
        box(0, -0.297, dz, 1.798, 0.006, 0.004, base12)
    T = T @ pose(0, 0.284, 0.552) @ Matrix.Rotation(radians(-13), 4, "X")
    box(0, 0, -0.02, 1.819, 0.082, 0.399, ben13)
    for j in [-0.66, 0.66]:
        for zz in [0.055, 0.274]:
            rod((j, -0.048, zz), (j, -0.04, zz), 0.014, zinc, 10)
    T = G13


for args0 in [
    (19.802, 4.56, -1.568),
    (16.796, 16.304, -0.749),
    (-9.788, 21.951, 0.124),
    (-21.923, 0.012, 1.523),
    (9.102, -19.999, -2.848),
    (-20.916, -5.437, 1.204),
]:
    seat13(*args0)
flush("醉花樱 · 六张靠背磨石长凳", 0.012)
for name in ["no050", "no063", "bin13"]:
    photo("醉花樱实拍 · " + name, name, 0.241)


def treeplate13(index, name, angle, zz):
    global T
    x, y, sw, sz, o, fl, ps, xf = inst13[index]
    around = [
        G13.inverted()
        @ xf
        @ (sum((v.co for v in o.data.vertices[17 * i : 17 * (i + 1)]), Vector()) / 17)
        for i in range(7)
    ]
    a, b = next((a, b) for a, b in zip(around, around[1:]) if a.z <= zz + 0.076 <= b.z)
    center = a.lerp(b, (zz + 0.076 - a.z) / (b.z - a.z))
    T = G13 @ pose(center.x, center.y, zz, angle)
    box(0, -0.12, 0, 0.251, 0.016, 0.148, ben13)
    plane(0, -0.129, 0.003, 0.247, 0.143, "醉花樱实拍 · " + name)
    for xx in (-0.08, 0.08):
        rod((xx, -0.105, 0.079), (0, 0, 0.025), 0.003, zinc, 6)
        rod((xx, -0.104, 0.079), (xx, -0.132, 0.079), 0.004, metal, 6)
    T = G13


treeplate13(28, "no050", 2.612, 1.022)
treeplate13(24, "no063", 2.868, 0.897)
T = G13 @ pose(-17.276, 20.026, 0.085, -0.721)
for u in [-0.247, 0.247]:
    box(u, 0, 0.01, 0.466, 0.452, 0.658, bronze13)
    box(u, -0.016, 0.672, 0.409, 0.377, 0.013, joint)
    box(u, -0.231, 0.069, 0.426, 0.028, 0.578, bronze13)
    rod((u - 0.13, -0.248, 0.344), (u - 0.13, -0.268, 0.344), 0.018, metal, 10)
    for side in [-1, 1]:
        box(u + side * 0.222, 0, 0.648, 0.021, 0.448, 0.053, bronze13)
        box(u, side * 0.214, 0.658, 0.465, 0.022, 0.049, bronze13)
    box(u, 0, 0.863, 0.483, 0.495, 0.072, bronze13)
    cyl(u, 0, 0.935, 0.071, 0.004, rub, 24)
box(0, 0, 0, 0.057, 0.484, 0.934, slate)
plane(0, -0.251, 0.856, 0.124, 0.069, "醉花樱实拍 · bin13")
T = G13
flush("醉花樱 · 050 和 063 树牌、双口分类箱", 0.002)
