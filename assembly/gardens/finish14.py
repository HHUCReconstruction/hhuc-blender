group("168 | 林间节点 · 入廊小路与近景种植")
T = W
pavePoints = list(pavePoints)
walk14([(218.55, 96.81), (219.67, 99.21), (222.64, 100.45)], 1.863)
walk14([(256.7, 101.36), (259.71, 100.68), (261.62, 99.81)], 1.917)
walk14([(-117.14, 8.25), (-116.92, 9.28), (-116.74, 10.46)], 2.183, 1)
walk14([(323.18, 172.71), (322.2, 177.34), (321.54, 180.43)], 1.352)
flush("水园 · 亭前和廊下接道")
pavePoints = np.array(pavePoints)
# Re-site woody stems on the verge if the preliminary photogrammetric location lies inside the reconstructed paving.
for ob in list(s.objects):
    if (
        ob.name in keep
        or ob.type != "MESH"
        or not ob.name.startswith(("乐水园 · 棕榈", "水园 · 乔木", "组团 · 灌木"))
    ):
        continue
    x, y, z = inv @ ob.matrix_world.translation
    r = 0.32 if not ob.name.startswith("组团") else 0.48
    if pathfree14(x, y, r) and dry14(x, y):
        continue
    for ra in [0.5, 0.88, 1.31, 1.72, 2.1, 2.7, 3.12]:
        ok = False
        for a in np.linspace(0, tau, 13, endpoint=False):
            xx = x + ra * cos(a)
            yy = y + ra * sin(a)
            if (
                pathfree14(xx, yy, r)
                and dry14(xx, yy)
                and (x > 0 or hypot(xx + 118.22, yy - 3.39) > 3.09)
            ):
                ob.matrix_world.translation = W @ vv(xx, yy, z)
                ok = True
                break
        if ok:
            break
# Densify the shrubs behind the bench and below the outer beam, kept separate from the walks
random.seed(27014)
for x, y, u, v, n in [
    (205.39, 97.13, 7.41, 3.72, 25),
    (227.89, 104.16, 7.91, 1.91, 23),
    (247.4, 106.56, 7.1, 2, 24),
    (239.4, 97.76, 11.41, 1.05, 31),
    (-81.53, 31.67, 2.22, 11, 25),
    (-92.82, 22.21, 1.07, 3.1, 12),
    (350.87, 118.72, 3.11, 26.55, 33),
    (314.33, 139.83, 3.21, 15.4, 24),
    (217.78, 73.72, 3, 3.36, 13),
]:
    for j in range(n):
        xx = x + R(-u, u)
        yy = y + R(-v, v)
        if pathfree14(xx, yy, 0.586) and dry14(xx, yy):
            shrub14(xx, yy, R(0.67, 1.514), R(1.17, 2.3))
for u in [-1, 1]:
    for i in range(4):
        xx = -118.23 + u * (3.62 + i * 0.48)
        yy = 0.21 + R(-1.52, 2.7)
        if pathfree14(xx, yy, 0.65):
            tree14(xx, yy, R(4.115, 5.166), R(3.21, 4.63), bigtree[3])
# Broken grass, groundcover and sedge at shore
more14 = []
for q in range(3):
    p0 = islands[q]
    norms = strip14(np.array(p0))
    for j, (x, y) in enumerate(p0):
        for i in range(8):
            xx = x + R(0.42, 1.29) * norms[j, 0] + R(-0.29, 0.29)
            yy = y + R(0.42, 1.29) * norms[j, 1] + R(-0.29, 0.29)
            if not onbridge(xx, yy) and dry14(xx, yy) and away14(xx, yy, 1.08):
                more14.append(
                    ((xx, yy, 0.164), (0, 0, R(0, tau)), (0.973, 1.064, R(0.8, 1.61)), randint(0, 5))
                )
for j in range(2253):
    x = R(-95.14, -78.4)
    y = R(23.55, 43.31)
    if away14(x, y, 1.07):
        more14.append(((x, y, 0.109), (0, 0, R(0, tau)), (0.95, 0.94, R(0.23, 0.47)), randint(0, 5)))
grow14("水园 · 驳岸草叶与雕塑草坪", grasses, more14)
# Soft light under the canopy compensates for the very dark shadows on the north-facing plaque.
T = SZ
for name, pt, pow14, ww14, dest in [
    ("师泽亭 · 林下漫反射", (-2.632, -5.38, 3.868), 185, 5.21, (0, -0.343, 2.98)),
    ("师泽亭 · 地面反光", (0.328, 0.06, 1.633), 49, 2.82, (0, 0, 4.036)),
]:
    area(name, pt, pow14, ww14, (1, 0.956, 0.896), dest)
    lampobject = bpy.data.lights.get(name)
    lampobject.energy = 0
T = W
