# North lawn | survey from IMG_2399 and three lateral views of the same clipped plants
group("36 | 西北草坪 · 造型树")
TOP = W @ pose(-43.72, 37.65, 0, pi)
T = TOP
# Restore the open lawn and move the aerial markers into the boundary layer.
for o in list(s.objects):
    if o.type != "MESH" or not o.name.startswith(("树冠 ", "复冠 ·", "为学 · ", "为学 · 绿篱")):
        continue
    x, y, z = TOP.inverted() @ o.location
    if -16.75 < x < 15.72 and -20.2 < y < 18.01 and z < 0.32:
        if o.name.startswith("树冠 "):
            if y < -9:
                continue
            o.location = TOP @ Vector((x, 9.63 + R(-0.5, 1.34), z))
            fac = min(0.69, 5.25 / (o.scale.z * (19.47 if o.data == plants["jacaranda"][0] else 4.56)))
            o.scale.z *= fac
            o.scale.x *= 0.51
            o.scale.y *= 0.51
        else:
            bpy.data.objects.remove(o, do_unlink=True)
random.seed(8482)
rng = np.random.default_rng(202308)
# Close foliage is an opaque dark core with geometric sprays on the entire measured curved envelope.
for q, (a, b) in enumerate(
    [
        ("122817", "4c6a2b"),
        ("1a3213", "59742f"),
        ("172c19", "40593b"),
        ("191618", "543638"),
        ("202e18", "596533"),
    ]
):
    key = "修剪叶丛 · " + str(q)
    p = mat(key, a, 0.84)
    v = node("TexCoord", -1500, -330).outputs["Object"]
    u = noise(v, 16, -1250, -122, 5)
    f = noise(v, 62, -1090, -657, 4)
    a1 = ramp(u, a, b, -708, 330, 0.29, 0.76)
    link(mult(a1, ramp(f, "655d4b", "ffffe3", -557, -256, 0.21, 0.72), 0.54), p.inputs[0])
    bump(p, f, 0.024, 0.77)
for j, c in enumerate(
    [
        "2a461c",
        "406225",
        "345125",
        "557732",
        "647c3c",
        "4f632b",
        "253b23",
        "48613b",
        "262f17",
        "553b32",
        "452632",
        "58313a",
        "683b40",
        "30241c",
        "817343",
        "3a4a22",
    ]
):
    mat("细梢 %02d" % j, c, 0.79)


def meshfast(n, v, faces, mats, ids=None, smooth=False):
    me = bpy.data.meshes.new(n)
    me.from_pydata(
        np.asarray(v, dtype="f").reshape(-1, 3).tolist(), [], np.asarray(faces, dtype="i").tolist()
    )
    for m in mats:
        me.materials.append(M[m])
    if ids is not None:
        me.polygons.foreach_set("material_index", np.array(ids, dtype="i").ravel())
    if smooth:
        me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), dtype="bool"))
    me.update()
    o = bpy.data.objects.new(n, me)
    collection.objects.link(o)
    o.matrix_world = T
    return o


def norm(x):
    return x / np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), 1e-8)


def soften(ctrl):
    p = np.asarray(ctrl, float)
    p = np.vstack((p[0], p, p[-1]))
    arr = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1 : i + 3]
        nn = max(4, int(np.linalg.norm(c[:3] - b[:3]) / 0.055))
        t = np.arange(nn)[:, None] / nn
        arr.append(
            0.5
            * (
                (2 * b)
                + (-a + c) * t
                + (2 * a - 5 * b + 4 * c - d) * t * t
                + (-a + 3 * b - 3 * c + d) * t**3
            )
        )
    return np.vstack(arr + [p[-1]])


