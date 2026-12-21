group("156 | 醉花樱 · 近景花枝和含苞花序")
# Place the close study at an outward-growing real branch tip on the same tree used in the wide views.
x, y, w, h, tree, blooms, tipdata, xf = inst13[29]
endpoints = [G13.inverted() @ xf @ v[0] for v in tipdata]
root = max((v for v in endpoints if 1.93 < v.z < 4.36), key=lambda v: -v.x + 0.14 * v.y)
azimuth = -1.659
MT = G13 @ pose(*root, azimuth)
random.seed(503210)
hmm = Mesh13()


def bouquet13(p, axis, num, radius, order):
    u, v = basis(axis)
    phase = R(0, tau)
    a = axis.normalized()
    for i in range(num):
        t = phase + i * 2.397
        d = (a * R(0.376, 1.219) + u * cos(t) + v * sin(t)).normalized()
        hold = p + d * R(0.024, 0.046) + a * 0.013
        n = (d * 0.74 + a * 0.492 + jitter(0.275)).normalized()
        tmp = hold - n * 0.003
        hmm.tube(
            [p, p.lerp(tmp, 0.58) + up * 0.0026, tmp, hold],
            [0.00081, 0.00066, 0.00071, 0.001],
            choice([calyx, greens[0]]),
            6,
        )
        if R(0, 1) < 0.13:
            hmm.ell(hold + n * 0.004, n, 0.0046, 0.0078, bud, 9)
            hmm.tube([hold - n * 0.005, hold + n * 0.003], [0.0012, 0.00345], calyx, 7)
        else:
            floret13(hmm, hold, n, radius * R(0.857, 1.101), 0, True)
            u1, v1 = basis(n)
            for ang in np.arange(0, 6.24, tau / 5):
                ev = u1 * cos(ang) + v1 * sin(ang)
                mid = hold + ev * 0.0035 - n * 0.002
                hmm.polygon(
                    [
                        hold - n * 0.007,
                        mid + n.cross(ev) * 0.0019,
                        hold + ev * 0.0076 - n * 0.002,
                        mid - n.cross(ev) * 0.0019,
                    ],
                    calyx,
                )


def closebranch(pts, dia, step, r):
    hmm.tube(pts, [dia * (1 - 0.86 * i / (len(pts) - 1)) for i in range(len(pts))], twig13, 9, 0.119)
    for i in range(len(pts) - 1):
        a, b = pts[i : i + 2]
        for j in range(step):
            p = a.lerp(b, (j + R(0.27, 0.76)) / step)
            d = vv(R(-0.78, 0.72), R(-1.02, 0.43), R(-1.23, -0.057)).normalized()
            q = p + R(0.008, 0.023) * d
            hmm.tube([p, q], [0.00124, 0.000918], calyx, 5)
            bouquet13(q, d, randint(3, 5), r, i)
            if R(0, 1) < 0.306:
                blade13(hmm, p, d + jitter(0.5), R(0.022, 0.053), R(0.004, 0.009), choice(greens[:3]))


closebranch(
    [
        vv(0, 0, 0),
        vv(0.104, -0.114, 0.027),
        vv(0.214, -0.256, 0.048),
        vv(0.34, -0.397, 0.067),
        vv(0.446, -0.51, 0.094),
        vv(0.538, -0.575, 0.134),
    ],
    0.0097,
    2,
    0.0166,
)
closebranch(
    [
        vv(0.214, -0.256, 0.048),
        vv(0.284, -0.379, 0.112),
        vv(0.351, -0.443, 0.142),
        vv(0.418, -0.519, 0.177),
    ],
    0.0047,
    2,
    0.0171,
)
closebranch(
    [
        vv(0.34, -0.397, 0.067),
        vv(0.264, -0.431, 0.038),
        vv(0.154, -0.496, 0.013),
        vv(0.102, -0.535, -0.043),
    ],
    0.0044,
    2,
    0.0181,
)
closebranch(
    [
        vv(0.446, -0.51, 0.094),
        vv(0.351, -0.511, 0.087),
        vv(0.266, -0.559, 0.068),
        vv(0.163, -0.601, 0.053),
    ],
    0.0042,
    2,
    0.01779,
)
assign13("醉花樱 · 五瓣花、花丝和红褐萼筒", hmm.mesh("五瓣近景枝 · 花蕾与开花"), MT)


def closecam13():
    global T
    T = MT
    a = (0.298, -1.104, -0.129)
    b = (0.287, -0.531, 0.038)
    view13(
        11,
        "花萼与春樱近景",
        a,
        b,
        31,
        "f695-4",
        0.344,
        1920,
        1.778,
        (Vector(a) - Vector(b)).length,
        0.0 + 5.6,
    )
    T = G13
