group("147 | 工训周边 · 道路、东侧草地和边界林带")
T = W
# Complete the tree belts, with a low stratum below the taller crowns near the ramp.
for x, y in [(196.79, 20.317), (204.245, 21.491), (211.364, 20.13), (218.84, 20.504)]:
    plant(x, y, R(8.666, 11.884), R(6.29, 8.17), 0.165, bigtree[0], "工训 · 内院阔叶树")
# Widen only the seven existing crowns. Preserve the seeded positions of the other vegetation.
for _ in range(6):
    R(0, tau)
    R(0.85, 1.13)
assert len([o for o in collection.objects if o.name.startswith("工训 · 西侧校道行道树")]) == 7
for i in range(42):
    x, y = R(240.179, 304.263), R(-76.221, -69.521)
    plant(x, y, R(3.657, 7.801), R(4.497, 7.59), 0.037, choice(bigtree[:3]), "工训 · 挡墙后小乔木")
for i in range(68):
    x, y = R(243.723, 302.16), R(-72.516, -68.95)
    bush(x, y, R(1.436, 3.31), R(2.28, 4.439), 0.05)
for x, y in [
    (248.479, 25.211),
    (257.555, 36.188),
    (246.696, 6.487),
    (285.94, 45.294),
    (254.311, 45.91),
    (280.772, 3.831),
    (278.442, 29.42),
    (287.282, 19.464),
    (290.471, -7.882),
    (248.984, -7.392),
    (282.434, -11.282),
    (260.663, -7.667),
]:
    foliage12(x, y, R(6.85, 11.69), R(6.409, 9.279), 2)
for x, y in [
    (275.782, 14.284),
    (281.452, 26.51),
    (265.98, 12.52),
    (268.211, 22.307),
    (257.118, 26.342),
    (265.281, 4.16),
    (282.64, 5.9),
    (286.833, 35.014),
]:
    for j in range(5):
        bush(x + R(-1.052, 1.055), y + R(-1.185, 1.317), R(0.711, 1.604), R(1.149, 2.681), 0.052)
border12((180.05, 64.601), (273.03, 65.838), 17, 11.752, 10.97, 1.324, 2)
border12((193.52, 53.091), (221.637, 52.242), 6, 11.783, 10.629, 1.551, 2)
border12((234.414, 36.042), (236.39, -3.028), 6, 11.793, 7.605, 1.149, 1)
border12((211.293, -32.467), (224.32, -34.886), 4, 8.04, 6.172, 1.13, 1)
# Low curb around the tree row at the southern edge of the sheds, a worn red-brown patch by the western gate.
slab12(196.291, 225.297, -35.104, -31.336, 0.164, soil)
for y in [-35.137, -31.298]:
    box(210.762, y, 0.133, 29.176, 0.113, 0.147, curb)
for k in range(24):
    x, y = R(196.39, 225.208), R(-34.831, -31.748)
    bush(x, y, R(0.436, 1.406), R(0.94, 2.562), 0.16)
slab12(183.906, 191.986, -40.044, -35.582, 0.158, "海苑 · 陶板")
for x, y in [(174.352, 0.316), (173.098, -13.31), (173.238, 24.881), (173.784, 31.476)]:
    for j in range(10):
        box(x + 0.041 * j, y, 0.144, 0.029, 0.441, 0.008, slate)
for x, y in [(189.524, -10.44), (219.651, -14.133), (233.27, 23.5), (235.335, -8.909)]:
    cyl(x, y, 0.137, 0.336, 0.018, slate)
    ring9(x, y, 0.154, 0.257, 0.01, alu)
flush("工训 · 场边树床、门前雨水篦与井盖")
group("148 | 工训场地外 · 住宅背景参照")
# Street tree line and masses beyond the close row. Only used for long views beyond the campus boundary.
border12((175.384, -90.83), (268.038, -90.59), 14, 8.74, 7.534, 1.033, 1)
border12((175.83, -111.826), (330.817, -110.881), 22, 12.782, 12.155, 1.84, 2)
for x0, y0, flrs in [
    (191.69, -127.957, 15),
    (226.869, -133.259, 19),
    (265.226, -130.81, 18),
    (301.413, -125.112, 17),
]:
    T = W @ pose(x0, y0, 0, pi)
    box(0, 0, -0.027, 29.15, 14.34, flrs * 2.932, iv)
    for j in range(10):
        x = -13.072 + 2.904 * j
        v = -7.225
        if j % 3 == 0:
            box(x, -7.468, 0.015, 2.827, 0.839, flrs * 2.943, base12)
            v = -7.923
        for k in range(flrs):
            z = k * 2.929 + 0.817
            box(x, v, z, 1.836, 0.127, 1.745, "外窗" + str(choice([1, 2, 3, 6, 7])))
            box(x, v - 0.083, z, 0.052, 0.049, 1.735, alu)
    box(-4.218, 0.79, flrs * 2.932, 6.451, 6.484, 2.721, base12)
T = W
flush("南界外 · 街区远景轮廓")
lsun = bpy.data.lights.new("工训 · 西南侧日光", "SUN")
lsun.color = (1, 0.912, 0.792)
lsun.angle = 0.094
osun = bpy.data.objects.new(lsun.name, lsun)
collection.objects.link(osun)
osun.matrix_world = (
    W @ pose(0, 0, 130) @ vv(0.765, 0.542, -1.182).to_track_quat("-Z", "Y").to_matrix().to_4x4()
)
lsun.energy = 0
