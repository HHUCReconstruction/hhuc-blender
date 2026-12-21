random.seed(80951)
group("162 | 师泽亭 · 六角攒尖、回纹和师泽亭匾")
rockpool = lib15(
    [("rock_moss_set_01", lambda n: True), ("rock_09", lambda n: n.endswith("LOD0"))],
    "西园 · 池岸与阶前山石",
)
fern15 = lib15([("fern_02", lambda n: True)], "西园 · 林坡蕨类")
shr15 = lib15(
    [
        ("shrub_02", lambda n: n.endswith("LOD1")),
        ("shrub_04", lambda n: n.endswith("LOD1")),
        ("shrub_03", lambda n: n.endswith("LOD1")),
    ],
    "西园 · 贴坡灌丛",
)
stonepts = []
frns = []
shrubpts = []
T = SZ
terra15 = [
    material14("师泽亭 · 釉陶 %d" % i, a, b, 6, 0.394, 0.00076)
    for i, (a, b) in enumerate(
        [
            ("61271c", "a94930"),
            ("712a22", "b3573e"),
            ("772820", "ad503b"),
            ("78372a", "be674d"),
            ("692b23", "a24a38"),
        ]
    )
]
deep15 = material14("师泽亭 · 瓦口阴缝", "2a1513", "4f211b", 6)
cedar = material14("师泽亭 · 隔扇包边", "271918", "693527", 7, 0.53)
slit = material14("西园 · 踏步磨边", "757672", "b6b5af", 42)
red14 = "师泽亭 · 旧漆与裸木"
p = shade(red14, "79221c", "b94536", 0.484, 3.13, 0.00075)
og = node("TexCoord", -1714, 316).outputs["Object"]
wear = noise(og, 4.32, -1208, 676, 6)
mask = ramp(wear, "030303", "e9e9e9", -868, 651, 0.672, 0.72)
q = node("MixRGB", -125, 537)
link(mask, q.inputs[0])
link(p.inputs[0].links[0].from_socket, q.inputs[1])
q.inputs[2].default_value = rgb("aaa18d")
link(q.outputs[0], p.inputs[0])
component("west_garden/pavilion_frame")
for j in range(3):
    y = -4.91 + 0.464 * j
    w = 4.996 - 0.27 * j
    z = 0.276 + j * 0.153
    box(0, y, 0.058, w, 0.471, z - 0.068, gran2)
    for i in range(15):
        box((i - 7) * w / 15, y - 0.232, z - 0.144, w / 15 - 0.004, 0.018, 0.138, choice(greys))
        box((i - 7) * w / 15, y, z - 0.01, w / 15 - 0.004, 0.462, 0.035, choice(greys))
    box(0, y - 0.229, z + 0.025, w, 0.028, 0.003, slit)
box(0, -3.593, 0.076, 3.907, 0.551, 0.527, gran2)
for j in range(13):
    box((j - 6) * 0.3, -3.593, 0.598, 0.296, 0.543, 0.016, choice(greys))
for j in range(4):
    y = -3.177 + 0.345 * j
    z = 0.773 + 0.157 * j
    box(0, y, 0.071, 2.231, 0.354, z - 0.083, gran2)
    box(0, y, z - 0.045, 2.252, 0.373, 0.045, gran)
    for k in range(3):
        box(0, y - 0.157 + k * 0.015, z, 2.16, 0.005, 0.0013, slit)
for j in range(2):
    box(0, 2.143 + 0.335 * j, 0.072, 2.245, 0.378, 1.05 - 0.153 * j, gran)
# Stone joints, footings, post caps, bracket blocks and the hanging fretwork
component("west_garden/pavilion_brackets")
for k in range(6):
    T = SZ @ pose(0, 0, 0, k * pi / 3)
    for j in range(5):
        r = 2.677 + j * 0.089
        box(0, -1.849, 3.909 + j * 0.053, 2.177, 0.19 + 0.027 * (j % 2), 0.021, cedar)
    for i in [-1, 1]:
        x = i * 1.053
        for j, (w, z, d, h) in enumerate(
            [
                (0.278, 4.073, 0.362, 0.114),
                (0.215, 4.181, 0.528, 0.104),
                (0.341, 4.269, 0.604, 0.11),
                (0.188, 4.357, 0.79, 0.124),
            ]
        ):
            box(x, -1.958 - 0.049 * j, z, w, d, h, cedar)
            box(x, -1.973 - 0.049 * j - d * 0.5, z + 0.012, w * 0.764, 0.039, h * 0.612, beam)
        for v in [0, 1, 2]:
            thick(
                (x - i * 0.14, -1.91 - v * 0.14, 4.139 + v * 0.104),
                (x + i * 0.03, -2.08 - v * 0.14, 4.303 + v * 0.126),
                0.082,
                0.094,
                cedar,
            )
    for dz, r, w in [
        (1.232, 0.216, 0.028),
        (1.287, 0.193, 0.027),
        (1.332, 0.168, 0.022),
        (3.827, 0.173, 0.035),
        (4.002, 0.181, 0.038),
    ]:
        cyl(1.068, -1.8498, dz, r, w, slit if dz < 2 else beam, 42)
    for r in [1.1, 1.74, 2.21]:
        box(0, -r, 1.244, 2 * r / sqrt(3), 0.005, 0.0015, gran2)
    thick((0, 0, 1.245), (1.161, -2.011, 1.245), 0.006, 0.0017, gran2)
    box(0, -2.204, 4.397, 2.641, 0.124, 0.154, beam)
