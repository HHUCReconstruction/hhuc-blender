group("72 | 英才楼 · 西北角卵石庭与红枫")
T = S


# The two road kerbs meet at the front of this tapering pebble bed.
def edge(y):
    return 1.018 + 0.349 * max(0, -y - 0.468) + 0.083 * sin(y * 2.772 + 0.6)


def yard(x, y):
    p = Y.inverted() @ S @ Vector((x, y, 0))
    return p.x >= -29.18 and p.y <= 31.865 and abs(x) < edge(y) and y < -0.312 - 0.235 * x * x


shade("卵石庭 · 洗砂", "745440", "c6aa89", 0.95, 65, 0.004)
peb = []
for i, (c, c1) in enumerate(
    [
        ("a39177", "f1dfc7"),
        ("8e7966", "b99b84"),
        ("6f4b39", "aa764e"),
        ("655b51", "84735d"),
        ("b9a68f", "fbf3e5"),
        ("957461", "dfbc9f"),
        ("97725e", "deaa86"),
        ("716052", "beb1a6"),
        ("726358", "99897d"),
        ("504336", "72635b"),
    ]
):
    n = "鹅卵石 · %02d" % i
    peb.append(n)
    shade(n, c, c1, 0.68, 44, 0.0018)
# Boundary measured from the existing ground object. Keep the pavement below the top of the kerb.
ring = []
for a0 in np.arange(0, tau, 0.021):
    dx, dy = cos(a0), sin(a0)
    lo = 0.0
    hi = 7.0
    for _ in range(16):
        r = (lo + hi) / 2
        if yard(r * dx, -3.42 + r * dy):
            lo = r
        else:
            hi = r
    ring.append((lo * dx, -3.42 + lo * dy))
poly(ring, 0.036, 0.055, "卵石庭 · 洗砂")
flush("两条校道交角 · 卵石垫层", 0.008)
rng = np.random.default_rng(6702)
pebble_materials = peb + [granite]
component("pebbles")
xs = []
rs = []
ag = []
mi = []
for iy, yy in enumerate(np.arange(-8.34, -0.33, 0.034)):
    for xx in np.arange(-2.955, 2.986, 0.049):
        x = xx + 0.0236 * (iy % 2) + R(-0.0058, 0.0058)
        y = yy + R(-0.0053, 0.0053)
        if not yard(x, y) or random.random() < 0.029:
            continue
        a = R(-0.673, 0.674) + 0.633 * sin(x * 4 + y * 2.17) + 0.23 * sin(y * 4 - x * 2.01)
        r = R(0.0224, 0.032)
        xs.append([x, y, R(0.088, 0.094)])
        rs.append((r, R(0.0148, 0.0225), R(0.011, 0.019)))
        ag.append(a)
        mi.append(choice([0, 1, 1, 2, 3, 4, 4, 5, 5, 5, 6, 7, 8, 9]))
stonesmesh("浅色卵石 · 校道至碑前", xs, rs, ag, mi)
print("Pebbles", len(xs), flush=True)
points = [
    (-0.784, -0.642, 0.122),
    (0.026, -0.763, 0.132),
    (1.187, -1.159, 0.161),
    (-1.381, -0.997, 0.136),
    (-1.576, -1.56, 0.124),
    (1.572, -1.91, 0.095),
]
stonesmesh(
    "碑脚 · 两块黄石与散置山石",
    points,
    [
        (0.253, 0.152, 0.094),
        (0.295, 0.198, 0.097),
        (0.248, 0.174, 0.198),
        (0.225, 0.179, 0.109),
        (0.211, 0.142, 0.118),
        (0.22, 0.167, 0.118),
    ],
    [0.017, -0.18, 0.222, -0.27, 0.63, -0.43],
    [5, 6, 10, 3, 10, 3],
    16,
    9,
    0.105,
)


# Individual leaf fans, rolled margins and arching blades around the base of the stone.
def palette(n, cols, rough=0.631):
    names = []
    for i, c in enumerate(cols.split()):
        name = n + " · " + str(i + 1)
        p = mat(name, c, rough)
        p.inputs["Specular IOR Level"].default_value = 0.274
        names.append(name)
    return names


blade = palette("碑前麦冬", "28351a 435523 637435 2d401e 40562b 506437 8b954f")
broad = palette("庭前新叶", "20351b 2c4b26 456528 475d20 365423 67812c 799247 566b33")
maplecol = palette("槭树叶色", "392019 5e2419 612021 7c251d 932822 983b20 a5411c b35f23 7c4e22 573821")
bloom = palette("金丝桃 · 五瓣", "ffba08 ffd32b f0a302 eca30d f6ba0a ffc112")
pinks = palette("树下小花", "eb6b9e ad3678 e08abe e2548f")
twigs = palette("槭树 · 皮孔", "423127 593c28 795439 805a3c")
goldleaf = palette(
    "银杏扇叶", "687121 868a29 b6a422 c3ab27 d2b632 edc832 f4d641 f1cd2a dcb22f a19b26 787729"
)


def direct(a):
    return vv(cos(a), sin(a), 0)


dz = vv(0, 0, 1)


def batch():
    return ([], [], [])


def add(b, pts, fs, m):
    v, f, col = b
    i = len(v)
    v.extend(pts)
    f.extend(tuple(i + k for k in face) for face in fs)
    col.extend([m] * len(fs))


def emit(b, n, smooth=False):
    if b[0]:
        return mesh(n, *b, smooth, fix=False)


