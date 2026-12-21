group("45 | 英才楼 · 玻璃塔楼与楼名")
# High facade faces the north-south street. Glass returns turn onto the tower cheeks.
xw = -6.291
ym = 5.872
zt = 30.287
zb = N2 + 0.072
at(xw, ym, -pi / 2)
rt(-5.18, 5.18, 0.347, 10.439, zb, zt - zb - 0.15, wt)
rt(-2.067, 2.067, -0.091, 0.47, zb, zt - zb, wt)
rt(-5.266, 5.266, -0.006, 0.41, 25.371, zt - 25.371, wt)
for q in [-1, 1]:
    box(2.045 * q, -0.076, zb, 0.047, 0.053, zt - zb, co)


def curtain(w):
    for j in range(5):
        z = zb + j * 3.44
        for k in range(4):
            x = (k - 1.5) * w / 4
            box(x, 0.047, z, w / 4 - 0.007, 0.064, 3.428, gl + str(choice([7, 7, 8, 9])))
            box(x, 0.004, z, w / 4 - 0.023, 0.037, 1.151, gl + "8")
            if (j + k) % 3 == 0:
                box(x + w * 0.049, -0.002, z + 1.21, 0.196, 0.024, 2.135, gl + "8")
            box(x, -0.032, z + 2.944, w * 0.23, 0.052, 0.033, dk)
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
        T @ pose(-ctr[0], -0.159, 24.179 - i * 2.817 - ctr[1]) @ Matrix.Rotation(pi / 2, 4, "X")
    )
    ob["字形"] = "黑体 SimHei"
    bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.curves.remove(cu)
bpy.data.fonts.remove(font)
box(0, 5.23, zt - 0.15, 10.452, 10.46, 0.151, bm)
rim(rect(-5.215, 5.215, 0.078, 10.45), zt, 0.235, 0.153, wt)
# Recessed landing behind the tower, with full side returns and splayed parapets.
for i in [-1, 1]:
    t = i * 5.182
    pts = [(t, 10.395, 22.43), (t, 19.74, 22.43), (t, 19.74, 23.715), (t, 10.395, 30.469)]
    build(
        pts + [(a - i * 0.241, b, c) for a, b, c in pts],
        [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)],
        iv,
    )
    rod((t, 10.397, 30.493), (t, 19.79, 23.745), 0.083, co, 8)
    T = U @ pose(i * 5.25, 7.33, 0, i * pi / 2)
    box(0, 0.146, zb, 6.274, 0.344, zt - zb, iv)
    for zz in [23.32, 27.642]:
        for xx in [-1.56, 1.573]:
            win(xx, zz, 1.223, 1.469, 2, False, 0.035, -0.084, dk)
    T = U
rt(-5.073, 5.073, 10.39, 19.73, N6, 0.211, bm)
for v in [10.56, 16.61, 19.53]:
    box(0, v, N6 + 0.184, 10.19, 0.199, 0.344, co)
for xx in np.arange(-4.31, 4.49, 1.13):
    box(xx, 15.11, N6 + 0.226, 0.033, 8.95, 0.014, ze)
rt(-4.961, 4.96, 10.39, 12.12, N6 + 0.21, 2.828, iv)
T = U @ pose(0, 12.19, 0, pi)
for xx in [-3.719, -0.41, 3.84]:
    win(xx, 23.27, 1.547, 1.83, 3, False, 0.028, -0.031, dk)
T = U
rt(-4.961, 4.96, 18.62, 19.69, N6 + 0.21, 1.365, iv)
for x in [-3.83, 1.341, 3.798]:
    box(x, 18.99, N6 + 1.576, 2.072, 1.395, 0.095, co)
    box(x, 13.76, N6 + 0.22, 0.571, 0.48, 0.165, ze)
T = U @ pose(0, 19.751, 0, pi)
for xx in [-3.75, -1.04, 3.55]:
    win(xx, 22.769, 1.674, 1.176, 3, False, 0.033, -0.064, dk)
T = U
for xx in [-4.18, 4.05]:
    rod((xx, 12.24, N6 + 0.43), (xx, 18.62, N6 + 0.43), 0.073, ir)
for xx in [-4.32, -1.77, 0.91, 3.662]:
    box(xx, 5.31, zt + 0.01, 0.04, 10.19, 0.011, ds)
for yy in [2.5, 4.15, 7.18, 9.08]:
    box(0, yy, zt + 0.014, 10.16, 0.041, 0.015, ds)
