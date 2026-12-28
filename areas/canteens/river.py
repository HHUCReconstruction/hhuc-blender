group("91 | 河苑餐厅 · 东南角门厅与双拱侧门")
T = RIV
random.seed(20710)
# South and east wings meet above the diagonal entrance.
hg = 9.43
outline = [(-46, 0), (-9, 0), (0, 9), (0, 39.6), (-43.5, 39.6), (-43.5, 32.6), (-46, 32.6)]
poly(outline, 0.027, hg - 0.274, yellow)
poly(outline, 0.019, 1.435, foot)
box(-4.53, 4.53, 4.426, 9.14, 9.14, 4.766, yellow)
parapet(-23, 16.3, 46, 32.6, hg, 0.28, slate)
parapet(-21.75, 36.1, 43.5, 7, hg, 0.29, slate)
box(-4.482, 4.48, 3.984, 9.074, 9.068, 0.467, "河苑 · 蓝檐")
box(-4.48, 4.48, 3.936, 9.103, 9.085, 0.054, metal)
for y in np.arange(0.38, 8.9, 0.606):
    for x in np.arange(-8.65, -0.05, 0.61):
        if y < x + 8.84:
            box(x, y, 3.894, 0.603, 0.597, 0.046, frost)
for x, y in [(-8.99, 0.07), (-0.06, 9.07)]:
    cyl(x, y, 0.077, 1.011, 9.846, yellow, 48)
    cyl(x, y, 0.072, 1.036, 1.383, foot, 48)
    cyl(x, y, 9.923, 1.04, 0.057, slate, 48)
for k in range(4):
    a = 0.432 - k * 0.334
    poly([(-9 - a, -a), (a, -a), (a, 9 + a), (-9 - a, 9 + a)], 0.083 + k * 0.145, 0.154, stone)
box(-0.982, 0.947, 0.078, 0.769, 0.769, 3.855, "河苑 · 灰色立柱")
for z in np.arange(0.73, 3.84, 0.584):
    for x, y, w, d in [(-0.982, 0.557, 0.77, 0.009), (-0.592, 0.946, 0.009, 0.778)]:
        box(x, y, z, w, d, 0.009, seam)
for x, y in [(-2.46, 1.86), (-4.69, 2.91), (-1.88, 4.91)]:
    cyl(x, y, 3.865, 0.153, 0.041, lamp10, 20)
for a in range(2):
    T = RIV @ pose(-8.92, 0) if not a else RIV @ pose(0, 0.02, 0, pi / 2)
    band(4.45, -0.07, 5.716, 8.94, 2.723, 10, metal, None, 0.642, 0.126, 0.055)
    for j in range(6):
        box(j * 1.775, -0.133, 5.673, 0.082, 0.062, 2.801, fr)
    box(4.45, -0.12, 5.617, 8.99, 0.137, 0.111, alu)
T = RIV @ pose(-4.5, 4.5, 0, pi / 4)
marble = "河苑 · 芝麻黑门套"
shade(marble, "484546", "a09a95", 0.36, 31, 0.0008, 0.05)
box(0, -0.027, 0.141, 11.187, 0.139, 3.724, marble)
box(0, -0.123, 0.618, 4.972, 0.045, 2.952, shadow)
doors(0, -0.184, 0.674, 4.666, 2.836, 6, curtain9, steel)
for k in [-1, 1]:
    for j in range(2):
        u = k * (3.431 + j * 0.741)
        band(u, -0.127, 1.443, 0.51, 1.404, 1, alu, None, 0.72)
    box(k * 2.437, -0.193, 0.68, 0.128, 0.19, 2.99, steel)
box(0, -0.197, 3.54, 5.021, 0.184, 0.12, steel)
pic10(2.862, -0.13, 1.267, 0.382, 0.84, "exit")
showboard(-4.141, -0.418, 0.953, "notice")
showboard(4.048, -0.463, 0.953, "board")
showboard(4.842, -0.481, 0.953, "notice")
T = RIV @ pose(0, 4.138, 0, pi / 2)
# The generated letters extrude on both sides of their origin. Back -2 mm, face +36 mm.
sign9("河苑餐厅", 0, -0.017, 4.598, 1.09, 1.013, 1.917, signblue, 0.038, True)
for x in [5.86]:
    box(x, -0.168, 1.48, 0.442, 0.068, 7.079, jade)
flush("河苑 · 斜入口、转角柱、双侧通窗和门前台阶", 0.004)


