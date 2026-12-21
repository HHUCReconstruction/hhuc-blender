group("181 | 北区水塔 · 圆筒、倒锥和红色校名")
wt17 = make17("水塔 · 风化细砂水泥", "968570", "bcad98", 1.58, 0.78, 0.0016)
wtD17 = make17("水塔 · 雨痕与分仓板缝", "61594f", "988975", 4.43, 0.866, 0.002)
wtR17 = make17("水塔 · 朱红金属字", "81172a", "ec4443", 3.41, 0.268, 0.00036, 0.51)
wtB17 = make17("水塔 · 字壳暗红折边", "531823", "ad3535", 12.54, 0.294, 0.00018, 0.61)
TWR = W @ pose(-36.195, 236.748, 0, pi)
T = TWR
srcT = "《HHUC》水塔正面、《可每水塔旋转一分钟》686、1719、2210、2917、3733 帧"


def shell17(u, z, r=1.554):
    return (r * sin(u), -r * cos(u), z)


def section17(a, b, za, zb, opening):
    cx = (a + b) / 2
    cz = (za + zb) / 2
    if opening and abs(a + pi / 4) < 0.001:
        cx0 = cx + 0.457
    else:
        cx0 = cx
    if opening is None:
        for i in range(24):
            x = a + (b - a) * i / 24
            y = a + (b - a) * (i + 1) / 24
            build([shell17(x, za), shell17(y, za), shell17(y, zb), shell17(x, zb)], [(0, 1, 2, 3)], wt17)
        return
    zc = opening

    def point(i, r):
        ang = tau * i / 56
        u = cos(ang)
        v = sin(ang)
        if not r:
            return shell17(
                cx + (b - a) * 0.5 * u / max(abs(u), abs(v)),
                cz + (zb - za) * 0.5 * v / max(abs(u), abs(v)),
            )
        return shell17(cx0 + 0.215 * u, zc + 0.327 * v, r)

    for i in range(56):

        def smoothCone(idx, lam):
            a0 = point(idx, 0)
            b0 = point(idx, 1.554)
            return shell17(
                atan2(a0[0], -a0[1]) * (1 - lam) + atan2(b0[0], -b0[1]) * lam,
                a0[2] * (1 - lam) + b0[2] * lam,
            )

        def curvePoint(idx, t):
            p = point(idx, 0)
            q = point(idx, 1.554)
            u = atan2(p[0], -p[1])
            du = atan2(q[0], -q[1]) - u
            if du > pi:
                du -= tau
            if du < -pi:
                du += tau
            return shell17(u + du * t, p[2] * (1 - t) + q[2] * t)

        for n in range(14):
            t0 = n / 14
            t1 = (n + 1) / 14
            build(
                [curvePoint(i, t0), curvePoint(i + 1, t0), curvePoint(i + 1, t1), curvePoint(i, t1)],
                [(0, 1, 2, 3)],
                wt17,
            )
        for ir, ro, m in [(1.554, 1.338, wtD17)]:
            build([point(i, ir), point(i + 1, ir), point(i + 1, ro), point(i, ro)], [(0, 1, 2, 3)], m)
        rod(point(i, 1.555), point(i + 1, 1.555), 0.018, wtD17, 6)
        build([point(i, 1.338), point(i + 1, 1.338), shell17(cx0, zc, 1.276)], [(0, 1, 2)], seal)


for j in range(4):
    a = j * pi / 2 - pi / 4
    b = a + pi / 2
    for k, (l, h) in enumerate([(0.063, 7.37), (7.37, 14.872), (14.872, 21.268), (21.268, 27.728)]):
        z = ([None, 9.82, None, 23.372] if j % 2 == 0 else [3.715, None, 15.553, 26.255])[k]
        section17(a, b, l, h, z)
for r, z, h, m in [
    (1.855, 0.053, 0.341, cement17),
    (1.689, 0.378, 0.144, wtD17),
    (1.651, 27.369, 0.183, wtD17),
    (1.814, 27.549, 0.082, cement17),
    (2.014, 27.63, 0.696, wt17),
    (2.129, 28.298, 0.092, wtD17),
    (2.04, 28.389, 0.303, wt17),
]:
    cyl(0, 0, z, r, h, m, 112)


# Sweep the tank profile in annular courses, changing slope near the stem and rim.
def lathe17(vv0, mt, n=144):
    for j in range(n):
        ang = tau * j / n
        ang1 = ang + tau / n
        for k, ((r, z), (u, q)) in enumerate(zip(vv0, vv0[1:])):
            build(
                [shell17(ang, z, r), shell17(ang1, z, r), shell17(ang1, q, u), shell17(ang, q, u)],
                [(0, 1, 2, 3)],
                mt if type(mt) == str else mt[k],
            )


profile17 = [
    (1.943, 28.612),
    (2.238, 28.978),
    (2.826, 29.593),
    (4.875, 31.584),
    (6.43, 33.083),
    (6.731, 33.384),
    (6.854, 33.612),
]
lathe17(profile17, wt17)
for i in range(32):
    u = tau * i / 32
    for (r, z), (rr, q) in zip(profile17, profile17[1:]):
        rod(shell17(u, z, r + 0.008), shell17(u, q, rr + 0.008), 0.026, wtD17, 7)
