group("150 | 醉花樱 · 主花林与环坛早樱")


def cherry13(idx, pink=False):
    model = Mesh13()
    tips = []
    ns = 5 if pink else 8

    def shoot(a, b, rad, tip, n, nsides, amt, sag=0, mt=wood13):
        v = b - a
        p = [a]
        dirs = []
        for j in range(1, n):
            t = j / n
            p.append(a + v * t + jitter(amt) + up * (sin(pi * t) * sag))
        p.append(b)
        model.tube(p, [tip + (rad - tip) * (1 - j / n) ** 0.84 for j in range(n + 1)], mt, nsides, 0.087)
        return p

    def spray(pt, d, sc=1.0):
        d = (d.normalized() + jitter(0.22)).normalized()
        k = randint(0, ns - 1)
        tips.append(
            (
                pt,
                tuple(orient(d).to_euler()),
                (sc * R(0.88, 1.31), sc * R(0.921, 1.34), sc * R(0.84, 1.244)),
                k,
            )
        )

    def along(p, t):
        u = t * (len(p) - 1)
        j = min(len(p) - 2, int(u))
        return p[j].lerp(p[j + 1], u - j)

    alpha = R(0, tau)
    lean = xy(alpha, R(0.083, 0.367))
    fork = R(1.015, 1.668) if not pink else R(0.234, 0.653)
    tr = [
        vv(0, 0, -0.068),
        lean * 0.032 + up * 0.178,
        lean * 0.271 + up * (fork * 0.421),
        lean * 0.676 + up * (fork * 0.794),
        lean + up * fork,
        lean * 1.138 + up * (fork + 0.34),
        lean * 1.498 + up * (fork + 0.673),
    ]
    model.tube(tr, [0.221, 0.161, 0.138, 0.125, 0.111, 0.086, 0.051], wood13, 17, 0.133)
    for j in range(8):
        a0 = alpha + j * 0.785
        shoot(
            tr[0] + up * R(0.116, 0.242),
            xy(a0, R(0.284, 0.528), -0.134),
            R(0.041, 0.075),
            0.009,
            4,
            8,
            0.021,
            -0.046,
        )
    for j in range(89):
        # Small broken horizontal lenticels on the trunk
        u = R(0.145, 0.95)
        pt = along(tr, u)
        r0 = np.interp(u * 6, range(7), [0.221, 0.161, 0.138, 0.125, 0.111, 0.086, 0.051])
        a0 = R(0, tau)
        model.tube(
            [pt + xy(a0 + k * r0, r0 * R(0.954, 1.049), R(-0.002, 0.002)) for k in [-1, 0, 1]],
            [0.0007, 0.0027, 0.00064],
            bark13,
            4,
        )
    n = randint(7, 9)
    for j in range(n):
        aa = alpha + j * 2.4 + R(-0.234, 0.234)
        p0 = along(tr, R(0.469, 0.997))
        mid = j % 3 == 0
        rad = R(1.046, 1.726) if mid else R(1.703, 2.682)
        z = R(3.54, 4.592) if mid else R(2.476, 3.687)
        e = xy(aa, rad, z) + lean
        p = shoot(p0, e, R(0.045, 0.079), 0.024, 8, 10, 0.093, R(-0.025, 0.29))
        for k in range(5):
            ang = aa + (-1) ** k * R(0.279, 1.599)
            base = along(p, 0.26 + 0.172 * k + R(-0.023, 0.037)) if k != 4 else p[-1]
            vec = xy(ang, R(0.777, 1.697), R(0.413, 1.402))
            if k == 4:
                vec = xy(aa + R(-0.582, 0.586), R(0.821, 1.463), R(0.327, 1.288))
            if mid:
                vec.z += R(0.186, 0.463)
            top = base + vec
            pp = shoot(base, top, R(0.020, 0.038), 0.009, 5, 7, 0.066, R(-0.083, 0.143))
            for u in range(4):
                base3 = along(pp, R(0.235, 0.386) + u * 0.197) if u != 3 else top
                angle = ang + (-1) ** u * R(0.162, 1.81)
                vec3 = xy(angle, R(0.425, 1.036), R(-0.195, 0.942))
                out = base3 + vec3
                if out.z < 2.3:
                    out.z += 0.455
                pp3 = shoot(base3, out, R(0.0088, 0.0179), 0.0043, 4, 6, 0.038, R(-0.076, 0.098), twig13)
                spray(out, vec3 + up * 0.251, R(0.882, 1.196))
                for t in range(3):
                    b = along(pp3, t * 0.24 + R(0.158, 0.387))
                    vec4 = xy(angle + (-1) ** t * R(0.482, 1.914), R(0.284, 0.81), R(-0.118, 0.817))
                    spray(b, vec4 + up * 0.146, R(0.689, 1.102))
            if R(0, 1) < 0.858:
                spray(along(pp, R(0.16, 0.53)), xy(aa + R(-2, 2), 0.75, R(-0.38, 0.843)), 0.836)
        for k in range(2):
            spray(
                along(p, R(0.44, 0.9)), xy(aa + R(-2.41, 2.41), 0.84, R(-0.225, 0.916)), R(0.476, 0.889)
            )
    return (
        model.mesh("醉花樱 · 主干与三级枝 %02d" % idx),
        pointset("醉花樱 · 开花节位 %02d" % idx, tips),
        tips,
    )


