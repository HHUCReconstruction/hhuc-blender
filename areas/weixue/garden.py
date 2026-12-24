T = W
group("28 | 为学楼 · 两道架空连廊")
random.seed(604)
run_part("arcade")
bridge((-22.51, -17.03), (-22.51, 9.5), False, False)
bridge((22, -12.13), (22, 3.875), False, True)
bridge((23.715, 5.59), (25.735, 5.59), False, False, True)
bridge((27.45, 7.305), (27.45, 15.13), True, False)
# A narrow grey roof links the southern classrooms. It has no upper blue walkway.
box(-7.74, -27.645, .024, 2.99, 13.91, .237, rd)
box(-7.74, -27.645, 3.66, 3.08, 13.91, .261, pl)
box(-7.74, -27.645, 3.921, 2.86, 13.91, .055, "为学 · 屋面沥青收口")
for sign in (-1,1):
    box(-7.74+sign*1.477, -27.645, 3.88, .154, 13.91, .32, iv)
    for y in (-33.98, -29.71, -25.44, -21.32):
        box(-7.74+sign*1.308, y, .26, .304, .321, 3.4, "步廊 | 灰蓝立柱")
for y in (-31.85, -27.58, -23.38):
    cyl(-7.74,y,3.61,.144,.05,fr)
    cyl(-7.74,y,3.599,.12,.012,"灯罩")
flush("南院 · 有盖单层联络廊")
# The turn in the east bridge has open junctions. Continuous corner plates and outer parapets.
for x, y in [(22, 5.59), (27.45, 5.59)]:
    box(x, y, 3.663, 3.43, 3.43, 0.369, pl)
    box(x, y, 4.032, 3.43, 3.43, 0.053, "为学 · 连廊蓝色防滑层")
    box(x, y, 0.016, 3.67, 3.67, 0.226, rd)
for a, b in [
    ((20.32, 3.875), (20.32, 7.32)),
    ((20.32, 7.28), (23.715, 7.28)),
    ((25.735, 3.90), (29.14, 3.9)),
    ((29.14, 3.89), (29.14, 7.305)),
]:
    line(a,b,.18,3.754,1.009,iv)
    line(a,b,.214,5.057,.145,"步廊 | 窄条陶砖")
    for k in range(17):
        f=(k+.5)/17
        box(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,4.763,.032,.032,.294,fr)
flush("转角 · 扩宽平台", 0.008)
# Tiled gallery steps end above the lawn. Extend the masonry under the lower nosing.
for a, b in [
    ((-60.5, 9.178), (-21.08, 9.178)),
    ((-54.35, -25.4), (-54.35, 9.3)),
    ((50.86, -12.12), (50.86, 26.03)),
]:
    line(a, b, 0.43, -0.039, 0.189, sc)
flush("教室外廊 · 连续基座")
group("29 | 为学楼 · 天井铺装与室外步道")
box(0, 0, -0.56, 1400, 1400, 0.481, "草地 | 冷季草")
box(-19.85, -6.1, -0.059, 162.95, 72.7, 0.088, "草地 | 冷季草")
box(-2, -46.8, -0.052, 143, 10.2, 0.080, "草地 | 冷季草")
box(-39, 42.39, -0.077, 145, 44.51, 0.107, "草地 | 冷季草")
box(4, 48.1, -0.035, 60, 13.24, 0.066, "草地 | 冷季草")
box(9, 66.69, -0.15, 231, 10.84, 0.193, "路面 | 沥青")
box(64.12, -0.28, -0.128, 4.9, 132, 0.172, "路面 | 沥青")
box(-18, -50.19, -0.124, 173, 3.889, 0.162, "铺地 | 刷面")
box(46.5, 47.11, -0.087, 34.83, 28.49, 0.109, "路面 | 沥青")
box(52, 35.43, -0.097, 19.31, 9.03, 0.119, "路面 | 沥青")
box(-41.8, 60.96, -0.042, 132.45, 2.87, 0.121, rd)
for x in [-69.03, -31.42]:
    box(x, 47.46, 0.021, 2.214, 16.16, 0.06, "铺地 | 刷面")