def crown(n, ctrl, variant=0, expo=1, card=86, rate=270, rough=0.026, tilt=False):
    p = soften(ctrl)
    count = len(p)
    c = p[:, :3]
    fwd = norm(np.gradient(c, axis=0))
    lat = norm(np.cross(fwd, np.array([0.0, 1.0, 0.0])))
    other = norm(np.cross(lat, fwd))
    a = np.arange(card) * tau / card

    def shaped(x):
        return np.sign(x) * np.abs(x) ** expo

    h = np.maximum(0.009, p[:, 3, None, None])
    w = np.maximum(0.009, p[:, 4, None, None])
    v = (
        c[:, None, :]
        + lat[:, None, :] * h * shaped(np.cos(a))[None, :, None]
        + other[:, None, :] * w * shaped(np.sin(a))[None, :, None]
    )
    uo = norm(np.cross(np.gradient(v, axis=0), np.roll(v, -1, axis=1) - np.roll(v, 1, axis=1)))
    sd = np.sign(np.sum((v - c[:, None, :]) * uo, axis=-1, keepdims=True))
    uo = uo * sd
    noise0 = rough * (
        0.47 * np.sin(v[:, :, 0] * 7.81 + v[:, :, 1] * 6.59) * np.cos(v[:, :, 2] * 7.71)
        + 0.45 * np.sin(v[:, :, 0] * 15.15 + v[:, :, 2] * 14.521) * np.cos(v[:, :, 1] * 16.7)
        + rng.uniform(-0.49, 0.49, (count, card))
    )
    v += uo * noise0[:, :, None]
    ind = np.arange((count - 1) * card)
    nx = ind + 1 - (ind % card == card - 1) * card
    quads = np.stack((ind, nx, nx + card, ind + card), axis=1)
    vv = v.reshape(-1, 3)
    nn = uo.reshape(-1, 3)
    if (np.cross(vv[1] - vv[0], vv[card] - vv[0]) @ nn[0]) < 0:
        quads = quads[:, ::-1]
    meshfast(n + " · 冠形", vv, quads, ["修剪叶丛 · " + str(variant)], smooth=True)
    tri = vv[quads]
    xa = tri[:, 1] - tri[:, 0]
    xb = tri[:, 3] - tri[:, 0]
    ar = np.linalg.norm(np.cross(xa, xb), axis=-1)
    ar /= np.maximum(1.0, ar / 0.021)
    nleaf = round(ar.sum() * rate)
    sel = rng.choice(len(ar), size=nleaf, p=ar / ar.sum())
    t1 = rng.random((nleaf, 1))
    t2 = rng.random((nleaf, 1))
    pt = tri[sel, 0] + xa[sel] * t1 + xb[sel] * t2
    no = nn[quads[sel, 0]]
    side = norm(np.cross(no, rng.normal(size=no.shape)))
    up = norm(np.cross(side, no))
    rr = rng.uniform(0.025, 0.064, (nleaf, 1)) * (1.55 if tilt else 1)
    pt -= no * 0.014
    piece = pt + no * rr + np.array([0, 0, 0.64 if tilt else 0.24]) * rr
    verts1 = np.stack(
        (
            pt - side * rr * 0.4,
            pt + side * rr * 0.44,
            piece + side * rr * 0.26,
            piece + up * rr * 0.58,
            pt - up * rr * 0.48,
            pt + up * rr * 0.35,
            piece - up * rr * 0.23 + side * rr * 0.51,
        ),
        axis=1,
    ).reshape(-1, 3)
    polys = (
        np.arange(nleaf)[:, None, None] * 7 + np.array([[0, 1, 2], [1, 0, 3], [4, 5, 6]])[None, :, :]
    ).reshape(-1, 3)
    opts = [
        [0, 1, 2, 3, 4, 5],
        [1, 2, 3, 4, 4, 5],
        [0, 2, 6, 7, 8],
        [9, 10, 11, 12, 13],
        [2, 5, 7, 8, 14, 15],
    ][variant]
    meshfast(
        n + " · 修剪细梢",
        verts1,
        polys,
        ["细梢 %02d" % idx for idx in opts],
        np.repeat(rng.integers(0, len(opts), nleaf), 3),
    )


# Interior garden visible through the colonnade. Separate the nearby stone garden from the clipped plants.
group("30 | 为学楼 · 中庭圆角花池与置石")
T = W
saved = random.getstate()
random.seed(28036)
for x, y, h, w in [
    (-2.51, -0.098, 1.526, 0.731),
    (1.916, -0.822, 1.29, 0.621),
    (1.516, 0.655, 1.076, 0.51),
]:
    cyl(x, y, 0.337, 0.051, 0.601, "树身 | 悬铃木", 8)
    crown(
        "中庭 · 紫叶球",
        [
            (x, y, 0.647, 0.054, 0.064),
            (x, y, 0.782, w * 0.7, w * 0.75),
            (x, y, 0.808 + 0.36 * h, w, w * 0.944),
            (x + 0.017, y, 0.6 + 0.77 * h, 0.57 * w, 0.6 * w),
            (x + 0.024, y, 0.573 + 0.841 * h, 0.058, 0.06),
        ],
        3,
        0.942,
        65,
        627,
        0.065,
    )
