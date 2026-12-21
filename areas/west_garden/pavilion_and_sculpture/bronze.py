group("170 | 西园 · 师生与飞鸟圆雕")
mm15 = 0.0051


def P15(x, z, y=0):
    return vv((x - 247) * mm15, y * mm15, 0.119 + (584 - z) * mm15)


def stoneMat(n, low, hi, amp, wear):
    p = shade(n, low, hi, 0.722, 8, 0.00146)
    p.inputs["Subsurface Weight"].default_value = 0.035
    p.inputs["Subsurface Radius"].default_value = (0.024, 0.026, 0.021)
    coord = node("TexCoord", -1530, 0)
    og = coord.outputs["Object"]
    im = node("TexImage", -874, 630)
    im.image = bpy.data.images.load(str(D / "refs/marble.jpg"), check_existing=True)
    im.extension = "EXTEND"
    link(coord.outputs["UV"], im.inputs[0])
    aa = node("Attribute", -763, 876)
    aa.attribute_name = "可见石面"
    fac = node("Math", -444, 774)
    fac.operation = "MULTIPLY"
    link(aa.outputs["Fac"], fac.inputs[0])
    fac.inputs[1].default_value = amp
    col = p.inputs[0].links[0].from_socket
    mix = node("MixRGB", -8, 418)
    link(fac.outputs[0], mix.inputs[0])
    link(col, mix.inputs[1])
    link(im.outputs[0], mix.inputs[2])
    link(mix.outputs[0], p.inputs[0])
    nm = p.inputs["Normal"].links[0].from_socket
    scale = node("VectorMath", -1345, -336)
    scale.operation = "MULTIPLY"
    scale.inputs[1].default_value = (1.46, 1.25, 2.2)
    link(og, scale.inputs[0])
    car = noise(scale.outputs[0], 21, -900, -665, 3)
    nm = bump(p, car, wear, 0.64, nm)
    h = node("MixRGB", -400, -900)
    link(fac.outputs[0], h.inputs[0])
    h.inputs[1].default_value = (0.5, 0.5, 0.5, 1)
    link(im.outputs[0], h.inputs[2])
    bump(p, h.outputs[0], 0.005, 0.66, nm)
    return n


statmt = stoneMat("师生 · 老白石与原照凿痕", "bfc2bc", "eaeae3", 0.83, 0.0038)
basemt = stoneMat("师生 · 石座錾凿痕", "969a91", "ddded5", 0.86, 0.016)


def proj15(o, back=False):
    me = o.data
    me.update()
    n = len(me.vertices)
    co = np.empty((n, 3), "f")
    ns = np.empty_like(co)
    me.vertices.foreach_get("co", co.ravel())
    me.vertices.foreach_get("normal", ns.ravel())
    uv = np.column_stack(((co[:, 0] / mm15 + 247) / 440, 1 - (584 - (co[:, 2] - 0.119) / mm15) / 620))
    ids = np.empty(len(me.loops), "i")
    me.loops.foreach_get("vertex_index", ids)
    me.uv_layers.new(name="实拍 · 正面").data.foreach_set("uv", uv[ids].astype("f").ravel())
    f = np.clip(-ns[:, 1] * 1.55 + 0.07, 0, 1) * np.clip((0.099 - co[:, 1]) / 0.104, 0, 1)
    me.attributes.new("可见石面", "FLOAT", "POINT").data.foreach_set("value", f.astype("f"))
    me.update()


def rows15(arr, n, mt=None):
    ff = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j)
        for k in range(len(arr) - 1)
        for j in range(n)
    ]
    fig.fill(
        [q for a in arr for q in a],
        ff + [tuple(range(n))[::-1], tuple(range((len(arr) - 1) * n, len(arr) * n))],
        mt or statmt,
    )


def body15(seq, f=0.035, phase=0, por=1, n=44):
    rows = []
    for x, z, w, d, y in series(seq, 4):
        pts = []
        for j in range(n):
            a = tau * j / n
            k = a + 0.14 * sin(0.032 * z + phase) + 0.00068 * z
            u = 1 + f * (
                0.5 * sin(k * 7 + phase)
                + 0.44 * sin(4 * k - 0.045 * z + phase)
                + 0.33 * sin(13 * k + phase + 0.012 * z)
                + 0.28 * cos(a * 3 + z * 0.07)
            )

            def sig(t):
                return math.copysign(abs(t) ** por, t)

            pts.append(
                P15(x + w * sig(cos(a)) * u, z + 0.7 * sin(3 * a + 0.037 * z), y + d * sig(sin(a)) * u)
            )
        rows.append(pts)
    rows15(rows, n)