flush("校道与楼群外缘")
tile("人行道 | 灰色联锁砖", "777e80", "959390", "504f4c", 0.243, 0.121, 0.0033)
M["人行道 | 灰色联锁砖"].node_tree.nodes.get("Brick Texture").offset = 0.5
for i, (c, d) in enumerate(
    [
        ("aeac9c", "d2cebe"),
        ("a19e98", "c6c1b9"),
        ("775046", "aa6856"),
        ("444443", "706c64"),
        ("b68b5b", "d5ad7a"),
        ("726b61", "9e998d"),
    ]
):
    grain("天井花砖" + str(i), c, d, 0.71, 23, 0.0016)
for key, mm in [
    ("hex", "缝隙"),
    ("peb", "园路 | 深色卵石"),
    ("red", "园路 | 红灰交错路砖"),
    ("se", "园路 | 深色卵石"),
    ("park", "园路 | 深色卵石"),
    ("walk", "人行道 | 灰色联锁砖"),
]:
    for rim in ["", "rim"]:
        z = (0.084 if key == "walk" else 0.049 if key == "hex" else 0.059) + (0.006 if rim else 0)
        for tri in data[key + rim]:
            if (tri[1][0] - tri[0][0]) * (tri[2][1] - tri[0][1]) < (tri[2][0] - tri[0][0]) * (
                tri[1][1] - tri[0][1]
            ):
                tri = tri[::-1]
            build(
                [(x, y, z) for x, y in tri],
                [(0, 1, 2)],
                ("石材 | 浅灰" if key in ["walk", "park", "se"] else "收边 | 红砖") if rim else mm,
            )
        b = flush(
            "路网 · "
            + {
                "peb": "中西天井卵石路",
                "red": "花池环路",
                "se": "东南林下步道",
                "park": "林缘支路",
                "walk": "西侧灰砖路",
                "hex": "东院花砖基层",
            }[key]
            + (" · 收边" if rim else "")
        )
        if b:
            mod = b.modifiers.new("地坪厚度", "SOLIDIFY")
            mod.thickness = 0.045 if key != "walk" else 0.076
for x, y in data["hexes"]:
    rad = R(0.1155, 0.1199)
    z = R(0.059, 0.063)
    p = [(x + rad * cos(i * pi / 3 + pi / 6), y + rad * sin(i * pi / 3 + pi / 6)) for i in range(6)]
    poly(p, 0.049, z - 0.049, "天井花砖" + str(choice([0, 0, 0, 1, 1, 1, 2, 2, 3, 4, 5])))
flush("东天井 · 彩色六角水泥砖")
# The clipped corners of the low tiled planting bed, with a lawn and standing stones.
group("30 | 为学楼 · 中庭圆角花池与置石")


def edging(coords, z, w, h, mm):
    for a, b in zip(coords, coords[1:] + coords[:1]):
        line(a, b, w, z, h, mm)


def rimbed(h):
    p = []
    for x, y, t0 in [
        (-4.99, -2.591, pi / 2),
        (4.99, -2.591, pi),
        (4.99, 2.591, 3 * pi / 2),
        (-4.99, 2.591, 2 * pi),
    ]:
        for t in np.linspace(t0, t0 - pi / 2, 23):
            p.append(
                (
                    x + (0.75 + 0.21 * h) * cos(t) + copysign(h, x),
                    y + (0.75 + 0.21 * h) * sin(t) + copysign(h, y),
                )
            )
    return p


tile("花池 · 白色条砖", "cad0d1", "e8e9df", "45494a", 0.056, 0.172, 0.004)


def rimwall(w, z, h, material):
    out, inn = rimbed(0.5 * w), rimbed(-0.5 * w)
    n = len(out)
    u = 0
    for i in range(n):
        k = (i + 1) % n
        a, b, c, d = out[i], out[k], inn[k], inn[i]
        v = u + math.dist(a, b)
        pp = [(*p, z0) for z0 in [z, z + h] for p in [a, b, c, d]]
        build(pp, [(0, 1, 5, 4), (2, 3, 7, 6)], material, [(u, z), (v, z), (v, z + h), (u, z + h)])
        build(pp, [(4, 5, 6, 7), (3, 2, 1, 0)], material, [(u, 0), (v, 0), (v, w), (u, w)])
        u = v


