# Junction at the north gate, the narrow north block, 9 and the new graduate residence.
group("119 | 9 号楼 · 一层附房和封窗阳台")
patch11 = 9
T = W @ pose(210.14, 232.46)
P9 = T
box(0, 4.732, 0.048, 47.86, 9.464, 21.373, wall)
box(0.672, -1.01, 0.036, 45.998, 2.36, 3.676, stu)
for j in range(6):
    z = 3.646 + j * 2.969
    for a in range(6):
        u = (a - 2.5) * 7.88
        if a in [0, 5]:
            u += 0.417 if not a else -0.417
        ww = 5.269 if a != 2 else 4.994
        box(u, -0.761, z, ww, 1.631, 1.07, bal)
        box(u, -1.556, z + 0.08, ww, 0.074, 0.096, curb)
        for q in [-1, 1]:
            box(u + q * (ww * 0.5 - 0.044), -0.795, z + 0.83, 0.101, 1.65, 2.164, ash)
        band(u, -1.498, z + 1.071, ww - 0.114, 1.895, 6, alu, None, 0.782, 0.096, 0.048)
        if a < 5:
            win(u + 3.823, 0, z + 1.04, 1.384, 1.55, 2, alu, None, 0.81)
        if (j + a) % 2 == 1:
            ac(u + 2.714, -0.743, z + 0.24)
        if j == 5:
            box(u, -0.794, 21.423, ww + 0.172, 1.915, 0.146, ash)
    for k in [-1, 1]:
        T = P9 @ pose(k * 23.932, 4.732, 0, k * pi * 0.5)
        win(0, 0, z + 1.12, 0.88, 1.3)
        box(0, -0.011, z, 9.43, 0.024, 0.022, curb)
        T = P9
for i in range(14):
    u = (i - 6.5) * 3.265
    if abs(u - 6.47) > 2.72:
        win(u, -2.193, 1.107, 1.769, 1.65, 2, alu, None, 0.766, True)
    for j in range(7):
        T = P9 @ pose(u, 9.476, 0, pi)
        win(0, 0, j * 2.98 + 1.046, 1.896, 1.55)
        T = P9
doors(6.47, -2.261, 0.144, 4.24, 2.61, 4, "外窗3")
box(6.47, -2.79, 2.815, 5.042, 1.293, 0.33, slate)
box(6.47, -3.424, 2.799, 5.072, 0.085, 0.534, navy)
for x in [-21.96, -15.45, -7.612, 0, 7.91, 15.57, 23.58]:
    drip(x, -0.17, 3.64, 17.92)
tilecap(0, 4.493, 47.97, 10.18, 21.515, beige, strip, 6)
box(18.83, 5.56, 21.568, 9.377, 7.484, 0.073, storm)
for x in [-18, -6.29, 8.393, 18.06]:
    box(x, 8.153, 21.578, 1.235, 1.134, 1.395, ash)
    box(x, 8.153, 22.972, 1.44, 1.342, 0.102, curb)
T = P9 @ pose(23.943, 3.016, 0, pi / 2)
badge(9, 0, 0, 6.07)
T = P9
for i in range(18):
    box(24.891, 1.062 + i * 0.279, 0.093, 1.784, 0.281, 0.191 * (i + 1), stone)