def river_vault(x, y):
    """One closed double vault, shared by the south and northeast entrances."""
    # Estimated from the north-gate portal and panorama 90. Keep the old crowns,
    # centre spacing and spring line. The yellow edge wraps onto both skins.
    offset, outer, inner = 1.156, 1.214, 1.024
    spring, depth, fold = 3.12, 1.693, 0.089
    steps = 48
    section, caps, edges = [], [], []
    ends = {}
    # The two outside arcs meet at a single valley, above the two inner feet.
    section.append((0, sqrt(outer**2 - offset**2)))
    for side in (-1, 1):
        top, lining = [], []
        for j in range(steps + 1):
            t = pi * j / steps
            u = t if j <= steps // 2 else pi / 2 + (2 * j / steps - 1) * asin(offset / outer)
            if j == steps:
                top.append(0)
            else:
                top.append(len(section))
                section.append((side * (offset + outer * cos(u)), outer * sin(u)))
            lining.append(len(section))
            section.append((side * (offset + inner * cos(t)), inner * sin(t)))
        ends[side] = lining[-1]
        for j in range(steps):
            face = (top[j], top[j + 1], lining[j + 1], lining[j])
            if side < 0:
                face = face[::-1]
            caps.append(face)
            # Low yellow apron along the two outside spring lines.
            pair = top[j], top[j + 1]
            soffit = lining[j + 1], lining[j]
            edges.append((pair[::side], yellow if j < 3 else roofc))
            edges.append((soffit[::side], frost))
        edges.append(((lining[0], top[0])[::side], metal))
    caps.append((0, ends[-1], ends[1]))
    edges.append(((ends[-1], ends[1]), metal))

    n = len(section)
    points = [(x + u, y + v, spring + h)
              for v in (-depth, -depth + fold, 0.008) for u, h in section]
    panels = caps + [tuple(i + 2 * n for i in reversed(face)) for face in caps]
    finishes = [yellow] * len(panels)
    for (i, j), finish in edges:
        panels.extend(((i, i + n, j + n, j), (i + n, i + 2 * n, j + 2 * n, j + n)))
        finishes.extend((yellow, finish))
    # Share vertices across the fascia, soffit and sheeting, including the valley.
    build(points, panels, yellow)
    ids[-len(panels):] = finishes


def double(x, y):
    river_vault(x, y)
    box(x, y - 0.043, 0.526, 4.781, 0.11, 2.73, shadow)
    doors(x, y - 0.135, 0.54, 4.712, 2.592, 6, curtain9)
    box(x, y - 0.123, 0.47, 0.254, 0.147, 2.707, yellow)
    stairs(x, y - 2.19, 0.091, 5.636, 3, 0.364, 0.149)
    box(x, y - 0.544, 0.098, 5.633, 1.1, 0.44, stone)
    showboard(x + 0.503, y - 0.821, 0.82, "board")
    showboard(x + 1.404, y - 0.818, 0.82, "notice")


for side0 in range(4):
    T = [
        RIV @ pose(-46, 0),
        RIV @ pose(0, 0, 0, pi / 2),
        RIV @ pose(0, 39.6, 0, pi),
        RIV @ pose(-46, 32.6, 0, -pi / 2),
    ][side0]
    length = [36, 29, 43, 32.6][side0]
    start = [0, 10.297, 0, 0][side0]
    count = [5, 4, 6, 5][side0]
    for i in range(count):
        a = start + (i + 0.5) * length / count
        w = length / count - 0.75
        for z in [1.51, 5.735]:
            if (side0 == 0 and i == 1 or side0 == 1 and i == 3) and z < 2:
                continue
            if side0 == 2 and z < 2 and i % 2 == 0:
                box(a, -0.062, 0.17, 1.039, 0.137, 2.591, wood)
                box(a, -0.572, 2.784, 1.97, 1.331, 0.13, ash)
            else:
                band(
                    a,
                    -0.031,
                    z,
                    w if side0 < 2 else w * 0.687,
                    1.929 if z < 2 else 1.858,
                    8 if side0 < 2 else 6,
                    alu,
                    None,
                    0.736,
                )
                box(a, -0.084, z - 0.088, w if side0 < 2 else w * 0.71, 0.201, 0.088, metal)
                if side0 >= 2 and z < 2:
                    for u in np.arange(a - w * 0.34, a + w * 0.34, 0.135):
                        cyl(u, -0.113, z, 0.011, 1.935, metal, 6)
    if side0 == 0:
        double(10.8, 0)
    elif side0 == 1:
        # Looking south from the north gate the canteen is on the right.
        # Its last bay faces EAST across Qiushi Road, not towards the pool.
        river_vault(10.297 + 3.5 * 7.25, 0)
    for x in np.arange(start + 0.234, start + length, 14.44):
        roofpipe(x, -0.148, 9.27)
    flush("河苑 · " + ["南面双拱雨篷", "东面双拱与侧窗", "北侧厨房窗", "西侧成组侧窗"][side0], 0.004)
