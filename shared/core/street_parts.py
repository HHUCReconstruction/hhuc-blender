def pic10(x, y, z, w, h, n):
    plane(x, y, z, w, h, "展板印刷 · " + n)


def wall10(x1, x2, y, z, d, h, m):
    box((x1 + x2) / 2, y, z, x2 - x1, d, h, m)


def rect10(a, b, c, d, z, h, m):
    box((a + b) / 2, (c + d) / 2, z, b - a, d - c, h, m)


def line(a, b, w, z, h, m):
    line9(a, b, w, z, h, m)


def thick(a, b, w, h, m):
    global T
    A = Vector(a)
    B = Vector(b)
    l = (A - B).length
    tm = T
    T = T @ pose(*((A + B) * 0.5)) @ (B - A).to_track_quat("X", "Z").to_matrix().to_4x4()
    box(0, 0, -h * 0.5, l, w, h, m)
    T = tm


def arcpts(cx, cy, r, a, b, n):
    return [(cx + r * cos(u), cy + r * sin(u)) for u in np.linspace(a, b, n + 1)]


def ringpart(x, y, r1, r2, a, b, z, h, mt, n=48):
    poly(arcpts(x, y, r2, a, b, n) + arcpts(x, y, r1, b, a, n), z, h, mt)


def doors(x, y, z, w, h, num=4, glass=clear9, trim=steel):
    band(x, y, z, w, h, num, trim, glass, 0.804, 0.109, 0.065)
    box(x, y - 0.06, z + h * 0.77, w, 0.134, 0.119, trim)
    for j in range(num):
        l = w / num
        u = x + l * (j - 0.5 * (num - 1))
        box(u, y - 0.065, z, l - 0.033, 0.06, 0.16, trim)
        xx = u + (-1 if j % 2 else 1) * (0.5 * l - 0.139)
        for a in [z + 0.69, z + 1.48]:
            rod((xx, y - 0.049, a), (xx, y - 0.157, a), 0.017, trim)
        cyl(xx, y - 0.153, z + 0.603, 0.021, 0.957, trim, 10)


def upright(txt, x, y, z, w, h, space, m, dep=0.042):
    for j, ch in enumerate(txt):
        sign9(ch, x, y, z + (len(txt) - 1 - j) * space, w, h, 0, m, dep)


def tree10(x, y, h=11, w=9, z=0.095, con=False):
    a = plant(x, y, h, w, z, spruce if con else choice(bigtree[:3]), "北区 · 行道树")
    if not con and h < 8:
        cyl(x, y, z, 0.012 * h, 0.77, lime, 9)


def hedge(x, y, length, d=0.95, vertical=False, z=0.089):
    for t in np.arange(-length / 2, length / 2, 0.65):
        bush(
            x + (R(-0.115, 0.115) if vertical else t),
            y + (t if vertical else R(-0.115, 0.115)),
            R(0.84, 1.23) * d,
            R(1.36, 1.92) * d,
            z,
        )


def lamp(x, y, z=0.08):
    cyl(x, y, z, 0.086, 3.9, slate, 9)
    cyl(x, y, z, 0.151, 0.42, slate)
    rod((x, y, 3.84), (x, y, 4.2), 0.118, metal, 12, 0.314)
    cyl(x, y, 4.16, 0.299, 0.182, lampglass)
    cyl(x, y, 4.347, 0.342, 0.057, slate)


def roofpipe(x, y, h):
    cyl(x, y, 0.074, 0.063, h, metal, 10)
    for z in np.arange(0.4, h, 2.3):
        cyl(x, y, z, 0.074, 0.039, alu, 10)


def treestrip(a, b, n, hs=12, ws=9, scatter=0.76, con=False):
    for x, y in np.linspace(a, b, n):
        tree10(
            x + R(-scatter, scatter),
            y + R(-scatter, scatter),
            hs * R(0.86, 1.19),
            ws * R(0.81, 1.18),
            0.077,
            con,
        )


def showboard(x, y, z, f):
    box(x, y, z, 0.768, 0.043, 1.043, metal)
    pic10(x, y - 0.023, z + 0.02, 0.73, 1, f)
    for k in [-1, 1]:
        rod((x + 0.31 * k, y, z - 0.28), (x + 0.31 * k, y, z + 1.04), 0.015, steel)
        rod((x + 0.31 * k, y + 0.44, z - 0.28), (x + 0.31 * k, y, z + 0.97), 0.015, steel)


def batchview(n):
    flush(n, 0.005)


def cove(x, y, z, w, l, mt, trim):
    for i in [-1, 1]:
        pts = [
            (x + a * w / 2, y + b * l / 2, z + (1 - b * i) * 0.98)
            for a, b in [(-1, 0), (1, 0), (1, i), (-1, i)]
        ]
        build(pts, [(0, 1, 2, 3)], mt)
        rod(pts[2], pts[3], 0.087, trim)
        for a in np.arange(-w / 2, w / 2, 0.343):
            rod((x + a, y, z + 1.014), (x + a, y + i * l * 0.5, z + 0.038), 0.02, mt, 6)
        for a in [-w / 2, w / 2]:
            build(
                [
                    (x + a, y, z + 1),
                    (x + a, y, z - 0.16),
                    (x + a, y + i * l / 2, z - 0.16),
                    (x + a, y + i * l / 2, z),
                ],
                [(0, 1, 2, 3)],
                oldw,
            )


RIV = W @ pose(54.63, 183.17)
SEA = W @ pose(341.4, 206.9)
ACT = W @ pose(9.76, 138.61, 0, pi / 2)
SPD = W @ pose(-186.12, 165.72)
WC = W @ pose(-17.08, 162.71)