rail((25.735, 0.984, 0.189), (25.735, 5.9, 3.58), 1, 0.174, 0.017)
box(24.9, 6.424, 3.399, 1.795, 1.329, 0.17, stone)
oo = flush("9 号楼 · 封闭玻璃窗带及底层服务用房")
oo["楼号"] = 9
oo["资料"] = plans[9][-1]
patch11 = None
group("121 | 研究生楼 · 海苑西侧高楼")
TT = W @ pose(280.075, 220.81)
T = TT
gran = "研究生楼 · 乳白干挂板"
panel = "研究生楼 · 炭灰板"
shade(gran, "cecabe", "fbf8ed", 0.54, 1.32, 0.00045)
shade(panel, "3d4348", "65676a", 0.48, 2.66, 0.0003, 0.19)
# The offset west part rises only to the sixth floor.
for wid, x0, depth, n, jump in [(54.42, 0, 16.11, 10, 15), (4.283, -29.351, 14.43, 6, 1)]:
    h = 4.932 + (n - 1) * 3.217
    T = TT @ pose(x0, depth / 2)
    box(0, 0, 0.044, wid, depth, h - 0.044, panel)
    for side in [-1, 1]:
        T = TT @ pose(x0, depth * 0.5, 0, 0 if side == -1 else pi) @ pose(0, -depth * 0.5)
        step = wid / jump
        for j in range(jump):
            x = (j + 0.5) * step - wid * 0.5
            box(x - step * 0.417, -0.286, 0.12, 0.872, 0.677, h - 0.094, gran)
            if j % 3 == 0:
                for jj in range(8):
                    box(x + step * 0.359 + jj * 0.037, -0.315, 0.104, 0.016, 0.18, h - 0.089, alu)
            for i in range(n):
                z = 4.932 + (i - 1) * 3.217 if i > 0 else 0.026
                if i == 0 and abs(x) < 4.1 and jump > 1 and side < 0:
                    continue
                box(x + 0.126, -0.124, z + 0.14, step - 0.91, 0.26, 0.651 if i else 0.387, slate)
                band(
                    x + 0.127,
                    -0.069,
                    z + (0.758 if i else 0.41),
                    step - 0.99,
                    1.934 if i else 4.067,
                    3 if not i else 2,
                    dark,
                    glass11(),
                    0.254 if i else 0.703,
                    0.111,
                    0.062,
                )
                box(x + 0.117, -0.234, z + (2.681 if i else 4.423), step - 0.91, 0.46, 0.121, slate)
                if i:
                    box(x + 0.134, -0.264, z + 1.232, step - 0.94, 0.064, 0.054, steel)
                box(x - step * 0.417, -0.627, z + 0.072, 0.872, 0.038, 0.014, slate)
        box(wid / 2 - 0.266, -0.281, 0.081, 0.536, 0.652, h - 0.088, gran)
        for i in [2, 4, 6, 8, 10]:
            if i > n:
                continue
            z = 4.932 + (i - 1) * 3.217
            box(0, -0.407, z - 0.234, wid + 0.132, 0.672, 0.23, dark)
            box(0, -0.442, z + 0.021, wid + 0.191, 0.693, 0.076, alu)
    for side in [-1, 1]:
        if jump == 1 and side == 1:
            continue
        T = TT @ pose(x0 + wid * 0.5 * side, depth / 2, 0, side * pi / 2)
        for j in range(6):
            xx = (j - 2.5) * depth / 6
            box(xx, -0.086, 0.061, depth / 12, 0.19, h - 0.061, gran)
        for i in range(n):
            z = 4.932 + (i - 1) * 3.217 if i else 0
            if not i % 2 and i:
                box(0, -0.211, z - 0.18, depth + 0.921, 0.47, 0.216, dark)
            if i > 0:
                band(0.457, -0.219, z + 0.78, 1.715, 1.81, 2, dark, glass11(), 0.4)
    T = TT
    tilecap(x0, depth / 2, wid + 0.131, depth + 0.712, h, curb, gran, 5)
    if jump == 1:
        continue
    for x in [-21.944, 18.774]:
        box(x, 8.86, h + 0.032, 8.884, 9.86, 2.688, gran)
        tilecap(x, 8.86, 9.14, 10.08, h + 2.744, slab, panel)
        for u in [-2.75, 0, 2.75]:
            win(x + u, 3.918, h + 0.64, 1.351, 1.178, 2, dark)
    for x in np.arange(-15, 14, 1.005):
        for y in [1.392, 5.315, 9.238, 13.162]:
            T = TT @ pose(x, y, h + 0.392) @ Matrix.Rotation(0.21, 4, "X")
            box(0, 0, 0, 0.965, 3.022, 0.074, mid)
            for t in [-0.474, 0.474]:
                box(t, 0, 0.076, 0.025, 3.035, 0.021, metal)
            box(0, 0, 0.078, 0.97, 0.022, 0.022, metal)
            for u in [-0.33, 0.33]:
                box(u, 1.153, -0.693, 0.045, 0.056, 0.71, steel)
    T = TT