T = RIV
for x, y, w, d, h in [
    (-22.31, 21.94, 5.31, 4.92, 3.04),
    (-35.87, 37.42, 4.721, 4.272, 2.845),
    (-41.98, 21.66, 5.883, 3.81, 2.89),
]:
    box(x, y, hg, w, d, h, yellow)
    box(x, y, hg + h, w + 0.261, d + 0.274, 0.18, roofc)
    band(x, y - d / 2 - 0.049, hg + 0.943, 2.32, 1.371, 3, fr)
for x in np.arange(-44, -2, 4.21):
    for y in np.arange(1.55, 38, 6.1):
        if x < -42 and y > 32:
            continue
        box(x, y, hg + 0.004, 0.545, 0.533, 0.182, curb)
        box(x, y, hg + 0.186, 0.613, 0.618, 0.055, slab)
services(-37.52, 13.8, 5, 3, 9.46)
services(-34.1, 27.2, 6, 2, 9.47)
for x in [-38.5, -37.74, -36.98]:
    box(x, 20, 9.495, 0.628, 12, 0.68, metal)
for x in [-42.3, -30.26]:
    box(x, 26.62, 9.484, 4.44, 1.397, 0.603, alu)
T = RIV
for k in [-1, 1]:
    box(-43.55, 36.13 + 3.27 * k, 0.02, 0.376, 0.274, 10.13, yellow)
T = RIV @ pose(-46, 32.6, 0, -pi / 2)
for k in range(3):
    x = 1.029 + k * 1.224
    y = -2.162 if k % 2 else -0.91
    box(x, y, 0.08, 0.223, 0.242, 9.43, yellow)
for i in [0, 1]:
    for j in range(15):
        x = 5.66 - 0.309 * j if i == 0 else 1.33 + 0.309 * j
        z = 0.416 + i * 2.391 + j * 0.1594
        box(x, -0.83 - i * 1.426, z - 0.221, 0.332, 1.41, 0.221, stone)
        for y in [-0.134 - i * 1.426, -1.52 - i * 1.426]:
            if j % 2 == 0:
                cyl(x, y, z, 0.022, 1.071, steel, 7)
    for y in [-0.134 - i * 1.426, -1.52 - i * 1.426]:
        for z in [0.5, 1.069]:
            rod(
                ((5.66 if not i else 1.33), y, 0.416 + i * 2.391 + z),
                ((1.33 if not i else 5.66), y, 2.647 + i * 2.391 + z),
                0.029,
                steel,
            )
for x, z in [(0.435, 2.743), (6.518, 5.129)]:
    box(x, -1.543, z - 0.2, 1.552, 3, 0.2, slab)
    rail((x - 0.78, -3.025, z), (x + 0.78, -3.025, z), 1, 0.179, 0.012)
for x in [-0.18, 7.152]:
    box(x, -2.93, 0.082, 0.336, 0.357, 9.472, yellow)
box(3.46, -1.527, 9.33, 7.934, 3.15, 0.23, stone)
rail((-0.506, -3.09, 9.56), (7.425, -3.09, 9.56), 1.023, 0.151, 0.012)
box(3.36, -0.194, 0.127, 3.541, 0.424, 2.774, yellow)
for j in range(5):
    x = 17.05 + j * 3.777
    rod((x, -4.337, 0.114), (x, -4.337, 2.77), 0.058, white)
    rod((x, -4.337, 2.64), (x, -0.21, 3.211), 0.056, white)
    rod((x, -4.337, 1.717), (x, -2.24, 2.977), 0.033, white)
build(
    [
        (x, y, z)
        for x, y, z in [
            (17, -4.499, 2.65),
            (32.19, -4.499, 2.65),
            (32.19, -0.22, 3.243),
            (17, -0.22, 3.243),
        ]
    ],
    [(0, 1, 2, 3)],
    cloth,
)
flush("河苑 · 外楼梯、车棚、屋顶风机及管道")
