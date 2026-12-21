# Folded corollas, dentate tips and central disc florets, intended for the near cluster only.
def close14(mm, o, normal, r, mt, detail=True):
    d = normal.normalized()
    a, b = basis(d)
    ph = R(0, tau)
    ext = R(-0.24, 0.19)
    for j in range(8):
        t = ph + tau * j / 8 + R(-0.047, 0.047)
        u = a * cos(t) + b * sin(t)
        v = -a * sin(t) + b * cos(t)
        rr = r * R(0.907, 1.064)
        tilt = ext + R(-0.183, 0.17)
        turn = R(-0.147, 0.147)
        pp = []
        rows = 17
        cols = 17
        for l in range(rows):
            f = l / (rows - 1)
            for m in range(cols):
                w = m / (cols - 1) * 2 - 1
                length = (
                    0.078
                    + 0.942 * f
                    + f**5 * (0.023 * cos(3 * pi * w + 0.38) - 0.117 * w**6 + 0.007 * cos(13 * w + j))
                )
                wd = (0.048 + 0.294 * sin(pi * 0.61 * f) ** 1.41) * w
                ht = (
                    0.161 * sin(f * 2.72)
                    + tilt * f**2.75
                    + w * w * (0.031 + f * 0.026)
                    + turn * w * f**1.51
                    + 0.021 * sin(3.5 * pi * w + 0.21) * f**1.21
                )
                pp.append(o + rr * (u * length + v * wd + d * ht))
        mm.fill(
            pp,
            [
                (l * cols + m, (l + 1) * cols + m, (l + 1) * cols + m + 1, l * cols + m + 1)
                for l in range(rows - 1)
                for m in range(cols - 1)
            ],
            mt,
        )
        for m in [3, 6, 9, 12, 15]:
            mm.tube(
                [pp[l * cols + m] + d * 0.000047 for l in range(1, 15)],
                [0.000092 * (1 - l / 22) for l in range(14)],
                mt,
                3,
            )
    mm.ell(o + d * r * 0.046, d, r * 0.207, r * 0.093, anther14, 24)
    for i in range(128):
        t = i * 2.399964
        rad = 0.196 * sqrt((i + 0.31) / 128)
        h = r * (0.118 + 0.091 * (rad / 0.203) ** 1.4)
        v = a * cos(t) + b * sin(t)
        z = o + d * h + r * v * rad
        mm.tube([z - d * 0.00184, z, z + d * 0.00055], [0.00048, 0.00079, 0.00053], anther14, 5)
        if i > 63:
            for k in range(3):
                arm = a * cos(k * tau / 3 + t) + b * sin(k * tau / 3 + t)
                mm.tube(
                    [z, z + d * 0.00103 + arm * 0.00041, z + d * 0.00124 + arm * 0.00064],
                    [0.00023, 0.000216, 0.00009],
                    choice([anther14, "醉花樱 · 花药"]),
                    4,
                )
    for i in range(9):
        t = i * tau / 9
        v = a * cos(t) + b * sin(t)
        blade13(mm, o - d * 0.004, v - d * 0.287, r * 0.287, 0.00268, flowergreen[3], 0.129)