for sx, sy in [
    (-3.159, -1.338),
    (-2.867, 1.357),
    (-0.983, 1.771),
    (1.936, -1.64),
    (3.076, -0.833),
    (0.499, -1.58),
]:
    for j in range(11):
        a = R(0, tau)
        r = R(0.12, 0.549)
        ht = R(0.84, 1.926)
        pt = Vector((sx + R(-0.061, 0.059), sy + R(-0.068, 0.074), 0.367))
        for i in range(4):
            end = pt + Vector(
                (cos(a) * r / 4 + R(-0.063, 0.064), sin(a) * r / 4 + R(-0.061, 0.062), ht / 4)
            )
            rod(pt, end, 0.0126 - 0.0019 * i, "树身 | 悬铃木", 6)
            for _ in range(5):
                root = pt.lerp(end, R(0.15, 1))
                az = R(0, tau)
                u = Vector((cos(az), sin(az), R(-0.35, 0.75))) * R(0.059, 0.148)
                v = Vector((-sin(az), cos(az), R(-0.32, 0.36))) * R(0.018, 0.041)
                build(
                    [
                        root,
                        root + u * 0.42 - v,
                        root + 0.57 * u + Vector((0, 0, 0.008)),
                        root + 0.618 * u + v,
                        root + u,
                    ],
                    [(0, 1, 2), (0, 2, 3), (1, 4, 2), (3, 2, 4)],
                    "细梢 %02d" % choice([0, 2, 6, 7, 8, 15]),
                )
            pt = end
        if j % 3:
            continue
        for level in range(3):
            for k in range(6):
                az = a + k * pi / 3 + level * 0.488
                u = Vector((cos(az), sin(az), 0.55 + level * 0.31)) * (0.031 - level * 0.006)
                v = Vector((-sin(az), cos(az), 0)) * 0.025
                build(
                    [pt, pt + u - v, pt + 0.76 * u + Vector((0, 0, 0.018)), pt + u + v, pt + 1.67 * u],
                    [(0, 1, 2), (0, 2, 3), (1, 4, 2), (3, 2, 4)],
                    "蔷薇花" + str(choice([0, 0, 1, 2, 2])),
                )
for i in range(280):
    a = R(0, tau)
    r = sqrt(R(0.01, 1))
    inst("麦冬", 4.32 * cos(a) * r, 1.966 * sin(a) * r, R(0.417, 0.961), 0.374)
