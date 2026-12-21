group("144 | 南侧实训场 · 水泥地坪、训练弯线和坡道")
T = W
for j, (lo, hi) in enumerate(
    [
        ("787168", "bdb4aa"),
        ("6f685f", "bdb7ab"),
        ("827d76", "b8b1a5"),
        ("857e76", "c4bcae"),
        ("867f75", "b8b2a6"),
        ("736f68", "a9a499"),
    ]
):
    p = shade("工训 · 旧场地%d" % j, lo, hi, 0.854, 0.482, 0.0032)
    v = node("TexCoord", -1486, -638).outputs["Object"]
    a0 = p.inputs[0].links[0].from_socket
    for k, (freq, amt) in enumerate([(0.09, 0.33), (1.572, 0.22), (12, 0.164)]):
        f = noise(v, freq, -1280, -677 - 203 * k, 7)
        a0 = mult(
            a0,
            ramp(f, "564c42", "ffffff", -977, -697 - 203 * k, 0.311, 0.58),
            amt,
            -633 + k * 148,
            -628 - 244 * k,
        )
    link(mult(a0, "e4dace", 0.916, -127, -418), p.inputs[0])
mroad = ["工训 · 旧场地%d" % j for j in range(6)]


def panels12(x0, x1, y0, y1, nx, ny):
    slab12(x0, x1, y0, y1, 0.142, joint)
    dx = (x1 - x0) / nx
    dy = (y1 - y0) / ny
    for j in range(nx):
        for i in range(ny):
            x = x0 + j * dx
            y = y0 + i * dy
            gap = R(0.006, 0.014)
            slab12(x + gap, x + dx - gap, y + gap, y + dy - gap, 0.153, choice(mroad), 0.039)
            if R(0, 1) < 0.125:
                u = x + R(0.7, dx - 0.55)
                v = y + dy - 0.012
                for k in range(random.randint(3, 6)):
                    aa = u + R(-0.34, 0.34)
                    bb = v - R(0.084, 0.479)
                    line((u, v), (aa, bb), R(0.004, 0.021), 0.153, 0.002, joint)
                    u, v = aa, bb


panels12(181.93, 305.1, -61.31, -42.79, 24, 4)
panels12(181.93, 226.758, -42.79, -36.65, 9, 1)
panels12(232.5, 305.1, -42.79, -31.752, 14, 2)
panels12(210.128, 305.09, -68.65, -61.31, 19, 2)
slab12(226.75, 232.508, -42.794, -40.514, 0.146, pav)
slab12(181.777, 227.026, -36.704, -30.311, 0.134, pav)
slab12(232.463, 238.97, -31.757, -16.135, 0.103, asph)
slab12(221.03, 243.9, -74.08, -68.628, 0.122, pav)
for y in np.arange(-60.73, -43.0, 2.72):
    box(184.57, y, 0.153, 5.143, 0.073, 0.004, strips)
for x in np.arange(195.08, 221.89, 2.726):
    box(x, -39.057, 0.153, 0.074, 4.565, 0.004, strips)
for x in [246.363, 269.19, 284.59, 295.32]:
    for u in [-1, 1]:
        box(x + u * 1.365, -35.752, 0.153, 0.065, 5.164, 0.004, och)
        box(x + u * 0.835, -38.333, 0.153, 1.064, 0.077, 0.004, och)
for y in [-60.566, -48.37, -33.412]:
    for x in [213.643, 239.128, 292.103]:
        cyl(x, y, 0.151, 0.375, 0.014, slate, 32)
        cyl(x, y, 0.162, 0.319, 0.012, joint, 32)
        ring9(x, y, 0.174, 0.274, 0.009, alu, 24)
        for j in range(-3, 4):
            box(x, y + j * 0.066, 0.173, 0.36, 0.014, 0.003, slate)
