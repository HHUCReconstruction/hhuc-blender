def finish14(mm, title, smooth=True, xf=None):
    if len(mm.v):
        return assign13(title, mm.mesh(title, smooth), W if xf is None else xf)


def rock14(mm, x, y, z, rx, ry, h, mt=None, n=9):
    ang = R(0, tau)
    dx = R(-0.21, 0.21)
    dy = R(-0.23, 0.23)
    pts = []
    a0 = R(0, tau)
    for i, (t, w) in enumerate(
        [(-0.28, 0.63), (0.04, 0.96), (0.48, 1), (0.81, 0.8), (0.96, 0.54), (1.013, 0.19)]
    ):
        for j in range(n):
            a = tau * j / n + ang
            d = w * (1 + 0.115 * cos(a * 3 + a0) + R(-0.15, 0.12))
            pts.append(
                (
                    x + rx * (d * cos(a) + dx * t),
                    y + ry * (d * sin(a) + dy * t),
                    z + h * (t + R(-0.113, 0.084)),
                )
            )
    ff = [
        (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)
        for i in range(5)
        for j in range(n)
    ]
    mm.fill(pts, ff + [tuple(range(n))[::-1], tuple(range(5 * n, 6 * n))], mt or choice(rocks))


def grow14(tag, assets, items, smooth=False):
    lib = bpy.data.collections.new(tag + " · 植株库")
    for i, mm in enumerate(assets):
        name = tag + " %02d" % i
        assign13(name, mm.mesh(name, smooth), Matrix.Identity(4), lib)
    obj = scatter(tag, pointset(tag, items), instance13(tag, lib))
    obj["实例数"] = len(items)
    return obj


def strip14(pts):
    ar = np.asarray(pts)
    t = np.roll(ar, -1, axis=0) - np.roll(ar, 1, axis=0)
    t[0] = ar[1] - ar[0]
    t[-1] = ar[-1] - ar[-2]
    return np.c_[-t[:, 1], t[:, 0]] / np.linalg.norm(t, axis=1)[:, None]


def isle14(poly0):
    pts = sampled13(poly0, 0.428, True)[:-1]
    return [(float(x), float(y)) for x, y in pts]


def inside14(x, y, points):
    ans = False
    for (a, b), (c, d) in zip(points, points[1:] + points[:1]):
        if ((b > y) != (d > y)) and x < (c - a) * (y - b) / (d - b) + a:
            ans = not ans
    return ans


def top14(x, y):
    return 0.118
