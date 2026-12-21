group("171 | 西园 · 林坡、青砖与镶边")
random.seed(5172)
T = W


def pixelw(u, v):
    return (X0 + 0.046 * (v - 471) - 0.0038 * (u - 781), Y0 + 0.046 * (u - 781) + 0.0038 * (v - 471))


edgepix = [
    (45, 262),
    (70, 211),
    (119, 187),
    (202, 190),
    (249, 224),
    (316, 254),
    (363, 300),
    (348, 359),
    (291, 402),
    (237, 440),
    (236, 475),
    (280, 511),
    (379, 525),
    (464, 559),
    (527, 608),
    (555, 673),
    (566, 733),
    (549, 810),
    (510, 885),
    (442, 929),
    (376, 929),
    (315, 904),
    (270, 859),
    (231, 780),
    (206, 725),
    (192, 648),
    (159, 577),
    (147, 527),
    (145, 487),
    (147, 447),
    (128, 414),
    (98, 385),
    (56, 339),
]
shore = isle14([pixelw(*p) for p in edgepix])
sh = np.array(shore)
nh = strip14(sh)
bx, by = pixelw(190, 463)
ba = -0.004
print("Bridge and shore", bx, by, sh.min(0), sh.max(0), flush=True)
# signed distance and grade, sampled at 18 cm in W
xx0 = -142
yy0 = -45
du = 0.18
gx, gy = np.meshgrid(np.arange(xx0, -69, du), np.arange(yy0, 56, du))
dist = np.full(gx.shape, 1e6)
wet = np.zeros_like(gx, bool)
for (a, b), (c, d) in zip(shore, shore[1:] + shore[:1]):
    k = slice(max(0, int((b - 7 - yy0) / du)), int((b + 7 - yy0) / du))
    j = slice(max(0, int((a - 7 - xx0) / du)), int((a + 7 - xx0) / du))
    dist[k, j] = np.minimum(dist[k, j], (gx[k, j] - a) ** 2 + (gy[k, j] - b) ** 2)
    if abs(b - d) > 0.000001:
        k = slice(max(0, int((min(b, d) - yy0) / du)), int((max(b, d) - yy0) / du) + 2)
        wet[k] ^= ((b > gy[k]) != (d > gy[k])) & (gx[k] < (c - a) * (gy[k] - b) / (d - b) + a)
dist = np.sqrt(dist)
dist[wet] *= -1


def cap(x):
    return np.minimum(1.0, np.maximum(0.0, x))


def ease(x):
    a = cap(x)
    return a * a * (3 - 2 * a)


def knoll(x, y, w, h, amp):
    return amp * np.exp(-(((gx - x) / w) ** 2) - ((gy - y) / h) ** 2)


noiseg = (
    0.031 * np.sin(0.72 * gx + np.sin(gy))
    + 0.014 * np.sin(1.7 * gy + gx * 0.67)
    + 0.004 * np.sin(4 * gx + gy * 2.52)
)
u0 = (gx - X0) * cos(pa) + (gy - Y0) * sin(pa)
v0 = -(gx - X0) * sin(pa) + (gy - Y0) * cos(pa)
land = (
    0.116
    + (0.202 + noiseg) * ease((7.8 - dist) / 5.5)
    + knoll(-129, 39, 9, 8, 0.25)
    + knoll(-114, 42, 8, 6, 0.676)
    + knoll(-131, 24, 6, 6, 0.32)
    + knoll(-104, 0, 9, 8, 0.27)
    + knoll(-130, -15, 10, 11, 0.389)
    + knoll(-96, 45, 6, 4, 0.233)
)
land += (
    noiseg
    * 0.395
    * ease((gx + 141) / 2)
    * ease((-82 - gx) / 5)
    * ease((gy + 44) / 4)
    * ease((54 - gy) / 3)
)
land = np.maximum(0.125, land)
q0 = np.hypot(u0 * 0.94, v0 - 0.61)
mound = 0.37 + 1.016 * ease((6.81 - q0) / 4.64) + 0.064 * np.sin(u0 * 1.44 + v0) * ease((q0 - 1.89) / 2)
landing = ease((2.7 - np.abs(u0) + 0.196 * (-v0 - 4)) / 0.62) * ease((-v0 - 1.9) / 0.59)
mound = mound * (1 - landing) + landing * (0.359 + 0.997 * cap((5.0 + v0) / 3.15))
land = land * (1 - ease((8.3 - q0) / 2.1)) + mound * ease((8.3 - q0) / 2.1)
land = 0.085 + (land - 0.085) * ease((dist + 0.38) / 0.94)
land = 0.113 + (land - 0.113) * ease((gx + 140) / 1.25) * ease((-70.25 - gx) / 1.85) * ease(
    (gy + 44.77) / 1.57
) * ease((55.4 - gy) / 1.65)


