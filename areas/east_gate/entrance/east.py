group("176 | 东门 · 题名墙、四柱与石砌水幕")
T = EE
random.seed(36124)
# Inclined leading edge, bronze drip, alternating ashlar joints and narrow red granite edging.
xR = -7.18
xL = -18.61
wtop = -15.97
z0 = 0.139
z1 = 4.622
box(-12.877, 0.473, 0.021, 11.397, 1.093, 0.139, mah2)
prism16([(xL, z0), (xR, z0), (xR, z1), (wtop, z1)], 0, 1.03, mah)
prism16(
    [(xL + 0.66, z0), (xR - 0.038, z0), (xR - 0.038, 4.082), (wtop + 0.33, 4.082)], -0.021, 0.042, lineg
)


def leftE(z):
    return xL + 0.679 + (z - z0) * 0.589


for j in range(7):
    a = z0 + j * 0.563
    b = a + 0.556
    for k in range(12):
        right = xR - 0.058 - 1.248 * k + (0.632 if j % 2 else 0)
        v = min(xR - 0.056, right)
        u = right - 1.239
        if v <= leftE(a):
            continue
        if v > leftE(b):
            polyE = [(max(u, leftE(a)), a), (v, a), (v, b), (max(u, leftE(b)), b)]
            if leftE(a) < u < leftE(b):
                polyE.append((u, z0 + (u - xL - 0.679) / 0.589))
        else:
            polyE = [(max(u, leftE(a)), a), (v, a), (v, z0 + (v - xL - 0.679) / 0.589)]
        prism16(polyE, -0.059 - R(0.001, 0.009), 0.051, choice(gneiss))
for j in range(8):
    x = xR - 1.093 * (j + 0.5)
    box(x, -0.034, 4.091, 1.084, 0.083, 0.522, mah)
for j in range(6):
    l = j / 6
    r = (j + 1) / 6
    strip16(
        (xL + 0.309 + 2.64 * l, z0 + 4.39 * l),
        (xL + 0.309 + 2.64 * r - 0.003, z0 + 4.39 * r - 0.004),
        -0.071,
        0.092,
        0.522,
        mah,
    )
strip16((xL + 0.653, 0.146), (leftE(4.081), 4.081), -0.093, 0.046, 0.041, brong)
strip16((leftE(4.081), 4.081), (xR - 0.02, 4.081), -0.094, 0.043, 0.045, brong)
strip16((xL, 0.151), (wtop, 4.608), -0.067, 0.068, 0.052, gm)
box((wtop + xR) * 0.5, 0.483, 4.612, xR - wtop + 0.05, 1.14, 0.047, mah2)
box(xR - 0.014, 0.457, 0.07, 0.101, 1.057, 4.521, slab)
for j in range(4):
    x = -14.791 + j * 2.142
    for dx in [-0.153, 0.153]:
        box(x + dx, 0.172, 4.644, 0.028, 0.292, 0.126, gm)
    T = EE @ pose(x, 0.069, 4.838) @ Matrix.Rotation(-0.443, 4, "X")
    box(0, 0, -0.099, 0.483, 0.338, 0.164, slate)
    box(0, -0.173, -0.073, 0.43, 0.022, 0.121, lampglass)
    for i in range(9):
        box((i - 4) * 0.048, 0.165, -0.083, 0.023, 0.051, 0.137, slate)
T = EE
flush("东门 · 斜收边灰麻石题名墙和四盏照明", 0.004)
title16("东门", EE @ pose(-11.35, -0.059, 2.546), 1.873, 1.568, 0.105)
roman16(-11.32, -0.059, 1.385, 7.436, 0.404)
# Four separated square red piers frame a pedestrian entrance. Their cap members cross on the two diagonals.
cx = -5.08
for xx in [cx - 1.672, cx + 1.672]:
    for y in [0.398, 3.151]:
        box(xx, y, 0.085, 0.772, 0.776, 9.101, mah2)
        for j in range(11):
            box(xx, y, 0.101 + j * 0.826, 0.792, 0.79, 0.817, mah)
        box(xx, y, 9.181, 0.799, 0.801, 0.047, mah2)
        for k in [-1, 1]:
            box(xx + k * 0.398, y, 4.044, 0.018, 0.158, 0.28, lampblue if k < 0 else rojo)
        if y < 1:
            for k in [-1, 1]:
                box(xx + k * 0.119, -0.013, 4.131, 0.192, 0.043, 0.228, lampblue if k < 0 else rojo)
