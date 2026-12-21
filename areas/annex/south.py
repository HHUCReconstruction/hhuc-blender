group("186 | 文体馆南侧 · 折角楼和沿墙小棚")
T = W
random.seed(172165)
srcG = "文体馆南翼 · 《航拍河海大学常州校区——常州老校区最后的时光》2076、2165 帧及文体馆东上空斜视，按馆后巷与折角位置配准"
wing17 = make17("文体馆南 · 银灰色水刷石", "798183", "aeb4b1", 6.21, 0.73, 0.0024)
tube17 = make17("南翼屋面 · 集热排管", "0f131a", "373640", 13.94, 0.233, 0.00022, 0.302)
yard17 = make17("沿墙场地 · 旧混凝土", "898678", "b7b1a4", 2.185, 0.88, 0.004)
shed17 = make17("沿墙矮房 · 陈旧石灰", "a09683", "d7d0bf", 2.8, 0.86, 0.0029)
old17 = make17("沿墙矮房 · 灰色压型板", "575b57", "878a82", 6.43, 0.64, 0.0013, 0.251)
turq17 = make17("沿墙矮房 · 墨绿色板", "1a3333", "3a514b", 3.72, 0.6, 0.0007, 0.198)
shut17 = make17("沿墙矮房 · 卷帘门", "69716d", "a8aba4", 9, 0.56, 0.00082, 0.317)
# Set out the L as a continuous parapet so the return has no interior upstand or joint running across the eave.
gg = [
    (-229.31, -63.73),
    (-150.18, -63.73),
    (-150.18, -52.34),
    (-219.74, -52.34),
    (-219.74, -32.372),
    (-229.31, -32.372),
]
H = 10.314
poly(gg, -0.124, H + 0.124, wing17)
poly(gg, H - 0.027, 0.136, tt17)
for a, b in zip(gg, gg[1:] + gg[:1]):
    for z, w, h, m0 in [
        (-0.061, 0.082, 0.504, cement17),
        (3.432, 0.146, 0.147, cloud),
        (6.753, 0.146, 0.148, cloud),
        (10.073, 0.161, 0.154, off17),
        (10.249, 0.239, 0.512, wing17),
        (10.756, 0.287, 0.072, cement17),
    ]:
        line9(a, b, w, z, h, m0)
for x in np.arange(-225.02, -150.67, 3.963):
    box(x, -58.037, H + 0.106, 0.066, 11.273, 0.016, dark17)
    if x < -220:
        box(x, -42.368, H + 0.106, 0.063, 19.995, 0.016, dark17)
for j in range(1, 9):
    y = -63.737 + j * 3.812
    w = 78.949 if j < 3 else 9.469
    box(-229.22 + w * 0.5, y, H + 0.106, w, 0.064, 0.017, dark17)


def southFace(A, B, nn, special):
    global T
    dx = B[0] - A[0]
    dy = B[1] - A[1]
    le = hypot(dx, dy)
    st = (le - 0.31) / nn
    T = W @ pose(A[0], A[1], 0, atan2(dy, dx))
    for j in range(nn):
        xx = 0.155 + (j + 0.5) * st
        wide = j in special
        if wide:
            box(xx, -0.093, 0.29, st - 0.033, 0.227, H - 0.024, off17)
            for z in [1.245, 4.578, 7.882]:
                window17(xx, -0.214, z, st - 0.366, 1.881, 4, metal, False, 0.753)
            box(xx, -0.486, 3.113, st + 0.223, 1.14, 0.123, cement17)
        else:
            for k in range(3):
                if nn == 22 and j in (0, 1) and k == 0:
                    continue
                if j in (5, nn - 4) and k == 0:
                    doors(xx, -0.104, 0.161, 2.047, 2.59, 2, "外窗2", metal)
                    box(xx, -0.602, 2.83, 2.567, 1.312, 0.122, off17)
                    box(xx, -0.445, 0.029, 2.309, 0.932, 0.133, slab)
                else:
                    window17(
                        xx,
                        -0.021,
                        1.15 + k * 3.322,
                        1.645 if nn != 24 else 1.478,
                        1.526,
                        3,
                        metal,
                        k == 0,
                        0.735,
                    )
        if j % 5 == 2:
            gutter17(xx - st * 0.447, -0.186, H + 0.375)
        if j % 6 == 4:
            box(xx + st * 0.48, -0.019, 0.38, 0.103, 0.154, H - 0.326, cloud)
    T = W


