group("174 | 西园 · 亭前枫树、地被与林下落叶")
random.seed(95598)
T = W
# Bronze-red palmate canopy, asymmetrical trunk and flat side branches at the left shoulder of the stairs.
mc15 = [
    living("师泽亭 · 枫掌 %d" % i, d, b, b, 0.34, 0.63, 31)
    for i, (d, b) in enumerate(
        [
            ("692516", "b34923"),
            ("9e321b", "e97036"),
            ("813418", "ca492b"),
            ("a7411b", "ee8c3d"),
            ("993621", "db5336"),
            ("643723", "b55b2a"),
            ("625020", "b78534"),
        ]
    )
]


def palmate(m, p, a, l, mt):
    u = xy(a)
    v = xy(a + pi / 2)
    tilt = R(-0.71, 0.45)
    rot = R(-0.47, 0.52)
    t = p + u * l * 0.11
    for j in range(-3, 4):
        z = j * 0.486
        d = (u * cos(z) + v * sin(z) + up * (tilt + rot * sin(z))) * (1 - 0.114 * abs(j)) * l
        u0 = (-u * sin(z) + v * cos(z)) * l * 0.104
        m.fill(
            [
                t,
                t + d * 0.51 - u0,
                t + d * 0.46 + up * l * 0.071,
                t + d * 0.51 + u0,
                t + d - up * l * 0.164,
            ],
            [(0, 1, 2), (0, 2, 3), (2, 1, 4), (2, 4, 3)],
            mt,
        )


leaves = []
m = Mesh13()
for j in range(7):
    cl = Mesh13()
    for k in range(15):
        a = R(0, tau)
        p = xy(a, R(0.02, 0.225), R(-0.058, 0.091))
        cl.tube([vv(0, 0, 0), p], [0.0028, 0.0013], bark14, 3)
        for i in [-1, 1]:
            palmate(cl, p, a + i * 0.61, R(0.071, 0.109), choice(mc15) if k % 4 else mc15[j])
    leaves.append(cl)


def maple15(xl, yl):
    x, y, _ = LA @ vv(xl, yl, 0)
    base = vv(x, y, val15(x, y) - 0.069)
    o = base + vv(0.022, 0.023, 1.474)
    m.tube(
        [base, base + vv(0.11, -0.08, 0.51), base + vv(0.027, -0.045, 1.197), o],
        [0.115, 0.078, 0.068, 0.06],
        bark14,
        12,
        0.21,
    )
    pts = []
    for j in range(13):
        ang = j * 2.395 + 0.454
        z = 1.18 + 0.152 * j
        w = 2.459 - 0.084 * j
        v = xy(ang, w, z)
        root = o - up * 0.46 + up * min(j * 0.15, 0.469)
        mid = root + v * 0.368 + up * 0.514 + jitter(0.162)
        tip = root + v
        br = [root, mid, root + v * 0.642 + up * 0.45 + jitter(0.127), tip]
        m.tube(br, [0.046, 0.031, 0.021, 0.008], bark14, 9, 0.17)
        for i in range(10):
            v1 = br[1].lerp(br[3], R(0.08, 0.947)) + up * 0.163
            dir0 = xy(ang + R(-1.76, 1.83), R(0.43, 1.005), R(0.074, 0.445))
            m.tube([v1, v1 + dir0 * 0.48 + up * 0.097, v1 + dir0], [0.013, 0.009, 0.003], bark14, 5)
            for k in range(8):
                p0 = v1 + dir0 * R(0.37, 1.19)
                d = xy(ang + R(-pi, pi), R(0.1, 0.39), R(-0.12, 0.24))
                m.tube([p0, p0 + d], [0.005, 0.0014], bark14, 4)
                f = R(0.61, 1.072)
                pts.append(
                    (p0 + d, (R(-0.29, 0.27), R(-0.39, 0.33), R(0, tau)), (f, f, f), randint(0, 6))
                )
    return pts


