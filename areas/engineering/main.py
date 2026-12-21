group("140 | 工程训练中心 · 西侧三层主教学楼")
T = HT
tile12 = "工训 · 老面砖"
ceil12 = "工训 · 吊顶"
pale12 = "工训 · 地砖"
# Origin on the western wall. The two glass openings, stair bay and rear exit remain open through the building.
N12 = -20.71
S12 = 28.63
depth12 = 8.71
for x0, x1 in [(N12, -3.764), (3.763, S12)]:
    rect10(x0, x1, 0, depth12, 0.038, 12.214, pl)
    box((x0 + x1) * 0.5, -0.029, 0.057, x1 - x0, 0.079, 1.209, base12)
    box((x0 + x1) * 0.5, -0.093, 8.348, x1 - x0, 0.207, 0.184, iv)
    box((x0 + x1) * 0.5, -0.053, 4.49, x1 - x0, 0.158, 0.194, pl)
    for k in range(3):
        z = 1.255 + 3.854 * k
        n = round((x1 - x0) / 3.56)
        step = (x1 - x0) / n
        for j in range(n):
            u = x0 + (j + 0.5) * step
            if k > 0 and abs(u) < 7.58:
                continue
            if k == 0 and abs(u) < 7.58:
                continue
            w12(u, -0.015, z, step - 0.407, 2.044, 4, zinc, None, k == 0 and abs(u) > 16)
            if (k * 3 + j) % 5 == 0 and k > 0 and abs(u) > 13:
                vents12(u + step * 0.296, -0.229, z - 0.647)
        if k == 0:
            u = 5.574 * (1 if x0 > 0 else -1)
            w12(u, -0.032, 1.406, 2.062, 1.921, 3)
    for a in np.arange(x0 + 0.1, x1 - 0.2, 8.326):
        if abs(a) > 7.81:
            pipe12(a, -0.194, 0.123, 12.126)
# Rows of smaller windows at the court and the two end walls.
T = HT @ pose(0, depth12, 0, pi)
for u in np.arange(-26.882, 20.23, 3.484):
    for k in range(3):
        if -4.9 < u < 5.106:
            continue
        w12(u, 0, 1.28 + 3.854 * k, 2.541, 1.938, 3, zinc, None, k == 0)
for i in [-1, 1]:
    T = HT @ pose(N12 if i < 0 else S12, 4.357, 0, i * pi / 2)
    for z in [1.437, 5.265, 9.066]:
        w12(-1.607, 0, z, 1.436, 1.819, 2, zinc, None, z < 2)
        box(0, -0.024, z - 0.849, 8.74, 0.057, 0.061, base12)
    box(0, -0.036, 0.042, 8.72, 0.079, 1.172, base12)
    if i > 0:
        vents12(0.248, -0.216, 0.343)
T = HT
# Roof deck, weathering joints and the long sloping edge along the front.
rect10(-3.788, 3.788, 0, depth12, 4.404, 7.848, pl)
rect10(N12, S12, 0, depth12, 12.229, 0.145, "工训 · 旧屋顶")
for v in [0, depth12]:
    box(3.96, v, 12.346, 49.5, 0.151, 0.288, slate)
    box(3.96, v, 12.628, 49.51, 0.184, 0.059, zinc)
for u in [N12, S12]:
    box(u, 4.354, 12.288, 0.158, 8.862, 0.384, base12)
for u in np.linspace(N12 + 0.13, S12 - 0.13, 15):
    box(u, 4.346, 12.372, 0.182, 8.59, 0.041, joint)
for v in [2.87, 5.84]:
    box(3.963, v, 12.37, 49.037, 0.173, 0.039, joint)
for u, a in [(-4.65, 1.973), (18.32, 5.168)]:
    box(u, a, 12.361, 0.622, 0.621, 0.293, cloud)
    box(u, a, 12.648, 0.705, 0.677, 0.069, zinc)
box(3.97, -0.105, 12.33, 49.496, 0.377, 0.112, steelblue)
for i, z in enumerate([5.52, 9.148]):
    T = HT @ pose(0, depth12, 0, pi)
    for u in [-2.036, 1.922]:
        w12(u, 0, z, 3.026, 1.821, 4)
T = HT
# A one-bay projection forms an open four-column porch. Tile ceiling and recessed lights stay above its lintel.
slab12(-7.521, 7.521, -4.114, 0.203, 0.551, pale12, 0.51)
stairs(0, -4.75, 0.106, 15.198, 3, 0.273, 0.148, stone)
for zz in range(3):
    for gap0 in [0.05, 0.11]:
        box(0, -4.75 + 0.273 * zz + gap0, 0.255 + zz * 0.148, 15.115, 0.012, 0.004, zinc)
