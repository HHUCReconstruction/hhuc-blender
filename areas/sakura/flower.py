def floret13(mm, o, n, r, kind=0, detail=False):
    # Five cupped petals with a cleft tip radiate from a pink throat.
    n = n.normalized()
    a, b = basis(n)
    a0 = R(0, tau)
    pet = choice(reds if kind else whites)
    tilt = R(0.133, 0.458)
    ratio = R(0.915, 1.064)
    for k in range(5):
        ang = a0 + k * tau / 5 + R(-0.071, 0.071)
        u = (a * cos(ang) + b * sin(ang)) * r * R(0.878, 1.1)
        v = n.cross(u) * ratio
        d = n * r
        z = tilt + R(-0.15, 0.16)
        if not detail:
            mm.polygon(
                [
                    o,
                    o + u * 0.589 - v * 0.429 + d * (z * 0.457 + 0.1),
                    o + u * 0.94 - v * 0.305 + d * z,
                    o + u * 1.014 + d * z,
                    o + u * 0.864 + v * 0.353 + d * (z + 0.07),
                    o + u * 0.526 + v * 0.405 + d * z * 0.45,
                ],
                pet,
            )
        else:
            coords = [
                (0, 0, 0.01),
                (0.33, -0.27, 0.079),
                (0.32, 0, 0.026),
                (0.33, 0.27, 0.078),
                (0.652, -0.443, 0.148),
                (0.647, 0, 0.042),
                (0.652, 0.447, 0.159),
                (0.851, -0.389, 0.143),
                (0.905, -0.179, 0.097),
                (0.891, 0, 0.071),
                (0.917, 0.205, 0.123),
                (0.85, 0.393, 0.141),
                (0.965, -0.297, 0.141),
                (1.013, -0.145, 0.128),
                (0.95, -0.016, 0.074),
                (1.014, 0.131, 0.113),
                (0.958, 0.323, 0.129),
            ]
            pp = [o + u * x + v * y + d * (z * x * x + h) for x, y, h in coords]
            mm.fill(
                pp,
                [
                    (0, 1, 2),
                    (0, 2, 3),
                    (1, 4, 5, 2),
                    (2, 5, 6, 3),
                    (4, 7, 8, 5),
                    (5, 8, 9),
                    (5, 9, 10),
                    (5, 10, 11, 6),
                    (7, 12, 13, 8),
                    (8, 13, 14, 9),
                    (9, 14, 15, 10),
                    (10, 15, 16, 11),
                ],
                pet,
            )
            for offs in [-0.118, 0, 0.118]:
                p1 = o + u * 0.044 + n * r * 0.03
                p2 = o + u * 0.51 + v * offs + n * r * (0.05 + z * 0.29)
                mm.polygon([p1 + v * 0.038, p1 - v * 0.039, p2], core)
    if detail:
        mm.ell(o, n, r * 0.191, r * 0.123, core, 10)
        mm.tube([o - n * r * 0.418, o - n * 0.001, o], [r * 0.064, r * 0.217, r * 0.166], calyx, 8)
        for j in range(15):
            angle = j * 2.399
            d = a * cos(angle) + b * sin(angle)
            p0 = o + n * r * 0.052 + d * r * 0.078
            p1 = o + d * r * R(0.149, 0.369) + n * r * R(0.278, 0.598)
            mm.tube([p0, p1], [r * 0.011, r * 0.006], honey, 4)
            mm.ell(p1, d, r * 0.026, r * 0.037, pollen, 6)
    else:
        mm.polygon(
            [
                o + (a * cos(t) + b * sin(t)) * r * 0.198 + n * r * 0.083
                for t in (0, 1.257, 2.51, 3.77, 5.026)
            ],
            core,
        )


