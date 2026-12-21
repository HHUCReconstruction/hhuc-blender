# Flowering season follows the October east-gate footage and p410. The field remains independent from the spring cherry collections.
group("167 | 海苑 · 波斯菊花田和弯曲田埂")
random.seed(48647)
T = W
flowers14 = [
    living("花田 · 花瓣 %d" % i, a, b, b, 0.31, 0.618, 71)
    for i, (a, b) in enumerate(
        [
            ("a11e5c", "ed599a"),
            ("dc5286", "ffb4d3"),
            ("a01d60", "e04486"),
            ("e284bc", "ffcce1"),
            ("ebe5dc", "fffdf9"),
            ("c12b75", "ff77bd"),
            ("ce7c16", "ffd54e"),
            ("a31637", "eb3b58"),
        ]
    )
]
anther14 = material14("花田 · 金色筒状花", "b47314", "ffd642", 94, 0.61, 0.00044)
flowergreen = [
    living("花田 · 羽状叶 %d" % i, a, b, b, 0.238)
    for i, (a, b) in enumerate(
        [("40581e", "748732"), ("5b7020", "abb746"), ("30491b", "667d26"), ("4a5720", "99a33b")]
    )
]


def cosmos14(mm, o, normal, r, mt, detail=True):
    d = normal.normalized()
    a, b = basis(d)
    ph = R(0, tau)
    tilt = R(-0.107, 0.377)
    for j in range(8):
        t = j * pi / 4 + ph + R(-0.08, 0.08)
        u = a * cos(t) + b * sin(t)
        v = -a * sin(t) + b * cos(t)
        q = o + d * r * 0.02
        rr = r * R(0.866, 1.052)
        bend = tilt + R(-0.12, 0.116)
        if detail:
            rows = []
            for l, w, h in [
                (0.161, 0.066, 0.0),
                (0.47, 0.179, 0.147),
                (0.83, 0.316, 0.136 + bend * 0.482),
                (0.972, 0.29, 0.141 + bend),
            ]:
                for m in [-1, 0, 1]:
                    rows.append(
                        q
                        + rr
                        * (
                            u * (l + (0.056 * abs(m) if l > 0.96 else 0))
                            + v * (m * w)
                            + d * (h + 0.051 * m * m)
                        )
                    )
            mm.fill(
                rows,
                [
                    (k * 3 + i, k * 3 + i + 3, k * 3 + i + 4, k * 3 + i + 1)
                    for k in range(3)
                    for i in range(2)
                ],
                mt,
            )
        else:
            mm.polygon(
                [
                    q + u * 0.09 * r,
                    q + (0.626 * u - v * 0.264 + d * 0.117) * rr,
                    q + (0.929 * u - v * 0.327 + d * bend) * rr,
                    q + (u * 1.05 + d * (bend + 0.1)) * rr,
                    q + (0.91 * u + v * 0.33 + d * bend) * rr,
                    q + (0.62 * u + v * 0.266 + d * 0.117) * rr,
                ],
                mt,
            )
    mm.ell(o + d * r * 0.078, d, 0.214 * r, 0.145 * r, anther14, 8)
    if detail:
        for i in range(16):
            t = tau * i / 16
            f = o + (a * cos(t) + b * sin(t)) * r * 0.148 + d * r * 0.212
            mm.ell(f, d, 0.036 * r, R(0.036, 0.071) * r, anther14, 4)


def swatch14(index, rich=False):
    mm = Mesh13()
    num = 17 if not rich else 7
    for i in range(num):
        o = vv(R(-0.429, 0.429), R(-0.429, 0.429), 0)
        d = xy(R(0, tau), R(0.041, 0.22), R(0.46, 1.072))
        g = choice(flowergreen)
        pt = [o, o + d * 0.343 + jitter(0.032), o + d * 0.677 + jitter(0.031), o + d]
        mm.tube(pt, [0.0053, 0.0043, 0.0032, 0.0021], g, 4)
        for j in range(5 if not rich else 9):
            t = R(0.124, 0.735)
            v = xy(j * 2.399 + index, R(0.047, 0.152), R(0.037, 0.132))
            p0 = o + d * t
            mm.tube([p0, p0 + v], [0.00234, 0.00093], g, 3)
            for k in range(3 if not rich else 6):
                blade13(
                    mm,
                    p0 + v * R(0.24, 0.872),
                    v + jitter(0.138),
                    R(0.053, 0.135),
                    R(0.003, 0.009),
                    g,
                    0.06,
                )
        for j in range(2 if i % 3 == 0 else 1):
            t = pt[-1]
            if j:
                t = pt[2] + xy(R(0, tau), R(0.07, 0.214), R(0.12, 0.3))
                mm.tube([pt[2], t], [0.0034, 0.0021], g, 4)
            if i % 6 == 5:
                mm.ell(t, d, 0.014, 0.017, verts14[1], 6)
                continue
            c = choice([0, 1, 2, 3, 4, 4, 5, 5, 1, index % 6]) if index < 13 else choice([6, 6, 6, 7])
            cosmos14(
                mm, t, xy(R(0, tau), R(0.05, 0.91), R(0.36, 1.1)), R(0.037, 0.061), flowers14[c], rich
            )
    return mm