for x in np.arange(237, 304, 6.451):
    box(x, -32.103, 0.154, 0.684, 0.373, 0.013, slate)
    for u in range(-7, 8):
        box(x + 0.042 * u, -32.105, 0.165, 0.023, 0.317, 0.008, joint)
flush("实训场 · 现浇板缝、补缝、雨篦和车位标线")
# The narrow raised black/yellow edging follows a reverse bend visible in panorama 46.
path = series(
    [
        (244.0, -47.6),
        (250.81, -46.53),
        (257.23, -47.32),
        (263.18, -49.596),
        (269.32, -51.84),
        (274.97, -52.17),
        (280.419, -50.526),
        (286.036, -47.35),
        (290.68, -46.62),
    ],
    28,
)
for side in [-1, 1]:
    lastp = None
    dist = 0
    for i, xy in enumerate(path):
        vc = path[min(len(path) - 1, i + 1)] - path[max(i - 1, 0)]
        q = xy + side * np.array([-vc[1], vc[0]]) * 3.76 / np.linalg.norm(vc)
        if lastp is not None:
            dist += np.linalg.norm(q - lastp)
            line(lastp, q, 0.131, 0.154, 0.036, och if dist % 3.12 < 1.22 else rub)
        lastp = q
for x, y in [(240.46, -61.8), (289.621, -62.48), (253.19, -60.11), (246.31, -55.27)]:
    for xx in [x - 0.721, x + 0.721]:
        rod((xx, y, 0.157), (xx, y, 0.334), 0.037, slate)
    rod((x - 1.095, y, 0.321), (x + 1.095, y, 0.321), 0.057, rub)
    for j in range(4):
        rod((x - 0.974 + j * 0.553, y, 0.321), (x - 0.711 + j * 0.553, y, 0.321), 0.06, och)
flush("实训场 · 黄黑弯线和低挡杆")
rampwall = "工训 · 坡道挡墙"
p = shade(rampwall, "817c71", "b9b5ab", 0.839, 1.73, 0.0032)
v = node("TexCoord", -1589, -644).outputs["Object"]
m0 = node("VectorMath", -1351, -665)
m0.operation = "MULTIPLY"
link(v, m0.inputs[0])
m0.inputs[1].default_value = (5.72, 5.72, 0.301)
link(
    mult(
        p.inputs[0].links[0].from_socket,
        ramp(noise(m0.outputs[0], 1.101, -1125, -567, 5), "453d2e", "ffffff", -817, -697, 0.303, 0.566),
        0.514,
        -369,
        -654,
    ),
    p.inputs[0],
)
# cross-section in x/z, closed wedge and independent concrete riding surface
rx = [245.71, 247.23, 259.99, 262.317, 266.446, 268.531, 281.829, 283.252]
rz = [0.154, 0.256, 2.044, 2.169, 2.169, 2.042, 0.253, 0.154]
for j in range(len(rx) - 1):
    x, u = rx[j : j + 2]
    hh, kk = rz[j : j + 2]
    build(
        [(xu, y, z) for y in (-67.713, -63.337) for xu, z in [(x, 0.081), (u, 0.081), (u, kk), (x, hh)]],
        [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)],
        rampwall,
    )
    thick((x, -65.525, hh - 0.022), (u, -65.525, kk - 0.022), 4.341, 0.063, mroad[1])
    for y in [-63.421, -67.623]:
        thick((x, y, hh + 0.024), (u, y, kk + 0.024), 0.185, 0.104, base12)
for x in np.linspace(247.11, 282.5, 8):
    z = np.interp(x, rx, rz)
    for y in [-63.429, -67.613]:
        cyl(x, y, z, 0.071, 0.836, strips, 10)
        cyl(x, y, z + 0.795, 0.076, 0.046, alu, 10)