lathe17(
    [
        (6.847, 33.59),
        (7.037, 34.19),
        (7.127, 34.23),
        (7.134, 34.375),
        (6.776, 34.394),
        (6.357, 34.513),
        (4.281, 35.29),
        (2.346, 35.941),
        (2.332, 36.037),
    ],
    [wt17, wtD17, wtD17, wt17, wt17, wt17, wt17, wtD17],
)
for j in range(24):
    ang = tau * j / 24
    rod(shell17(ang, 34.373, 6.705), shell17(ang, 35.675, 6.705), 0.021, steel, 8)
    rod(shell17(ang, 35.94, 2.356), shell17(ang, 34.489, 6.411), 0.014, cement17, 6)
for z in [34.996, 35.652]:
    for i in range(144):
        rod(
            shell17(tau * i / 144, z, 6.705),
            shell17(tau * (i + 1) / 144, z, 6.705),
            0.02 if z < 35.1 else 0.027,
            gm,
            8,
        )
cyl(0, 0, 35.974, 2.301, 0.939, dark17, 88)
for i in range(12):
    a = tau * i / 12
    rod(shell17(a, 36.002, 2.254), shell17(a, 36.935, 2.65), 0.087, cement17, 9)
lathe17(
    [
        (2.29, 35.984),
        (2.318, 36.138),
        (2.334, 36.817),
        (2.901, 36.878),
        (2.892, 37.032),
        (2.181, 37.221),
        (0.516, 37.47),
        (0.001, 37.5),
    ],
    [wtD17, dark17, cement17, wtD17, cement17, cement17, cement17],
)
cyl(0, 0, 37.432, 0.237, 0.326, slate, 22)
rod((0, 0, 37.746), (0, 0, 38.114), 0.227, burn, 20, 0.062)
rod((0, 0, 38.07), (0, 0, 45.603), 0.044, gm, 12, 0.012)
for j in range(4):
    cyl(0, 0, 38.289 + j * 1.731, 0.053, 0.072, slate, 10)
o = meta17("水塔 · 孔洞筒身、分瓣倒锥、顶亭、双道栏杆与避雷针", srcT, 0)
# Keep the cylinder smooth even at the edges of the high-aspect cutout panels.
shaftxf = TWR.inverted() @ o.matrix_world
normals = [None] * len(o.data.loops)
for f in o.data.polygons:
    vv0 = [shaftxf @ o.data.vertices[idx].co for idx in f.vertices]
    if max(p.z for p in vv0) < 27.731 and all(abs(hypot(p.x, p.y) - 1.554) < 0.0025 for p in vv0):
        f.use_smooth = True
        for li, p in zip(f.loop_indices, vv0):
            normals[li] = tuple(TWR.to_3x3() @ vv(p.x, p.y, 0).normalized())
o.data.normals_split_custom_set([p if p is not None else (0, 0, 0) for p in normals])
o["高度依据"] = "筒径、锥口、锥高、短檐和顶针依正面帧比例估算，非实测"
gold16 = wtR17
brong = wtB17
component("official_letters")
# Individual faces follow the curvature of the reinforced concrete shaft. Rear fasteners share that radius.
for j, (c, idx, zbase) in enumerate(
    zip("河海大学", [[0, 1], [2, 3, 4], [7, 6], [5]], [25.225, 21.407, 17.589, 13.771])
):
    pts = [p for i in idx for p in vec[i]]
    a = np.concatenate(pts)
    xf = TWR @ pose(0, 0, zbase, 0)
    o = glyph16(
        "水塔 · 官网竖排 " + c,
        xf,
        pts,
        2.565 * (a[:, 1].max() - a[:, 1].min()) / 55.41,
        0.132,
        0.0034,
        wtR17,
    )
    for v in o.data.vertices:
        theta = v.co.x / 1.708
        r = 1.621 + v.co.z
        v.co.x = r * sin(theta)
        v.co.z = r * cos(theta)
    o.data.update()
    o["题字中心线"] = "塔心正北，沿同一竖直母线等距安装"
    o["字壳厚度 m"] = 0.132
    o["题字"] = c
    o["字形出处"] = websrc
    o["SVG 路径"] = ", ".join("路径_" + str(40210 + i) for i in idx)
    o["源文件 SHA256"] = sha16
    T = xf
    back = [p.center.copy() for p in o.data.polygons if p.normal.z < -0.75 and p.area > 0.001]
    for ctr in sorted(back, key=lambda c: c.y)[:: max(1, len(back) // 14)]:
        q = atan2(ctr.x, ctr.z)
        zz = ctr.y
        rod(shell17(q, zz, 1.52), shell17(q, zz, 1.668), 0.027, wtB17, 10)
meta17("水塔 · 贴合圆筒的红字背架", srcT, 0.001)
T = W
