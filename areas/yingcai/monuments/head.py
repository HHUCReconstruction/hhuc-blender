collection = g50
T = H
och = "铸钢 · 老黄漆"
under = "铸钢 · 内壁"
red = "刀齿 · 朱红漆"
worn = "刀齿 · 迎刃磨面"
chip = "刀齿 · 棱边"
rim = "底环 · 蓝灰旧漆"
blue = "轴毂 · 蓝釉"
darkm = "轴毂 · 氧化"
ox = "刀齿 · 锈色"
for name, c, d, r, f, z, m in [
    (och, "c47f11", "ffcb19", 0.61, 4, 0.0033, 0.19),
    (under, "935312", "df9e1e", 0.68, 8, 0.006, 0.21),
    (red, "772219", "bf4931", 0.57, 7, 0.003, 0.24),
    (worn, "aa593c", "dd9670", 0.63, 9, 0.003, 0.29),
    (chip, "985443", "db9f70", 0.58, 31, 0.002, 0.29),
    (ox, "502b21", "924d37", 0.79, 8, 0.006, 0.24),
    (rim, "354857", "8aa5b6", 0.56, 12, 0.005, 0.36),
    (blue, "14365a", "376f9a", 0.47, 6, 0.002, 0.48),
    (darkm, "191d20", "403630", 0.68, 5, 0.004, 0.52),
]:
    shade(name, c, d, r, f, z, m)
stonecols = [
    ("815339", "cc9a71"),
    ("936244", "c9916b"),
    ("845339", "daa982"),
    ("754b39", "be8762"),
    ("88604c", "d4a179"),
    ("85513a", "dca680"),
    ("82654d", "c7a272"),
]
stones = []
for j, (a, b) in enumerate(stonecols):
    n = "基座 · 劈面石 %02d" % j
    shade(n, a, b, 0.82, 6.1, 0.012)
    stones.append(n)
shade("基座 · 接缝", "644234", "896958", 0.84, 35, 0.006)
shade("基座 · 铁锈盖板", "4a3026", "975f41", 0.71, 15, 0.003, 0.31)
# Speckled cast iron, weathered pigment, and fine oxide streaks vary separately from the forging.
for nm in [red, och, blue, under, rim, worn, chip] + stones + ["基座 · 铁锈盖板"]:
    nodes(M[nm])
    p = N.get("Principled BSDF")
    before = p.inputs[0].links[0].from_socket
    tc = node("TexCoord", -1740, -531).outputs["Object"]
    geo = node("VectorMath", -1530, -675)
    geo.operation = "MULTIPLY"
    geo.inputs[1].default_value = (3.71, 3.62, 0.923)
    link(tc, geo.inputs[0])
    rains = noise(geo.outputs[0], 5.54, -1260, -774, 6)
    speck = noise(tc, 64, -1275, -1078, 5)
    layer = mult(
        before,
        ramp(rains, "452e27", "fffdf8", -913, -688, 0.245, 0.575),
        0.629 if nm in stones else 0.415,
        -408,
        556,
    )
    weather = mult(
        layer,
        ramp(speck, "38291e", "ffffff", -892, -985, 0.332, 0.465),
        0.671 if nm not in stones else 0.431,
        -183,
        571,
    )
    link(weather, p.inputs[0])
    bump(p, speck, 0.004 if nm not in stones else 0.012, 0.51, p.inputs["Normal"].links[0].from_socket)
# Four courses of individually pitched, broken-face stone under a thin steel cap.
box(0, 0, -0.019, 3.546, 3.009, 0.865, "基座 · 接缝")
box(0, 0, 0.843, 3.686, 3.124, 0.029, "基座 · 铁锈盖板")
flush("绞刀座 · 砂浆基层与薄压顶", 0.006)


def blockface(x, y, w, z, h, j):
    m = choice(stones)
    r = R(0.011, 0.024)
    a = 0.005
    cont = [
        (-0.5, 0.044),
        (-0.45, 0),
        (0.413, 0),
        (0.5, 0.04),
        (0.5, 0.898),
        (0.46, 1),
        (-0.431, 1),
        (-0.5, 0.936),
    ]
    rows = []
    for k, (sz, dy) in enumerate([(1, 0.036), (1, -0.004), (0.885, -0.016), (0.54, -r - 0.013)]):
        rows.append(
            [
                (
                    x + tx * w * sz + (R(-0.021, 0.021) if k > 1 else 0),
                    y + dy + (R(-0.009, 0.006) if k > 1 else 0),
                    z + h * (0.5 + (tz - 0.5) * sz) + R(-0.003, 0.003),
                )
                for tx, tz in cont
            ]
        )
    rings("绞刀座 · 劈面石 %d" % j, rows, m, False, 0.0022)