for k in [-1, 1]:
    thick(
        (cx - 1.661, 1.776 + k * 1.383, 8.857), (cx + 1.661, 1.776 - k * 1.383, 8.857), 0.269, 0.281, gm
    )
for y in [0.392, 3.14]:
    box(cx, y, 3.811, 2.586, 0.755, 0.653, mah)
    for j in [-1, 0, 1]:
        box(cx + j * 0.858, y - 0.387, 3.817, 0.851, 0.047, 0.639, mah)
for k in [-1, 1]:
    box(cx + k * 1.669, 1.786, 3.804, 0.758, 2.128, 0.638, mah)
box(cx, 2.124, 3.778, 3.44, 3.587, 0.338, cream0)
box(cx, 1.994, 0.048, 4.08, 4.215, 0.127, bstr)
for j in [-1, 1]:
    box(cx + j * 0.464, 0.101, 0.166, 0.068, 0.786, 0.118, gm)
    for m in range(9):
        x = cx + j * (1.24 - m * 0.038)
        box(x, 1.317 + m * 0.113, 0.174, 0.022, 0.051, 2.154, gm)
    for z in [0.29, 1.34, 1.964, 2.367]:
        box(cx + j * 1.119, 1.677, z, 0.304, 1.956, 0.048, gm)
for y in [1.177, 2.566]:
    cyl(cx, y, 3.706, 0.252, 0.076, lampglass, 24)
for h, n, z, w in [(0.397, "badge", 2.099, 0.583), (0.709, "street", 1.373, 0.491)]:
    box(cx - 1.648, -0.027, z, w + 0.024, 0.029, h + 0.025, metal)
    plane(cx - 1.648, -0.043, z + 0.01, w, h, "校门 · " + n)
rod((cx - 0.914, 0.453, 3.848), (cx - 0.914, 0.453, 2.979), 0.026, metal)
rod((cx - 0.914, 0.45, 2.988), (cx - 0.914, 0.135, 2.988), 0.029, metal)
box(cx - 0.914, 0.032, 2.942, 0.139, 0.341, 0.103, metal)
box(cx - 0.914, -0.136, 2.962, 0.121, 0.021, 0.071, seal)
for j in range(12):
    t = j / 12
    u = (j + 1) / 12

    def wire(a):
        return (xR + 1.61 * a, -0.063, 4.576 - 1.09 * a - 0.484 * sin(pi * a))

    rod(wire(t), wire(u), 0.014, white, 6)
flush("东门 · 十字顶梁、四根石柱和行人通道", 0.004)
# Guardroom behind the pedestrian bay, booth and security office on the north side
box(-8.915, 3.049, 0.022, 3.079, 4.047, 3.694, ash)
box(-8.421, 3.247, 3.684, 4.721, 4.41, 0.517, slate)
T = EE @ pose(-7.354, 2.948, 0, pi / 2)
band(0, -0.056, 1.271, 2.721, 1.513, 4, alu, "外窗0", 0.68)
box(0, -0.177, 1.202, 2.984, 0.448, 0.083, slab)
T = EE
flush("东门 · 门房、挑檐与传达窗", 0.006)
box(8.79, 3.628, 0.016, 6.916, 5.669, 3.742, eastpaint)
box(8.779, 3.624, 0.112, 7.013, 5.759, 0.554, lampblue)
box(8.66, 3.593, 3.708, 7.47, 6.015, 0.472, lampblue)
T = EE @ pose(5.262, 3.625, 0, -pi / 2)
band(0, -0.038, 1.16, 3.773, 1.654, 5, metal, "外窗0", 0.52)
for j in range(22):
    box(-1.882 + j * 0.179, -0.153, 1.164, 0.022, 0.021, 1.635, gm)