southFace(gg[2], gg[3], 22, [5, 19])
southFace(gg[3], gg[4], 6, [4])
southFace(gg[0], gg[1], 24, [4, 18])
southFace(gg[5], gg[0], 9, [])
# East entrance projects beyond the long wall. Gable faces left blank as in the overhead view.
box(-154.106, -51.34, 0.026, 7.808, 2.069, 3.373, wing17)
top17(-154.106, -51.34, 3.377, 7.822, 2.052, wing17, tt17, 0.172)
T = W @ pose(-154.106, -50.292, 0, pi)
doors(0, -0.016, 0.216, 3.046, 2.66, 4, "外窗2", alu)
for k in [-1, 1]:
    window17(k * 2.771, -0.016, 1.086, 1.095, 1.413, 2, metal, True)
box(0, -0.54, 2.903, 3.642, 1.216, 0.123, metal)
for j in range(2):
    box(0, -0.395 - 0.371 * j, 0.004, 3.852, 0.791, 0.213 - 0.095 * j, slab)
T = W
for x in [-190.772, -191.07]:
    box(x, -58.13, 10.413, 0.163, 11.027, 0.392, cement17)
meta17("文体馆南 · 三层灰墙、横向白线、回翼和门斗", srcG, 0.004)
for j, cx in enumerate([-211.722, -173.985]):
    for q in range(3):
        cy = -61.271 + q * 3.072
        for k in range(8):
            x = cx - 6.808 + k * 1.94
            for y, z in [(cy - 0.936, 10.765), (cy + 0.937, 11.546)]:
                box(x, y, 10.415, 0.23, 0.251, 0.165, cement17)
                rod((x, y, 10.546), (x, y, z), 0.042, alu, 8)
            rod((x, cy - 0.949, 10.73), (x, cy + 0.967, 11.556), 0.042, gm, 9)
            rod((x, cy - 0.923, 10.635), (x, cy + 0.935, 10.61), 0.035, alu, 8)
            if k < 7:
                for n in range(20):
                    u = x + 0.043 + n * 0.0967
                    rod((u, cy - 0.935, 10.809), (u, cy + 0.935, 11.594), 0.041, tube17, 7)
                for v in [-1, 1]:
                    rod(
                        (x, cy + v * 0.939, 11.203 + v * 0.388),
                        (x + 1.94, cy + v * 0.939, 11.203 + v * 0.388),
                        0.071,
                        metal,
                        9,
                    )
        rod((cx - 7.304, cy + 0.942, 11.569), (cx + 7.331, cy + 0.942, 11.569), 0.106, alu, 12)
        for k in [-1, 1]:
            rod((cx + 7.21 * k, cy + 0.937, 10.652), (cx + 7.21 * k, cy + 0.937, 11.588), 0.074, gm, 9)
    for k in [-1, 1]:
        rod((cx + 7.21 * k, -60.531, 10.646), (cx + 7.21 * k, -54.103, 10.646), 0.077, alu, 10)
    ux = cx + (7.982 if j else -7.982)
    cyl(ux, -54.884, 10.413, 0.642, 1.908, metal, 32)
    for z in [10.492, 11.71, 12.254]:
        cyl(ux, -54.884, z, 0.663, 0.079, gm, 32)
    cyl(ux, -54.884, 12.304, 0.197, 0.173, alu, 12)
    rod((ux, -54.95, 10.672), (cx, -54.95, 10.672), 0.071, metal, 10)
    for x in [cx - 4.71, cx + 4.71]:
        box(x, -53.284, 10.419, 0.641, 0.681, 0.446, cement17)
        cyl(x, -53.284, 10.844, 0.245, 0.336, slate, 16)
        cyl(x, -53.284, 11.131, 0.329, 0.076, alu, 20)
meta17(
    "文体馆南 · 两组斜排管架、立罐和屋面管线", srcG + "。管架外形可辨，具体设备型号与用途未核实", 0.001
)