for x in np.arange(248.4, 281.79, 2.641):
    z = np.interp(x, rx, rz)
    box(x, -63.332, 0.149, 0.012, 0.013, z - 0.149, joint)
    if z > 0.72:
        rod((x + 0.22, -63.36, 0.441), (x + 0.22, -63.285, 0.441), 0.059, joint, 12)
        for j in range(3):
            box(x + 0.22 + R(-0.067, 0.067), -63.33, 0.154, 0.025, 0.02, R(0.107, 0.263), base12)
flush("实训场 · 双向混凝土坡道、标杆和泄水孔", 0.003)
group("145 | 南侧实训场 · 高杆灯与弧顶棚")
T = W @ pose(236.65, -53.39)
cyl(0, 0, 0.151, 0.456, 0.174, base12, 12)
cyl(0, 0, 0.314, 0.293, 0.062, zinc, 12)
rod((0, 0, 0.36), (0, 0, 14.012), 0.168, strips, 14, 0.087)
box(0, -0.153, 0.709, 0.156, 0.044, 0.431, zinc)
for a in np.linspace(0, tau, 8, endpoint=False):
    cyl(0.231 * cos(a), 0.231 * sin(a), 0.366, 0.028, 0.048, steel, 6)
    rod((0, 0, 13.351), (0.969 * cos(a), 0.969 * sin(a), 13.562), 0.043, alu, 9)
for z, r in [(13.591, 0.962), (13.327, 0.468)]:
    ring9(0, 0, z, r, 0.034, metal, 24)
for i in range(8):
    a = i * tau / 8
    T = W @ pose(236.65, -53.39, 0, a) @ pose(0.945, 0, 13.608) @ Matrix.Rotation(radians(-42), 4, "Y")
    box(0, 0, -0.006, 0.595, 0.435, 0.178, slate)
    box(0, 0, -0.027, 0.548, 0.406, 0.037, zinc)
    box(0, 0, -0.032, 0.471, 0.337, 0.008, lampglass)
    for k in range(7):
        box(-0.205 + 0.066 * k, 0, 0.159, 0.023, 0.348, 0.043, joint)
flush("实训场 · 八头环形投光灯及钢柱", 0.004)
teal = "工训 · 绿蓝钢棚"
shade(teal, "388791", "90d1ce", 0.463, 1.437, 0.0014, 0.24)
T = W @ pose(228.154, -72.497, 0, pi)
box(0, 2.748, 0.042, 11.57, 5.223, 3.446, ash)
box(0, -2.535, 0.043, 11.552, 5.424, 3.521, roofr)
box(0, -5.292, 0.052, 11.652, 0.132, 1.765, base12)
for x in [-3.932, 0, 3.912]:
    w12(x, -5.339, 1.272, 2.841, 1.394, 4, zinc, "外窗3", True)
for v in [-5.472, 5.393]:
    for x in [-5.732, 5.732]:
        box(x, v, 0.083, 0.193, 0.19, 3.583, zinc)


def arch12(x):
    return 3.715 + 1.87 * (1 - (x / 6.33) ** 2)


for j in range(30):
    x = -6.33 + 12.66 * j / 30
    u = x + 12.66 / 30
    thick((x, 0.021, arch12(x)), (u, 0.021, arch12(u)), 11.94, 0.077, teal)
    rod((x, -5.929, arch12(x) + 0.034), (x, 5.968, arch12(x) + 0.034), 0.021, teal, 6)
    for v in [-5.75, 5.775]:
        rod((x, v, arch12(x) - 0.041), (u, v, arch12(u) - 0.041), 0.047, zinc, 7)
        if j % 2 == 0:
            rod((x, v, 3.605), (u, v, arch12(u) - 0.036), 0.025, alu, 7)
        else:
            rod((x, v, arch12(x) - 0.038), (u, v, 3.605), 0.025, alu, 7)
for v in [-5.754, 5.778]:
    box(0, v, 3.518, 12.416, 0.132, 0.154, alu)
T = W
flush("实训场 · 蓝绿弧面钢棚与三角桁架", 0.002)