random.seed(982091)
treebank = [cherry13(j, j >= 6) for j in range(9)]
inst13 = []


def place13(x, y, sc=1, zscale=1, k=None, pink=False, rot=None):
    idx = randint(6, 8) if pink else (randint(0, 5) if k is None else k)
    curve, points, tips = treebank[idx]
    r = R(0, tau) if rot is None else rot
    xf = G13 @ pose(x, y, 0.08, r) @ Matrix.Diagonal((sc, sc * R(0.897, 1.085), zscale, 1))
    n = ("海棠" if pink else "早樱") + " %02d" % (len(inst13) + 1)
    tree = assign13("醉花樱 · " + n + " 主干", curve, xf)
    bloom = scatter("醉花樱 · " + n + " 花序", points, gr13 if pink else gf13, xf)
    bloom["花朵数"] = sum((cr13 if pink else cf13)[a[3]] for a in tips)
    tree["种植位置"] = [cx + x, cy + y]
    tree["参照"] = "醉花樱 1 至 5 号全景与春季航拍"
    inst13.append((x, y, sc, zscale, tree, bloom, tips, xf))


# The central tree, the outer line of the round hedge and the two noticeably unequal groups on the northwest spoke.
place13(0.251, 0.661, 1.069, 1.04, 5)
for j, (a0, rad, ws, hs) in enumerate(
    [
        (6, 7.93, 0.846, 0.953),
        (28, 8.05, 0.795, 0.93),
        (59, 7.887, 0.908, 0.994),
        (90, 8.096, 0.915, 0.964),
        (121, 8.34, 0.88, 0.918),
        (151, 8.061, 0.83, 0.949),
        (188, 7.965, 0.932, 0.933),
        (232, 8.136, 0.878, 0.965),
        (260, 8.219, 0.822, 0.995),
        (294, 8.094, 0.954, 1.006),
        (335, 7.981, 0.914, 0.957),
    ]
):
    a0 = radians(a0 + 0.74)
    place13(cos(a0) * rad, sin(a0) * rad, ws, hs, j % 6)
group("151 | 醉花樱 · 草坪疏樱与海棠")
for x, y, w, h in [
    (-11.22, 8.999, 0.704, 0.889),
    (-7.723, 12.581, 0.743, 0.839),
    (-13.874, 12.59, 0.687, 0.807),
    (-5.63, 15.916, 0.451, 0.625),
    (-3.928, 12.038, 0.765, 0.862),
    (-15.134, 9.06, 0.728, 0.864),
    (-13.244, 6.621, 0.924, 0.914),
    (-11.74, 3.842, 0.681, 0.724),
    (-16.913, 5.108, 0.518, 0.697),
    (-15.491, 14.05, 0.43, 0.665),
    (-8.473, 17.681, 0.52, 0.63),
    (-2.529, 19.08, 0.457, 0.611),
    (4.983, 16.461, 0.526, 0.68),
    (6.486, 11.782, 0.678, 0.825),
    (12.661, 11.165, 0.673, 0.719),
    (15.24, 7.149, 0.487, 0.676),
    (15.33, 2.066, 0.681, 0.785),
    (14.187, -4.364, 0.548, 0.71),
    (14.648, -8.201, 0.617, 0.756),
    (11.981, -11.358, 0.728, 0.796),
    (8.314, -12.491, 0.473, 0.62),
    (5.702, -15.688, 0.588, 0.722),
    (0.646, -18.615, 0.664, 0.83),
    (-4.771, -17.346, 0.512, 0.692),
    (-9.69, -15.624, 0.365, 0.535),
    (-14.264, -12.968, 0.519, 0.641),
    (-16.152, -7.284, 0.423, 0.62),
    (-12.206, -5.227, 0.365, 0.544),
]:
    place13(x, y, w, h)
for x, y, w, h in [
    (21.725, -9.486, 0.787, 0.691),
    (20.631, -6.812, 0.763, 0.753),
    (20.893, -2.719, 0.812, 0.811),
    (21.816, 0.984, 0.742, 0.714),
    (22.148, 5.204, 0.814, 0.836),
    (21.4, 8.127, 0.78, 0.84),
    (20.875, 10.997, 0.887, 0.727),
    (20.272, 13.77, 0.707, 0.738),
    (17.634, 17.762, 0.775, 0.75),
    (13.883, 20.89, 0.681, 0.849),
    (9.217, 22.692, 0.824, 0.897),
    (-18.42, 21.747, 0.826, 0.743),
    (-21.191, 19.793, 0.82, 0.823),
    (-21.801, 15.857, 0.723, 0.798),
]:
    place13(x, y, w, h, pink=True)
print("Flowering trees", len(inst13), "blossoms", sum(g[5]["花朵数"] for g in inst13), flush=True)