def littleRoof17(x, y, h, w, d, rise, mt):
    global T
    op = T
    for k in [-1, 1]:
        T = (
            op
            @ pose(x, y + k * d * 0.25, h + rise * 0.5)
            @ Matrix.Rotation(-k * atan2(rise, d * 0.5), 4, "X")
        )
        track17(0, 0, 0, w, hypot(d * 0.5, rise), mt)
    T = op
    rod((x - w * 0.5, y, h + rise + 0.019), (x + w * 0.5, y, h + rise + 0.019), 0.077, mt, 9)
    for k in [-1, 1]:
        for v in [-1, 1]:
            u = x + k * (w * 0.5 - 0.164)
            a = y + v * (d * 0.5 - 0.152)
            box(u, a, 0.013, 0.101, 0.104, h + 0.016, alu)
            rod((u, a, h - 0.433), (u - 0.556 * k, a, h - 0.058), 0.047, metal, 8)


for x, y, w, d, ah in [
    (-147.618, -56.864, 4.427, 11.311, 3.345),
    (-154.94, -38.354, 5.371, 7.437, 3.028),
]:
    littleRoof17(x, y, ah, w, d, 0.635, sheet17)
    for k in range(4):
        yy = y + (k - 1.5) * 1.386
        box(x + 0.172, yy, 0.112, 2.246, 1.253, 1.181, cement17)
        for xx in [x - 0.36, x + 0.73]:
            cyl(xx, yy, 1.297, 0.474, 0.061, burn, 24)
            for r in [0.118, 0.237, 0.371, 0.461]:
                for j in range(16):
                    rod(
                        (xx + cos(j * pi / 8) * r, yy + sin(j * pi / 8) * r, 1.363),
                        (xx + cos((j + 1) * pi / 8) * r, yy + sin((j + 1) * pi / 8) * r, 1.363),
                        0.009,
                        alu,
                        5,
                    )
meta17("文体馆南 · 东侧两处蓝棚与设备列", srcG, 0.002)
group("187 | 为学楼南 · 灰顶、红顶、蓝色披檐和小院")
srcW17 = "为学楼南侧正射航拍、为学楼东侧俯拍。依据屋顶轮廓及色块推定，被树遮挡的立面和院内门窗为估计"


def littleHouse17(tag, a, b, c, d, height, cols, mt, gl, style=0, back=False):
    global T
    w = b - a
    dep = d - c
    cx = (a + b) * 0.5
    cy = (c + d) * 0.5
    box(cx, cy, -0.101, w, dep, height + 0.101, gl)
    box(cx, cy, -0.063, w + 0.128, dep + 0.128, 0.619, cement17)
    if style == 0:
        top17(cx, cy, height, w, dep, gl, mt, 0.274)
    else:
        rise = 0.376 if style == 1 else 0.175
        for k in [-1, 1]:
            T = (
                W
                @ pose(cx, cy + k * dep * 0.25, height + rise * 0.5)
                @ Matrix.Rotation(-k * atan2(rise, dep * 0.5), 4, "X")
            )
            track17(0, 0, 0, w + 0.579, hypot(dep * 0.5, rise) + 0.475, mt)
        T = W
        rod((a - 0.322, cy, height + rise + 0.022), (b + 0.322, cy, height + rise + 0.022), 0.074, mt, 9)
        for x in [a, b]:
            build(
                [(x, c, height - 0.023), (x, d, height - 0.023), (x, cy, height + rise - 0.023)],
                [(0, 1, 2)],
                gl,
            )
    for k in [-1, 1]:
        T = W @ pose(cx, cy + k * dep * 0.5, 0, pi if k == 1 else 0)
        st = (w - 0.284) / cols
        for j in range(cols):
            x = st * (j - (cols - 1) * 0.5)
            doorpos = j == cols // 2
            if k == 1 and (doorpos or (style == 2 and j % 3 == 0)):
                if style:
                    ww = min(3.324, st - 0.286)
                    hh = height - 0.553
                    box(x, -0.032, 0.112, ww, 0.085, hh, shut17)
                    for z in np.arange(0.189, hh + 0.091, 0.095):
                        box(x, -0.084, z, ww, 0.038, 0.014, alu)
                    box(x, -0.196, hh + 0.093, ww + 0.134, 0.412, 0.266, mt)
                    for t in [-1, 1]:
                        box(x + ww * t * 0.5, -0.119, 0.115, 0.108, 0.176, hh, metal)
                else:
                    doors(x, -0.06, 0.138, min(1.832, st * 0.682), 2.479, 2, "外窗2", metal)
                    box(x, -0.49, 2.723, min(st, 2.393), 1.038, 0.143, cement17)
                box(x, -0.247, 0.006, st * 0.876, 0.512, 0.136, slab)
            elif not (k == -1 and back):
                window17(
                    x,
                    -0.01,
                    1.116 if k > 0 else 1.424,
                    min(1.888, st * 0.621),
                    1.471 if k > 0 else 1.132,
                    3,
                    alu,
                    True,
                    0.695,
                )
            if j % 4 == 1:
                gutter17(x - 0.443 * st, -0.189, height - 0.038)
        box(0, -0.119, height - 0.206, w + 0.215, 0.308, 0.111, gl)
        if not back and w > 8:
            T = W @ pose(cx + k * w * 0.5, cy, 0, k * pi / 2)
            window17(0, -0.014, 1.468, 1.227, 1.075, 2, metal, True)
    T = W
    meta17("南沿矮房 · " + tag, srcW17, 0.003)


