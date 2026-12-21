random.seed(92633)
T = HD
group("83 | 厚德楼 · 海阔石、步道与校道绿化")
# Low kerbs, pavement drainage, weather streaks and variable groundcover.
for q in [-24.19, -32.693]:
    for j in range(-51, 41):
        box(j * 1.41, q, 0.007, 1.395, 0.183, 0.107, floor0)
for x in [-28.5, -10.525, 10.54, 28.221]:
    box(x, -24.475, 0.012, 1.114, 0.322, 0.014, slate)
    for j in range(20):
        box(x - 0.508 + j * 0.053, -24.473, 0.023, 0.03, 0.254, 0.009, seal)
for x in [-27.252, -5.84, 8.725, 33.56]:
    cyl(x, -28.219, 0.01, 0.388, 0.015, slate, 40)
    ring9(x, -28.219, 0.027, 0.347, 0.014, steel, 32)
for x, y in [
    (-10.122, -18.4),
    (-12.9, -8.059),
    (10.23, -18.764),
    (10.517, -11.22),
    (-19, -10),
    (-24.148, -6.653),
    (-35.6, -8.77),
    (-44.467, -6.23),
]:
    for j in range(23):
        a = R(0, tau)
        r = R(0.74, 1.631)
        u = x + r * cos(a)
        v = y + r * sin(a)
        if -22.64 < u < -18.62 or (-19.17 < u < -16.7 and -11.24 < v < -6.8):
            u = -15.997 + 0.63 * cos(a)
            v = -6.68 + 0.812 * sin(a)
        if -35.8 < u < -22.205 and (
            any(abs(v - (y9 + 0.177 * (u + 22.209))) < 0.828 for y9 in [-5.56, -8.19, -10.88])
            or v > -3.928
        ):
            v = -15.626 + 0.588 * sin(a)
        plant(u, v, R(0.136, 0.327), R(0.271, 0.628), 0.043, tree0("麦冬 · 林缘"), "地被 · 鸢尾状叶丛")
# Align paths around the half-storey platform and the west stair access.
box(-46.182, 1.037, 0.009, 17.128, 2.021, 0.069, pave)
box(-49.313, -0.848, 0.014, 2.075, 3.38, 0.065, pave)
for x in [-28.42, -24.658, -20.095, -15.15]:
    box(x, -1.204, 0.08, 0.142, 0.339, 1.01, ash)
for x in np.arange(-25.565, -19.85, 0.808):
    box(x, -1.293, 0.019, 0.014, 0.019, 1.198, grid)
for z in [0.643, 1.196]:
    box(-22.8, -1.289, z, 6.07, 0.016, 0.017, grid)
box(-22.84, 22.33, 0.08, 5.82, 0.281, 3.416, slate)
band(-22.84, 22.529, 0.18, 5.241, 2.918, 6, alu, "外窗0", 0.795)
for x in [-22.4, -23.234]:
    cyl(x, 22.628, 0.817, 0.027, 1.2, steel)
box(-22.834, 22.91, 3.427, 6.53, 2.236, 0.213, metal)
box(-22.813, 23.027, 0.012, 6.338, 1.679, 0.155, floor0)
# Ties to the main avenue at the two ends of the study area.
for x in [-61.936, 33.25]:
    box(x, 4.127, -0.034, 5.416, 56.716, 0.081, "铺地 | 刷面")
    for sg in [-1, 1]:
        box(x + sg * 2.616, 4.12, 0.031, 0.14, 56.716, 0.062, floor0)
for x in np.arange(-72, 66, 5.12):
    if abs(x) > 5:
        plant(x, -40.29 + R(-2.12, 2.11), R(11.214, 15.663), R(9.86, 14.281), 0.042, bigtree[2])
for j in range(104):
    x = R(-58, 33)
    if abs(x + 22.541) > 3.55:
        plant(
            x,
            R(25.4, 29.12),
            R(1.684, 4.22),
            R(2.341, 4.841),
            0.01,
            choice(bigtree[:3]),
            "南侧 · 树下常绿",
        )
flush("厚德 · 南入口与校园道路接缝", 0.003)
T = GY
group("85 | 体育馆 · 门厅、双跑大台阶和广场")
for j in range(170):
    x = R(-1.354, 1.385)
    i = random.randint(0, 1)
    y = R(0, 5.79)
    z = 3.15 * i + 0.175 * (1 + int(y / 0.322))
    boulder(
        "中轴水景 · 填缝碎石",
        GY @ pose(x, -19.46 + i * 7.198 + y, z - 0.051, R(0, tau)),
        round9(),
        R(0.182, 0.483),
        R(0.188, 0.531),
        R(0.253, 0.447),
        choice(["石材 | 青灰", "花岗岩 | 园石", "石材 | 浅灰"]),
        power=1.083,
    )
