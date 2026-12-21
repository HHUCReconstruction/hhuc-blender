# Linked copies of the V6 scan-based vegetation supply the hedge understorey.
T = S
group("72 | 英才楼 · 西北角卵石庭与红枫")


def locally(n, base, x, y, z, h, w):
    ob = base.copy()
    ob.name = n
    collection.objects.link(ob)
    sx, sy, sz = base.dimensions
    sc = base.scale
    ob.matrix_world = (
        T @ pose(x, y, z, R(0, tau)) @ Matrix.Diagonal((sc.x * w / sx, sc.y * w / sy, sc.z * h / sz, 1))
    )
    if "正射参考像素" in ob:
        del ob["正射参考像素"]
    return ob


brs = [o for o in list(s.objects) if o.name.startswith("英才 · shrub") and o.dimensions.z > 0.78]
trees0 = [o for o in list(s.objects) if o.name.startswith("英才楼 · 深绿树冠")]
for i, (x, y, h, r) in enumerate(
    [
        (-2.162, 2.527, 4.16, 3.185),
        (-0.315, 2.674, 4.748, 4.11),
        (1.852, 2.73, 3.92, 3.371),
        (3.76, 2.18, 4.107, 3.72),
        (-4.113, -0.805, 3.876, 3.58),
        (4.284, -1.202, 3.813, 3.236),
    ]
):
    locally("路口 · 小叶乔木", choice(trees0), x, y, 0.043, h, r)
for j in range(72):
    x = R(-4.37, 4.24)
    y = R(0.858, 3.496)
    if j < 36:
        y = R(-4.945, 0.958)
        x = choice([-1, 1]) * (max(1.882, edge(y)) + 0.558 + R(0.138, 1.19))
    if (
        not -28.63 < (Y.inverted() @ S @ vv(x, y, 0)).x < -18.99
        or (Y.inverted() @ S @ vv(x, y, 0)).y > 31.12
    ):
        continue
    locally("碑后 · 常绿灌木", choice(brs), x, y, 0.047, R(1.132, 2.484), R(1.28, 2.55))


def twig(a, b, w, w1, m):
    rod(a, b, w, m, 6, w1)


def mleaf(b, p, az, len0, m):
    direction = direct(az)
    u = direct(az + pi / 2)
    f = (direction + dz * R(-0.614, 0.478)).normalized()
    z = dz * len0 * R(0.057, 0.18)
    v0 = [p]
    sg = R(-0.26, 0.26)
    for j in range(11):
        ang = (j - 5) * 0.289
        q = 1 if j % 2 else 0.428
        v0.append(
            p
            + (f * cos(ang) + u * sin(ang)) * len0 * q * (1 - 0.035 * abs(j - 5))
            + z * abs(j - 5) / 4
            + dz * sg * len0 * sin(ang)
        )
    add(b, v0, [(0, k, k + 1) for k in range(1, 11)], m)


def maple(x, y, h, r):
    b = batch()
    p = vv(x, y, 0.037)
    a = p + vv(R(-0.214, 0.196), R(-0.06, 0.133), h * 0.292)
    twig(p, a, 0.049, 0.036, twigs[0])
    for j in range(8):
        da = j * 2.41
        v = direct(da)
        c = a + v * r * R(0.211, 0.46) + dz * h * R(0.219, 0.466)
        twig(a, c, 0.028, 0.016, choice(twigs))
        for k in range(6):
            az = da + R(-1.1, 1.1)
            p0 = c + direct(az) * r * R(0.195, 0.564) + dz * R(0.18, 0.36) * h
            twig(c, p0, 0.013, 0.0045, choice(twigs))
            for f0 in range(8):
                az0 = az + f0 * 2.41
                tip = p0 + direct(az0) * R(0.189, 0.413) * r + dz * R(-0.119, 0.157)
                twig(p0, tip, 0.0036, 0.0011, choice(twigs))
                hue = random.randint(0, 7)
                for i in range(14):
                    org = p0.lerp(tip, R(0.21, 1.096))
                    angle = az0 + R(0.51, 1.48) * (-1 if i % 2 else 1)
                    q = org + direct(angle) * R(0.024, 0.064) + dz * R(-0.035, 0.047)
                    m = maplecol[hue + random.randrange(3)]
                    mleaf(b, q, angle, R(0.058, 0.115), m)
                    add(b, [org + vv(0.0011, 0.0011, 0), org - vv(0.0011, 0.0011, 0), q], [(0, 1, 2)], m)
    emit(b, "庭槭 · 分裂掌状叶")
    flush("庭槭 · 分枝与细梢")


maple(-1.814, 0.68, 1.862, 1.098)
maple(1.4, 0.815, 2.298, 1.208)
maple(3.108, -0.957, 2.084, 1.354)
# Small arching sprays on the two existing ginkgo crowns, with the central cleft modelled in each fan.
group("70 | 英才楼 · 雕塑周边与树下铺地")
T = U