for row in [
    ("西端灰屋面", -129.932, -110.031, -60.854, -54.912, 3.456, 6, old17, shed17, 1),
    ("西小院转角", -107.288, -102.962, -63.18, -53.039, 3.594, 1, tt17, cement17, 0, True),
    ("深绿顶院落", -82.238, -69.756, -62.89, -56.873, 3.424, 4, turq17, off17, 2),
    ("蓝棚东侧小房", -55.48, -49.766, -62.326, -52.317, 3.421, 2, cement17, shed17),
    ("西段浅灰平顶", -36.572, -18.248, -60.395, -52.073, 3.899, 6, cement17, shed17),
    ("中段红色坡顶", -18.185, -3.535, -60.788, -52.287, 3.871, 4, roof17, shed17, 1, True),
    ("东段灰顶", -3.429, 10.676, -60.534, -54.153, 3.652, 4, old17, off17, 1, True),
    ("低跨浅蓝披檐", -10.635, 4.844, -64.802, -60.982, 2.934, 4, tin, cement17, 2, True),
    ("东头转角", 11.41, 16.942, -60.282, -53.355, 3.745, 2, roofr, ash, 0),
    ("东院灰顶", 35.391, 43.949, -63.093, -53.817, 3.526, 3, cement17, shed17),
    ("东院南跨", 44.143, 56.196, -66.108, -60.568, 3.421, 4, tt17, shed17),
    ("东院北跨", 44.135, 56.014, -60.452, -53.064, 3.731, 4, cement17, off17, 0, True),
]:
    littleHouse17(*row)
for x, y, h, w, d in [
    (-57.727, -58.929, 3.141, 3.722, 10.013),
    (-6.718, -58.542, 3.416, 7.146, 4.066),
    (13.502, -62.438, 2.936, 4.693, 3.815),
]:
    if x == -6.718:
        # Blue patch on the south face of the rusty roof.
        T = W @ pose(x, -58.799, 4.138) @ Matrix.Rotation(0.0882, 4, "X")
        track17(0, 0, 0, w, d, sheet17)
        T = W
    else:
        littleRoof17(x, y, h, w, d, 0.314, tin)
for a, b, c, d in [
    (-86.148, -67.992, -65.141, -54.227),
    (-110.815, -96.313, -64.477, -53.655),
    (16.772, 29.971, -63.851, -54.319),
]:
    for p, q in [
        ((a, c), (a, d)),
        ((a, c), (b, c)),
        ((b, c), (b, d)),
        ((a, d), (a + 2.819, d)),
        ((a + 6.554, d), (b, d)),
    ]:
        line9(p, q, 0.208, -0.09, 2.151, cement17)
        line9(p, q, 0.302, 2.052, 0.116, dark17)
    for xx in [a + 2.791, a + 6.552]:
        box(xx, d, -0.079, 0.463, 0.447, 2.368, off17)
        box(xx, d, 2.267, 0.542, 0.53, 0.105, slate)
    pad17(a, b, c, d, 0.04, yard17)
meta17("南沿矮房 · 三进小院、沿墙雨棚和铁皮披檐", srcW17, 0.003)
T = W