def val15(x, y, grid=land):
    g, h = (x - xx0) / du, (y - yy0) / du
    j, i = int(g), int(h)
    if j < 0 or i < 0 or j + 1 >= grid.shape[1] or i + 1 >= grid.shape[0]:
        return 0.114 if grid is land else 30
    a, b = g - j, h - i
    return float(
        (1 - b) * ((1 - a) * grid[i, j] + a * grid[i, j + 1])
        + b * ((1 - a) * grid[i + 1, j] + a * grid[i + 1, j + 1])
    )


def dry(x, y, r=0.25):
    return val15(x, y, dist) > r


nums = np.arange(gx.size, dtype="i").reshape(gx.shape)
ii = nums[:-1, :-1].ravel()
st = gx.shape[1]
terr = mesh(
    "西园 · 池岸与林下连坡",
    np.c_[gx.ravel(), gy.ravel(), land.ravel()].tolist(),
    np.c_[ii, ii + 1, ii + 1 + st, ii + st].tolist(),
    turf14,
    True,
    0,
    False,
)
mi = terr.data
mi_idx = np.zeros(len(mi.loops), "i")
mi.loops.foreach_get("vertex_index", mi_idx)
mi.uv_layers.new(name="西园 · 按米展开").data.foreach_set(
    "uv", np.c_[gx.ravel(), gy.ravel()][mi_idx].astype("f").ravel()
)
routes = []
peb = Mesh13()
verges = []
fall = []


def path15(path, w=1.22, pebb=True):
    arr = sampled13(path, 0.302, False)
    nn = strip14(arr)
    b = w * 0.5
    off = 0.135
    k = len(routes)
    routes.append((arr, w))
    rows = round(w / 0.155)

    def trans(i, t, d):
        x, y = arr[i] * (1 - t) + arr[i + 1] * t + (nn[i] * (1 - t) + nn[i + 1] * t) * d
        return (x, y, val15(x, y) + 0.035 + 0.0008 * k)

    for i in range(len(arr) - 1):

        def quad(t, u, c, d, h):
            return [
                (x, y, z + h)
                for x, y, z in [trans(i, t, c), trans(i, u, c), trans(i, u, d), trans(i, t, d)]
            ]

        build(quad(-0.002, 1.002, -b - off, b + off, -0.005), [(0, 1, 2, 3)], gran2)
        for j in range(rows):
            c = -b + j * w / rows
            d = c + w / rows
            build(quad(0.006, 0.994, c + 0.002, d - 0.002, 0), [(0, 1, 2, 3)], choice(greys))
        for side in [-1, 1]:
            pp = quad(0.002, 0.998, side * b, side * (b + off), 0.001)
            build(
                pp + [(x, y, z - 0.085) for x, y, z in pp],
                [(0, 1, 2, 3), (3, 2, 6, 7), (1, 0, 4, 5)],
                gran,
            )
            if pebb:
                for r in range(4):
                    for d in [0.021, 0.066, 0.111]:
                        x, y, z = trans(i, (r + R(0.26, 0.74)) / 4, side * (b + d + R(-0.009, 0.009)))
                        peb.ell(
                            vv(x, y, z + 0.001),
                            xy(R(0, pi), 1, 0.014),
                            R(0.012, 0.019),
                            R(0.023, 0.039),
                            choice([gran2, greys[2], gran, greys[1]]),
                            5,
                        )
            for j in range(3):
                x, y, z = trans(i, R(0, 1), side * (b + R(0.19, 0.69)))
                verges.append((x, y))
            if pebb:
                for j in range(randint(1, 5)):
                    x, y, z = trans(i, R(0, 1), side * (b + R(-0.54, 0.18)))
                    fall.append((x, y, z + 0.003))
    if len(verts) > 43000:
        flush("西园 · 随坡青砖路 %02d" % k)


