group("45 | 英才楼 · 玻璃塔楼与楼名")
# High facade faces the north-south street. Glass returns turn onto the tower cheeks.
xw = -6.291
ym = 5.872
zt = 30.287
zb = N2 + 0.072
at(xw, ym, -pi / 2)
rt(-5.18, 5.18, 0.347, 5.535, zb, zt - zb - 0.15, wt)
rt(-2.067, 2.067, -0.091, 0.47, zb, zt - zb, wt)
rt(-5.266, 5.266, 0.023, 0.403, 25.371, zt - 25.371, wt)
for q in [-1, 1]:
    box(2.045 * q, -0.076, zb, 0.047, 0.053, zt - zb, co)


def curtain(w):
    for j in range(5):
        z = zb + j * 3.44
        for k in range(4):
            x = (k - 1.5) * w / 4
            box(x, 0.047, z, w / 4 - 0.007, 0.064, 3.428, gl + str(choice([7, 7, 8, 9])))
            box(x, 0.004, z, w / 4 - 0.023, 0.037, 1.151, gl + "8")
            box(x - w / 8, -0.039, z, 0.061, 0.122, 3.442, dk)
        for t in [0.015, 0.663, 1.155, 3.39]:
            box(0, -0.044, z + t, w, 0.111, 0.057, dk)
        for k in [-1, 1]:
            box(k * (w / 2 - 0.036), -0.061, z, 0.074, 0.124, 3.444, dk)
    for x in np.arange(-w / 2, w / 2, 0.13):
        box(x, -0.084, zb, 0.021, 0.03, 1.716, rb)
    for t in [0.41, 1.11, 1.706]:
        box(0, -0.088, zb + t, w, 0.034, 0.036, rb)


U = T.copy()
for k in [-1, 1]:
    T = U @ pose(k * 3.644)
    curtain(3.169)
    T = U @ pose(k * 5.239, 2.136, 0, k * pi / 2)
    curtain(4.188)
    box(0, 0.045, 25.374, 4.28, 0.204, zt - 25.374, wt)
T = U
font = bpy.data.fonts.load(os.environ["HHUC_FONT_ZH"])
for i, h in enumerate("英才楼"):
    cu = bpy.data.curves.new(h, "FONT")
    cu.body = h
    cu.font = font
    cu.size = 2.076
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.extrude = 0.064
    cu.bevel_depth = 0.006
    cu.materials.append(M[bc])
    o = bpy.data.objects.new(h, cu)
    collection.objects.link(o)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    ob = bpy.data.objects.new("英才楼黑体 · " + h, me)
    collection.objects.link(ob)
    bb = np.array([v.co for v in me.vertices])
    ctr = (bb.min(0) + bb.max(0)) * 0.5
    ob.matrix_world = (
        T @ pose(-ctr[0], -0.172, 24.179 - i * 2.817 - ctr[1]) @ Matrix.Rotation(pi / 2, 4, "X")
    )
    ob["字形"] = "黑体 SimHei"
    bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.curves.remove(cu)
bpy.data.fonts.remove(font)
box(0, 2.801, zt - 0.15, 10.452, 5.625, 0.151, bm)
rim(rect(-5.215, 5.215, 0.078, 5.548), zt, 0.235, 0.153, wt)
for i in [-1, 1]:
    t = i * 5.119
    pts = [(t, 5.45, 22.2), (t, 11.349, 22.2), (t, 11.349, 23.653), (t, 5.45, 30.38)]
    build(
        pts + [(a - i * 0.255, b, c) for a, b, c in pts],
        [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)],
        iv,
    )
    rod((t, 5.465, 30.404), (t, 11.38, 23.672), 0.098, co, 6)
    for j in range(3):
        xx = t - i * (1.2 + j * 0.788)
        rod((xx, 5.49, 29.96), (xx, 10.936, 23.46), 0.037, ir, 8)
rt(-5.085, 5.085, 5.36, 11.32, N6, 0.921, bm)
for y in [6.2, 9.42]:
    box(0, y, N6 + 0.883, 9.86, 0.214, 0.307, wt)
for i in [-1, 1]:
    box(4.108 * i, 6.934, N6 + 0.873, 0.858, 2.187, 1.616, iv)
flush("塔楼 · 浅砖芯柱、茶玻转角与双斜山墙")
group("46 | 英才楼 · 屋面桁架与检修台")
T = U @ pose(0.162, 2.96, zt)


def node4(i, j, k):
    z = [0.26, 1.72, 3.36, 4.98, 6.35, 7.95, 9.32, 10.61, 11.87][k]
    r = [2.156, 1.673, 1.446, 1.356, 1.258, 1.057, 0.861, 0.618, 0.47][k]
    return (r * i, r * j, z)


for i in [-1, 1]:
    for j in [-1, 1]:
        x, y, z = node4(i, j, 0)
        box(x, y, 0, 0.595, 0.598, 0.216, st)
        box(x, y, 0.216, 0.46, 0.46, 0.044, ir)
        for k in range(8):
            a = node4(i, j, k)
            b = node4(i, j, k + 1)
            rod(a, b, 0.048, ir, 8)
            rod(a, node4(-i, j, k + 1), 0.022, ir, 6)
            rod(a, node4(i, -j, k + 1), 0.022, ir, 6)
            if i == 1:
                rod(a, node4(-i, j, k), 0.023, ir, 6)
            if j == 1:
                rod(a, node4(i, -j, k), 0.023, ir, 6)
for z, r in [(5.01, 2.02), (9.31, 1.52), (11.839, 1.21)]:
    box(0, 0, z, 2 * r, 2 * r, 0.087, ir)
    for a in range(4):
        Q = T.copy()
        T = Q @ pose(a=a * pi / 2)
        for x in np.linspace(-r, r, 6):
            cyl(x, -r, z, 0.017, 0.962, ir, 6)
        for k in [0.426, 0.949]:
            box(0, -r, z + k, 2 * r, 0.033, 0.033, ir)
        if a != 1 or z < 8:
            for x in [-0.8, 0.8]:
                rod((x, -r, z + 0.77), (x, -r - 0.511, z + 1.504), 0.024, ir, 8)
                box(x, -r - 0.477, z + 0.648, 0.236, 0.147, 1.71, "陶瓷天线罩")
        T = Q
for i in [-1, 1]:
    cyl(0.195 * i, -1.04, 0.15, 0.023, 11.69, ir)
for j in range(36):
    box(0, -1.04, 0.38 + j * 0.313, 0.411, 0.043, 0.041, ir)
cyl(0, 0, 11.92, 0.146, 0.27, ir)
cyl(0, 0, 12.19, 0.049, 2.577, steel)
cyl(0, 0, 14.767, 0.019, 1.681, steel)
flush("塔楼屋面 · 四座锚墩、三道检修平台及独立避雷针")
at()
