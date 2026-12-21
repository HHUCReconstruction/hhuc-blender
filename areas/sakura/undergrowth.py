group("155 | 醉花樱 · 草坪、落樱与林下小花")
T = G13
random.seed(194522)
# Perimeter bushes and smaller crowns leave a clear lawn inside the loop.
for j in range(0, len(looppts) - 1, 4):
    x, y = looppts[j]
    r = hypot(x, y)
    a = atan2(y, x)
    sn = sin(a)
    cs = cos(a)
    if hypot(x + 18.28, y - 19.39) < 3.48 or hypot(x - 20, y + 13.334) < 3.06:
        continue
    if j % 8 == 0:
        delta = R(3.62, 5.18)
        plant(
            x + cs * delta,
            y + sn * delta,
            R(4.03, 7.90),
            R(4.415, 8.509),
            0.037,
            choice(bigtree[:3]),
            "醉花樱 · 外缘乔木",
        )
    for k in range(3):
        delta = R(2.451, 4.88)
        u = x + cs * delta + R(-0.637, 0.637)
        v = y + sn * delta + R(-0.633, 0.633)
        h = R(0.812, 2.02)
        br = R(1.592, 2.467)
        if (
            min(
                hypot(u - xx, v - yy)
                for xx, yy in [
                    (19.797, 4.56),
                    (16.796, 16.304),
                    (-9.788, 21.951),
                    (-21.923, 0.012),
                    (9.102, -19.999),
                    (-20.916, -5.437),
                ]
            )
            > 2.83
        ):
            bush(u, v, h, br, 0.074)
        else:
            R(0, tau)
            R(0, 1)
            choice(smalls)
for x, y in [(-17.511, 20.928), (-17.63, 21.261), (-16.938, 20.914), (-17.928, 21.102)]:
    bush(x, y, 1.61, 1.835, 0.075)
for i in range(4):
    plant(
        3.62 + 4.719 * i,
        -23.23 + R(-0.881, 0.885),
        R(8.312, 12.053),
        R(7.827, 10.408),
        0.059,
        bigtree[3],
        "醉花樱 · 南缘疏枝树",
    )
# Vegetation reproduces the continuous green screen seen along the boundary with the practice lot.
bamboo13 = "醉花樱 · 苗竹"
shade(bamboo13, "3d4a1a", "777736", 0.62, 11, 0.0007)
bm = Mesh13()
for j in range(169):
    x = R(-14.78, 17.524)
    y = -23.326 + R(-1.522, 1.132) + x * x * 0.0092
    o = vv(x, y, 0.015)
    d = vv(R(-0.863, 0.852), R(-0.64, 0.608), R(2.51, 5.61))
    bm.tube([o, o + d * 0.5, o + d], [0.021, 0.016, 0.006], bamboo13, 6)
    for k in range(12):
        a = R(0, tau)
        p = o + d * R(0.229, 0.995)
        v = xy(a, R(0.481, 1.326), R(0.124, 0.845))
        bm.tube([p, p + v], [0.006, 0.002], bamboo13, 4)
        for ix in range(12):
            blade13(
                bm,
                p + v * R(0.242, 1.02),
                v * 0.55 + jitter(0.881) - up * 0.536,
                R(0.116, 0.335),
                R(0.011, 0.031),
                choice([greens[3], greens[0], leaf13[1]]),
                -0.46,
            )
assign13("醉花樱 · 南面竹丛", bm.mesh("醉花樱 · 南面竹丛"))
# Small grass and fallen petal meshes share physical units. The density follows local canopies.
grassm = []
for j, c in enumerate(
    ["435522", "5c7528", "768b3d", "8f964d", "988452", "3b5923", "596f2e", "61904b", "6c7731"]
):
    m = "醉花樱 · 草尖 " + str(j)
    mat(m, c, 0.782)
    grassm.append(m)
for j, c in enumerate(["f0dfe4", "f6efe4", "d4acbc", "f0cdd3", "dfccca", "eee7ee", "ce7899"]):
    mat("醉花樱 · 落瓣 " + str(j), c, 0.762)