path15(
    [
        (-145.1, 15.08),
        (-139, 15.21),
        (-134.44, 16.72),
        (-130, 19.31),
        (-126.57, 17.69),
        (bx, by + 4.23),
        (bx, by + 2.38),
    ],
    1.22,
)
path15(
    [
        (bx, by - 2.47),
        (bx, by - 4.1),
        (-128.37, 3.4),
        (-133.72, 1.61),
        (-137.84, 4.83),
        (-139, 10.51),
        (-139, 15.21),
    ],
    1.19,
)
path15(
    [
        (bx, by - 4.12),
        (-119, 5.49),
        (-113.49, 7.33),
        (-107.79, 10.96),
        (-103.1, 15.28),
        (-99.04, 21.19),
        (-98.33, 26.73),
        (-101.7, 30.18),
        (-107.1, 31.82),
        (-112, 32.88),
        (-118.27, 34.32),
        (-121.09, 34.26),
        (-124.37, 29.58),
        (-128.31, 23.69),
        (-130, 19.31),
    ],
    1.27,
)
path15(
    [
        (-121.1, 34.26),
        (-119.88, 39.15),
        (-115.89, 43.52),
        (-111.56, 46.85),
        (-103.73, 47.73),
        (-96.31, 50.67),
        (-84.3, 50.83),
        (-70.15, 50.91),
    ],
    1.26,
)
path15(
    [
        (-101.7, 30.18),
        (-98.19, 33.65),
        (-92.98, 35.07),
        (-88.61, 36.33),
        (-84.03, 39.14),
        (-80.76, 45.03),
        (-80.56, 50.82),
    ],
    1.12,
)
path15(
    [
        (-103.08, 15.28),
        (-97.52, 16.79),
        (-90.24, 15.62),
        (-85.58, 16.55),
        (-77.18, 19.3),
        (-70.13, 20.01),
    ],
    1.24,
)
path15(
    [
        (-97.52, 16.79),
        (-96.53, 22.43),
        (-95.52, 29.56),
        (-98.19, 33.65),
        (-101.36, 40.43),
        (-103.73, 47.73),
    ],
    1.14,
)
path15(
    [
        (-142.36, -28.5),
        (-128.1, -28.18),
        (-113.91, -24.06),
        (-102.51, -17.61),
        (-94.11, -20),
        (-83.42, -28.79),
        (-70.01, -36.63),
    ],
    1.47,
    False,
)
path15(
    [
        (-106.7, -44.91),
        (-106.39, -33.04),
        (-108.51, -21.3),
        (-111.8, -11.28),
        (-109.12, 1.25),
        (-113.49, 7.33),
    ],
    1.25,
    False,
)
path15(
    [(-83.7, -28.84), (-82.75, -21.77), (-88.19, -10.74), (-97.82, -4.62), (-109.34, 1.65)], 1.27, False
)
path15([(-142.44, -15.15), (-133.92, -10.4), (-128.43, -1.91), (-128.37, 3.4)], 1.25, False)
flush("西园 · 南坡岔路与草坪弯道")
finish14(peb, "西园 · 青砖两侧嵌卵石")
nav = np.concatenate([np.c_[ar, np.full(len(ar), w / 2 + 0.14)] for ar, w in routes])


def free15(x, y, r=0.19):
    return np.all((nav[:, 0] - x) ** 2 + (nav[:, 1] - y) ** 2 > (nav[:, 2] + r) ** 2)