flush("师泽亭 · 雀替、斗口与柱石收边", 0.003)


def roofpt(a, t, z=0):
    r = t * 2.69
    return vv(
        a * r / sqrt(3), -r, 4.651 + 1.464 * (1 - t) ** 2.47 + 0.677 * abs(a) ** 3.98 * t**3.29 + z
    )


def rpath(a, t, z):
    return roofpt(a, t, z)


for k in range(6):
    T = SZ @ pose(0, 0, 0, k * pi / 3)
    for j in range(16):
        u = -1 + j / 8
        v = u + 0.125
        for it in range(15):
            a = 0.019 + it * 0.981 / 15
            b = 0.019 + (it + 1) * 0.981 / 15
            pts = [roofpt(t, q, -0.023) for t, q in [(u, a), (u, b), (v, b), (v, a)]]
            build([pt - up * 0.132 for pt in pts], [(0, 3, 2, 1)], beam)
            mt = choice(terra15)
            m0 = choice(terra15)
            for l in range(5):
                l0 = l / 5
                l1 = (l + 1) / 5

                def tp(x, y, h):
                    return roofpt(u + x * 0.125, y, -0.014 - 0.032 * sin(x * pi) * y + h)

                build(
                    [tp(l0, a, -0.006), tp(l0, b, 0.007), tp(l1, b, 0.007), tp(l1, a, -0.006)],
                    [(0, 1, 2, 3)],
                    mt,
                )
                build(
                    [tp(l0, b, 0.007), tp(l0, b, -0.012), tp(l1, b, -0.012), tp(l1, b, 0.007)],
                    [(0, 1, 2, 3)],
                    deep15,
                )
            if j:
                rod(
                    roofpt(u, a, -0.001),
                    roofpt(u, b, 0.006),
                    0.014 + 0.041 * a,
                    m0,
                    12,
                    0.018 + 0.044 * b,
                )
                rod(
                    roofpt(u, b, 0.005),
                    roofpt(u, b - 0.01, 0.005),
                    0.022 + 0.042 * b,
                    m0,
                    12,
                    0.019 + 0.042 * b,
                )
            thick(roofpt(u, a, -0.166), roofpt(u, b, -0.166), 0.069, 0.085, beam)
            if it == 14:
                build(pts[1:3] + [q - up * 0.144 for q in pts[2:0:-1]], [(0, 1, 2, 3)], beam)
                thick(roofpt(u, 1, -0.18), roofpt(v, 1, -0.18), 0.089, 0.117, cedar)
                tip = roofpt(u, 1)
                rod(tip, tip + vv(0, -0.059, 0), 0.075, m0, 28)
                for rad, off, mt1 in [
                    (0.062, 0.062, deep15),
                    (0.058, 0.064, m0),
                    (0.051, 0.066, deep15),
                    (0.015, 0.073, m0),
                ]:
                    rod(tip + vv(0, -off + 0.007, 0), tip + vv(0, -off, 0), rad, mt1, 24)
                for l in range(8):
                    a = tau * l / 8
                    pt = tip + vv(0.017 * cos(a), -0.069, 0.017 * sin(a))
                    rod(pt, pt + vv(0.03 * cos(a), -0.004, 0.03 * sin(a)), 0.0087, m0, 7, 0.0048)
                q1 = roofpt((u + v) / 2, 1, -0.05)
                build(
                    [
                        tip + vv(0.019, -0.029, -0.02),
                        roofpt(v, 1) + vv(-0.019, -0.029, -0.02),
                        q1 + vv(0.036, -0.054, -0.052),
                        q1 + vv(0, -0.061, -0.084),
                        q1 + vv(-0.036, -0.054, -0.052),
                    ],
                    [(0, 1, 2, 3, 4)],
                    mt,
                )
    for j in range(36):
        a = 0.014 + 0.986 * j / 36
        b = a + 0.986 / 36
        rt = 0.087 + 0.033 * b
        rod(roofpt(1, a, 0.049), roofpt(1, b, 0.049), rt, choice(terra15), 16, rt + 0.002)
        rod(roofpt(1, a, -0.117), roofpt(1, b, -0.117), 0.131, beam, 14)
        rod(roofpt(1, a, 0.145), roofpt(1, b, 0.145), 0.022 + 0.026 * a, terra15[2], 12)
    e = roofpt(1, 1, 0.074)
    for j in range(10):

        def horn(t):
            return e + vv(0.17 * t, -0.264 * t, 0.19 * t + 0.253 * t * t)

        rod(horn(j / 10), horn((j + 1) / 10), 0.126 - 0.009 * j, terra15[1], 16, 0.117 - 0.009 * j)
flush("师泽亭 · 仰瓦、筒瓦、勾头与滴水")
T = SZ
component("west_garden/pavilion_finial")
for i in [-1, 1]:
    for j in range(7):
        xl = i * (1.52 + j * 0.159 + R(-0.08, 0.1))
        yl = -1.938 - j * 0.402
        X, Y, _ = LA @ vv(xl, yl, 0)
        h = R(0.36, 0.688)
        w = R(0.38, 0.614)
        if j == 4:
            h = 1.02
            w = 0.48
        spr(stonepts, rockpool, X, Y, val15(X, Y) - h * 0.27, w, R(0.412, 0.634), h, None, 0.146)
for j in range(6):
    T = SZ @ pose(0, 0, 0, j * pi / 3)
    rod((0, 0, 5.81), (1.261, -2.19, 4.57), 0.104, cedar, 12, 0.084)
flush("师泽亭 · 亭内六根角梁")
T = W
