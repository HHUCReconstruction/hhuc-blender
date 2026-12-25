group("44 | 英才楼 · 西门厅与两侧窗带")
wc = -1.72
ww = 12.60
p = [
    (-18.75, -20.7),
    (0, -20.7),
    (0, 0.04),
    (-0.01, 15.43),
    (13.14, 15.43),
    (13.14, 21.15),
    (-18.75, 21.15),
]
roof(p, N2 + 0.043, bm, 0.392)
rt(-16.36, -0.39, -20.34, -10.57, 0.023, N2 - 0.13, "暗部")
rt(-16.38, -5.73, 4.34, 20.77, 0.01, N2 - 0.12, "暗部")
rt(-5.73, -0.25, 4.34, 20.77, 3.4, N2 - 3.51, "暗部")
rt(-5.73, -0.25, 9.41, 20.77, 0.01, 3.39, "暗部")
rt(-18.32, 12.77, 15.42, 20.758, 0.03, N2 - 0.197, "暗部")
rt(-16.43, -0.32, -10.612, 4.39, 3.371, 4.567, "檐底 | 灰泥")
rt(-18.75, -0.033, -10.658, 4.472, 0.031, 0.509, fl)
for y in [-0.46, -5.59, -10.33, 4.083]:
    for x in [-1.29, -8.62, -15.64]:
        box(x, y, 0.541, 0.42, 0.42, 2.88, iv)
for y in [-8.03, -3.44, 1.57]:
    for x in [-3.8, -8.1, -12.4, -16.2]:
        box(x, y, 3.304, 0.92, 0.45, 0.041, "顶灯")
area("英才 · 门厅反射", (-8.4, -4.45, 3.29), 259, 4.4)
# Two east-west rows, piping and empty collector bays at the low west roof.
for y in [-0.938, -3.124]:
    for j in range(8):
        x = -16.39 + j * 1.93
        for dx in [-0.816, 0.816]:
            rod((x + dx, y + 0.74, N2 + 0.113), (x + dx, y + 0.74, N2 + 1.144), 0.029, ir, 7)
            rod((x + dx, y - 0.74, N2 + 0.172), (x + dx, y + 0.74, N2 + 1.13), 0.031, ir, 7)
        for side0 in [-0.45, 0.45]:
            xx = x + side0
            build(
                [
                    (xx - 0.442, y - 0.745, N2 + 0.22),
                    (xx + 0.442, y - 0.745, N2 + 0.22),
                    (xx + 0.442, y + 0.754, N2 + 1.166),
                    (xx - 0.442, y + 0.754, N2 + 1.166),
                ],
                [(0, 1, 2, 3)],
                "英才 | 烟蓝板",
            )
        for dx in [-0.916, 0, 0.916]:
            rod((x + dx, y - 0.746, N2 + 0.237), (x + dx, y + 0.754, N2 + 1.171), 0.023, rb, 6)
        for dy, h in [(-0.751, 0.235), (0.753, 1.175)]:
            box(x, y + dy, N2 + h, 1.925, 0.046, 0.041, rb)
for y in [-5.21, -7.44, -9.92, -12.45, -15.1, -17.92]:
    for xx in [-16.07, -12.83, -9.49, -6.18, -2.82]:
        box(xx, y, N2 + 0.065, 0.732, 0.448, 0.212, ze)
        box(xx, y, N2 + 0.276, 0.361, 0.318, 0.114, co)
        box(xx, y, N2 + 0.383, 0.095, 0.102, 0.63, ir)
        if y < -8:
            rod((xx, y - 0.91, N2 + 0.338), (xx, y + 0.852, N2 + 1.12), 0.037, ir)
    for t in [-0.78, 0.76]:
        z = N2 + (0.414 if t < 0 else 1.096)
        box(-9.42, y + t, z, 14.161, 0.083, 0.095, dk)
        for xx in [-16.07, -12.83, -9.49, -6.18, -2.82]:
            rod((xx, y, N2 + 0.797), (xx, y + t, z), 0.027, ir)
for j in range(4):
    for k in range(3):
        box(-15.36 + j * 1.15, -5.49 - k * 0.974, N2 + 0.188, 1.074, 0.964, 0.042, wt)
for y in [-14.97, -17.81]:
    for j in range(2):
        x = -15.684 + j * 1.864
        build(
            [
                (x - 0.899, y - 0.75, N2 + 0.42),
                (x + 0.899, y - 0.75, N2 + 0.42),
                (x + 0.899, y + 0.75, N2 + 1.18),
                (x - 0.899, y + 0.75, N2 + 1.18),
            ],
            [(0, 1, 2, 3)],
            gl + "6",
        )
for y in [-18.1, -14.9, -11.91, -8.39]:
    box(-1.06, y, N2 + 0.054, 0.82, 0.612, 0.591, co)
for y in [0.71, 3.669, 7.724, 11.88]:
    box(-7.14, y, N2 + 0.051, 0.591, 0.814, 0.549, rb)
    box(-7.454, y, N2 + 0.127, 0.051, 0.625, 0.402, dk)