ips = maple15(-3.47, -2.57)
finish14(m, "师泽亭 · 枫树分叉主干")
obj = grow14("西园 · 亭前红枫与掌状叶", leaves, ips)
obj["树位依据"] = "下载 (3).jpg，正对台阶左侧"
# Flowering branches at the edge of the front image. The camera side of the lawn remains clear.
T = statbase
ftr = Mesh13()
pet15 = [
    living("西园 · 海棠花瓣 %d" % i, "bb6471", c, c, 0.216)
    for i, c in enumerate(["f5dadd", "fff4f0", "efc5c6"])
]
for a0, x0 in [(0, -3.638)]:
    b0 = vv(x0, -5.53, 0.086)
    ftr.tube(
        [
            b0,
            b0 + vv(0.126, 0.051, 0.87),
            b0 + vv(0.07, 0.13, 1.46),
            b0 + vv(0.341, 0.226, 2.37),
            b0 + vv(0.168, 0.24, 3.24),
        ],
        [0.124, 0.103, 0.087, 0.054, 0.023],
        bark14,
        13,
        0.1,
    )
    for j in range(12):
        a = j * 2.399
        origin = b0 + vv(0.107, 0.09, 1.08 + j * 0.143)
        delta = xy(a, R(0.91, 1.96), R(0.52, 1.572))
        mid = origin + delta * 0.438 + vv(0.214, 0.029, -0.113)
        ftr.tube([origin, mid, origin + delta], [0.048, 0.027, 0.008], bark14, 8, 0.16)
        for k in range(16):
            p = mid.lerp(origin + delta, R(0.001, 1.04))
            q = p + xy(a + R(-1.5, 1.47), R(0.181, 0.61), R(-0.135, 0.362))
            ftr.tube([p, q], [0.006, 0.002], bark14, 4)
            for n in range(9):
                blade13(ftr, q + jitter(0.103), jitter(0.71), R(0.067, 0.123), 0.031, choice(verts14))
            if k % 2 == 0:
                for l in range(4):
                    ctr = q + jitter(0.065)
                    for t in range(5):
                        d = xy(t * tau / 5, 0.026, R(-0.016, 0.014))
                        ftr.ell(ctr + d * 0.64, d, 0.0119, 0.0158, choice(pet15), 6)
finish14(ftr, "师生 · 画面左侧海棠花枝", True, statbase)
T = W
# Tufted lawn with fine clipped grass, shaded banks, low clumps in front of the stone wall.
lawn = [
    living("西园 · 草色 %d" % j, lo, hi, hi, 0.19, 0.77, 42)
    for j, (lo, hi) in enumerate(
        [
            ("43531b", "93a848"),
            ("34451a", "809542"),
            ("535924", "9aa450"),
            ("43551a", "9fb34b"),
            ("526320", "8bae44"),
        ]
    )
]
lmat = "西园 · 草皮与树荫"
pbr(lmat, "grass_ground", "57642a", 1.64, "a0c56f", 0.88)
p = M[lmat].node_tree.nodes.get("Principled BSDF")
tc = node("TexCoord", -1412, -742)
ns = noise(tc.outputs["Object"], 0.39, -1002, -853)
link(
    mult(
        p.inputs[0].links[0].from_socket, ramp(ns, "636426", "ffffda", -662, -758, 0.247, 0.675), 0.731
    ),
    p.inputs[0],
)
terr.data.materials[0] = M[lmat]
tuft = []
for i in range(6):
    m = Mesh13()
    for j in range(84):
        a = R(0, tau)
        p0 = xy(a, R(0.002, 0.157), -0.004)
        l = R(0.023, 0.078)
        for j2 in range(2):
            u = xy(a + R(-1.63, 1.63), R(0.012, 0.037), l * R(0.68, 1.21))
            v = xy(a + pi / 2, R(0.0012, 0.0028))
            m.fill(
                [p0 + v, p0 - v, p0 + u * 0.46 + v + up * 0.005, p0 + u * 0.46 - v + up * 0.005, p0 + u],
                [(0, 1, 3, 2), (2, 3, 4)],
                choice(lawn),
            )
    tuft.append(m)
sod = []
for x0, y0, w, h, ct in [
    (SX + 2.46, SY, 6.7, 6.5, 8900),
    (-86.3, 41.6, 5.51, 4.21, 1880),
    (-117.16, 33.36, 7.9, 3.29, 2570),
    (-121.42, 28.2, 6.41, 4.1, 1930),
    (-120.34, 6.43, 6.72, 3.71, 1120),
]:
    for j in range(ct):
        x = x0 + R(-w, w)
        y = y0 + R(-h, h)
        lx, ly = local15(x, y)
        if not dry(x, y, 0.27) or not free15(x, y, 0.16) or (abs(lx) < 2.66 and -5.29 < ly < 2):
            continue
        q = R(0.6, 1.26)
        sod.append(
            ((x, y, val15(x, y) - 0.004), (0, 0, R(0, tau)), (q, q, R(0.51, 1.22)), randint(0, 5))
        )