for k in [-1, 1]:
    for y in np.arange(-36, 53, 3.56):
        box(k * 30.465, y, 0.045, 0.135, 3.533, 0.076, floor0)
    for y in [-13.117, -1.778, 13.532, 26.791, 40.412]:
        x = k * 26.48
        cyl(x, y, 0.039, 0.059, 3.827, slate, 12)
        rod((x, y, 3.811), (x, y, 4.213), 0.079, "灯罩", 16, 0.281)
        cyl(x, y, 4.214, 0.312, 0.054, dark)
    for j in range(48):
        plant(
            k * R(24.15, 26.314),
            R(1.3, 46.38),
            R(1.25, 2.849),
            R(1.633, 3.287),
            0.015,
            choice(bigtree[:3]),
            "体育馆 · 林缘绿带",
        )
flush("体育馆 · 路灯、路沿石")
# The residential strips outside the south boundary are background massing only.
group("90 | 南侧校外 · 航拍远景简模")


def far9(tr, local_y, start, count):
    global T
    T = tr
    box(0, local_y - 12, -0.076, 243, 10, 0.081, "路面 | 沥青")
    for j in range(count):
        x = start + j * 32.18
        y = local_y + R(-2, 2)
        floors = random.choice([5, 6, 6, 7])
        w = R(25, 29)
        h = floors * 2.931 + 0.48
        box(x, y, 0.01, w, 11.73, h, choice([ash, cloud, "文体馆 · 墙砖"]))
        box(x, y - 5.916, h - 0.24, w + 0.219, 0.341, 0.266, metal)
        for a in range(10):
            u = x + (a - 4.5) * w / 10
            for b in range(floors):
                z = b * 2.931 + 0.875
                box(u, y - 5.944, z, 1.692, 0.134, 1.641, "外窗" + str(choice([0, 3, 4, 5])))
                box(u, y - 6.026, z, 0.058, 0.038, 1.624, alu)
                if a % 3 == 0:
                    box(u, y - 6.25, z - 0.12, 2.291, 0.976, 0.257, ash)
        for k in [-1, 1]:
            build(
                [
                    (x - w / 2 - 0.29, y - 6.157 * k, h),
                    (x + w / 2 + 0.29, y - 6.157 * k, h),
                    (x + w / 2, y, h + 1.839),
                    (x - w / 2, y, h + 1.839),
                ],
                [(0, 1, 2, 3)],
                "门厅 · 胡桃木" if j % 3 == 0 else roof,
            )
        for g in [-1, 1]:
            a = x + g * w / 2
            build(
                [(a, y - 5.916, h - 0.048), (a, y + 5.916, h - 0.048), (a, y, h + 1.844)],
                [(0, 1, 2)],
                ash,
            )
        box(x - 6.574, y, h, 3.46, 3.822, 2.29, ash)
        for b in range(5):
            plant(
                x + w * (b - 2) / 5,
                y - 17.773,
                R(9.672, 15.44),
                R(7.986, 11.79),
                0,
                choice(bigtree[:3]),
                "南界 · 林带",
            )
    flush("南界外 · 住宅远景轮廓")


far9(ZY, 56.6, -93, 7)
far9(GY, 97, -95, 7)
group("83 | 厚德楼 · 海阔石、步道与校道绿化")
T = HD
# A break in the roadside plane trees opens onto the lawn opposite the glass doors.
box(0.24, -49.031, -0.039, 3.219, 32.64, 0.07, pave)
for k in [-1, 1]:
    for j in range(13):
        y = -36.463 - j * 2.27
        plant(
            k * R(4.143, 5.834),
            y,
            R(0.574, 1.137),
            R(1.479, 2.434),
            0.016,
            choice(smalls),
            "北门对面 · 草地边缘",
        )
for x in np.arange(-62, 56, 5.518):
    grove9(x, -76.41 + R(-3.6, 2.6), R(9.483, 15.634), R(11.479, 20.117))
for x in np.arange(-24, 28, 4.575):
    plant(x, -67.6, R(4.27, 7.341), R(4.611, 7.412))
for k in [-1, 1]:
    for y in [-38.49, -44.663, -51.891, -57.704]:
        plant(k * R(6.793, 10.833), y, R(8.83, 12.44), R(7.186, 10.113), 0.036, bigtree[2])
flush("东门 · 对景小路")
# Anchor UV orientation to the same survey grid as the buildings.
for ob in list(s.objects):
    if (
        ob.type != "MESH"
        or ob.name in keep
        or not ob.data.uv_layers
        or ob.data.uv_layers.active.name != "Survey UV"
    ):
        continue
    me = ob.data
    me.update()
    matset = {
        i
        for i, m in enumerate(me.materials)
        if m.name
        in [pink, pave, grid, "东区 · 小砖", "门厅 · 亮面", "门厅 · 浅带", grass, "铺地 | 刷面"]
    }
    if not matset:
        continue
    ly = me.uv_layers.active
    local9 = inv @ ob.matrix_world
    for f in me.polygons:
        if f.material_index not in matset or abs(f.normal.z) < 0.96:
            continue
        for idx in f.loop_indices:
            v = local9 @ me.vertices[me.loops[idx].vertex_index].co
            ly.data[idx].uv = (v.x, v.y)