flush("中庭花池 · 月季花枝和红叶球根茎")
random.setstate(saved)
T = TOP
group("36 | 西北草坪 · 造型树")
# Survey profiles are independent volumes; no flat cutouts or photographic billboards.
crown(
    "造型树 01 · 西侧长背",
    [
        (-6.35, 3.68, 0.33, 0.03, 0.04),
        (-5.59, 3.58, 0.51, 0.46, 0.68),
        (-4.13, 3.48, 0.774, 0.715, 1.3),
        (-2.93, 3.38, 1.21, 1.14, 1.81),
        (-1.38, 3.37, 1.664, 1.58, 2.027),
        (0.26, 3.42, 1.723, 1.62, 2.18),
        (1.82, 3.3, 1.685, 1.551, 1.87),
        (3.04, 3.2, 1.64, 1.453, 1.39),
        (3.681, 3.1, 1.62, 1.21, 0.87),
        (3.99, 3.1, 1.626, 0.23, 0.11),
    ],
    0,
    0.78,
    120,
    442,
)
crown(
    "造型树 02 · 中部弯颈",
    [
        (1.36, 2.32, 1.27, 0.42, 0.46),
        (2.35, 2.17, 1.77, 1.04, 1.152),
        (2.695, 2.03, 2.447, 0.794, 0.899),
        (2.995, 1.87, 3.16, 0.647, 0.72),
        (3.55, 1.775, 3.471, 0.705, 0.72),
        (4.16, 1.67, 3.455, 0.641, 0.652),
        (4.67, 1.567, 3.286, 0.509, 0.519),
        (4.941, 1.492, 3.02, 0.197, 0.262),
        (4.987, 1.475, 2.925, 0.022, 0.021),
    ],
    0,
    0.91,
    76,
    636,
)
crown(
    "造型树 03 · 东侧垂尾",
    [
        (3.73, 4.63, 1.57, 0.08, 0.11),
        (4.53, 4.48, 1.635, 1.426, 1.578),
        (5.769, 4.308, 1.99, 1.899, 2.169),
        (7.366, 4.36, 1.983, 1.863, 2.222),
        (8.894, 4.26, 1.834, 1.809, 2.121),
        (10.42, 4.23, 1.613, 1.553, 1.724),
        (11.48, 4.114, 1.13, 1.075, 1.277),
        (12.483, 4.084, 0.77, 0.736, 0.969),
        (13.927, 4.062, 0.465, 0.421, 0.631),
        (14.62, 4.03, 0.304, 0.048, 0.051),
    ],
    0,
    0.77,
    121,
    421,
)
crown(
    "造型树 04 · 后排高颈",
    [
        (6.28, 4.26, 2.1, 1.5, 1.35),
        (5.67, 4.21, 3.28, 1.14, 1.21),
        (5.311, 4.15, 4.289, 0.799, 0.937),
        (5.075, 4.08, 5.17, 0.724, 0.784),
        (4.714, 3.98, 5.907, 0.698, 0.764),
        (4.195, 3.9, 6.152, 0.723, 0.734),
        (3.555, 3.83, 6.152, 0.567, 0.631),
        (3.087, 3.805, 5.951, 0.394, 0.438),
        (2.818, 3.806, 5.853, 0.089, 0.102),
    ],
    2,
    0.93,
    97,
    502,
)
crown(
    "造型树 05 · 临草坪低枝",
    [
        (8.79, -1.14, 0.769, 0.022, 0.032),
        (8.572, -1.13, 0.647, 0.399, 0.378),
        (7.893, -1.112, 0.605, 0.535, 0.693),
        (6.394, -1.136, 0.587, 0.577, 0.808),
        (5.175, -1.111, 0.624, 0.631, 0.859),
        (4.33, -1.02, 0.783, 0.812, 0.958),
        (4.038, -0.96, 1.382, 0.773, 0.814),
        (4.247, -0.928, 1.985, 0.639, 0.702),
        (4.691, -0.892, 2.562, 0.516, 0.572),
        (5.05, -0.829, 2.929, 0.579, 0.653),
        (5.536, -0.726, 3.09, 0.538, 0.593),
        (5.994, -0.685, 3.056, 0.386, 0.497),
        (6.256, -0.657, 2.986, 0.101, 0.137),
    ],
    1,
    0.88,
    94,
    645,
)
for ix, (x1, x2, cy) in enumerate([(-9.79, 3.66, 0), (4.62, 14.61, 0.16)]):
    crown(
        "下缘紫叶篱 " + str(ix),
        [
            (x1, cy, 0.592, 0.511, 0.502),
            (x1 + 0.203, cy, 0.593, 0.536, 0.553),
            ((x1 + x2) * 0.5, cy, 0.592, 0.546, 0.538),
            (x2 - 0.104, cy, 0.587, 0.54, 0.531),
            (x2, cy, 0.569, 0.503, 0.498),
        ],
        3,
        0.228,
        84,
        826,
        0.063,
    )
    for x in [x1, x2]:
        box(x, cy, 0.091, 0.064, 0.992, 1.017, "修剪叶丛 · 3")
# Short emerging twigs along the clipped hedge, with a few stems exposed underneath.
for i in range(2840):
    x = R(-9.74, 14.5)
    y = 0.16 if x > 4 else 0
    if 3.47 < x < 4.75:
        continue
    fy = R(-0.48, 0.43) if i % 3 == 0 else R(-0.571, -0.518)
    root = Vector((x, y + fy, R(1.085, 1.164) if i % 3 == 0 else R(0.071, 1.104)))
    a = R(0, tau)
    q = Vector((cos(a), sin(a) - 0.45, R(-0.4, 0.95)))
    u = Vector((-sin(a), cos(a), R(-0.164, 0.29))) * R(0.011, 0.029)
    tip = root + q * R(0.049, 0.099)
    build(
        [
            root,
            root.lerp(tip, 0.46) + u,
            root.lerp(tip, 0.48) + Vector((0, 0, 0.01)),
            root.lerp(tip, 0.61) - u,
            tip,
        ],
        [(0, 1, 2), (0, 2, 3), (1, 4, 2), (3, 2, 4)],
        "细梢 %02d" % choice([8, 9, 9, 10, 11, 12, 13]),
    )
    if i % 18 == 0:
        rod((x, y - 0.318, 0.014), (x + 0.02, y - 0.389, 0.201), 0.018, "树身 | 悬铃木", 5, 0.009)
