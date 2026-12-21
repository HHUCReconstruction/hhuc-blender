def sprig(a, b, scale):
    v = Vector(b) - Vector(a)
    rod(a, b, 0.005 * scale, "竹叶 · 3", 5, 0.0018)
    for j in range(11):
        root = Vector(a) + (0.04 + 0.92 * j / 11) * v
        ang = atan2(v.y, v.x) + (-1 if j % 2 else 1) * R(0.35, 1.36)
        along = Vector((cos(ang), sin(ang), R(-0.68, 0.07))) * R(0.11, 0.23) * scale
        across = Vector((-sin(ang), cos(ang), R(-0.45, 0.45))) * R(0.009, 0.025) * scale
        center = root + 0.44 * along + Vector((0, 0, 0.021 * scale))
        build(
            [
                root,
                center + across,
                center + Vector((0, 0, 0.006 * scale)),
                center - across,
                root + along,
            ],
            [(0, 2, 1), (0, 3, 2), (1, 2, 4), (2, 3, 4)],
            "竹叶 · %d" % random.randrange(7),
        )