field14 = [
    (367.41, 159.31),
    (375.95, 157.41),
    (393.23, 164.97),
    (414.69, 158.17),
    (427.56, 148.96),
    (423.95, 128.83),
    (427.07, 111.86),
    (417.91, 86.17),
    (393.08, 86.16),
    (371.34, 90.33),
    (360.78, 103.92),
    (361.43, 126.73),
    (361.69, 144.11),
]
fieldPoly = isle14(field14)
pathsoil = material14("海苑 · 田埂和花土", "3f3924", "89724a", 1.74, 0.91, 0.008)
poly(fieldPoly, 0.087, 0.046, pathsoil)
flush("海苑 · 不规则田埂和花床")
turflo = material14("海苑 · 叶丛底色", "2f461b", "727c32", 2.76, 0.92, 0.009)
poly(
    isle14([(392 + (x - 392) * 0.991, 125 + (y - 125) * 0.992) for x, y in field14]),
    0.127,
    0.029,
    turflo,
)
flush("海苑 · 植株底层")
bulk = []
fine = []
ct14 = [swatch14(i) for i in range(16)]
detail14 = [swatch14(i, True) for i in range(8)]
for y in np.arange(85.9, 165.4, 0.743):
    for x in np.arange(360.63, 428.69, 0.743):
        xx = x + R(-0.185, 0.185)
        yy = y + R(-0.204, 0.204)
        if not inside14(xx, yy, field14):
            continue
        wave = (
            0.087 * sin(0.61 * xx + 0.148 * yy)
            + 0.083 * cos(0.378 * yy - 0.273 * xx)
            + 0.084 * sin(0.12 * xx + 0.3 * yy)
        )
        f = R(0.835, 1.07) + wave
        if (
            abs(xx - 387.71 - 3.22 * sin(0.14 * yy)) < 0.463
            or abs(yy - 109.86 - 0.257 * (xx - 389) - 1.85 * cos(0.255 * xx)) < 0.396
        ):
            f *= 0.29
        if 370.41 < xx < 378.7 and 126.07 < yy < 136.75:
            for i in range(3):
                fine.append(
                    (
                        (xx + R(-0.28, 0.28), yy + R(-0.34, 0.34), 0.139),
                        (0, 0, R(0, tau)),
                        (1.021, 1.021, f * R(0.92, 1.033)),
                        randint(0, 7),
                    )
                )
        else:
            bulk.append(
                ((xx, yy, 0.143), (0, 0, R(0, tau)), (R(0.91, 1.22), R(0.91, 1.22), f), randint(0, 12))
            )
for x, y in [(353.74, 121.54), (345.238, 146.226), (351.33, 102.41), (356.83, 129.756), (349.24, 95.74)]:
    for k in range(80):
        xx, yy = x + R(-2, 2), y + R(-4.3, 4.3)
        if away14(xx, yy, 1.47):
            bulk.append(
                ((xx, yy, 0.116), (0, 0, R(0, tau)), (0.93, 0.93, R(0.481, 0.771)), randint(13, 15))
            )
# Clear the narrow maintenance slot and focus the close camera on a live plant in the same bed.
fine = [it for it in fine if hypot(it[0][0] - 372.62, it[0][1] - 127.92) > 0.97]
run_part("macro14")
heroFlower = Mesh13()
macroOrigin = vv(372.62, 128.219, 1.053)
stem0 = vv(372.72, 128.31, 0.117)
heroFlower.tube(
    [stem0, stem0 + vv(-0.032, 0.013, 0.31), macroOrigin + vv(0.043, -0.011, -0.23), macroOrigin],
    [0.005, 0.0042, 0.0034, 0.0022],
    flowergreen[2],
    9,
)
for j in range(12):
    a = j * 2.365
    p = stem0.lerp(macroOrigin, 0.054 + 0.061 * j)
    u = xy(a, 0.182, 0.091)
    heroFlower.tube([p, p + u], [0.0019, 0.00084], flowergreen[2], 5)
    for k in range(9):
        blade13(
            heroFlower,
            p + u * R(0.113, 0.977),
            u + jitter(0.156),
            R(0.061, 0.12),
            R(0.002, 0.007),
            choice(flowergreen),
        )
close14(heroFlower, macroOrigin, vv(-0.21, -0.714, 0.854), 0.0615, flowers14[0], True)
for x, y, z, c in [
    (0.18, 0.089, -0.043, 4),
    (-0.159, 0.19, 0.027, 3),
    (-0.084, 0.21, -0.094, 1),
    (0.05, 0.092, -0.131, 4),
]:
    pt = macroOrigin + vv(x, y, z)
    heroFlower.tube(
        [stem0, stem0.lerp(pt, 0.55) + jitter(0.073), pt], [0.0045, 0.003, 0.002], flowergreen[1], 6
    )
    close14(heroFlower, pt, vv(R(-0.336, 0.48), R(-0.69, 0.07), 1), R(0.048, 0.066), flowers14[c], True)
finish14(heroFlower, "海苑 · 近景波斯菊与羽状叶", True)
grow14("海苑 · 花田混植", ct14, bulk)
grow14("海苑 · 羽状叶、金色花蕊与双层花瓣", detail14, fine)
print("Field clumps", len(bulk), len(fine), flush=True)