for j in [-1, 1]:
    for xx in [-0.274, 0.274]:
        cyl(5.314 * j, 8.382 + xx, 16.41, 0.028, 14.287, dk)
    for k in range(45):
        box(5.316 * j, 8.382, 16.591 + k * 0.312, 0.059, 0.638, 0.031, ir)
for a, b in [
    ((5.18, 8.04, 30.31), (5.18, 8.04, 32.77)),
    ((5.18, 8.04, 30.39), (5.18, 9.87, 28.13)),
    ((5.18, 8.04, 30.369), (3.41, 9.16, 30.342)),
]:
    rod(a, b, 0.043, ir, 8)
for z in [30.52, 31.04, 31.668]:
    box(5.34, 8.05, z, 0.251, 0.223, 0.47, rb)
flush("塔楼 · 方形主楼、山墙、退台窗组与侧面检修梯")
group("46 | 英才楼 · 屋面桁架与检修台")
T = U @ pose(1.898, 4.372, zt) @ Matrix.Diagonal((1, 1, 1.126, 1))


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
            rod(a, b, 0.063, dk, 8)
            rod(a, node4(-i, j, k + 1), 0.031, dk, 6)
            rod(a, node4(i, -j, k + 1), 0.031, dk, 6)
            if i == 1:
                rod(a, node4(-i, j, k), 0.023, ir, 6)
            if j == 1:
                rod(a, node4(i, -j, k), 0.023, ir, 6)
for i in [-1, 1]:
    for j in [-1, 1]:
        a = (i * 2.873, j * 3.537, 0.269)
        box(a[0], a[1], 0.009, 0.43, 0.438, 0.271, st)
        rod(a, node4(i, j, 1), 0.058, dk)
        rod(a, node4(i, j, 2), 0.044, ir)
for z, r in [(6.34, 1.696), (11.83, 0.928)]:
    for y in np.arange(-r + 0.028, r, 0.142):
        box(0, y, z, 2 * r, 0.087, 0.074, dk)
    for a in range(4):
        Q = T.copy()
        T = Q @ pose(a=a * pi / 2)
        box(0, -r, z - 0.124, 2 * r, 0.15, 0.231, dk)
        for x in np.linspace(-r, r, 7):
            cyl(x, -r, z, 0.018, 0.951, ir, 7)
        for k in [0.426, 0.949]:
            box(0, -r, z + k, 2 * r, 0.036, 0.036, ir)
        if (a in [0, 2, 3] and z < 8) or (z > 8 and a == 2):
            for x in [-0.823, 0.624] if z < 8 else [0.267]:
                rod((x, -r, z + 0.23), (x, -r - 0.66, z + 1.108), 0.036, ir, 8)
                rod((x, -r, z + 0.896), (x, -r - 0.626, z + 1.108), 0.037, ir, 8)
                box(x, -r - 0.62, z + 0.32, 0.232, 0.118, 1.51, "陶瓷天线罩")
        T = Q
for i in [-1, 1]:
    cyl(0.195 * i, -0.508, 0.15, 0.026, 11.69, ir)
for j in range(37):
    box(0, -0.508, 0.38 + j * 0.313, 0.411, 0.051, 0.048, ir)
for i in [-1, 1]:
    for k in range(1, 8):
        a0, b0, z0 = node4(i, 1, k)
        a1, b1, z1 = node4(i, 1, k + 1)
        rod((a0 - 0.103 * i, b0, z0), (a1 - 0.103 * i, b1, z1), 0.024, dk, 6)
    for x0 in [-0.05, 0.06]:
        rod((i * 0.849 + x0, 1.26, 6.392), (i * 0.517 + x0, 0.641, 11.81), 0.022, dk, 6)
    rod((i * 0.64, 0.76, 11.86), (i * 1.176, 0.852, 12.923), 0.034, ir)
    box(i * 1.106, 0.85, 12.432, 0.192, 0.15, 0.851, rb)
for j in [-1, 1]:
    rod((j * 0.456, -0.38, 11.88), (j * 0.062, -0.11, 13.071), 0.036, ir)
cyl(0, 0, 11.92, 0.146, 0.27, dk)
cyl(0, 0, 12.19, 0.065, 2.577, dk)
cyl(0, 0, 14.767, 0.024, 2.11, steel)
flush("塔楼屋面 · 四座锚墩、两道检修平台及独立避雷针")
at()
