def plane(x, y, z, w, h, m, u=0, v=1):
    build(
        [(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y, z + h), (x - w / 2, y, z + h)],
        [(0, 1, 2, 3)],
        m,
        [(u, 0), (v, 0), (v, 1), (u, 1)],
    )


def band(x, y, z, w, h, count, fr=jade, glass=None, split=0.48, depth=0.092, fw=0.055):
    step = w / count
    for i in range(count):
        u = x - w / 2 + step * (i + 0.5)
        plane(u, y, z, step, h, glass or "外窗" + str(choice([0, 1, 2, 3, 3, 4, 5, 6, 7])))
    for i in range(count + 1):
        box(x - w / 2 + step * i, y - 0.016, z, fw, depth, h, fr)
    for a in [0, h - fw] + ([h * split] if split else []):
        box(x, y - 0.017, z + a, w + 0.01, depth, fw, fr)


def rail(a, b, h=1, spacing=0.17, r=0.013, m=steel):
    a = vv(*a)
    b = vv(*b)
    d = vv(0, 0, h)
    rod(a + d, b + d, r * 2, m, 12)
    rod(a + d * 0.062, b + d * 0.062, r * 1.18, m, 10)
    for i in np.linspace(0, 1, ceil((a - b).length / spacing) + 1):
        v = a.lerp(b, i)
        rod(v, v + d, r, m, 7)


def line9(a, b, w, z, h, m):
    global T
    x, y = a
    u, v = b
    t = T
    T = t @ pose(x, y, 0, atan2(v - y, u - x))
    l = hypot(u - x, v - y)
    box(l / 2, 0, z, l, w, h, m)
    T = t


def stairs(x, edge, z, w, n, d, h, mt=floor0):
    for i in range(n):
        y = edge + d * (i + 0.5)
        box(x, y, z - 0.05, w, d + 0.004, (i + 1) * h + 0.05, mt)
        box(x, y - d * 0.5 - 0.009, z + (i + 1) * h - 0.048, w + 0.014, 0.032, 0.048, mt)


def ring9(x, y, z, r, b, m, n=32):
    for j in range(n):
        a = j * tau / n
        t = (j + 1) * tau / n
        rod((x + r * cos(a), y + r * sin(a), z), (x + r * cos(t), y + r * sin(t), z), b, m, 6)


def globe(x, y, z, r, m):
    res = 12
    rows = [
        [
            (x + r * cos(t) * cos(a), y + r * sin(t) * cos(a), z + r * sin(a))
            for t in np.linspace(0, tau, res, endpoint=False)
        ]
        for a in np.linspace(-1.54, 1.54, 9)
    ]
    v = sum(rows, [])
    build(
        v,
        [
            (j * res + i, j * res + (i + 1) % res, (j + 1) * res + (i + 1) % res, (j + 1) * res + i)
            for i in range(res)
            for j in range(8)
        ],
        m,
    )


def bouquet(x, y, z=0):
    cyl(x, y, z, 0.098, 5.44, slate)
    cyl(x, y, z, 0.154, 0.58, slate)
    for k in range(10):
        a = tau * k / 10
        for b in [-1, 1]:
            last = (x + 0.098 * cos(a), y + 0.098 * sin(a), z + 3.8)
            for f in [0.33, 0.67, 1]:
                u = a + b * 0.31 * f
                r = 0.1 + 0.82 * f**1.44
                pt = (x + r * cos(u), y + r * sin(u), z + 3.8 + 1.65 * f)
                rod(last, pt, 0.016, slate, 6)
                last = pt
    for i, (r, h, n) in enumerate(
        [(0.92, 5.49, 18), (0.67, 5.16, 13), (0.446, 4.85, 9), (0.28, 4.56, 6)]
    ):
        ring9(x, y, z + h - 0.088, r, 0.022, slate)
        for a in np.linspace(0.13, tau + 0.13, n, endpoint=False):
            globe(x + r * cos(a), y + r * sin(a), z + h, 0.121, lampglass)
    flush("厚德楼 · 四层球灯花架")


def cage(x, y, z=0):
    cyl(x, y, z, 0.31, 1.08, steel)
    cyl(x, y, z, 0.093, 7.63, steel)
    for h in [1.07, 3.21, 5.38, 7.45]:
        ring9(x, y, z + h, 0.308 + (h - 1.07) * 0.112, 0.017, steel)
    for a in np.linspace(0, tau, 10, endpoint=False):
        rod(
            (x + 0.31 * cos(a), y + 0.31 * sin(a), z + 1.05),
            (x + 1.035 * cos(a), y + 1.035 * sin(a), z + 7.54),
            0.018,
            steel,
            7,
        )
    for j in range(4):
        a = j * pi / 2 + pi / 4
        u = x + 0.96 * cos(a)
        v = y + 0.96 * sin(a)
        rod((x, y, z + 7.28), (u, v, z + 7.63), 0.032, steel)
        box(u, v, z + 7.49, 0.38, 0.32, 0.15, slate)
        box(u, v, z + 7.48, 0.32, 0.26, 0.018, "灯罩")
    flush("广场 · 锥笼投光灯")