rimwall(0.246, 0.062, 0.155, "花池 · 白色条砖")
rimwall(0.347, 0.217, 0.302, "花池 · 白色条砖")
rimwall(0.37, 0.519, 0.038, "花池 · 白色条砖")
p = rimbed(-0.091)
grain("石峰 · 青灰纹", "4f544f", "949899", 0.81, 6.61, 0.026)
poly(p, 0.08, 0.296, "草地 | 冷季草")
for x, y, ht in [
    (-1.34, 0.673, 1.67),
    (1.43, -0.4, 1.13),
    (0.67, 1.02, 0.93),
    (6.94, -2.78, 1.14),
    (8.24, -4.11, 0.68),
    (-8.164, 3.36, 0.653),
    (9.9, 5.5, 2.03),
    (10.51, 6.45, 1.26),
    (9.29, 6.66, 1.57),
    (11.04, 6.04, 0.72),
    (9.08, 5.46, 0.89),
    (9.89, 4.94, 0.75),
    (-17.05, -6.4, 0.67),
]:
    h0 = 0.375 if abs(x) < 4 else 0.029
    for j in range(4):
        r = R(0.114, 0.226) * ht
        xx = x + R(-0.19, 0.18) * ht
        yy = y + R(-0.17, 0.17) * ht
        hh = R(0.48, 1.1) * ht
        blob(xx, yy, h0 + hh * 0.402, r, r * R(0.58, 1.13), hh * 0.565, "石峰 · 青灰纹", 9, 7, 0.21)
for x, y, h, r in [
    (-0.16, 0.024, 3.22, 0.339),
    (-0.51, -0.19, 1.725, 0.35),
    (-0.46, 0.598, 1.394, 0.315),
    (-2.89, 0.299, 1.275, 0.269),
    (-1.25, -0.968, 1.34, 0.299),
    (2.415, -0.276, 1.113, 0.28),
]:
    rings = []
    for j, frac in enumerate([1, 0.926, 0.748, 0.554, 0.504, 0.404, 0.369, 0.244, 0.147, 0.057]):
        off = 0.048 * sin(j * 0.7)
        rings.extend(
            [
                (
                    x + 0.129 * j / 9 + r * frac * R(0.78, 1.26) * cos(a * 0.6283),
                    y + off + r * frac * R(0.87, 1.17) * sin(a * 0.6283),
                    0.36 + j / 9 * h + R(-0.025, 0.022),
                )
                for a in range(10)
            ]
        )
    build(
        rings,
        [
            (j * 10 + i, j * 10 + (i + 1) % 10, (j + 1) * 10 + (i + 1) % 10, (j + 1) * 10 + i)
            for j in range(9)
            for i in range(10)
        ]
        + [tuple(range(90, 100))],
        "石峰 · 青灰纹",
    )
flush("白砖花池 · 太湖石组与圆弧嵌边")
# Vine trellis, precast tile-clad piers, low seats.
group("31 | 为学楼 · 藤架与木平台")
T = W @ pose(34.02, -3.69, 0, 0.204)
for sx in [-1, 1]:
    for sy in [-1, 1]:
        box(1.78 * sx, 1.426 * sy, 0.168, 0.345, 0.371, 2.674, ye)
        box(1.78 * sx, 1.426 * sy, 2.781, 0.48, 0.588, 0.211, sc)
    box(0, sx * 1.467, 2.929, 4.749, 0.219, 0.231, ye)
    box(1.778 * sx, 0, 0.552, 0.371, 2.55, 0.097, sc)
    for j in [-1, 1]:
        box(1.78 * sx, j * 0.989, 0.175, 0.287, 0.14, 0.38, ye)