T = TT
box(0, -0.48, 0.079, 11.044, 1.002, 4.512, panel)
doors(0, -1.037, 0.516, 9.686, 3.77, 8, "外窗4", alu)
stairs(0, -4.018, 0.108, 11.33, 3, 0.41, 0.136)
box(0, -1.9, 0.088, 11.3, 1.875, 0.431, stone)
for j in range(15):
    x = (j - 7) * 0.914
    box(x, -1.934, 4.376, 0.093, 3.881, 0.21, alu)
    if j < 14:
        box(x + 0.457, -1.93, 4.552, 0.913, 3.87, 0.043, curtain9)
for yy in [-3.874, -2.33, -0.83]:
    box(0, yy, 4.418, 12.922, 0.076, 0.135, alu)
for x in [-5.594, 5.594]:
    rail((x, -4.015, 0.247), (x, -2.822, 0.544), 0.94, 0.175, 0.014)
grad = flush("研究生楼 · 分段塔身、退台、玻璃挑篷和屋顶阵列")
grad["资料"] = "40、41 号全景，海苑航拍，研究生楼身份据年代及方位推定"
grad["地上层数（影像估算）"] = 10
group("127 | 北门 · 至正楼与临街楼群")
T = W
# Northern neighbouring block with the paired open balconies and full-height masonry piers.
for x, y, w, d, n, t in [
    (145.74, 234.01, 55.26, 9.37, 6, 0),
    (88.886, 229.291, 43.335, 15.392, 7, 1),
    (33.159, 235.962, 36.16, 10.514, 5, 2),
]:
    H = 0.23 + 3.161 * n
    T = W @ pose(x, y)
    box(0, d / 2, 0.037, w, d, H - 0.037, stu if t == 1 else wall)
    tilecap(0, d / 2, w, d, H, storm if t else beige, strip, 5)
    if t == 2:
        for u in range(9):
            box((u - 4) * 2.684, d * 0.53, H + 0.193, 0.173, d - 0.324, 1.123, ash)
        for v in [-0.366, 0.366]:
            box(0, d * (0.53 + v), H + 1.106, 22.15, 0.158, 0.21, bal)
    if t == 1:
        for u in [-19.13, 19.24]:
            box(u, 11.621, H, 2.155, 2.776, 1.984, wall)
            tilecap(u, 11.621, 2.175, 2.886, H + 1.98, storm)
    for side in [-1, 1]:
        T = W @ pose(x, y + d * 0.5, 0, 0 if side < 0 else pi) @ pose(0, -d * 0.5)
        for i in range(n):
            z = 0.238 + i * 3.161
            cnt = round(w / 3.211)
            for j in range(cnt):
                u = (j + 0.5) * w / cnt - w * 0.5
                if t == 1 and i == 0 and side < 0 and j < 3:
                    continue
                win(
                    u,
                    0,
                    z + 0.878,
                    1.81 if t != 2 else 2.693,
                    1.494,
                    3,
                    windowmt,
                    None,
                    0.824 if t == 2 else 0,
                )
            if t == 1 and side < 0:
                for a in [-0.255, -0.087, 0.081, 0.249]:
                    box(w * a, -0.431, z + 0.153, 1.996, 0.852, 0.13, bal)
                    if i > 0:
                        box(w * a, -0.854, z + 0.264, 1.996, 0.06, 0.074, steel)
                        box(w * a, -0.854, z + 0.89, 1.996, 0.06, 0.062, steel)
                        for u in np.arange(-0.956, 0.965, 0.152):
                            box(w * a + u, -0.866, z + 0.213, 0.022, 0.044, 0.677, steel)
            if t == 0 and side == -1:
                for u in [-19.58, -4.644, 10.43, 23.28]:
                    ww = 10.649 if u < 20 else 5.29
                    pts = [
                        (u - ww * 0.5, 0),
                        (u - ww * 0.5, -1.816),
                        (u - ww * 0.247, -1.921),
                        (u, -1.227),
                        (u + ww * 0.233, -1.921),
                        (u + ww * 0.5, -1.816),
                        (u + ww * 0.5, 0),
                    ]
                    poly(pts, z - 0.14, 0.18, bal)
                    for a, b in zip(pts, pts[1:]):
                        line(a, b, 0.13, z, 0.279, bal)
                        line(a, b, 0.118, z + 0.921, 0.099, ash)
                        for t0 in np.arange(0.03, 1, 0.175 / dist(a, b)):
                            box(
                                a[0] + (b[0] - a[0]) * t0,
                                a[1] + (b[1] - a[1]) * t0,
                                z + 0.263,
                                0.043,
                                0.043,
                                0.663,
                                alu,
                            )
        if t == 1 and side < 0:
            doors(-16.54, -0.118, 0.671, 6.892, 2.585, 6, "外窗4")
            stairs(-16.54, -3.841, 0.088, 7.542, 4, 0.349, 0.145)
            box(-16.54, -1.23, 0.062, 7.535, 2.476, 0.61, stone)
            box(-16.54, -1.377, 3.486, 8.676, 2.835, 0.397, curb)
            for a in [-19.933, -13.112]:
                box(a, -1.204, 0.601, 0.448, 0.447, 2.94, curb)
    for sg in [-1, 1]:
        T = W @ pose(x + sg * w / 2, y + d / 2, 0, sg * pi / 2)
        for i in range(n):
            for xx in [-2.411, 2.411]:
                win(xx, 0, 1.052 + i * 3.161, 1.218, 1.474)
    flush(
        [
            "北排 · 树后折线栏板楼（图上未标号）",
            "至正楼 · 北门东侧主楼与门厅",
            "北门西侧 · 屋面格架与长条窗",
        ][t]
    )