def line15(seq, rad, samp=3, n=12, mt=None):
    a = series([[*p, r] for p, r in zip(seq, rad)], samp)
    ps = [P15(*v[:3]) for v in a]
    rads = [float(v[3] * mm15) for v in a]
    axis = None
    ar = []
    for j, (p, r) in enumerate(zip(ps, rads)):
        v = (ps[min(j + 1, len(ps) - 1)] - ps[max(j - 1, 0)]).normalized()
        if axis == None:
            axis = v.orthogonal().normalized()
        ax = v.cross(axis).normalized()
        axis = ax.cross(v).normalized()
        ar.append([p + r * (cos(k * tau / n) * axis + sin(k * tau / n) * ax) for k in range(n)])
    rows15(ar, n, mt)


def ball15(x, z, y, w, h, d=None):
    body15(
        [
            (x, z + h * cos(t), w * max(0.025, sin(t)), (d or w) * max(0.025, sin(t)), y)
            for t in np.linspace(0, pi, 7)
        ],
        0,
        0,
        1,
        18,
    )


def unite15(name, fig, sz, sm):
    o = finish14(fig, name, True, statbase)
    me = o.data
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    me.remesh_voxel_size = sz
    bpy.ops.object.voxel_remesh()
    o.select_set(False)
    me = o.data
    if not me.materials:
        me.materials.append(M[statmt])
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), dtype=bool))
    md = o.modifiers.new("磨圆刻面", "SMOOTH")
    md.factor = 0.61
    md.iterations = sm
    bpy.ops.object.modifier_apply(modifier=md.name)
    me = o.data
    co = np.empty(len(me.vertices) * 3, "f")
    ns = np.empty_like(co)
    me.vertices.foreach_get("co", co)
    me.vertices.foreach_get("normal", ns)
    co = co.reshape(-1, 3)
    ns = ns.reshape(-1, 3)
    x, y, z = co.T
    fr = (
        0.42 * np.sin(96 * x + 68 * z + np.sin(154 * y))
        + 0.54 * np.sin(132 * x - 117 * z + 75 * y + np.sin(66 * z))
        + 0.32 * np.sin(340 * x - 176 * z + 250 * y)
    ) * 0.00185
    co += ns * (fr * np.where(z > 2.24, 0.49, 1))[:, None]
    me.vertices.foreach_set("co", co.ravel())
    me.update()
    proj15(o)
    print(name, len(me.vertices), flush=True)
    return o


fig = Mesh13()
# Trousers follow four separate load-bearing legs. The coat hems and creases differ front to back.
for i, (x, a, dep, q0) in enumerate(
    [(166, 155, -5, -1), (207, 203, 13, 1), (286, 307, 10, -1), (324, 341, -4, 0.52)]
):
    senior = i >= 2
    w = 18 if not senior else 19.6
    hz = 291 if senior else 274
    body15(
        [
            (a, 526, w - 2, 18, dep),
            (a, 514, w, 19, dep),
            (a - 1, 508, w + 2, 20, dep - 1),
            (a + 1, 500, w, 19, dep),
            (a + (x - a) * 0.23, 459, w - 0.9, 17.4, dep + 2),
            (a + (x - a) * 0.54, 404, w + 0.4, 20, dep - 3),
            (a + (x - a) * 0.67, 388, w + 1, 21, dep - 4),
            (a + (x - a) * 0.79, 372, w + 0.6, 21, dep - 4),
            (x, 327, w + 3.8, 24, dep),
            (x, hz, 23.4, 27, dep),
            (x, hz - 12, 24, 25, dep),
        ],
        0.052,
        i * 3,
        0.91,
    )
    body15(
        [
            (a + q0 * 9, 534, 25, 34, dep - 11),
            (a + q0 * 10, 531, 26.6, 35.6, dep - 11),
            (a + q0 * 10, 525, 26, 35, dep - 11),
            (a + q0 * 8, 521, 21, 28, dep - 8),
            (a + q0 * 3, 512, 15, 20, dep),
            (a, 503, 14, 18, dep),
        ],
        0.02,
        i,
        0.69,
    )
    line15(
        [
            (a - 4, 503, dep - 17),
            (a - 5, 450, dep - 16),
            (0.5 * (x + a) - 4, 393, dep - 23),
            (x - 4, 333, dep - 21),
            (x - 5, hz + 11, dep - 23),
        ],
        [1.5, 2.1, 2.2, 1.6, 0.4],
    )
    for r in range(3):
        line15(
            [
                (a - 13, 513 + r * 3, dep - 14 - r * 3),
                (a + q0 * 4, 513 + r * 3, dep - 22 - r * 3),
                (a + 12, 515 + r * 3, dep - 16 - r * 3),
            ],
            [0.42, 1.1, 0.52],
        )
