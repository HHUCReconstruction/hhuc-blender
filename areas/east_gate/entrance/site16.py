group("175 | 校界 · 三处路口与接道")
random.seed(4613)
# In each local gate frame the camera outside the wall looks to +Y.
component("gate_pads")


def lines16(x1, x2, y1, y2, step, sw, z):
    # clip the diagonal yellow bars to the actual limits of the forecourt
    for side in [-1, 1]:
        for i in np.arange(-90, 90, step * sqrt(2)):
            a = max(x1, min((y1 - i) * side, (y2 - i) * side))
            b = min(x2, max((y1 - i) * side, (y2 - i) * side))
            if b - a > 0.079:
                line9((a, side * a + i), (b, side * b + i), sw, z, 0.0022, fresh)


def curb16(x0, x1, y, w, h=0.203):
    n = ceil(abs(x1 - x0) / 0.934)
    d = (x1 - x0) / n
    for k in range(n):
        box(x0 + d * (k + 0.5), y, 0.051, abs(d) - 0.006, w, h - 0.051, choice([bstr, curb, bstr]))


def fence16(a, b, y, h=1.87):
    n = round((b - a) / 3.01)
    d = (b - a) / n
    for j in range(n + 1):
        x = a + d * j
        box(x, y, 0.071, 0.305, 0.351, h + 0.08, slate)
        box(x, y, h + 0.14, 0.344, 0.381, 0.058, bstr)
        if j == n:
            break
        box(x + d * 0.5, y, 0.06, d, 0.231, 0.342, bstr)
        for z in [0.466, h - 0.24, h - 0.083]:
            box(x + d / 2, y, z, d, 0.048, 0.034, burn)
        for i in range(19):
            xx = x + d * (i + 0.5) / 19
            box(xx, y, 0.413, 0.018, 0.022, h - 0.405, burn)
            rod((xx, y, h), (xx, y, h + 0.08), 0.022, burn, 5, 0.002)


def boll16(x, y, z=0.119):
    cyl(x, y, z, 0.084, 0.115, slate)
    cyl(x, y, z + 0.114, 0.055, 0.688, gm)
    for h in [0.35, 0.578, 0.728]:
        cyl(x, y, z + h, 0.056, 0.062, rojo)
    cyl(x, y, z + 0.803, 0.056, 0.021, slate)


def pole16(x, y, z=0, h=6.211):
    cyl(x, y, z, 0.146, 0.483, lampblue, 16)
    rod((x, y, z + 0.46), (x, y, z + h), 0.094, gm, 14, 0.054)
    for u in [-1, 1]:
        pts = [
            (x, y, z + h - 0.472),
            (x + u * 0.48, y, z + h - 0.446),
            (x + u * 1.04, y, z + h - 0.23),
            (x + u * 1.224, y, z + h - 0.421),
        ]
        for a, b in zip(pts, pts[1:]):
            rod(a, b, 0.031, burn, 8)
        rod(pts[-1], (x + u * 1.224, y, z + h - 0.582), 0.091, burn, 16, 0.301)
        cyl(x + u * 1.224, y, z + h - 0.606, 0.261, 0.025, lampglass)


T = EE
pad16(-56, 67, -44, 0, 0.008, grass)
pad16(-158, 201, -44, -19, 0.073, asph)
pad16(-158, 201, -31.06, -29.37, 0.192, grass)
for x in np.arange(-154, 199, 6):
    for y in [-23.64, -26.9, -34.46, -38.27]:
        box(x, y, 0.074, 2.86, 0.112, 0.003, paint)
for y in [-43.26, -31.29, -29.16, -19.38]:
    box(21, y, 0.074, 357, 0.136, 0.003, paint)
pad16(-28, 28, -19.08, 1.15, 0.086, asph)
for k in [-1, 1]:
    poly(
        [
            (k * 15, -1.32),
            (k * 25, -11),
            (k * 33, -18.98),
            (k * 54, -18.98),
            (k * 54, 0.16),
            (k * 15, 0.16),
        ],
        0.081,
        0.054,
        grass,
    )
    for a, b in [
        ((k * 15, -1.32), (k * 25, -11)),
        ((k * 25, -11), (k * 33, -18.98)),
        ((k * 33, -18.98), (k * 54, -18.98)),
    ]:
        line9(a, b, 0.214, 0.075, 0.136, bstr)