T = W @ pose(59.749, 232.568)
for k in [-1, 1]:
    box(6.482 * k, 5.47, 0.038, 4.028, 11.13, 6.467, stu)
    box(6.482 * k, -0.185, 0.057, 4.011, 0.318, 5.591, wall)
    for q in [-4.257, 4.257]:
        box(5.282 * k, 5.608 + q, 0.061, 0.814, 0.847, 5.019, bal)
    for j in range(2):
        win(6.558 * k, -0.4, 1.021 + j * 2.886, 1.768, 1.294, 2, windowmt)
for j in range(36):
    a = -4.48 + j * 8.96 / 36
    b = a + 8.96 / 36
    lo = 4.872 + 0.684 * (1 - (a / 4.48) ** 2)
    hi = 4.872 + 0.684 * (1 - (b / 4.48) ** 2)
    pts = [(a, -0.261, lo), (b, -0.261, hi), (b, -0.261, 6.824), (a, -0.261, 6.824)]
    build(
        pts + [(x, 11.08, z) for x, y, z in pts],
        [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (2, 6, 7, 3)],
        stu,
    )
box(0, 5.466, 6.796, 17.041, 11.174, 17.447, wall)
for j in range(6):
    z = 7.471 + j * 2.841
    win(0, -0.168, z, 9.09, 1.435, 9, windowmt, None, 0)
    for k in [-1, 1]:
        win(k * 6.544, -0.168, z, 2.926, 1.428, 3, windowmt, None, 0)
    box(0, -0.147, z - 0.577, 17.223, 0.243, 0.102, bal)
box(0, -0.326, 9.397, 17.349, 0.72, 0.246, bal)
for v in [2.546, 7.423]:
    cyl(0, v, 5.449, 1.228, 0.091, frost, 32)
    ring9(0, v, 5.444, 1.202, 0.039, steel)
tilecap(0, 5.426, 17.239, 11.614, 24.276, beige, curb)
box(0, 5.4, 24.4, 11.377, 9.855, 1.245, ash)
tilecap(0, 5.4, 11.99, 10.084, 25.623, curb)
for u in [-4.306, 4.306]:
    box(u, 5.64, 0.094, 0.229, 11.24, 0.179, curb)
    for y0 in [1.23, 4.467, 7.688, 10.052]:
        cyl(u, y0, 0.149, 0.087, 1.144, dark, 10)
flush("北门 · 跨路拱洞、窗带和退台")
