def palm(x, y, h, r):
    global T
    T = palm_origin @ pose(x, y, 0, R(0, 6.28))
    for i in range(28):
        z = 0.024 + i * h / 28
        rr = (0.145 + 0.018 * sin(i * 0.412)) * r
        rod((0, 0, z), (0, 0, z + h / 28 + 0.014), rr, "树身 | 悬铃木", 12, rr + 0.026)
    for i in range(570):
        a = R(0, tau)
        z = h - R(0.15, min(h - 0.25, 2.08))
        r1 = 0.198 * r
        r2 = r1 + R(0.017, 0.173)
        rod(
            (cos(a) * r1, sin(a) * r1, z),
            (cos(a) * r2, sin(a) * r2, z - R(0.125, 0.42)),
            R(0.007, 0.018),
            "棕榈叶" + str(choice([6, 7, 8])),
            4,
            0.001,
        )
    for j in range(40):
        a = j * 2.3999
        el = 0.899 - j * 0.051 + R(-0.07, 0.07)
        q = Vector((cos(a), sin(a), 0))
        right = Vector((-sin(a), cos(a), 0))
        up = Vector((0, 0, 1))
        m = "棕榈叶" + str(random.randrange(6) if j < 34 else choice([5, 6, 8]))
        o = Vector((0, 0, h - 0.015 * j))
        hub = o + (q * cos(el) + up * sin(el)) * R(0.54, 0.77) * r
        rod(o, hub, 0.018, m, 6, 0.012)
        for k in range(24):
            aa = (k - 11.5) * 0.104
            v = (q * cos(el) + up * sin(el)) * cos(aa) + right * sin(aa)
            w = -sin(aa) * (q * cos(el) + up * sin(el)) + right * cos(aa)
            le = r * R(0.654, 0.932)
            p = hub + v * 0.38 * le
            u = hub + v * 0.74 * le - up * 0.051 * r
            tip = hub + v * le - up * R(0.104, 0.255) * r
            build(
                [
                    hub,
                    p - w * 0.026 * r,
                    p + w * 0.026 * r,
                    u - w * 0.027 * r,
                    u + w * 0.027 * r,
                    tip,
                    p + up * 0.013,
                    u + up * 0.024,
                ],
                [(0, 1, 6), (0, 6, 2), (1, 3, 7, 6), (6, 7, 4, 2), (3, 5, 7), (7, 5, 4)],
                m,
            )
    flush("棕榈 · 掌叶、叶柄及纤维干")
    T = palm_origin
