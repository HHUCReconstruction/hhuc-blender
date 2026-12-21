group("44 | 英才楼 · 西门厅与两侧窗带")
letters = json.loads((D / "refs/glyph.json").read_text())


def glyph(i, name, x, y, z, w, h, m, deep=0.046, bev=0.006):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = deep
    cu.bevel_depth = bev
    cu.bevel_resolution = 3
    cu.materials.append(M[m])
    for coords in letters[i]:
        sp = cu.splines.new("POLY")
        sp.points.add(len(coords) - 1)
        sp.use_cyclic_u = True
        for pt, (a, b) in zip(sp.points, coords):
            pt.co = (a * w, -b * h, 0, 1)
    ob = bpy.data.objects.new(name, cu)
    collection.objects.link(ob)
    ob.matrix_world = T @ pose(x, y, z) @ Matrix.Rotation(pi / 2, 4, "X")
    return ob


p = [
    (-18.75, -20.7),
    (0, -20.7),
    (0, 0),
    (-5.8, 0),
    (-5.8, 15.5),
    (13.14, 15.5),
    (13.14, 21.15),
    (-18.75, 21.15),
]
roof(p, N2 + 0.043, bm, 0.371)
rt(-18.36, -0.39, -20.34, -10.32, 0.023, N2 - 0.13, "暗部")
rt(-18.54, -0.19, -0.44, -0.21, 0, N2 - 0.13, iv)
rt(-18.398, -0.27, -0.33, 20.772, 0.01, N2 - 0.12, "暗部")
rt(-18.323, 12.77, 15.42, 20.765, 0.03, N2 - 0.197, iv)
rt(-18.47, -0.158, -10.32, -0.21, 3.36, 4.56, "檐底 | 灰泥")
rt(-18.762, 0.044, -10.565, -0.38, 0.032, 0.51, fl)
for y in [-0.64, -5.59, -10.32]:
    for x in [-1.29, -8.62, -15.64]:
        box(x, y, 0.541, 0.42, 0.42, 2.88, iv)
for y in [-8.03, -3.44]:
    for x in [-3.8, -8.1, -12.4, -16.2]:
        box(x, y, 3.304, 0.92, 0.45, 0.041, "顶灯")
area("英才 · 门厅反射", (-8.4, -5.5, 3.28), 200, 4.4)
solar(-14.9, -7.73, N2 + 0.044, 4, 2, 1.63)
rt(-18.21, -1.06, -19.44, -14.07, N2 + 0.049, 0.034, bm)
for x in [-17.15, -10.65, -4.87]:
    for y in np.arange(-18.83, -9.01, 1.863):
        for xx in [-0.69, 0.69]:
            box(x + xx, y, N2 + 0.047, 0.212, 0.211, 0.427, ir)
        box(x, y, N2 + 0.457, 1.69, 0.093, 0.102, steel)
    for xx in [-0.55, 0.55]:
        box(x + xx, -14.17, N2 + 0.567, 0.065, 9.47, 0.058, ir)
flush("西入口 · 门厅纵深与屋顶钢构")
face("西入口 · 北立面", 13.14, 21.15, pi, 31.89, 2, 6, "west")
face("西入口 · 北端面", 13.14, 15.6, pi / 2, 5.55, 2, 2, "west")
face("西入口 · 临街北段", -18.75, 21.15, -pi / 2, 22.72, 2, 5, "west")
face("西入口 · 临街南段", -18.75, -13.11, -pi / 2, 7.59, 2, 2, "west")
face("西入口 · 南端面", -18.75, -20.7, 0, 18.75, 2, 4, "west")
face("天井门厅 · 东面右侧两层", 0, -20.7, pi / 2, 10.02, 2, 4, "west")
at(0, -10.68, pi / 2)
front(10.68, 4, 2, "west", 1)
for xx in [0.187, 5.34, 10.493]:
    box(xx, 0.13, 0.051, 0.374, 0.524, 4.302, iv)
box(5.34, 0.15, 3.47, 10.68, 0.44, 0.875, iv)
for i in [2.76, 7.921]:
    gate(i, 4.77, 0.54, 2.972, 0.619)
    box(i, 0.222, 3.169, 4.788, 0.794, 0.295, dk)
box(5.339, -0.159, 2.123, 0.37, 0.047, 0.262, "防撞条 | 蓝")
for j in range(3):
    box(5.28, -1.343 + 0.168 * j, 0.079 + j * 0.154, 10.37, 2.859 - 0.336 * j, 0.154, st)