box(0, 0, 0.031, 4.266, 3.428, 0.159, rd)
for x in np.arange(-2.27, 2.31, 0.425):
    box(x, 0, 3.108, 0.151, 4.35, 0.181, sc)
for i in range(9):
    xx = choice([-1, 1]) * 1.782
    yy = choice([-1, 1]) * 1.44
    aa = R(0, 6)
    last = (xx + 0.265 * cos(aa), yy + 0.268 * sin(aa), 0.043)
    for j in range(1, 19):
        q = aa + j * 0.309
        pt = (xx + 0.277 * cos(q), yy + 0.292 * sin(q), 0.043 + j * 0.18)
        rod(last, pt, R(0.022, 0.061), "树身 | 悬铃木", 7)
        last = pt
flush("藤架 · 方柱、横梁、藤干与长坐凳", 0.008)
T = W
for y in np.arange(-1.27, 8.702, 0.139):
    length = 9.85 - (0.84 * max(0, 1.02 - y))
    box(-36.09, y, 0.073, length, 0.134, 0.091, "户外木")
for x in [-40.42, -37.3, -34.4, -31.7]:
    box(x, 3.74, 0.03, 0.158, 9.98, 0.049, gr)
flush("西天井 · 防腐木平台", 0.003)
m = "铸铁桌椅"
for i, (x, y) in enumerate([(-37.48, 2.11), (-33.32, 5.98)]):
    cyl(x, y, 0.161, 0.044, 2.597, m)
    cyl(x, y, 0.908, 0.597, 0.059, m, 36)
    for k in range(4):
        a = k * pi / 2
        rod((x, y, 0.329), (x + 0.422 * cos(a), y + 0.422 * sin(a), 0.173), 0.022, m)
        if k == 2:
            continue
        T = W @ pose(x + 1.12 * cos(a), y + 1.12 * sin(a), 0, a + pi / 2)
        for u in [-1, 1]:
            for v in [-1, 1]:
                rod((u * 0.224, v * 0.226, 0.162), (u * 0.183, v * 0.178, 0.615), 0.014, m)
            rod((u * 0.19, -0.177, 0.589), (u * 0.19, -0.309, 1.073), 0.016, m)
        box(0, 0, 0.588, 0.43, 0.44, 0.041, m)
        for v in np.arange(0.74, 1.068, 0.071):
            box(0, -0.18 - (v - 0.59) * 0.27, v, 0.397, 0.034, 0.047, m)
        T = W
    for k in range(8):
        a = k * pi * 0.25
        b = a + pi * 0.25
        if i == 0:
            pts = [(x, y, 2.968)] + [
                (x + rr * cos(t), y + rr * sin(t), z)
                for rr, z in [(0.65, 2.79), (1.69, 2.498)]
                for t in (a, (a + b) / 2, b)
            ]
            pts[5] = (x + 1.602 * cos((a + b) / 2), y + 1.602 * sin((a + b) / 2), 2.46)
            build(pts, [(0, 1, 2), (0, 2, 3), (1, 4, 5, 2), (2, 5, 6, 3)], "遮阳伞 | 藕灰")
            rod((x, y, 2.843), pts[4], 0.013, m)
        else:
            pts = [(x, y, 2.861)] + [
                (x + rr * cos(t), y + rr * sin(t), 1.63)
                for t, rr in [(a, 0.431), ((a + b) / 2, 0.253), (b, 0.431)]
            ]
            build(pts, [(0, 1, 2), (0, 2, 3)], "遮阳伞 | 藕灰")
for x, y, ang in [
    (-45.43, -4.33, 0.4),
    (-64.48, 2.61, -pi / 2),
    (-64.52, -25.24, -pi / 2),
    (4.82, -7.9, pi),
]:
    T = W @ pose(x, y, 0, ang)
    for j in [-0.77, 0.77]:
        box(j, 0, 0.031, 0.159, 0.437, 0.401, sc)
    box(0, 0, 0.431, 2.041, 0.465, 0.092, sc)
    box(0, 0.243, 0.542, 2.04, 0.096, 0.421, sc)
flush("座椅、圆桌、一开一合两把伞", 0.005)
T = W