for side0 in range(4):
    T = H @ pose(a=side0 * pi / 2)
    l, d = (3.608, 1.535) if side0 % 2 == 0 else (3.027, 1.804)
    for j in range(4):
        xs = (
            [-l / 2]
            + [x for x in np.arange(-l / 2 + (0.27 if j % 2 else 0.536), l / 2 - 0.136, 0.521)]
            + [l / 2]
        )
        for a, b in zip(xs, xs[1:]):
            blockface((a + b) * 0.5, -d, b - a - 0.005, 0.004 + j * 0.21, 0.205, j + 1)
T = H @ pose(a=-pi / 2)
box(0, -1.849, 0.248, 1.999, 0.023, 0.423, "英才 | 暗红石座")
for i in [-1, 1]:
    for j in [-1, 1]:
        rod(
            (i * 0.962, -1.858, 0.463 + j * 0.17),
            (i * 0.962, -1.874, 0.463 + j * 0.17),
            0.014,
            "拉丝不锈钢",
        )
flush("绞刀座 · 侧面铜牌与四角固定件", 0.004)
T = H @ pose(0.075, 0.022, 0.872)
lathe(
    "绞刀 · 水平耐磨底环",
    [
        (1.182, 0.009),
        (1.318, 0.004),
        (1.354, 0.02),
        (1.368, 0.06),
        (1.364, 0.104),
        (1.324, 0.133),
        (1.205, 0.134),
        (1.174, 0.105),
        (1.165, 0.032),
    ],
    rim,
    192,
)
for j in range(24):
    a = j * tau / 24
    u = T.copy()
    T = u @ pose(1.34 * cos(a), 1.34 * sin(a), 0.022, a)
    box(0.015, 0, 0.001, 0.059, 0.113 if j % 4 else 0.19, 0.096, rim)
    T = u
flush("底环 · 分段磨耗块", 0.01)
lathe(
    "绞刀 · 蓝色中空锥毂",
    [
        (0.196, 0.718),
        (0.348, 0.718),
        (0.354, 0.73),
        (0.348, 0.764),
        (0.337, 0.777),
        (0.335, 1.003),
        (0.341, 1.105),
        (0.384, 1.277),
        (0.402, 1.353),
        (0.411, 1.512),
        (0.315, 1.664),
        (0.198, 1.666),
    ],
    lambda i, j: darkm if i in (0, 1, 11) else blue,
    144,
)
lathe(
    "绞刀 · 毂顶连接法兰",
    [
        (0.196, 1.595),
        (0.392, 1.564),
        (0.455, 1.59),
        (0.449, 1.694),
        (0.401, 1.735),
        (0.22, 1.735),
        (0.197, 1.70),
    ],
    under,
    120,
    0.003,
)
for j in range(12):
    t = j * tau / 12
    cyl(0.341 * cos(t), 0.341 * sin(t), 1.73, 0.032, 0.031, darkm, 6)
flush("中心孔 · 法兰栓", 0.003)
# The root sweeps around the vertical axis before turning inward over the hub.
curve = series(
    [
        (1.273, 0.10, -2, 0.516, 0.14),
        (1.27, 0.189, 1, 0.431, 0.133),
        (1.262, 0.414, 8.9, 0.391, 0.128),
        (1.237, 0.722, 19.7, 0.398, 0.125),
        (1.194, 1.02, 30.8, 0.409, 0.128),
        (1.146, 1.30, 42.6, 0.433, 0.135),
        (1.068, 1.498, 52.2, 0.448, 0.143),
        (0.929, 1.637, 60.21, 0.457, 0.155),
        (0.756, 1.712, 66.4, 0.446, 0.158),
        (0.576, 1.743, 70.9, 0.388, 0.169),
        (0.367, 1.679, 75.1, 0.307, 0.173),
        (0.291, 1.557, 77.52, 0.218, 0.161),
    ],
    10,
)


def point(j, k, dx=0, dn=0):
    r, z, a, w, th = curve[k]
    t = radians(268 + a + 60 * j)
    p = curve[max(0, k - 1)]
    q = curve[min(len(curve) - 1, k + 1)]
    dr = q[0] - p[0]
    dz = q[1] - p[1]
    l = hypot(dr, dz)
    t += dx / r
    rr = r + dn * dz / l
    return vv(rr * cos(t), rr * sin(t), z - dn * dr / l)