def fan(b, p, az, l, rise, m):
    u = direct(az + pi / 2)
    f = (direct(az) * 0.795 + dz * rise).normalized()
    base = p + f * l * 0.319
    pts = [base]
    for j in range(9):
        t = (j - 4) * 0.256
        pts.append(
            base
            + (f * cos(t) + u * sin(t)) * l * (R(0.9, 1.036) if j != 4 else 0.82)
            + dz * l * 0.124 * abs(t)
        )
    add(b, pts, [(0, j, j + 1) for j in range(1, 9)], m)
    add(b, [p + u * 0.0012, p - u * 0.0012, base], [(0, 1, 2)], m)


a = U.inverted() @ Y @ vv(19.41, -9.843, 0.173)
for ii in range(3):
    b = batch()
    for j in range(8):
        o = a + dz * R(2.89, 6.471) + vv(0.019, 0.046, 0)
        az = R(2.62, 5.16)
        dest = o + direct(az) * R(1.78, 3.21) + dz * R(0.435, 1.291)
        md = o.lerp(dest, 0.47) + dz * 0.26
        twig(o, md, 0.039, 0.022, twigs[0])
        twig(md, dest, 0.022, 0.006, twigs[1])
        for k in range(11):
            p0 = md.lerp(dest, R(0.013, 1.02))
            ang = az + R(0.43, 1.409) * (-1 if k % 2 else 1)
            p1 = p0 + direct(ang) * R(0.34, 1.015) + dz * R(-0.211, 0.47)
            twig(p0, p1, 0.0091, 0.0027, twigs[2])
            for z0 in range(5):
                pos = p0.lerp(p1, R(0.1, 1.03))
                en = pos + direct(ang + R(-1.565, 1.54)) * R(0.115, 0.361) - dz * R(0.235, 1.017)
                twig(pos, en, 0.0029, 0.0009, twigs[3])
                col = choice([0, 1, 1, 2, 3, 3, 4, 6, 8])
                for t in range(15):
                    p = pos.lerp(en, (t + 0.18) / 15)
                    fan(
                        b,
                        p,
                        2.397 * t + ang,
                        R(0.039, 0.086),
                        R(-1.359, 0.282),
                        goldleaf[(col + random.randrange(3)) % len(goldleaf)],
                    )
    emit(b, "银杏 · 下垂小枝上的扇形叶")
    flush("银杏 · 下垂细枝")
# Box-trimmed top surface above the original square hedge.
T = Y @ pose(13.115, -9.551, 0)
b = batch()
for j in range(7400):
    x = R(-2.181, 2.18)
    y = R(-1.959, 1.959)
    if abs(x) < 1.432 and abs(y) < 1.23:
        continue
    p = vv(x, y, 0.778 + 0.022 * sin(x * 7.1) * sin(y * 5.8) + R(-0.056, 0.043))
    oval(
        b,
        p,
        R(0, tau),
        R(0.037, 0.066),
        R(0.011, 0.027),
        R(-0.065, 1.086),
        R(0.005, 0.016),
        choice(broad[:6]),
    )
emit(b, "银杏 · 绿篱新梢", True)
T = H
for i in range(4613):
    x = R(-4.76, 4.28)
    y = R(-5.46, 3.296)
    if abs(x) < 1.824 and abs(y) < 1.561:
        continue
    a = R(0, tau)
    l = R(0.013, 0.051)
    j = direct(a) * l
    k = direct(a + pi * 0.5) * l * R(0.276, 0.571)
    o = vv(x, y, R(-0.0088, -0.0056))
    v = [
        o - j,
        o - j * 0.35 + k * 0.704,
        o + k,
        o + j * 0.579 + k * 0.65,
        o + j + dz * R(0.001, 0.009),
        o + j * 0.453 - k * 0.72,
        o - k,
        o - j * 0.44 - k * 0.61,
        o + dz * R(0.001, 0.006),
    ]
    build(v, [(a0, (a0 + 1) % 8, 8) for a0 in range(8)], "台面落叶" + str(random.randrange(5)))
flush("绞刀头周边 · 林间落叶")
b = batch()
for i in range(9743):
    x = R(-4.76, 4.1)
    y = R(-5.37, -1.519)
    v = vv(x, y, -0.0101)
    if R(0, 1) > 0.67 + 0.29 * sin(x * 2.9 + y) * cos(y * 3.133):
        continue
    for j in range(4):
        a = j * 1.57 + R(-0.485, 0.64)
        u = direct(a) * R(0.014, 0.044)
        w = direct(a + pi / 2) * R(0.0018, 0.0041)
        add(b, [v - w, v + w, v + u + dz * R(0.014, 0.068)], [(0, 1, 2)], choice(blade))
emit(b, "石座前 · 林下草坪")
# Taller background screen visible through the cutter, matching the street-side photo.
for x, y, h, w in [
    (-3.06, 2.66, 6.84, 4.13),
    (-3.719, 0.384, 5.165, 2.777),
    (-1.511, 3.61, 5.778, 3.794),
]:
    locally("东院 · 林下树丛", choice(trees0), x, y, -0.01, h, w)
T = Y
