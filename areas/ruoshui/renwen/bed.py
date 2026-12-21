group("74 | 若水广场 · 人文河海花坛")
T = A


def many(col, cols, rough=0.67):
    keys = []
    for i, c in enumerate(cols.split()):
        key = col + " · %02d" % (i + 1)
        mat(key, c, rough)
        keys.append(key)
    return keys


def rimblock(a, b, w, zf, th, m, noise0=0):
    a = np.array(a)
    b = np.array(b)
    v = b - a
    side = np.array([-v[1], v[0]]) * 0.5 * w / np.linalg.norm(v)
    pp = [a - side, b - side, b + side, a + side]
    build(
        [(x, y, zf(y) + zz + R(-noise0, noise0)) for zz in [-th, 0] for x, y in pp],
        [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)],
        m,
    )


ashlar = []
for i, (c, d) in enumerate(
    [
        ("724937", "bb8265"),
        ("78513e", "af8366"),
        ("694232", "ad794e"),
        ("8d5742", "bd8762"),
        ("7a4d3b", "a76f56"),
        ("583b2e", "947059"),
        ("7f5b4c", "b27d6a"),
    ]
):
    n = "花池 · 叠砌石片 %02d" % i
    shade(n, c, d, 0.79, 16, 0.008)
    ashlar.append(n)
cap = []
for i, c in enumerate(["bd846d", "c49279", "be927d", "d19b80", "c99477"]):
    n = "花池 · 洋红砂岩压顶 %02d" % i
    shade(n, c, "d8ae90", 0.718, 24, 0.0029)
    cap.append(n)
soil = "花坛 · 泥炭与碎叶"
shade(soil, "382a1f", "856039", 0.876, 23, 0.008)
wall0 = "花坛 · 暗缝"
shade(wall0, "533a29", "805e4a", 0.91, 18, 0.0049)
rimblock(
    (-5.529, depth * 0.5), (5.529, depth * 0.5), depth - 0.142, lambda y: lip(y) - 0.043, 0.58, wall0
)
rimblock(
    (-5.469, depth * 0.5), (5.469, depth * 0.5), depth - 0.252, lambda y: lip(y) - 0.037, 0.082, soil
)
flush("斜面种植土 · 顺坡抬高后沿")
corners = [(-5.532, 0.069), (5.532, 0.069), (5.532, depth - 0.069), (-5.532, depth - 0.069)]
for i, a in enumerate(corners):
    b = np.array(corners[(i + 1) % 4])
    a = np.array(a)
    d = b - a
    length0 = np.linalg.norm(d)
    t = d / length0
    for j in range(6):
        u = 0
        while u < length0:
            v = min(length0, u + R(0.175, 0.47))
            if length0 - v < 0.12:
                v = length0
            start = a + u * t
            end = a + v * t
            if max(lip(start[1]), lip(end[1])) - 0.053 - j * 0.078 > -0.003:
                rimblock(
                    start + 0.002 * t,
                    end - 0.002 * t,
                    R(0.108, 0.128),
                    lambda y: lip(y) - 0.055 - j * 0.078,
                    0.075,
                    choice(ashlar),
                    0.002,
                )
            u = v
    extra = 0.069 if i % 2 == 0 else -0.069
    n = round((length0 + 2 * extra) / 0.496)
    step = (length0 + 2 * extra) / n
    for j in range(n):
        u = j * step - extra + 0.0012
        v = (j + 1) * step - extra - 0.0012
        rimblock(a + t * u, a + t * v, 0.138, lip, 0.056, choice(cap), 0.00081)
flush("人文河海 · 分层石片、转角和整排压顶", 0.0023)
# Compact leaf masses; five contour rings form the clipped shoulder and a lifted shadow edge.
darkleaf = "黄杨 · 老叶内膛"
shade(darkleaf, "12220b", "32500f", 0.83, 51, 0.008)
fresh = "黄杨 · 春梢底色"
shade(fresh, "315911", "6f9822", 0.774, 48, 0.0041)
bark = "黄杨 · 小枝"
shade(bark, "50311b", "7d5130", 0.81, 8, 0.003)
labels = "人文河海"
plans = json.loads(rd(D / "proof/plan.json"))


def rise(x, y):
    return (
        lip(y)
        + 0.327
        + 0.0062 * sin(8.8 * x + 3.24 * y)
        + 0.005 * sin(x * 12.8 - 7.3 * y)
        + 0.0045 * cos(14 * y + 8 * x)
    )


for k, rec in enumerate(plans):
    for tri in rec["top"]:
        build([(x, y, rise(x, y)) for x, y in tri], [(0, 1, 2)], fresh)
        build([(x, y, lip(y) + 0.055) for x, y in tri], [(2, 1, 0)], darkleaf)
    for chain in rec["shells"]:
        for a, b in zip(chain, chain[1:] + chain[:1]):

            def loc0(p, f, offset):
                x, y, nx, ny = p
                return (
                    x + offset * nx,
                    y + offset * ny,
                    lip(y) + 0.055 + (rise(x, y) - lip(y) - 0.055) * f,
                )

            v = [
                loc0(p, f, off)
                for f, off in [(0, -0.004), (0.38, 0.003), (0.858, 0.008), (1, 0)]
                for p in (a, b)
            ]
            build(v, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], darkleaf)
    ob = flush(labels[k] + " · 修剪轮廓与暗部")
    ob.hide_render = True
    ob.display_type = "WIRE"
    ob.hide_set(True)
    ob["用途"] = "修剪放样控制线，默认隐藏。出图仅使用独立叶片、根茎与分枝。"
    ob["冠幅边界"] = rec["bounds"]
    ob["等距字心"] = (k - 1.5) * 2.675
    ob["从花坛前沿量起的基线"] = rec["bounds"][1]
    pts = np.load(D / ("proof/leaf%d.npy" % k))
    for x, y in pts[::72]:
        org = vv(x, y, lip(y) - 0.059)
        top = org + vv(R(-0.045, 0.053), R(-0.04, 0.05), 0.298)
        rod(org, top, 0.0075, bark, 5, 0.004)
        fork = top + vv(R(-0.095, 0.09), R(-0.087, 0.09), 0.054)
        rod(org.lerp(top, 0.411), fork, 0.005, bark, 5, 0.0018)
    flush(labels[k] + " · 灌木根茎与侧枝")
T = A
