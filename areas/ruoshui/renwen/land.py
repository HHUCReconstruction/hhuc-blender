group("78 | 若水广场 · 溪岸植被与行道树")
T = A
# V3 used a long unbroken road box across the grove. End its east edge under the curb.
pav = s.objects["校道与楼群外缘"]
mx = inv @ pav.matrix_world
imx = mx.inverted()
ends = []
for v in pav.data.vertices:
    pt = mx @ v.co
    if abs(pt.x - 124.5) < 0.008 and 61.20 < pt.y < 72.13:
        pt.x = 66.791
        v.co = imx @ pt
        ends.append(v.index)
assert len(ends) == 4, ends
pav.data.update()
changed.append(pav.name)


# Small tree wells are cut in the foreground paving by using low planted basins.
def dup(n, base, x, y, z, h, w, a=None):
    ob = base.copy()
    ob.name = n
    collection.objects.link(ob)
    sx, sy, sz = base.dimensions
    sc = base.scale
    ob.matrix_world = (
        A
        @ pose(x, y, z, R(0, tau) if a is None else a)
        @ Matrix.Diagonal((sc.x * w / sx, sc.y * w / sy, sc.z * h / sz, 1))
    )
    for prop in ("正射参考像素", "航拍中心 px", "树干坐标 m", "航拍位置", "估算冠幅"):
        if prop in ob:
            del ob[prop]
    ob.display_type = "TEXTURED"
    return ob


baseTree = next(o for o in s.objects if o.name.startswith("英才楼 · 深绿树冠"))
secTree = next(o for o in s.objects if o.name.startswith("tree_small_02"))
bushes8 = [o for o in s.objects if o.name.startswith("英才 · shrub") and 0.94 < o.dimensions.z < 2.87]
fern8 = next(o for o in s.objects if o.name.startswith("fern_02."))
md = next(o for o in s.objects if o.name.startswith("麦冬 · 林缘"))
lowTree = next(o for o in s.objects if o.name.startswith("树冠 145"))
dup("投光灯旁 · 行道树", baseTree, -7.67, 1.036, -0.049, 7.485, 5.627, 1.147)
for x, y in [(-7.67, 1.036), (8.197, 0.902), (-12.667, 1.461), (12.623, 1.191)]:
    if abs(x) > 10:
        dup("花砖路 · 行道树", baseTree, x, y, -0.037, 10.28, 5.2)
    cyl(x, y, -0.008, 0.648, 0.026, soil, 44)
    for i in range(27):
        az = R(0, tau)
        r = R(0.153, 0.682)
        u = x + r * cos(az)
        v = y + r * sin(az)
        dup("树穴 · 麦冬", md, u, v, 0.009, R(0.223, 0.312), R(0.472, 0.677))
flush("灯下 · 树池土面")
# Richly varied mid-storey, with two low windows through the grove to the original paths.
for j, (x, y, z, w) in enumerate(
    [
        (-10.92, 6.741, 6.791, 5.181),
        (-7.99, 7.236, 6.051, 4.311),
        (-5.411, 8.776, 5.672, 4.575),
        (-2.76, 8.804, 4.753, 3.687),
        (-0.711, 9.19, 5.03, 4.711),
        (1.814, 9.014, 5.611, 4.291),
        (3.891, 8.147, 4.172, 3.875),
        (5.841, 8.767, 5.663, 4.286),
        (9.548, 7.77, 6.31, 5.542),
        (13.096, 7.19, 6.612, 5.631),
    ]
):
    dup("池后 · 高低错落小乔木", baseTree if j % 3 else secTree, x, y, terrain_z(x, y) - 0.112, z, w)
for i in range(89):
    x = R(-13.792, 13.96)
    y = R(8.41, 10.032)
    if 6.51 < x < 10.16 or -8.961 < x < -6.781:
        continue
    if abs(x) < 4 and y < 8.79:
        y += 0.634
    dup(
        "池后 · 林下小灌木",
        choice(bushes8),
        x,
        y,
        terrain_z(x, y) - 0.028,
        R(1.602, 3.221),
        R(1.561, 3.482),
    )
