group("96 | 水文化长廊 · 粉墙黛瓦、诗文与透空花格")
T = WC
random.seed(22703)
wallz = 0.21


def cap(x, w, z):
    box(x, 0.16, z, w + 0.111, 0.492, 0.064, slab)
    box(x, 0.158, z + 0.067, w + 0.19, 0.595, 0.058, wal)
    box(x, 0.159, z + 0.121, w + 0.226, 0.625, 0.056, slab)
    # Solid ridge and overlapping convex tile courses
    for sgn in [-1, 1]:
        for xx in [x - w * 0.5, x + w * 0.5]:
            build(
                [(xx, 0.167, z + 0.515), (xx, 0.167, z + 0.151), (xx, 0.163 + sgn * 0.331, z + 0.151)],
                [(0, 1, 2)],
                wal,
            )
        build(
            [
                (a, y, t)
                for a, y, t in [
                    (x - w * 0.5 - 0.105, 0.16, z + 0.491),
                    (x + w * 0.5 + 0.105, 0.16, z + 0.491),
                    (x + w * 0.5 + 0.105, 0.16 + sgn * 0.391, z + 0.171),
                    (x - w * 0.5 - 0.105, 0.16 + sgn * 0.391, z + 0.171),
                ]
            ],
            [(0, 1, 2, 3)],
            roofc,
        )
        for a in np.linspace(x - w * 0.5 - 0.088, x + w * 0.5 + 0.088, round(w / 0.141) + 2):
            for j in range(4):
                p = j / 4
                q = (j + 1) / 4
                rod(
                    (a, 0.16 + sgn * 0.397 * p, z + 0.523 - 0.316 * p),
                    (a, 0.16 + sgn * 0.397 * q, z + 0.523 - 0.316 * q),
                    0.045,
                    roofc,
                    10,
                    0.053,
                )
            rod(
                (a, 0.16 + sgn * 0.383, z + 0.218),
                (a, 0.16 + sgn * 0.417, z + 0.191),
                0.052,
                roofc,
                12,
                0.044,
            )
        a = x + sgn * (w * 0.5 + 0.061)
        rod((x, 0.16, z + 0.553), (a, 0.16, z + 0.553), 0.055, roofc)
        prev = (a, 0.16, z + 0.553)
        for j in range(1, 6):
            v = j / 5
            p = (a + sgn * 0.229 * v, 0.16, z + 0.553 + 0.173 * v**2)
            rod(prev, p, 0.058 - 0.029 * v, roofc, 10, 0.054 - 0.026 * v)
            prev = p


def panel(x, y, z, w, h, n, m=wood):
    box(x, y, z, w, 0.059, h, m)
    pic10(x, y - 0.032, z + 0.016, w - 0.033, h - 0.033, n)
    frame(x, y - 0.033, z, w, h, 0.015, 0.03, m)


def whitewall(a, b, z):
    wall10(a, b, 0.176, wallz, 0.352, z - wallz, wal)
    wall10(a, b, 0.176, 0.084, 0.389, 0.13, slab)
    cap(0.5 * (a + b), b - a, z)


def tracery(x, z, w, h, d=0.207):
    m = black
    y = 0.093
    frame(x, y, z, w, h, 0.038, 0.118, m)
    frame(x, y, z + d, w - 2 * d, h - 2 * d, 0.035, 0.081, m)
    for k in [-1, 1]:
        for j in range(2):
            aa = x + k * (w / 2 - j * d)
            for t in [-1, 1]:
                rod(
                    (aa, y, z + (h if t == 1 else 0)),
                    (x + k * (w / 2 - d), y, z + (h - d if t == 1 else d)),
                    0.016,
                    m,
                    6,
                ) if j == 0 else None
        for a, b in [(0, 1), (1, 0)]:
            start = z + d
            end = z + h - d
            if a:
                pt = lambda t, u: (x + (t - 0.5) * (w - 2 * d), y, z + (h * 0.5) + k * (h * 0.5 - d * u))
                count = 5
            else:
                pt = lambda t, u: (x + k * (w * 0.5 - d * u), y, start + (end - start) * t)
                count = 11
            prev = pt(0, 0)
            for j in range(1, count + 1):
                to = pt(j / count, j % 2)
                rod(prev, to, 0.018, black, 5)
                if j % 3 == 0:
                    rod(
                        tuple((Vector(prev) + Vector(to)) * 0.5),
                        pt(j / count, 1 - j % 2),
                        0.014,
                        black,
                        5,
                    )
                prev = to