grow14("西园 · 草坪剪草与路边草层", tuft, sod)
# Ground cover seen between the trunks in the reverse panorama, on the wooded slope and along the retaining wall.
low = Mesh13()
groundlib = []
for j in range(5):
    m = Mesh13()
    for t in range(36):
        a = t * 2.399
        o = xy(a, R(0, 0.24), 0.0)
        sh0 = xy(a, R(0.03, 0.14), R(0.069, 0.19))
        m.tube([o, o + sh0], [0.003, 0.0015], bark14, 4)
        for y0 in range(6):
            blade13(
                m,
                o + sh0 * R(0.41, 1.05),
                xy(a + 2.39 * y0, 0.81, R(-0.12, 0.61)),
                R(0.063, 0.136),
                R(0.018, 0.037),
                choice(verts14[:3]),
                0.09,
            )
    groundlib.append(m)
under = []
for x0, y0, w, d, n in [
    (-126.02, 37.32, 6.27, 5.85, 1110),
    (-127.33, 27.44, 5.67, 6.3, 812),
    (-115.23, 37.61, 7.73, 4.83, 911),
    (-112.57, 30.2, 8.73, 2.15, 412),
    (-117.66, 31.32, 3.1, 2.3, 151),
    (-134.18, 24.36, 4.41, 7.31, 412),
    (-102.05, 36.65, 5.73, 2.67, 211),
    (-117, 6.61, 5.52, 2.52, 175),
    (-90.29, 39.29, 4.32, 2.1, 131),
]:
    for j in range(n):
        x = x0 + R(-w, w)
        y = y0 + R(-d, d)
        lx, ly = local15(x, y)
        if (
            not dry(x, y, 0.24)
            or not free15(x, y, 0.162)
            or (abs(lx) < (2.66 if ly < -3.45 else 1.43) and -5.3 < ly < 2.2)
            or hypot(lx, ly) < 2.84
        ):
            continue
        f = R(0.48, 1.33)
        under.append(((x, y, val15(x, y) - 0.026), (0, 0, R(0, tau)), (f, f, R(0.63, 1.47)), j % 5))
grow14("西园 · 台地到水岸的常绿地被", groundlib, under)
ochre = [
    material14("西园 · 枯叶 %d" % i, a, b, 22)
    for i, (a, b) in enumerate(
        [
            ("945c25", "c79246"),
            ("8e5123", "b78452"),
            ("734732", "945741"),
            ("7b602c", "d3a645"),
            ("67602c", "979c34"),
        ]
    )
]
drymm = Mesh13()
for j in range(940):
    x = R(-3.36, 3.16)
    y = R(-5.77, -2.01)
    X, Y, _ = LA @ vv(x, y, 0)
    if -5.14 < y < -3.754 and abs(x) < 2.5 - 0.14 * int((y + 5.14) / 0.464):
        z = 0.306 + min(2, int((y + 5.14) / 0.464)) * 0.153
    elif -3.865 < y < -3.33 and abs(x) < 1.95:
        z = 0.618
    elif -3.358 < y < -1.988 and abs(x) < 1.109:
        z = 0.779 + min(3, int((y + 3.358) / 0.345)) * 0.157
    else:
        continue
    fall.append((X, Y, z + 0.247))
for x, y, z in fall:
    a = R(0, tau)
    u = xy(a, R(0.035, 0.084), 0.002)
    v = xy(a + pi / 2, R(0.009, 0.026), 0.001)
    o = vv(x, y, z)
    drymm.fill(
        [o, o + u * 0.46 + v, o + u * 0.51 + up * 0.006, o + u * 0.49 - v, o + u],
        [(0, 2, 1), (0, 3, 2), (1, 2, 4), (2, 3, 4)],
        choice(ochre),
    )
finish14(drymm, "西园 · 阶面与路缘散落的枫叶", False)