for u in [-7.101, -3.483, 3.483, 7.101]:
    box(u, -3.557, 0.547, 0.563, 0.575, 3.882, iv)
    for z in np.arange(1.11, 4.348, 0.618):
        box(u, -3.558, z, 0.569, 0.581, 0.005, base12)
    if abs(u) < 4:
        box(u, -3.879, 1.037, 0.37, 0.074, 2.739, zinc)
        pic(u, -3.918, 1.052, 0.354, 2.713, "left12" if u < 0 else "right12")
        for x in [-0.141, 0.141]:
            for z in [1.081, 3.733]:
                rod((u + x, -3.917, z), (u + x, -3.927, z), 0.012, zinc, 10)
rect10(-7.435, 7.435, -3.943, 0.057, 4.36, 0.249, ceil12)
rect10(-7.446, 7.446, -3.99, 0.121, 4.442, 3.899, pl)
for u in [-2.319, 0, 2.319]:
    cyl(u, -2.619, 4.331, 0.161, 0.037, metal, 24)
    cyl(u, -2.619, 4.322, 0.13, 0.021, dim, 24)
for u in [-7.079, 7.079]:
    box(u, -3.981, 4.312, 0.744, 0.169, 4.042, iv)
# Surface samples from panorama 36 retain the plaster loss below the aluminium windows.
box(0, -4.043, 4.321, 14.865, 0.174, 1.135, pl)
pic(0, -4.131, 4.335, 14.627, 1.128, "drip13")
box(0, -4.033, 7.548, 14.868, 0.192, 0.851, pl)
pic(0, -4.132, 7.55, 14.708, 0.842, "drip12")
pic(0, -4.006, 5.448, 13.19, 2.11, "blinds12")
for x in np.linspace(-6.595, 6.595, 19):
    box(x, -4.042, 5.438, 0.044, 0.104, 2.141, zinc)
for z in [5.444, 6.899, 7.53]:
    box(0, -4.053, z, 13.24, 0.109, 0.052, zinc)
# Third floor recessed strip and a thin overhanging cap with rusty roofing.
rect10(-6.472, 6.472, -2.617, 0.029, 8.342, 3.453, pl)
band(0, -2.643, 8.442, 12.891, 3.245, 21, zinc, None, 0.725, 0.099, 0.055)
for u in [-6.487, 6.487]:
    T = HT @ pose(u, -1.303, 0, pi / 2 if u > 0 else -pi / 2)
    band(0, -0.025, 8.451, 2.574, 3.182, 5, zinc, None, 0.719)
T = HT
rect10(-6.768, 6.768, -2.989, 0.077, 11.714, 0.186, base12)
for i in range(46):
    x = -6.734 + 0.294 * i
    box(x + 0.147, -1.471, 11.903, 0.293, 3.018, 0.033, roofr if i % 21 else base12)
    box(x, -1.472, 11.932, 0.023, 3.021, 0.034, roofr)
box(0, -2.979, 11.705, 13.571, 0.078, 0.242, zinc)
flush("工训 · 三层西翼、四柱门廊及两块实拍金属竖牌", 0.004)
# Jambs and public notices on the actual entrance plane.
for u in [-3.658, 0, 3.658]:
    box(u, 0.051, 0.547, 0.382, 0.401, 3.947, pl)
box(0, 0.058, 3.46, 7.477, 0.402, 0.994, warm)
entry12(-1.829, 0.01, 0.555, 3.264, 2.928, True)
band(1.829, 0.018, 0.561, 3.237, 2.915, 2, zinc, clear9, 0.77, 0.132, 0.064)
box(1.829, 0.005, 1.579, 3.229, 0.087, 0.101, "海苑 · 湖蓝字")
surface12(-4.217, -0.038, 1.643, 0.776, 0.869, "post12")
surface12(0, -0.156, 1.593, 0.343, 0.918, "blue12")
box(4.291, -0.04, 2.606, 0.644, 0.044, 0.378, brass)
for xx in [-2.521, -1.128, 1.829]:
    for a0 in [-0.337, 0, 0.337]:
        pic(xx + a0, -0.056, 1.568, 0.327, 0.075, "sticker")
flush("工训 · 打开的玻璃门、侧窗与入口公告", 0.002)
light12("工训 · 外廊反射", (0, -1.59, 4.223), 112, 2.422, (1, 0.916, 0.794), (0, 0.249, 1.34))
T = W