for j in range(107):
    x = R(-6.13, 5.018)
    y = 7.584 + 0.314 * sin(x) + R(-0.111, 0.863)
    if falloff(x, y) < 0.952 or y < 7.62 and abs(x) < 0.6:
        continue
    dup("叠石背面 · 野蕨", fern8, x, y, terrain_z(x, y) - 0.018, R(0.481, 1.119), R(0.67, 1.459))
for j in range(110):
    a = R(0, tau)
    x, y = pool_edge(a)
    x += R(-0.117, 0.23) + 0.241 * cos(a)
    y += 0.316 * sin(a)
    if y < 5 or falloff(x, y) < 0.58:
        continue
    dup("岸缝 · 石旁细叶", md, x, y, terrain_z(x, y) - 0.025, R(0.118, 0.444), R(0.186, 0.527))
# Burgundy hedge behind the end of the water, visually separated from the four green characters.
vend = "红花檵木 · 深叶层"
shade(vend, "1c0e16", "572338", 0.83, 26, 0.004)
for i, (u, v) in enumerate([(5.68, 6.979), (-13.153, 5.09)]):
    w = 8.04 if i == 0 else 6.79
    saved = pal
    pal = many(
        "紫叶细梢" + str(i), "291321 422135 571932 67253b 70263a 8f3a51 382132 301c21 492031 6c3542"
    )
    count = 40220
    az = rng.uniform(0, tau, count)
    theta = rng.uniform(-pi, pi, count)
    x = rng.uniform(u, u + w, count)
    weave = 0.023 * np.sin(x * 6) + 0.042 * np.sin(x * 2.12)
    y = v + (0.464 + weave) * np.sin(theta) + rng.normal(0.0, 0.054, count)
    z = 0.326 + (0.359 + weave) * np.cos(theta) + rng.normal(0, 0.033, count)
    col = np.clip(np.round(2.53 + np.cos(theta) * 1.5 + rng.normal(0, 2.2, count)), 0, len(pal) - 1)
    leafmesh(
        "溪边 · 紫红檵木实叶",
        np.c_[x, y, z],
        col,
        rng.uniform(0.019, 0.044, count),
        az,
        rng.uniform(-0.9, 0.9, count),
        rng.uniform(-0.452, 0.452, count),
    )
    for r in range(5):
        v1 = rng.uniform(-pi, pi, 2520)
        z = 0.283 + 0.321 * np.cos(v1) + rng.normal(0, 0.03, len(v1))
        leafmesh(
            "红叶篱 · 端部与侧枝",
            np.c_[u + r * 0.026 + rng.normal(0, 0.077, len(v1)), v + 0.456 * np.sin(v1), z],
            rng.integers(0, len(pal), len(v1)),
            rng.uniform(0.019, 0.046, len(v1)),
            rng.uniform(0, tau, len(v1)),
            rng.uniform(-1.0, 1.0, len(v1)),
            rng.uniform(-0.413, 0.44, len(v1)),
        )
    pal = saved
# Leafy clumps darken and soften the far edge of the pool.
for i in range(13):
    x = R(-4.6, 4.3)
    y = R(8.146, 9.541)
    h = R(1.37, 2.59)
    dup("水后 · 常绿球丛", choice(bushes8), x, y, -0.161, h, R(1.61, 2.89))
# Ground-level blades along the banks, never on the path.
grass8 = many("细草 · 临水", "48652a 38581e 5d802b 50771e 64851c 7d9526 3f6123 406722 6d8c28")
vtx = []
ff = []
mi = []
for j in range(41100):
    x = R(-11.9, 11.77)
    y = R(2.554, 8.391)
    if abs(y - path_y(x)) < 0.489 * path_w(x) or falloff(x, y) < 0.845:
        continue
    z = terrain_z(x, y) - 0.002
    for i in range(3):
        a = R(0, tau)
        d = R(0.009, 0.033)
        h = R(0.014, 0.041)
        w = R(0.0019, 0.0046)
        f = vv(d * cos(a), d * sin(a), h)
        side = vv(w * sin(a), -w * cos(a), 0)
        o = vv(x, y, z)
        k = len(vtx)
        vtx.extend([o - side, o + side, o + f + vv(0, 0, 0.004)])
        ff.append((k, k + 1, k + 2))
        mi.append(choice(grass8))
mesh("池畔 · 零星草叶", vtx, ff, mi, False, fix=False)
T = A