pad16(-5.91, 6.11, -0.42, 21.64, 0.093, asph)
lines16(-19.35, 20.287, -18.78, -1.38, 1.869, 0.115, 0.09)
for k in [-1, 1]:
    for j in range(9):
        box(k * 5.49, j * 2.3 + 1.06, 0.096, 0.108, 1.74, 0.003, paint)
    for j in range(5):
        boll16(5.812 * k, 2.4 + j * 1.991, 0.087)
fence16(-48.2, -15.27, 0.55)
fence16(15.45, 52.6, 0.53)
flush("东门 · 晋陵北路入口与网格禁停区", 0.0022)
T = WW
pad16(-77, 189, -29.31, -19.26, 0.092, asph)
pad16(-11.12, 9.83, -19.34, 1.02, 0.084, asph)
pad16(-5.477, 6.78, -0.06, 20.46, 0.091, asph)
for k in [-1, 1]:
    pad16(min(8.67 * k, 46 * k), max(8.67 * k, 46 * k), -18.99, 1, 0.102, grass)
    pad16(min(11.36 * k, 43 * k), max(11.36 * k, 43 * k), -19.34, -16.77, 0.151, pave)
    curb16(min(11.27 * k, 43 * k), max(11.27 * k, 43 * k), -19.37, 0.163, 0.164)
    for j in range(6):
        box(k * (12 + j * 5.8), -24.91, 0.093, 2.82, 0.109, 0.003, paint)
    for j in range(5):
        boll16(5.66 * k, 0.97 + j * 1.46, 0.084)
crosswalk16(0.35, -12.515, 9.6, 4.65, 0.094)
box(0, -9.82, 0.091, 9.61, 0.328, 0.003, paint)
for k in [-1, 1]:
    for i in range(11):
        box(k * 11.872, -19.912 - 0.838 * i, 0.094, 3.664, 0.374, 0.003, paint)
for a in np.arange(46.527, 187, 6.133):
    box(a, -24.91, 0.093, 2.85, 0.104, 0.003, paint)
for i in range(4):
    pole16(5.907, 6.131 + i * 12.3, 0.071, 6.44)
fence16(18.4, 46.16, 1.93)
fence16(-42.4, -12.2, 0.55)
flush("西门 · 体育场南侧接道与人行过街", 0.002)
T = NN
pad16(-48.5, 51.5, -33.62, -15.51, 0.101, asph)
pad16(-48, 51, -15.55, -0.61, 0.119, pave)
pad16(-5.754, 5.754, -15.733, 0.341, 0.134, asph)
for k in [-1, 1]:
    pad16(min(6.2 * k, 50 * k), max(6.2 * k, 50 * k), -15.58, -11.17, 0.176, grass)
    for y in [-15.44, -11.22]:
        curb16(min(6.172 * k, 50 * k), max(6.172 * k, 50 * k), y, 0.204, 0.234)
    for j in range(4):
        boll16(k * (5.63 + 1.181 * j), -9.933, 0.12)
    for j in range(7):
        x = k * (7.84 + j * 6.47)
        for y in [-19.37, -22.614, -29.11]:
            box(x, y, 0.106, 3.33, 0.113, 0.003, paint)
    for y in [-25.764, -25.948]:
        box(k * 26.5, y, 0.105, 46.75, 0.093, 0.004, fresh)
crosswalk16(0.15, -24.68, 5.76, 17.68, 0.108)
for k in [-1, 1]:
    box(k * 4.354, -24.31, 0.104, 0.284, 16.44, 0.004, paint)
for k in [-1, 1]:
    for j in range(3):
        boll16(k * (5.91 + j * 1.487), -33.727, -0.006)
pad16(-44, 42, -37.06, -33.65, 0.137, pave)
flush("北门 · 临街斑马线、隔离带和人行道", 0.0015)
T = W