def fadedpetal(mm, o, a, w, colour):
    u = xy(a, w)
    v = xy(a + pi / 2, w * R(0.537, 0.787))
    h = up * w * R(0.039, 0.277)
    mm.fill(
        [
            o - u * 0.621 + h * 0.38,
            o - v * 0.688 - u * 0.187,
            o + v * 0.692 - u * 0.14,
            o + u * 0.507 - v * 0.729 + h * 0.6,
            o + u * 0.579 + v * 0.661 + h * 0.427,
            o + u * 0.877 + h,
        ],
        [(0, 1, 2), (1, 3, 4, 2), (3, 5, 4)],
        "醉花樱 · 落瓣 " + str(colour),
    )


def tuftset():
    a = bpy.data.collections.new("春草 · 草丛库")
    b = bpy.data.collections.new("春草 · 工程预览")
    for j in range(9):
        mm = Mesh13()
        cheap = Mesh13()
        for i in range(68):
            o = xy(R(0, tau), sqrt(R(0, 1)) * 0.179, -0.006)
            h = R(0.024, 0.112)
            a0 = R(0, tau)
            for k in range(3):
                ang = a0 + 2.09 * k + R(-0.58, 0.58)
                t = xy(ang, R(0.012, 0.084), h * R(0.49, 1.0))
                w = xy(ang + 1.571, R(0.0017, 0.0048))
                m = choice(grassm[:6] if j in [0, 3] else grassm[1:] if j != 8 else grassm[3:5])
                mm.fill(
                    [
                        o - w,
                        o + w,
                        o + t * 0.465 + w * 0.75 + up * 0.014,
                        o + t * 0.465 - w * 0.75 + up * 0.014,
                        o + t,
                    ],
                    [(0, 1, 2, 3), (3, 2, 4)],
                    m,
                )
                if i % 11 == 0 and k == 0:
                    cheap.polygon([o - w * 3, o + w * 3, o + t], m)
        for other, col in [(mm, a), (cheap, b)]:
            assign13("春草 %02d" % j, other.mesh("春草 %02d" % j), Matrix.Identity(4), col)
    return instance13("醉花樱 · 林下地被", a, b)


gg13 = tuftset()
petals13 = bpy.data.collections.new("醉花樱 · 散瓣组合")
peproj = bpy.data.collections.new("醉花樱 · 散瓣预览")
for j in range(6):
    mm = Mesh13()
    cheap = Mesh13()
    for k in range(27):
        o = xy(R(0, tau), R(0.006, 0.224), R(0.0001, 0.003))
        a0 = R(0, tau)
        co = choice([0, 0, 1, 2, 3, 4, 5, 6] if j == 5 else [0, 0, 1, 1, 2, 3, 4, 5])
        fadedpetal(mm, o, a0, R(0.008, 0.019), co)
        if k % 7 == 0:
            fadedpetal(cheap, o, a0, 0.02, co)
    for other, col in [(mm, petals13), (cheap, peproj)]:
        assign13("散瓣 %02d" % j, other.mesh("散瓣 %02d" % j), Matrix.Identity(4), col)
gp13 = instance13("醉花樱 · 随树冠分布的落瓣", petals13, peproj)
rng = np.random.default_rng(312459)
gitems = []
pitems = []
# Distance maps keep the planting edges and the stepping stones legible in near views.
cell = 0.05
xs = np.arange(-25, 25.01, cell)
ys = np.arange(-24, 26.01, cell)
xx, yy = np.meshgrid(xs, ys)
rem = np.full(xx.shape, 60.0, dtype=np.float32)


def region13(x, y, r):
    i = int((x - xs[0]) / cell)
    j = int((y - ys[0]) / cell)
    n = int(r / cell) + 1
    return np.s_[max(j - n, 0) : min(j + n + 1, len(ys)), max(i - n, 0) : min(i + n + 1, len(xs))]


for arr, dist in [
    (looppts, 0.618),
    (sampled13([(-18.29, 19.42), (-21.18, 21.265), (-26.017, 22.371)]), 0.78),
    (sampled13([(19.994, -13.367), (22.414, -14.872), (24.34, -17.276)]), 0.727),
]:
    for x, y in arr:
        sl = region13(x, y, 1.21)
        rem[sl] = np.minimum(rem[sl], np.hypot(xx[sl] - x, yy[sl] - y) - dist)
for x, y, theta in steppts:
    sl = region13(x, y, 0.71)
    dx = xx[sl] - x
    dy = yy[sl] - y
    d = np.maximum(
        abs(dx * cos(theta) + dy * sin(theta)) - 0.23, abs(dx * sin(theta) - dy * cos(theta)) - 0.318
    )
    rem[sl] = np.minimum(rem[sl], d)