flush("下缘紫叶篱 · 零星抽梢和木质根茎")
for xx in [-9.44, 14.34]:
    for j in range(13):
        bush(xx, 0.38 + j * 0.475, 1.3, 1.11)
# The conifers have individual, asymmetrical radial profiles and upturned tips.
for k, (x, y, h, r, lean) in enumerate(
    [
        (-15.46, 5.24, 17.61, 2.285, -0.761),
        (-8.76, 8.74, 11.56, 1.69, 0.59),
        (-11.93, 7.34, 15.64, 1.26, 0.9),
        (-3.178, 7.71, 9.693, 1.216, 0.709),
        (-1.54, 8.01, 11.786, 1.09, -0.595),
        (10.22, 8.68, 7.34, 1.037, 0.438),
    ]
):
    trunk = "树身 | 悬铃木"
    rod((x, y, 0.022), (x + lean * 0.36, y, h * 0.869), r * 0.102, trunk, 11, 0.028)
    ctrl = []
    for j in range(25):
        t = j / 24
        rr = max(0.025, r * max(0, 1 - t**1.39) ** 0.736 * R(0.865, 1.098))
        ctrl.append(
            (
                x + lean * t**2 + 0.101 * sin(11 * t),
                y + 0.144 * sin(t * 8.4),
                0.293 + (h - 0.279) * t,
                rr,
                rr * R(0.89, 1.09),
            )
        )
    crown("高柏 %02d" % k, ctrl, 2 if k % 2 else 4, 0.973, 104, 327, 0.182, True)
    for j in range(705):
        a = R(0, tau)
        t = R(0.085, 0.967)
        radius = r * (1 - t**1.39) ** 0.736 * R(0.88, 1.098)
        xx = x + lean * t * t + 0.101 * sin(11 * t) + radius * cos(a)
        yy = y + 0.144 * sin(8.4 * t) + radius * sin(a)
        h0 = h * t + 0.201
        length = R(0.117, 0.352)
        for jj in range(5):
            root = Vector((xx, yy, h0)) + Vector((R(-0.117, 0.117), R(-0.114, 0.114), R(-0.113, 0.164)))
            f = Vector((cos(a + jj * 0.21) * 0.101, sin(a + jj * 0.21) * 0.101, length))
            d = Vector((-sin(a), cos(a), 0)) * R(0.014, 0.034)
            build(
                [
                    root - d,
                    root + d,
                    root + f * 0.551 + d * 0.77,
                    root + f * 0.5 - d,
                    root + f,
                    root + f * 0.38 + Vector((cos(a) * 0.037, sin(a) * 0.037, 0)),
                ],
                [(0, 1, 5), (0, 5, 3), (1, 2, 5), (2, 4, 5), (5, 4, 3)],
                "细梢 %02d" % choice([0, 2, 6, 6, 7, 8, 8, 15]),
            )
    flush("高柏 · 翘起的侧枝")
# A small ornamental tree in front of the bamboo is visible past the left-hand seat.
fall(-14.21, 0.649, 2.63, "乌桕", 1.112)
for j in range(38):
    x = R(-12.83, -2.337)
    y = R(4.22, 9.01)
    inst("shrub", x, y, R(2.51, 5.33), 0.035, 0.58)
for x, y, ht in [(1.92, 8.18, 6.71), (7.1, 8.71, 7.52), (9.19, 8.26, 6.07)]:
    palm(-43.72 - x, 37.65 - y, ht, 1.233)
T = TOP
component("sprig")
for i in range(155):
    x = R(-13.151, -2.28)
    y = R(4.83, 8.48)
    h = R(3.6, 7.47)
    a = R(0, tau)
    q = Vector((x, y, 0.04))
    v = Vector((1.09 * cos(a), 1.18 * sin(a), h))
    rod(q, q + v, 0.027, "竹叶 · 3", 7, 0.012)
    for j in range(14):
        p0 = q + v * R(0.46, 1)
        ang = a + R(-2.61, 2.61)
        sprig(p0, p0 + Vector((cos(ang) * 0.88, sin(ang) * 0.88, R(-0.566, 0.38))), R(1.22, 1.965))