def shoe(j, k, no):
    r, z, a, w, th = curve[k]
    t = radians(268 + a + 60 * j)
    root = point(j, k, 0, th * 0.5 - 0.015)
    b = point(j, k + 1) - point(j, k - 1)
    l = vv(-sin(t), cos(t), 0)
    out = l.cross(b).normalized()
    if out.dot(vv(cos(t), sin(t), 0)) < 0:
        out = -out
    up = out.cross(l).normalized()

    # Rolled, hooked saddle and narrowing forged nose. Square keeper on the wear tip.
    def qp(x, y, z):
        return root + l * x + up * y + out * z

    def cross(x, y, z, h, d):
        return [
            qp(x, y + q * h, z + v * d)
            for q, v in [
                (-0.41, -0.5),
                (0.41, -0.5),
                (0.5, -0.385),
                (0.5, 0.39),
                (0.39, 0.5),
                (-0.39, 0.5),
                (-0.5, 0.39),
                (-0.5, -0.39),
            ]
        ]

    rows = [
        cross(*row)
        for row in series(
            [
                (-0.183, 0.057, 0.004, 0.044, 0.033),
                (-0.147, 0.032, 0.018, 0.087, 0.057),
                (-0.052, -0.008, 0.035, 0.123, 0.089),
                (0.075, -0.035, 0.054, 0.143, 0.121),
                (0.176, -0.021, 0.086, 0.15, 0.16),
                (0.258, 0.009, 0.137, 0.132, 0.141),
                (0.28, 0.016, 0.148, 0.126, 0.139),
            ],
            4,
        )
    ]
    rings(
        "齿座 %02d.%02d · 弧形铲背" % (j + 1, no),
        rows,
        lambda i, j: worn if i in (2, 3) else red,
        True,
        0.0031,
    )
    rings(
        "齿尖 %02d.%02d · 楔头" % (j + 1, no),
        [
            cross(0.249, 0.009, 0.14, 0.145, 0.159),
            cross(0.26, 0.013, 0.148, 0.147, 0.16),
            cross(0.365, 0.037, 0.20, 0.103, 0.113),
            cross(0.389, 0.042, 0.209, 0.099, 0.103),
        ],
        lambda i, j: chip if j == 0 else worn if i == 2 else red,
        False,
        0.0045,
    )
    rows = [cross(x, 0.026, 0.176, 0.047, 0.18) for x in [0.301, 0.348]]
    rings("齿销 %02d.%02d" % (j + 1, no), rows, red, False, 0.003)
    # Twin webs below the shoe follow the forward edge of the arm.
    a0 = point(j, k - 4, w * 0.44, 0.01)
    a1 = point(j, k + 3, w * 0.44, 0.01)
    a2 = qp(0.247, 0, 0.128)
    v = [a0, a1, a2, a0 - out * 0.043, a1 - out * 0.043, a2 - out * 0.043]
    mesh(
        "齿根 %02d.%02d" % (j + 1, no),
        v,
        [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)],
        red,
        False,
        0.004,
    )


for j in range(6):
    rows = []
    for k, (r, z, a, w, th) in enumerate(curve):
        rows.append(
            [
                point(j, k, dx * w, dn * th)
                for dx, dn in [
                    (-0.50, -0.38),
                    (-0.46, -0.50),
                    (0.43, -0.50),
                    (0.50, -0.39),
                    (0.50, 0.385),
                    (0.445, 0.495),
                    (0.33, 0.51),
                    (0.09, 0.554),
                    (-0.23, 0.53),
                    (-0.459, 0.48),
                    (-0.5, 0.39),
                ]
            ]
        )
    ob = rings(
        "绞刀 · 第%d条回旋刀臂" % (j + 1),
        rows,
        lambda i, k: under if i in (0, 1, 2) else red if i in (3, 4, 5) else och,
        True,
        0.0035,
    )
    ob["结构"] = "从水平底环连续过渡到中心毂"
    ob["复原依据"] = "近照前排两臂与东院两处全景，背面等分推定"
    for ii, k in enumerate([17, 26, 35, 44, 53, 63, 75], 1):
        shoe(j, k, ii)
        r, z, a, w, th = curve[k]
        v = point(j, k, -0.49 * w, 0.01)
        u = point(j, k, -0.586 * w, 0.01)
        rod(v, u, 0.021, och, 8, 0.018)
    for k in [24, 42, 59]:
        line0 = point(j, k, -0.486 * curve[k][3], -0.029)
        line1 = point(j, k, -0.29 * curve[k][3], -0.073)
        linkrod(line0, line1, 0.013, under)
    flush("刀臂 %d · 背肋与凸耳" % (j + 1), 0.0028)
# Fallen leaves resting on the flat cap, away from the moving tooth profile.
T = H
for k, c in enumerate(["bc8334", "89542c", "bd9b5b", "725231", "c7a46b"]):
    mat("台面落叶" + str(k), c, 0.86)
for _ in range(349):
    x = R(-1.8, 1.8)
    y = R(-1.509, 1.509)
    if 1.13 < hypot(x - 0.075, y - 0.022) < 1.42:
        continue
    a = R(0, tau)
    l = R(0.011, 0.044)
    j = vv(l * cos(a), l * sin(a), 0.002)
    k = vv(-j.y * 0.465, j.x * 0.465, 0.006)
    o = vv(x, y, 0.875)
    v = [o - j, o + k, o + j, o + vv(-k.x, -k.y, 0.004), o]
    build(v, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], "台面落叶" + str(random.randrange(5)))
flush("锈色台面 · 散落枯叶")