whitewall(-2.058, 2.417, 2.731)
for i, (x, z, w, h) in enumerate(
    [
        (-1.451, 0.632, 0.96, 1.431),
        (0.005, 1.703, 1.303, 0.672),
        (0.005, 0.374, 1.323, 0.708),
        (1.473, 0.621, 0.979, 1.426),
    ]
):
    panel(x, -0.031, z, w, h, "ink" + str(i))
# The three strokes are openings with a deep charcoal return inside, following the 21 panorama.
xc = -3.141
hw = 1.139


def bend(t):
    return 0.903 - 0.483 * sin(t * pi) ** 1.21 + 0.195 * sin(t * 2 * pi - 0.398) + 0.115 * t**12


levels = np.linspace(0.203, 3.046, 43)
for k in [-1, 1]:
    for i, (a, b) in enumerate(zip(levels, levels[1:])):

        def seg(h):
            t = (h - 0.203) / 2.843
            ctr = bend(t)
            return [0.084, ctr - 0.098, ctr + 0.098, hw]

        u = seg(a)
        v = seg(b)
        for j in [0, 1, 2]:
            y0 = 0.003 if j != 1 else 0.301
            y1 = 0.355
            pts = [
                (xc + k * o, y, z)
                for y in [y0, y1]
                for o, z in [(u[j], a), (u[j + 1], a), (v[j + 1], b), (v[j], b)]
            ]
            build(pts, [(0, 1, 2, 3), (4, 5, 6, 7)], wal if j != 1 else black)
            for r, q in [(0, 3), (1, 2)]:
                build(pts, [(r, q, q + 4, r + 4)], black if (j == 0 or (j == 2 and r == 0)) else wal)
    box(xc + k * 0.081, 0.162, 0.211, 0.016, 0.318, 2.865, black)
box(xc, 0.28, 0.201, 0.157, 0.015, 2.99, black)
box(xc, 0.175, 3.045, hw * 2, 0.353, 0.31, wal)
box(xc, 0.176, 0.077, hw * 2, 0.402, 0.136, slab)
cap(xc, hw * 2, 3.352)
whitewall(-7.891, -5.623, 3.157)
panel(-6.814, -0.039, 1.639, 0.812, 1.157, "work0", black)
panel(-6.613, -0.038, 0.502, 1.087, 0.711, "work1", black)
tracery(-4.954, 0.238, 1.305, 2.468, 0.191)
panel(-4.95, 0.041, 0.444, 0.872, 0.944, "work2", black)
for k in [-1, 1]:
    box(-4.953 + k * 0.635, 0.121, 0.096, 0.067, 0.092, 0.282, black)
for j in range(3):
    box(-5.634 + 0.038 * j, 0.126, 2.47 + 0.185 * j, 0.219, 0.348, 0.182, slate)
cap(-5.821, 0.694, 2.924)
flush("长廊 · 水字深槽、校训和四方原迹诗牌", 0.0027)
a = 2.939
spacing = 1.867
w = 1.515
for i in range(4):
    x = a + spacing * (i + 0.5)
    tracery(x, 0.495, w, 2.469, 0.232)
    if i > 0:
        panel(x, 0.045, 0.809, 0.851, 1.841, "painting" + str(i - 1), black)
for i in range(5):
    box(a + i * spacing, 0.174, 0.216, 0.347, 0.346, 3.073, wal)
box(a + 2 * spacing, 0.174, 0.218, 4 * spacing + 0.344, 0.343, 0.277, wal)
box(a + 2 * spacing, 0.174, 2.963, 4 * spacing + 0.347, 0.35, 0.312, wal)
box(a + 2 * spacing, 0.169, 0.085, 4 * spacing + 0.356, 0.388, 0.135, slab)
cap(a + 2 * spacing, 4 * spacing + 0.355, 3.272)
whitewall(10.579, 12.32, 3.647)
whitewall(12.32, 13.07, 3.169)
upright("水文化长廊", 11.438, -0.017, 0.624, 0.27, 0.314, 0.461, black, 0.042)
for j in range(9):
    x = -8.372 - j * 0.514
    box(x, 0.259, 0.217, 0.471, 0.296, 2.251, slate)
    box(x, 0.094, 0.331, 0.055, 0.033, 1.83, curb)