box(3.917, -1.011, 0.546, 1.977, 1.225, 0.012, "英才 | 枣红")
flush("天井西端 · 两开间门厅及花岗岩踏步", 0.005)
at()
for x in np.arange(2.7, 8.73, 1.201):
    z = 0.53 - (x - 2.7) * 0.076
    for y in [-1.75, -0.41]:
        cyl(x, y, z, 0.021, 0.89, steel)
for y in [-1.75, -0.41]:
    for z in [0.252, 0.56, 0.886]:
        rod((2.68, y, z + 0.531), (8.73, y, z + 0.074), 0.022, steel)
T = Y @ pose(5.715, -1.081, 0.296) @ Matrix.Rotation(atan(0.076), 4, "Y")
box(0, 0, -0.118, 6.08, 1.462, 0.118, st)
flush("门厅东面 · 斜坡与不锈钢扶手", 0.005)
at(-18.75, -7.34, -pi / 2)
for x in [-5.61, 5.61]:
    box(x, 0.134, 0.016, 0.351, 0.612, 8.38, wt)
for x in [-3.611, 0, 3.611]:
    gate(x, 3.575, 0.539, 2.89, 1.05)
for i in range(3):
    box(0, -0.78 + i * 0.161, 0.069 + i * 0.157, 11.371, 3.791 - i * 0.322, 0.157, st)
box(0, -0.245, 3.373, 11.49, 1.594, 1.287, iv)
box(0, -0.168, 8.258, 11.112, 1.44, 0.249, iv)
for xx in [-5.566, -1.86, 1.86, 5.566]:
    box(xx, -0.571, 4.61, 0.236, 1.383, 2.199, iv)
    T = T @ pose(xx, -1.242, 6.76) @ Matrix.Rotation(-0.489, 4, "X")
    box(0, 0.641, 0, 0.237, 1.296, 2.42, iv)
    at(-18.75, -7.34, -pi / 2)
for i, x in enumerate([-3.712, 0, 3.712]):
    for j in range(6):
        xx = x + (j - 2.5) * 0.578
        box(xx, -0.91, 4.632, 0.581, 0.05, 2.098, gl + str(choice([10, 11, 12, 13])))
        box(xx - 0.29, -0.946, 4.632, 0.023, 0.043, 2.099, dk)
        T = T @ pose(xx, -0.91, 6.715) @ Matrix.Rotation(-0.477, 4, "X")
        box(0, 0, 0, 0.58, 0.081, 1.846, gl + str(choice([10, 11, 12, 13])))
        box(-0.29, -0.053, 0, 0.031, 0.048, 1.85, dk)
        box(0, -0.046, 0.976, 0.582, 0.051, 0.03, dk)
        at(-18.75, -7.34, -pi / 2)
    for z in [4.759, 5.249, 5.73]:
        box(x, -1.07, z, 3.57, 0.113, 0.072, steel)
    dat = np.load(D / ("refs/brass%d.npz" % i))
    v = dat["v"]
    f = dat["f"]
    nv = len(v)
    back = v.copy()
    back[:, 1] = 0.067
    edges = {}
    for face0 in f.tolist():
        for a, b in zip(face0, face0[1:] + face0[:1]):
            if (b, a) in edges:
                del edges[b, a]
            else:
                edges[a, b] = 1
    faces0 = f.tolist() + (f[:, ::-1] + nv).tolist() + [(b, a, a + nv, b + nv) for a, b in edges]
    name = "实验楼 · 浮雕金字 · " + "实验楼"[i]
    me = bpy.data.meshes.new(name)
    me.from_pydata(np.vstack((v, back)).tolist(), [], faces0)
    me.materials.append(M[gold])
    me.update()
    me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), dtype=bool))
    ob = bpy.data.objects.new(name, me)
    collection.objects.link(ob)
    ob.matrix_world = T @ pose(x, -1.195, 5.486)
    sm = ob.modifiers.new("弧面抛光", "SMOOTH")
    sm.factor = 0.74
    sm.iterations = 4
    sub = ob.modifiers.new("笔画边缘圆角", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 1
    ob["参考"] = "用户提供的白底金色实验楼题字"
box(0, -0.023, 8.307, 11.46, 0.347, 0.146, wt)
flush("三折绿玻璃 · 西门金字与不锈钢横档", 0.007)
at()