body15(
    [(188, 320, 35, 22, 5), (188, 308, 44, 29, 4), (189, 284, 44, 28, 4), (188, 261, 41, 30, 4)],
    0.041,
    1,
)
body15(
    [
        (188, 278, 49, 34, 2),
        (189, 273, 52, 35, 2),
        (189, 261, 51, 32, 2),
        (187, 238, 49, 31, 2),
        (185, 208, 50, 33, 2),
        (184, 186, 54, 35, 2),
        (183, 161, 54, 32, 3),
        (183, 144, 32, 24, 2),
        (196, 135, 20, 21, 2),
    ],
    0.054,
    3,
    0.87,
)
body15(
    [(311, 328, 37, 25, 2), (307, 312, 42, 27, 3), (305, 281, 42, 30, 5), (302, 260, 39, 27, 4)],
    0.033,
    2,
)
body15(
    [
        (308, 282, 43, 31, 3),
        (308, 273, 45, 31, 3),
        (305, 260, 44, 29, 3),
        (302, 226, 47, 31, 4),
        (300, 201, 49, 33, 5),
        (299, 182, 49, 28, 6),
        (297, 169, 36, 24, 6),
        (292, 158, 20, 19, 6),
    ],
    0.043,
    2,
    0.93,
)
# Raised right arm with the open short sleeve and four separate fingertips
body15(
    [
        (134, 183, 23, 23, 1),
        (135, 174, 26, 25, 1),
        (136, 152, 25, 25, 1),
        (133, 136, 17, 22, 1),
        (129, 128, 9, 14, 1),
    ],
    0.054,
    2,
)
line15(
    [
        (155, 163, 1),
        (128, 152, -3),
        (111, 130, -11),
        (102, 119, -16),
        (93, 101, -19),
        (86, 82, -23),
        (84, 75, -24),
    ],
    [23, 19, 14.6, 12.8, 10.1, 6.8, 7],
    5,
    24,
)
line15([(85, 79, -24), (82, 71, -25), (79, 62, -25), (78, 56, -25)], [5.9, 7.8, 7.7, 5.9])
for x, z, de in [(197, 151, -3), (289, 171, 1)]:
    for k in [-1, 1]:
        vs = [
            P15(x + k * u, z + v, de + w)
            for u, v, w in [(1, 10, -30.5), (17, -13, -20), (22, 10, -28), (16, 8, -30), (6, 8, -31)]
        ]
        fig.fill(
            vs + [v + vv(0, 0.05, 0) for v in vs],
            [(0, 1, 4), (4, 1, 3), (3, 1, 2), (5, 9, 6), (9, 8, 6), (8, 7, 6)]
            + [(i, (i + 1) % 5, (i + 1) % 5 + 5, i + 5) for i in range(5)],
            statmt,
        )
for j, (bx, bz, ex, ez) in enumerate(
    [(73, 61, 72, 49), (76, 57, 76, 45), (80, 57, 80, 43), (84, 62, 84, 49), (86, 72, 93, 65)]
):
    y = -29 + j * 2
    line15([(bx, bz, y), ((ex + bx) * 0.5 - 1, (ez + bz) * 0.5, y - 1), (ex, ez, y)], [2.62, 2.22, 1.43])
# Three forearms meet at the supporting grip. Forward hand rests on the cane.
line15(
    [(218, 187, 7), (232, 196, 10), (233, 221, 8), (228, 243, 1), (229, 257, -17), (237, 268, -34)],
    [21, 18, 15, 13, 11, 9],
    5,
    20,
)
line15(
    [(264, 194, 3), (251, 222, -2), (242, 249, -9), (234, 268, -12), (222, 288, -21), (211, 304, -34)],
    [17.5, 16, 16.4, 16, 14, 10],
    5,
    22,
)
line15([(211, 300, -34), (207, 311, -39)], [12, 10.5])
line15([(211, 308, -38), (204, 315, -43), (202, 324, -46)], [8.3, 8.9, 6.7])
for i in range(4):
    line15(
        [
            (197 + i * 3.6, 317, -46),
            (195 + i * 3.7, 323 + i * 0.3, -51),
            (196 + i * 3.75, 331 - i * 0.75, -49),
        ],
        [2.7, 2.1, 1.2],
    )