rad13 = np.hypot(xx, yy)
rem = np.minimum(rem, rad13 - 7.275)
blossom = np.full_like(xx, 0.0)
for x, y, w, h, *_ in inst13:
    sl = region13(x, y, 5.7)
    dd = (xx[sl] - x) ** 2 + (yy[sl] - y) ** 2
    blossom[sl] += np.exp(-dd / (6.78 * w * w + 0.002))
meadow = np.maximum(abs(xx / 23.22) ** 3 + abs(yy / 23.358) ** 3, 0)
for j in range(236 * 236):
    i = 2 + round(4.225 * (j % 236))
    k = 2 + round(4.225 * (j // 236))
    x = xs[i] + R(-0.081, 0.081)
    y = ys[k] + R(-0.081, 0.081)
    if meadow[k, i] > 1.023 or rem[k, i] < 0.014:
        continue
    w = min(1.385, R(1.046, 1.456), rem[k, i] * 6 + 0.117)
    sc = R(0.274, 0.658) * (0.81 + 0.237 * sin(x * 2.13) * cos(y * 1.88) + R(0.17, 0.373))
    if rem[k, i] < 0.441:
        sc *= 1.549
    gitems.append(
        ((x, y, 0.086), (0, 0, R(0, tau)), (w, w, sc), randint(0, 7) if R(0, 1) < 0.947 else 8)
    )
    if R(0, 1) < min(0.574, 0.052 + 0.551 * blossom[k, i]):
        pitems.append(
            ((x, y, 0.092 + R(0, 0.006)), (0, 0, R(0, tau)), (1.26, 1.26, 0.485), randint(0, 5))
        )
# Accumulations against curbs, on the red pavers and on the tops of individual stepping blocks.
for arr in [looppts, ringpts]:
    for x0, y0 in arr[:-1]:
        for j in range(3 if x0 > 10 else 2):
            a = R(0, tau)
            ww = R(0.581, 1.322)
            r = R(0.012, 0.481)
            pitems.append(
                ((x0 + cos(a) * r, y0 + sin(a) * r, 0.1229), (0, 0, a), (ww, ww, 0.68), randint(0, 5))
            )
for x, y, rot in steppts:
    for j in range(2):
        pitems.append(
            (
                (x + R(-0.092, 0.092), y + R(-0.092, 0.092), 0.1248),
                (0, 0, R(0, tau)),
                (0.817, 0.817, 0.593),
                randint(0, 4),
            )
        )
scatter("醉花樱 · 草尖与草缝", pointset("草丛生长点", gitems), gg13)
scatter("醉花樱 · 落花铺径", pointset("散瓣点位", pitems), gp13)
print("Understorey", len(gitems), len(pitems), flush=True)
# Small purple flowers along the shaded eastern part of the ring, as seen in the spring video.
purp = ["醉花樱 · 二月兰 %d" % k for k in range(3)]
for n, c in zip(purp, ["8c71c8", "a896df", "beb1ec"]):
    mat(n, c, 0.583)
mm = Mesh13()
for i in range(1041):
    y = R(0.223, 10.41)
    x = 19.866 + R(-0.162, 1.282) + 0.154 * cos(y)
    if 19.18 < x < 20.439 and 3.371 < y < 5.74:
        x = 20.442 + (x - 19.18) * 0.438
    v = vv(x, y, 0.071)
    d = jitter(0.114) + up * R(0.184, 0.409)
    mm.tube([v, v + d * 0.56, v + d], [0.0026, 0.0019, 0.0012], greens[3], 4)
    for k in range(6):
        blade13(
            mm,
            v + d * R(0.059, 0.71),
            jitter(0.81) + up * 0.278,
            R(0.087, 0.189),
            R(0.021, 0.038),
            choice([greens[3], greens[4], leaf13[1]]),
        )
    for k in range(randint(1, 4)):
        o = v + d + jitter(0.032)
        n = (jitter(1) + up * 0.514).normalized()
        a, b = basis(n)
        phase = R(0, tau)
        m = choice(purp)
        for z in range(4):
            theta = phase + pi * z / 2
            u = (a * cos(theta) + b * sin(theta)) * 0.017
            w = n.cross(u)
            mm.polygon(
                [o, o + u * 0.59 - w * 0.433, o + u + w * 0.027 + n * 0.006, o + u * 0.66 + w * 0.422], m
            )
assign13("醉花樱 · 林下紫色小花", mm.mesh("林缘花草"))