T = EE @ pose(8.794, 6.457, 0, pi)
band(0.94, -0.032, 1.172, 3.955, 1.654, 4, metal, "外窗4", 0.491)
for j in range(23):
    box(-1.01 + j * 0.176, -0.136, 1.169, 0.021, 0.021, 1.669, gm)
box(-2.296, -0.051, 0.14, 1.844, 0.13, 3.46, cream)
plane(-2.19, -0.133, 0.97, 0.957, 1.726, "校门 · booth")
plane(0.11, -0.16, 3.717, 6.819, 0.45, "校门 · police")
T = EE
flush("东门 · 校内侧联勤警务室与铁窗", 0.006)
# Retired cascade basin, as in the later photographs
box(10.304, 0.498, 0.077, 10.967, 1.057, 3.862, mah)
for x in [5.638, 15.04]:
    for j in range(6):
        box(x, -0.027, 0.107 + j * 0.634, 1.52, 0.057, 0.627, mah)
box(10.324, -0.079, 0.118, 7.99, 0.135, 3.755, soot)
for j in range(10):
    for i in range(8):
        x = 6.356 + i * 0.992
        box(
            x + 0.488,
            -0.157 - 0.021 * (j % 2),
            0.342 + 0.352 * j,
            0.986,
            0.112,
            0.341,
            choice(gneiss if j > 1 else [soot, bstr]),
        )
for i in range(3):
    box(10.318, -0.26, 0.844 + 1.042 * i, 7.966, 0.125, 0.076, bstr)
box(10.309, -0.176, 3.892, 8.087, 0.382, 0.102, bstr)
box(10.31, -0.951, 0.061, 11.301, 1.958, 0.205, soot)
for i in [-1, 1]:
    box(10.31 + i * 5.568, -0.954, 0.122, 0.179, 2.021, 0.384, bstr)
for j in range(17):
    x = 4.734 + 0.66 * (j + 0.5)
    box(x, -1.904, 0.139, 0.654, 0.187, 0.343, choice(gneiss))
    box(x, -1.904, 0.477, 0.656, 0.243, 0.071, slab)
    if j % 2 == 1:
        cyl(x, -0.957, 0.236, 0.038, 0.171, gm, 10)
for i in range(14):
    box(10.356, -1.083 + i * 0.062, 0.298, 10.954, 0.023, 0.041, burn)
flush("东门 · 右侧分层水幕墙与停喷水池", 0.006)
gate16(0.187, 4.819, 0.091, 19, "东门 · 不锈钢伸缩门、轮组与机头", 0.096, 1.694)
barrier16(4.483, 3.14, 4.293, -1, 0.097)
barrier16(-2.582, 3.092, 2.49, 1, 0.097)
box(0.04, 4.69, 0.087, 1.257, 2.161, 0.169, curb)
box(0.04, 4.83, 0.252, 1.144, 1.558, 1.027, gm)
T = EE @ pose(0.04, 5.622, 0, pi)
band(0, -0.014, 1.257, 1.123, 1.115, 2, gm, "外窗3", 0)
T = EE
for j in [-1, 1]:
    box(0.04 + j * 0.572, 4.83, 1.244, 0.041, 1.553, 1.103, "外窗2")
    for k in [-1, 1]:
        box(0.04 + j * 0.561, 4.83 + k * 0.736, 1.254, 0.07, 0.07, 1.153, gm)
band(0.04, 4.044, 1.257, 1.128, 1.13, 2, gm, "外窗2", 0)
box(0.04, 4.83, 2.361, 1.4, 1.771, 0.17, gm)
for x in [-0.841, 1.06]:
    for y in [3.75, 5.56]:
        for j in range(7):
            cyl(x, y, 0.089 + j * 0.114, 0.089, 0.115, burn if j % 2 else fresh, 16)
flush("东门 · 双道闸、中央岗亭和防撞柱", 0.005)
T = W