def sprig13(k, kind):
    # Make each library mesh reproducible independently of the other sprigs.
    random.seed(1317333 + 100 * kind + k)
    full = Mesh13()
    proxy = Mesh13()
    num = 0

    def flowerbud(o, d, r):
        full.ell(o, d, r * 0.536, r * 0.742, bud, 5)

    def floretcluster(o, scale):
        nonlocal num
        direction = (jitter(1.0) + up * 0.12).normalized()
        u, v = basis(direction)
        n = randint(5 if kind else 4, 7)
        r0 = R(0, tau)
        for j in range(n):
            angle = r0 + j * 2.4
            dn = (direction * R(0.137, 1.05) + u * cos(angle) + v * sin(angle)).normalized()
            len0 = R(0.030, 0.067) * scale
            tip = o + dn * len0 - up * 0.011 * scale
            full.tube([o, tip], [0.00065, 0.00046], calyx, 3)
            if R(0, 1) < 0.064:
                flowerbud(tip, dn, R(0.008, 0.013) * scale)
            else:
                # The grove scales each shoot down again at the twig.
                floret13(full, tip, dn, R(0.017, 0.0235) * scale, kind)
                num += 1
        u, v = basis(direction)
        w = R(0.052, 0.083) * scale
        for e in [u, v]:
            proxy.polygon(
                [o - e * w, o - direction * w, o + e * w, o + direction * w],
                choice(reds if kind else whites),
            )

    def shoot(o, d, length, r, num0, main):
        p = o
        points = [p]
        rads = [r]
        n0 = randint(4, 6) if main else 4
        for j in range(n0):
            pp = p + d * length / n0 + jitter(0.021)
            points.append(pp)
            rads.append(r * (1 - 0.804 * (j + 1) / n0))
            p = pp
        full.tube(points, rads, twig13, 5)
        proxy.tube(points, rads, twig13, 3)
        for i in range(num0):
            t0 = (i + R(0.24, 0.93)) / num0 * (n0 - 0.38) + 0.38
            j0 = int(t0)
            p = points[j0].lerp(points[j0 + 1], t0 - j0)
            if R(0, 1) < (0.95 if kind else 0.9):
                floretcluster(p, R(0.79, 1.19))
            if R(0, 1) < (0.624 if kind else 0.109):
                blade13(
                    full, p, d * 0.56 + jitter(0.822), R(0.028, 0.063), R(0.008, 0.015), choice(greens)
                )
        # A terminal cluster also drapes over the lower edge of the crown.
        floretcluster(points[-1], R(0.83, 1.13))
        return points

    stem = shoot(vv(0, 0, 0), up, R(0.72, 0.996), 0.0045, 13, True)
    base = R(0, tau)
    for j in range(6):
        ang = base + j * 2.39 + R(-0.35, 0.35)
        p = (j + R(0.37, 0.86)) / 6 * (len(stem) - 1) * 0.884
        i0 = int(p)
        o = stem[i0].lerp(stem[i0 + 1], p - i0)
        d = (xy(ang, R(0.46, 1.038), R(-0.21 if j < 3 else 0.18, 0.96))).normalized()
        shoot(o, d, R(0.251, 0.537) * (1.125 - j * 0.057), 0.0028, randint(5, 9), False)
    return full, proxy, num


def flowers13(kind):
    tag = "海棠" if kind else "早樱"
    detailed = bpy.data.collections.new("醉花樱 · " + tag + "花枝库")
    light = bpy.data.collections.new("醉花樱 · " + tag + "轻量预览")
    counts = []
    for j in range(5 if kind else 8):
        a, b, q = sprig13(j, kind)
        counts.append(q)
        label = tag + " · 花枝 %02d" % j
        for part, col, suf in [(a, detailed, "盛花"), (b, light, "预览")]:
            ob = assign13(label + suf, part.mesh(label + suf), Matrix.Identity(4), col)
            ob["花朵"] = q
    graph = instance13("醉花樱 · " + tag + "枝梢分布", detailed, light)
    print(tag, counts, flush=True)
    return graph, counts


gf13, cf13 = flowers13(0)
gr13, cr13 = flowers13(1)