def oval(b, o, az, l, w, slope, bend, m):
    f = direct(az)
    t = direct(az + pi / 2) * w
    up = f * l + dz * l * slope
    md = o + 0.48 * up + dz * bend
    tip = o + up
    a = o + up * 0.234 + dz * bend * 0.706
    k = o + up * 0.783 + dz * bend * 0.716
    pts = [
        o,
        a - t * 0.62,
        md - t,
        k - t * 0.69,
        tip,
        k + t * 0.69,
        md + t,
        a + t * 0.62,
        md + dz * w * 0.25,
    ]
    add(b, pts, [(i, (i + 1) % 8, 8) for i in range(8)], m)


def flower(b, o, az, g, c):
    f = direct(az)
    t = direct(az + pi * 0.5)
    face = f * 0.59 - dz * 0.81
    for j in range(5):
        a = j * tau / 5 + az
        di = (cos(a) * face + sin(a) * t) * g
        side = (sin(a) * face - cos(a) * t) * g
        tip = o + di + dz * 0.007
        add(
            b,
            [
                o,
                o + 0.58 * di - 0.36 * side,
                tip - di * 0.056 - 0.23 * side,
                tip,
                tip - di * 0.056 + 0.23 * side,
                o + 0.58 * di + 0.36 * side,
                o + di * 0.56 + dz * 0.002,
            ],
            [(i, (i + 1) % 6, 6) for i in range(6)],
            choice(c),
        )
    for _ in range(7):
        q = o + direct(R(0, tau)) * R(0, 0.24) * g
        add(b, [q, q + f * 0.002, q + dz * 0.009 + f * 0.005], [(0, 1, 2)], choice(bloom))


def lily(x, y, q):
    b = batch()
    for j in range(q):
        a = R(0, tau)
        r = R(0.039, 0.22)
        v = direct(a)
        w = direct(a + pi / 2) * R(0.0021, 0.006)
        ht = R(0.083, 0.17) - 0.184 * r
        org = vv(x, y, 0.048) + v * R(0.007, 0.068)
        pts = []
        for k in range(7):
            t = k / 6
            p = org + v * r * t**1.68 + dz * (ht * 1.66 * t - r * 0.996 * t**2.1)
            p.z = max(0.058, p.z)
            wd = w * (1 - 0.976 * t**4)
            pts.extend([p - wd, p + wd])
        add(b, pts, [(k * 2, k * 2 + 1, k * 2 + 3, k * 2 + 2) for k in range(6)], choice(blade))
    emit(b, "碑脚 · 麦冬丛", True)


for x, y in [
    (-1.165, -0.61),
    (-0.88, -0.423),
    (-0.528, -0.627),
    (-0.778, -0.849),
    (-0.272, -0.561),
    (0.084, -0.453),
    (0.387, -0.607),
    (0.662, -0.48),
    (0.844, -0.789),
    (1.193, -1.036),
    (-1.266, -1.313),
    (-1.585, -1.794),
    (-1.48, -1.148),
    (0.517, -1.017),
    (-0.345, -0.794),
]:
    lily(x, y, random.randint(112, 241))


def shrubbery(x, y, h, r, n, petals=None):
    b = batch()
    for j in range(n):
        o = vv(x, y, 0.043) + direct(R(0, tau)) * R(0.01, r * 0.43)
        ad = R(0, tau)
        di = direct(ad)
        a = R(0.17, 1.0)
        tip = o + di * r * a + dz * h * (0.34 + 0.724 * sqrt(1 - a * a)) * R(0.69, 1.18)
        rod(o, tip, 0.0036, choice(twigs), 5, 0.0013)
        for k in range(13):
            f = R(0.315, 1.011)
            org = o.lerp(tip, f)
            az = k * 2.404 + ad
            length = R(0.046, 0.117) * (1.108 - f * 0.219) * min(1, 0.57 + h)
            oval(
                b,
                org,
                az,
                length,
                R(0.014, 0.033) * min(1, 0.487 + h),
                R(-0.469, 0.73),
                R(0.008, 0.029),
                choice(broad),
            )
        if petals and R(0, 1) < 0.396:
            flower(b, tip, R(-2.8, -0.2), R(0.016, 0.029) * min(1, 0.467 + h), petals)
    emit(b, "金丝桃 · 花叶" if petals == bloom else "碑缘 · 花叶", True)
    flush("枝丛 · 木质茎")


for x, y, h, r, n in [
    (1.45, -0.56, 0.868, 0.554, 176),
    (1.626, -1.163, 0.716, 0.579, 189),
    (1.624, -1.725, 0.534, 0.365, 101),
    (1.985, -2.24, 0.563, 0.56, 106),
    (-1.74, -0.443, 0.701, 0.448, 100),
    (-1.847, -1.319, 0.454, 0.494, 104),
    (-1.696, -2.058, 0.566, 0.492, 86),
    (-2.106, -2.793, 0.628, 0.621, 98),
    (1.506, 0.486, 0.916, 0.604, 126),
    (-1.361, 0.506, 0.977, 0.606, 110),
]:
    shrubbery(x, y, h, r, n, bloom)
for x, y in [(0.487, -1.001), (0.823, -0.743), (-0.286, -0.58), (-1.167, -0.933)]:
    shrubbery(x, y, 0.175, 0.171, 47, pinks)
b = batch()
for x, y in [(-1.27, -0.347), (-1.666, -0.816), (-1.398, 0.233), (1.144, 0.375), (-2.004, -0.194)]:
    for i in range(51):
        a = R(0, tau)
        o = vv(x, y, 0.045) + direct(a) * R(0, 0.167)
        l = R(0.154, 0.365)
        ht = R(0.26, 0.79)
        oval(b, o, a, l, R(0.043, 0.094), ht / l, R(0.066, 0.193), choice(broad))
emit(b, "石侧阔叶 · 纵折叶脉", True)
T = Y