line15([(211, 314, -47), (213, 317, -52), (211, 325, -52)], [3.4, 3.5, 1.7])
ball15(244, 267, -31, 10, 12, 7)
for j in range(4):
    line15(
        [
            (246, 261 + j * 5, -33),
            (236 - j * 0.6, 258 + j * 5, -38),
            (223 - j * 0.9, 256 + j * 5, -33),
            (220 - j * 0.55, 257 + j * 5, -28),
        ],
        [3, 2.54, 2.13, 1.43],
        3,
        10,
    )
line15([(249, 267, -27), (251, 258, -30), (245, 253, -32)], [4.1, 3.2, 1.7])
# Professor's free arm, palm and long folded jacket
line15(
    [
        (331, 188, 4),
        (349, 197, 3),
        (367, 216, 1),
        (382, 233, -4),
        (373, 243, -14),
        (351, 251, -24),
        (324, 268, -33),
    ],
    [18, 17.8, 16.6, 16.4, 15, 13, 10],
    4,
    22,
)
line15([(332, 263, -32), (323, 271, -35), (314, 276, -37)], [11, 10, 8])
for j in range(4):
    line15(
        [
            (318, 271 + j * 3.4, -38),
            (311, 276 + j * 2.8, -42),
            (302 - j, 278 + j * 2.4, -40),
            (299 - j, 277 + j * 2.4, -37),
        ],
        [2.4, 2.1, 1.64, 0.86],
    )
line15([(321, 271, -40), (318, 267, -44), (311, 266, -43)], [3.6, 3.1, 1.5])
body15(
    [
        (376, 407, 19, 13, 3),
        (376, 398, 23, 19, 3),
        (371, 366, 23, 21, 2),
        (366, 331, 23, 21, 1),
        (363, 297, 22, 22, -4),
        (361, 267, 20, 24, -11),
        (364, 247, 18, 27, -13),
        (370, 235, 16, 19, -10),
        (376, 230, 8, 11, -9),
    ],
    0.092,
    1,
    0.79,
)
body15(
    [
        (371, 359, 12, 12, -22),
        (371, 353, 16, 14, -21),
        (369, 317, 14, 15, -24),
        (365, 289, 16, 14, -26),
        (359, 261, 18, 14, -30),
        (358, 244, 12, 12, -27),
        (364, 239, 10, 11, -22),
    ],
    0.076,
    5,
    0.8,
)
for j in range(4):
    line15(
        [
            (345 + j * 7, 247 - j * 2, -34),
            (354 + j * 6, 261, -41 + j * 1.9),
            (360 + j * 6, 281, -38 + j * 1.7),
            (361 + j * 6, 319, -36 + j * 1.2),
            (364 + j * 5, 354, -30 + j),
        ],
        [2, 4, 3.4, 2.9, 1],
    )
for x, z, y, sl in [(197, 151, -3, 1), (289, 171, 1, -1)]:
    for k in [-1, 1]:
        line15(
            [
                (x + k * 14, z - 20, y - 5),
                (x + k * 21, z - 9, y - 16),
                (x + k * 20, z + 3, y - 25),
                (x + k * 22, z + 11, y - 28),
                (x + k * 8, z + 6, y - 28),
                (x, z + 10, y - 30),
            ],
            [3.5, 4.2, 3.3, 1.62, 1.38, 1.15],
        )
    line15(
        [
            (x, z + 7, y - 29),
            (x + sl * 2, z + 45, y - 32),
            (x + sl * 3, z + 75, y - 30),
            (x + sl * 4, 273, y - 28),
        ],
        [2.43, 1.9, 1.7, 1],
    )
    for j in range(4):
        ball15(x + sl * (2 + j * 0.54), z + 18 + 23 * j, y - 33.8, 1.89, 1.9, 1.26)
for j in range(0):
    line15([(153, 181 + j * 9, -23), (171, 191 + j * 8, -31), (180, 199 + j * 6, -31)], [1.1, 2.8, 1])
for j in range(0):
    line15(
        [(268, 224 + j * 17, -16), (277, 231 + j * 16, -23), (295, 234 + j * 16, -26)], [0.4, 2.1, 1.05]
    )
for j in range(5):
    line15([(278 + j * 5, 274, -23), (278 + j * 5, 294, -24), (281 + j * 5, 325, -24)], [2.2, 3.55, 2.4])
line15([(311, 228, -26), (326, 227, -25), (337, 224, -19)], [1.4, 2.32, 1.1])