service(-17.26, -1.32, -19.43, N2 + 0.18)
service(-17.56, -7.25, 12.21, N2 + 0.269)
flush("西门 · 内退式门厅与东西向板列、钢架及管墩")
face("西入口 · 北立面", 13.14, 21.15, pi, 31.89, 2, 6, "west")
face("西入口 · 北端面", 13.14, 15.6, pi / 2, 5.55, 2, 2, "west")
face("西入口 · 南端面", -18.75, -20.7, 0, 18.75, 2, 4, "west")
# The flanking walls are recessed at grade. Continuous strips only on the upper floor.
for a, b, side0 in [(4.58, 21.15, 1), (-20.7, -8.02, -1)]:
    at(-18.75, b, -pi / 2)
    w = b - a
    xp = 0.5 * w + side0 * 0.21
    box(w / 2, 0.973, 3.25, w, 2.504, 2.106, wt)
    box(w / 2, 0.911, 6.89, w, 2.359, 1.582, wt)
    for x in [0.121, w - 0.121]:
        box(x, 0.791, 3.26, 0.232, 1.982, 5.206, wt)
    win(xp, 5.356, w * 0.606, 1.534, round(w * 0.86), False, 0.23, -0.192)
    for l0, r0 in [(0, xp - w * 0.303), (xp + w * 0.303, w)]:
        box((l0 + r0) / 2, 0.415, 5.354, r0 - l0, 1.168, 1.542, wt)
    box(w / 2, 2.423, 0.02, w, 0.36, 3.251, "英才 | 暗红石座")
    for j in range(2):
        win(w * (j * 0.395 + 0.309), 1.51, w * 0.35, 1.436, 6, True, 0.124, 2.078, dk)
    box(w / 2, 1.04, 0.024, w, 2.67, 0.251, st)
    for x in [0.22, 4.13] if side0 == 1 else [w - 0.21]:
        box(x, 1.081, 0.014, 0.377, 2.472, 3.269, wt)
    for x in [w * 0.269, w * 0.78]:
        box(x, -0.379, 3.551, 0.793, 0.395, 0.567, rb)
        box(x, -0.596, 3.635, 0.637, 0.042, 0.373, dk)
        for z in np.arange(3.653, 4.06, 0.057):
            box(x, -0.621, z, 0.663, 0.028, 0.027, rb)
    flush("西门两翼 · 通窗、深色勒脚和底层退廊")
at()
face("天井门厅 · 东面右侧两层", 0, -20.7, pi / 2, 10.02, 2, 4, "west")
at(0, -10.68, pi / 2)
front(10.68, 4, 2, "west", 1)
for xx in [0.187, 5.34, 10.493]:
    box(xx, 0.13, 0.051, 0.374, 0.524, 4.302, iv)
box(5.34, 0.15, 3.47, 10.68, 0.44, 0.875, iv)
for i in [2.76, 7.921]:
    # Both ends of the lobby are glazed. Keep the line of sight to the court.
    gate(i, 4.77, 0.54, 2.972, 0.619, through=True)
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
at(-18.75, wc, -pi / 2)
# The ground-floor shopfront and four risers are a separate entrance
# assembly (photo/entrances.py). Do not put opaque gate() inserts here.
box(0, -0.211, 3.236, 12.677, 1.577, 1.383, iv)
box(0, 0.058, 8.269, 12.641, 0.67, 0.341, wt)
for xx in [-6.233, -2.078, 2.078, 6.233]:
    box(xx, -0.593, 4.586, 0.245, 1.311, 2.188, iv)
    # prism top follows the sloped cover, with a narrow white fin above the glass
    P0 = [(-1.246, 6.749), (0.074, 6.749), (0.58, 8.951), (-0.327, 8.951)]
    build(
        [(xx + dx, p, z) for dx in [-0.119, 0.119] for p, z in P0],
        [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)],
        iv,
    )
    box(xx, 0.016, 8.937, 0.26, 0.923, 0.061, co)
for i, x in enumerate([-4.155, 0, 4.155]):
    for j in range(6):
        xx = x + (j - 2.5) * 0.653
        box(xx, -0.91, 4.612, 0.656, 0.058, 2.128, gl + str(choice([10, 11, 12, 13])))
        box(xx - 0.326, -0.957, 4.612, 0.029, 0.048, 2.136, dk)
        T = T @ pose(xx, -0.91, 6.72) @ Matrix.Rotation(-0.493, 4, "X")
        box(0, 0, 0, 0.657, 0.08, 2.076, gl + str(choice([10, 11, 12, 13])))
        box(-0.321, -0.053, 0, 0.035, 0.046, 2.088, dk)
        box(0, -0.052, 1.073, 0.657, 0.051, 0.063, dk)
        at(-18.75, wc, -pi / 2)
    for z in [4.758, 5.249, 5.73]:
        box(x, -1.072, z, 4.138, 0.114, 0.073, steel)
        for side0 in [-1, 1]:
            box(x + side0 * 1.935, -1.012, z - 0.013, 0.071, 0.223, 0.102, steel)
    dat = np.load(yingcai_inputs / ("refs/brass%d.npz" % i))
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
box(0, -0.023, 8.493, 12.46, 0.347, 0.146, wt)
flush("三折绿玻璃 · 西门金字与不锈钢横档", 0.007)
at()
