# shade around the entrance, ground cover and edge of site
T = P
group("11 | 若水广场 · 近景草叶与林下层")
for k in range(-13, 14):
    x = k * 2.76
    trees(x, R(-29.7, -23.4), R(5.7, 8.5), 0)
    for j in range(2):
        plant("shrub_02", x + R(-0.68, 0.68), -22.4 + R(-0.5, 0.5), R(2.52, 4.4))
for i in range(14):
    x = R(-34, 34)
    trees(x, R(32.3, 38.5), R(6, 9.3), 0)
for sg in (-1, 1):
    for j in range(6):
        trees(sg * R(23.7, 26.1), R(-14, -1), R(8, 12), 0)
    for j in range(9):
        x = sg * R(14.1, 22.9)
        y = R(-14.2, 25.5)
        plant("shrub_02", x, y, R(1.35, 2.6))
# additional interleaved edge strips
for offY in [-7.97, 7.98, 30.78]:
    for sg in (-1, 1):
        for k in range(6):
            x = sg * ((2.43 if offY < 0 else 0.84) + 1.5 + 3 * k)
            b = bpy.data.objects.new("边缘草带", choice(patches))
            collection.objects.link(b)
            b.matrix_world = (
                T @ pose(x, offY, -0.004, choice([0, pi])) @ Matrix.Diagonal((1, 1, 0.51, 1))
            )
# weathering and small wind-blown leaf litter
for i, h in enumerate(["8c7047", "9b844f", "69602b", "68472e", "8c7449", "636229"]):
    mat("落叶" + str(i), h, 0.88)
component("ground_litter")
for j in range(470):
    x = R(-19, 19)
    y = R(-16, 32)
    litter(
        x,
        y,
        0.078 if (abs(x) < 7.43 and abs(y) < 6.43) else (0.047 if y < 0 and abs(x) < 2.38 else 0.026),
    )
flush("草地和砖缝 · 枯叶")
T = pose()
group("04 | 校园路面 · 路缘与井盖")
for i in range(390):
    x = R(-19, 19)
    y = R(-8, 11)
    if abs(x) < 7.3 and R(0, 1) < 0.86:
        continue
    litter(x, y, -0.005)
flush("路面 · 散叶")
# Sidewalk just beyond the cylindrical corner
T = pose(18.21, 14.72, 0, 0.64)
box(0, 0, 0.003, 3.25, 15, 0.092, "铺地 | 刷面")
for i in range(15):
    box(-1.61, -7 + i, 0.001, 0.19, 0.992, 0.143, "石材 | 青灰")
flush("东侧人行步道", 0.007)
T = pose()
for o in list(s.objects):
    if o.type != "MESH":
        continue
    pt = P.inverted() @ o.location
    if (
        o.name.startswith(("shrub_02", "tree_small_02", "jacaranda_tree", "fern_02"))
        and abs(pt.x) < 5
        and 29.9 < pt.y < 43
    ):
        bpy.data.objects.remove(o, do_unlink=True)
    elif o.name.startswith(("tree_small_02", "jacaranda_tree")) and (
        o.location.length > 49 or o.location.y < 0
    ):
        o.display_type = "BOUNDS"
