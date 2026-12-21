def prism16(pts, y, d, mt):
    n = len(pts)
    build(
        [(x, y + v, z) for v in [0, d] for x, z in pts],
        [tuple(range(n)), tuple(range(n, 2 * n))[::-1]]
        + [(i, i + n, n + (i + 1) % n, (i + 1) % n) for i in range(n)],
        mt,
    )


def strip16(p1, p2, y, d, w, m):
    a, b = p1
    c, e = p2
    r = 0.5 * w / hypot(c - a, e - b)
    x = (b - e) * r
    z = (c - a) * r
    prism16([(a - x, b - z), (c - x, e - z), (c + x, e + z), (a + x, b + z)], y, d, m)


def ellipse16(x, y, z, rx, rz, r, mt, n=48):
    for j in range(n):
        a = j * tau / n
        b = (j + 1) * tau / n
        rod((x + rx * cos(a), y, z + rz * sin(a)), (x + rx * cos(b), y, z + rz * sin(b)), r, mt, 9)


def raised16(x, y, z, w, h, m):
    box(x, y, z, w, 0.05, h, m)
    frame(x, y - 0.029, z, w, h, 0.027, 0.02, alu)


def crosswalk16(x, y, w, d, level):
    for j in range(round(d / 0.91)):
        box(x, y + d / 2 - j * 0.91 - 0.254, level, w, 0.426, 0.003, paint)


def gate16(a, b, y, n, title, ground=0.135, height=1.51, reverse=False):
    w = (b - a) / n
    for j in range(n + 1):
        x = a + w * j
        for sd in [-1, 1]:
            Y = y + sd * 0.273
            box(x, Y, ground + 0.138, 0.036, 0.042, height - 0.265, gm)
            box(x, Y, ground + 0.168, 0.065, 0.06, 0.172, slate)
            for h0 in [0.24, 0.57, 1.128, height - 0.214]:
                rod((x, Y - 0.044, ground + h0), (x, Y + 0.044, ground + h0), 0.026, steel, 8)
            if j % 2 == 0:
                rod((x, Y - 0.043, ground + 0.086), (x, Y + 0.043, ground + 0.086), 0.086, burn, 16)
                rod((x, Y - 0.057, ground + 0.086), (x, Y + 0.057, ground + 0.086), 0.039, gm, 12)
            if j < n:
                for l, h0 in enumerate([0.22, 0.722]):
                    h1 = h0 + 0.611
                    for k in [-1, 1]:
                        thick(
                            (x, Y + k * 0.026, ground + (h1 if k == 1 else h0)),
                            (x + w, Y + k * 0.026, ground + (h0 if k == 1 else h1)),
                            0.024,
                            0.027,
                            gm,
                        )
                    rod(
                        (x + w * 0.5, Y - 0.049, ground + (h0 + h1) * 0.5),
                        (x + w * 0.5, Y + 0.049, ground + (h0 + h1) * 0.5),
                        0.027,
                        brong,
                        10,
                    )
        for k in range(8):

            def loop(i):
                return (
                    x,
                    y - 0.273 * cos(pi * i / 8),
                    ground + height - 0.144 + 0.145 * sin(pi * i / 8),
                )

            rod(loop(k), loop(k + 1), 0.024, gm, 9)
        box(x, y, ground + 0.199, 0.046, 0.571, 0.044, burn)
        if j % 4 == 1:
            box(x, y - 0.302, ground + 0.86, 0.039, 0.018, 0.287, fresh)
    x = a if not reverse else b
    box(x, y, ground + 0.11, 0.343, 0.659, height - 0.064, gm)
    box(x, y - 0.341, ground + 0.2, 0.287, 0.036, height - 0.243, slate)
    for k in range(7):
        box(x, y - 0.367, ground + 0.28 + k * 0.051, 0.228, 0.017, 0.018, alu)
    for k in [-1, 1]:
        rod(
            (x - 0.128, y + k * 0.339, ground + 0.104),
            (x + 0.128, y + k * 0.339, ground + 0.104),
            0.105,
            burn,
            14,
        )
    box(x, y, ground + height + 0.018, 0.394, 0.686, 0.068, slate)
    box(x, y - 0.368, ground + height - 0.413, 0.261, 0.031, 0.281, lampblue)
    flush(title, 0.0021)


def barrier16(x, y, d, sign=1, z=0.12):
    box(x, y, z, 0.294, 0.328, 1.108, slate)
    box(x, y - 0.166, z + 0.074, 0.251, 0.022, 0.949, fresh)
    box(x, y, z + 1.094, 0.303, 0.343, 0.071, burn)
    for j in range(12):
        box(
            x + sign * d * (j + 0.5) / 12,
            y,
            z + 0.927,
            d / 12 + 0.001,
            0.069,
            0.086,
            paint if j % 2 else rojo,
        )