for z in [0.491, 2.101]:
    box(-10.392, 0.063, z, 4.741, 0.078, 0.059, metal)
# Small queue markers follow the lane beneath the canopy.
for j in range(8):
    x = -15.221 + j * 4.356
    y = -1.216
    box(x, y, 0.095, 0.306, 0.306, 0.039, seal)
    rod((x, y, 0.13), (x, y, 0.68), 0.145, yellow, 14, 0.036)
    cyl(x, y, 0.635, 0.043, 0.08, black, 12)
    if j < 7:
        for l in range(12):
            pt = lambda f: (x + f * 4.356, y, 0.678 - 0.121 * sin(pi * f))
            rod(pt(l / 12), pt((l + 1) / 12), 0.008, cloud, 5)
flush("长廊 · 四面透空花格、三幅山水与端墙", 0.002)
group("97 | 水文化长廊 · 膜结构、钢桁架与后楼")
T = W
rect10(-37.57, 2.684, 165.614, 175.72, 0.018, 8.02, oldw)
parapet(-17.448, 170.663, 40.747, 10.374, 8.077, 0.445, ash)
for i in range(10):
    x = -35.512 + i * 3.979
    for z in [1.708, 4.807]:
        band(x, 165.543, z, 2.774, 1.019, 3, alu, None, 0)
        box(x, 165.44, z - 0.068, 2.954, 0.237, 0.09, slab)
    box(x - 1.896, 165.49, 0.073, 0.292, 0.397, 7.63, char)
    if i % 2:
        roofpipe(x - 1.66, 165.182, 7.856)
box(-17.151, 165.214, 7.467, 40.91, 1.062, 0.139, slab)
for j in range(23):
    x = -37.158 + 1.831 * j
    rod((x, 165.447, 6.905), (x, 164.886, 7.527), 0.056, ash, 6)
rect10(-32.246, -27.244, 169.678, 175.62, 8.03, 1.96, slate)
box(-29.747, 172.662, 10.031, 5.438, 6.263, 0.184, tin)
services(-35.47, 169.327, 2, 3, 8.165)
for x in np.arange(-22, 2, 4.44):
    box(x, 171, 8.126, 0.327, 8.984, 0.262, curb)
flush("长廊 · 后排高窗与排水管")
component("water_gallery/gallery_span")


def canopy(x1, x2, y1, y2):
    a = (x1 + x2) / 2
    b = (y1 + y2) / 2

    def p(u, v):
        return (
            a + (x2 - x1) * u * 0.5,
            b + (y2 - y1) * v * 0.5,
            7.595
            + 0.465 * (1 - u * u + 1 - v * v)
            + 2.356 * (1 - (u * u + v * v) ** 0.5 / 1.414214) ** 5.25,
        )

    for u, v in [(-1, -1), (1, -1), (1, 1), (-1, 1)]:
        rod((a, b, 8.394), (p(u, v)[0], p(u, v)[1], 7.341), 0.028, metal, 8)
        rod((a, b, 8.291), p(0.39 * u, 0.39 * v), 0.032, alu, 8)
    for j in range(4):
        for l in range(9):

            def vrt(f, t):
                v, w = [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)][j : j + 2]
                return p((v[0] + (w[0] - v[0]) * f) * t, (v[1] + (w[1] - v[1]) * f) * t)

            rod(vrt(0, l / 9), vrt(0, (l + 1) / 9), 0.016, slab, 6)
    for j in range(22):
        for k in range(22):
            build(
                [
                    p(-1 + (j + dx) / 11, -1 + (k + dy) / 11)
                    for dx, dy in [(0, 0), (1, 0), (1, 1), (0, 1)]
                ],
                [(0, 1, 2, 3)],
                cloth,
            )
    cyl(a, b, 8.26, 0.055, 2.621, metal)
    cyl(a, b, 10.841, 0.151, 0.068, "锈铁")


component("water_gallery/gallery_ribs")
flush("长廊 · 十片张拉膜、钢架和檐下吊灯")
T = WC
for x in [-8.3, 5.9]:
    area("长廊 · 天光漫反射", (x, -3.915, 5.735), 417, 6.46, (1, 0.937, 0.834), (x, 0, 1.982))