flush("造型树后 · 竹枝与下垂竹叶")
for j in range(17):
    x = R(-15.86, -11.03)
    y = R(3.6, 9.28)
    inst("shrub", x, y, R(1.91, 4.37), 0.033, 0.886)
for x, y, h in [(13.56, 3.42, 2.43), (15.216, 3.3, 1.565), (-11.13, 4.719, 2.16)]:
    bush(x, y, h * 1.06, h)
for i in range(2):
    x = 7.514 if not i else -9.421
    y = -1.95 if not i else -0.96
    cyl(x, y, 0.025, 0.048, 0.285, steel, 10)
    box(x, y, 0.228, 0.282, 0.256, 0.19, "白漆")
    rod((x, y, 0.332), (x, y + 0.12, 0.385), 0.156, "白漆", 12, 0.129)
    rod((x, y + 0.124, 0.388), (x, y + 0.135, 0.392), 0.106, "灯罩", 14)
xx = -11.58
for x in [xx - 0.688, xx + 0.688]:
    box(x, 0.689, 0.032, 0.11, 0.444, 0.418, sc)
    box(x, 0.843, 0.348, 0.08, 0.097, 0.567, sc)
box(xx, 0.678, 0.434, 1.92, 0.469, 0.085, sc)
box(xx, 0.901, 0.624, 1.919, 0.089, 0.367, sc)
flush("草坪 · 石长凳与两盏投光灯", 0.007)
area("草坪 · 环境漫射", (-2, -9.5, 12.4), 2160, 17, (1, 0.964, 0.889), (2, 3.4, 2.78))
area("草坪 · 斜射天光", (10.23, -3.1, 8.213), 1926, 5.73, (1, 0.935, 0.734), (3.11, 2.29, 2.181))
area("北楼 · 天光", (1.5, 1.2, 19.72), 3040, 23, (0.89, 0.93, 1), (1, 19.6, 11.88))
for j in range(96):
    x = -15.2 + 3.0 * (j % 12)
    y = -2.7 - 3 * (j // 12)
    inst("草甸", x, y, 0.39, 0.027, 2.55, rot=choice([0, pi / 2, pi]))
for j in range(705):
    x = R(-15, 14.82)
    y = R(-18.92, -0.87)
    if j % 4:
        inst("grass_medium", x, y, R(0.1, 0.246), 0.034)
    else:
        litter(x, y, 0.045)
flush("草坪 · 风落叶")
# Oval dish and support truss, photographed above the west gable.
for o in s.objects:
    if o.type == "LIGHT" and o.name.startswith(("草坪 · 环境", "北楼 · 天光", "草坪 · 斜射")):
        o.visible_glossy = False
T = W @ pose(-60.39, 16.25, BASE + 5 * FH + 0.187)
for sy in [-1, 1]:
    for xx in [0.98, 3.17]:
        box(xx, sy * 0.891, 0, 0.399, 0.43, 0.197, sc)
        rod((xx, sy * 0.891, 0.198), (1.893, sy * 0.444, 1.576), 0.048, dark, 8)
    rod((2.958, sy * 0.428, 1.48), (-0.04, sy * 0.46, 1.48), 0.054, dark, 8)
    rod((1.91, sy * 0.422, 1.541), (0.004, sy * 0.598, 0.831), 0.039, dark, 8)
cyl(1.61, 0, 1.41, 0.019, 2.112, dark)
steps = 50
pts = []
for j in range(14):
    r = 1.473 * j / 13
    for k in range(steps):
        a = k * tau / steps
        pts.append((-0.05 - 0.468 * (r / 1.473) ** 2, r * cos(a), 1.686 + r * sin(a)))
build(
    pts,
    [
        (
            j * steps + k,
            j * steps + (k + 1) % steps,
            (j + 1) * steps + (k + 1) % steps,
            (j + 1) * steps + k,
        )
        for j in range(13)
        for k in range(steps)
    ],
    fr,
)
for j in range(steps):
    rod(pts[13 * steps + j], pts[13 * steps + (j + 1) % steps], 0.025, dark, 6)
for k in range(0, 50, 5):
    rod((0.106, 0, 1.647), pts[13 * steps + k], 0.024, gr, 6)
flush("西端屋顶 · 抛物面天线及独立支架")
T = W
