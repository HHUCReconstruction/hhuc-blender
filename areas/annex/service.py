group("184 | 北排长楼 · 拱形山花、连廊与水塔东翼")
T = W
random.seed(170217)
srcS = "《可每水塔旋转一分钟》686、2405、2917 帧及《小破河海》1458、1587、1744 帧"
gm17 = make17("北排楼 · 绿玻璃", "163637", "46756c", 0.9, 0.172, 0.00013, 0.39)


def crest17(x, y, z, w, h):
    arc17(x, y - 0.211, z, w, h, 0.458, off17)
    for f, t, m0 in [(1, 0.109, cement17), (0.924, 0.056, metal)]:
        for j in range(44):

            def cp(jj):
                return (x + cos(jj * pi / 44) * w * 0.5 * f, y - 0.243, z + h * sin(jj * pi / 44) * f)

            rod(cp(j), cp(j + 1), t, m0, 8)
    box(x, y - 0.114, z - 0.118, w + 0.401, 0.529, 0.222, off17)


def side17(x, y, n, depth, az, fw=1.624):
    global T
    T = W @ pose(x, y, 0, az)
    for i in range(n):
        for k in [-1, 1]:
            window17(k * (depth * 0.237), -0.018, 1.186 + 3.299 * i, fw, 1.736, 2)
        box(0, -0.072, 0.445 + 3.298 * i, depth + 0.046, 0.158, 0.093, off17)
    T = W


def north17(a, b, ya, yb, high, cols, idx):
    x = (a + b) * 0.5
    y = (ya + yb) * 0.5
    w = b - a
    d = yb - ya
    h = 0.389 + 3.29 * high
    st = (w - 0.593) / cols
    box(x, y, -0.061, w, d, h + 0.061, off17)
    box(x, y, 0.072, w + 0.082, d + 0.082, 0.543, cement17)
    top17(x, y, h, w, d, off17, tt17, 0.5)
    for z in [h - 0.428, h - 0.145, h + 0.414]:
        box(x, ya - 0.132, z, w + 0.176, 0.339, 0.134, cloud if z < h else cement17)
    for j in range(cols):
        xx = a + 0.299 + (j + 0.5) * st
        for i in range(high):
            zz = 0.229 + i * 3.29
            if not (abs(xx - x) < 3.37 and idx == 0):
                window17(xx, ya - 0.004, zz + 0.847, st * 0.706, 1.764, 3, metal, i == 0, 0.754)
                if i > 0 and j % 5 == 3:
                    box(xx + 0.468, ya - 0.245, zz + 0.204, 0.867, 0.395, 0.557, metal)
                    box(xx + 0.468, ya - 0.449, zz + 0.249, 0.802, 0.031, 0.477, slate)
                    rod(
                        (xx + 0.47, ya - 0.456, zz + 0.47),
                        (xx + 0.47, ya - 0.494, zz + 0.47),
                        0.204,
                        burn,
                        20,
                    )
            if j % 3 == 1:
                box(xx + st * 0.45, ya - 0.133, zz + 0.07, 0.289, 0.302, 3.305, cloud)
            if i == 0 and j % 4 == 2:
                gutter17(xx - st * 0.446, ya - 0.276, h)
            box(xx, yb + 0.052, zz + 0.84, st * 0.68, 0.066, 1.695, "外窗" + str(choice([1, 2, 4, 6])))
            for q in [-1, 0, 1]:
                box(xx + q * st * 0.323, yb + 0.104, zz + 0.828, 0.046, 0.079, 1.711, metal)
            box(xx, yb + 0.128, zz + 0.709, st * 0.745, 0.242, 0.105, bstr)
    for i in range(1, high):
        z = 0.232 + i * 3.29
        box(x, ya - 0.092, z, w + 0.216, 0.254, 0.134, cloud)
        box(x, ya - 0.11, z + 0.139, w + 0.263, 0.277, 0.073, cement17)
    for k in [-1, 1]:
        box(x + k * (w * 0.5 - 0.214), ya - 0.227, 0.114, 0.391, 0.554, h - 0.133, cloud)
    if idx == 0:
        for k in [-1, 1]:
            box(x + k * 2.936, ya - 0.463, 0.184, 0.414, 0.941, h - 0.226, off17)
        box(x, ya - 0.354, 0.199, 5.539, 0.671, h - 0.405, cloud)
        doors(x, ya - 0.755, 0.272, 3.879, 2.694, 4, "外窗2", alu)
        box(x, ya - 1.143, 3.04, 5.619, 1.69, 0.243, cement17)
        for j in range(3):
            box(x, ya - 0.855 - 0.323 * j, 0.068, 5.803, 1.587 - 0.294 * j, 0.232 - 0.059 * j, slab)
        for j in [-1, 0, 1]:
            xx = x + j * 1.742
            window17(xx, ya - 0.72, 4.224, 1.369, 1.896, 2, metal, False, 0.666)
            band(xx, ya - 0.773, 7.391, 1.373, 1.499, 2, alu, "外窗2", 0)
            arc17(xx, ya - 0.791, 8.864, 1.39, 0.716, 0.127, "外窗2")
            for t in range(17):

                def arcW(nn):
                    return (xx + 0.704 * cos(nn * pi / 17), ya - 0.83, 8.868 + 0.717 * sin(nn * pi / 17))

                rod(arcW(t), arcW(t + 1), 0.037, metal, 9)
        crest17(x, ya - 0.67, h - 0.154, 8.073, 1.583)
    else:
        cx = x + 3.78
        box(cx, ya - 0.361, 0.207, 8.141, 0.866, h - 0.069, off17)
        for j in [-1, 0, 1]:
            xx = cx + j * 2.481
            box(xx, ya - 0.856, 0.317, 2.233, 0.164, 9.365, "外窗1")
            for i in range(3):
                window17(xx, ya - 0.933, 1.057 + i * 3.056, 2.021, 1.788, 3, alu, False, 0.761)
        for j in range(4):
            xx = cx + (j - 1.5) * 2.475
            box(xx, ya - 1.046, 0.151, 0.396, 0.632, h - 0.284, cloud)
            box(xx, ya - 1.062, h - 0.364, 0.579, 0.719, 0.394, cloud)
        crest17(cx, ya - 0.984, h - 0.139, 10.462, 1.624)
        for z in [3.453, 6.446]:
            box(cx, ya - 1.203, z, 7.621, 0.334, 0.127, bstr)
        box(cx, ya - 1.838, 0.015, 9.117, 2.934, 0.246, bstr)
    meta17("后勤区 · " + ("排球场北侧拱窗长楼" if idx == 0 else "水塔后方山花与柱廊"), srcS, 0.003)


north17(-133.614, -88.977, 234.76, 247.731, 3, 13, 0)
north17(-49.753, -8.761, 239.886, 249.957, 3, 12, 1)
side17(-133.615, 241.245, 3, 12.972, -pi / 2)
side17(-8.748, 244.922, 3, 10.063, pi / 2)
# Open ground floor at the north end of the pool. Upper ribbon of windows divided by a raised green-glass stair.
box(-69.361, 243.109, 3.224, 39.537, 10.522, 4.123, off17)
box(-69.361, 245.312, -0.042, 39.478, 6.119, 3.276, off17)
for j in range(11):
    x = -88.839 + j * 3.894
    box(x, 238.224, -0.048, 0.413, 0.462, 3.436, off17)
    box(x, 238.197, 0.094, 0.541, 0.584, 0.546, cement17)
    if j < 10:
        window17(x + 1.934, 242.201, 1.116, 2.434, 1.368, 3, alu)
        for z in [1.293, 4.71]:
            box(x + 1.94, 248.412, z, 2.594, 0.171, 1.64, "外窗2")
box(-69.392, 237.647, 3.111, 39.837, 0.65, 0.304, cloud)
for a, b in [(-88.786, -73.607), (-66.724, -49.844)]:
    for j in range(4):
        step = (b - a) * 0.25
        x = a + step * (0.5 + j)
        window17(x, 237.816, 4.224, step - 0.229, 2.278, 4, metal, False, 0.81)
        box(x - step * 0.5, 237.694, 3.375, 0.212, 0.383, 3.551, cloud)
    box((a + b) * 0.5, 237.597, 6.878, b - a + 0.272, 0.752, 0.231, cloud)
top17(-69.361, 243.109, 7.321, 39.499, 10.481, cement17, tt17)
box(-70.145, 241.927, -0.063, 6.976, 8.962, 9.473, off17)
top17(-70.145, 241.926, 9.358, 7.301, 9.186, cloud, tt17)
band(-70.148, 237.391, 3.519, 3.343, 5.215, 4, alu, gm17, 0)
for j in range(6):
    box(-70.148, 237.277, 3.559 + j * 1.013, 3.37, 0.069, 0.064, metal)
for sg in [-1, 1]:
    box(-70.145 + sg * 2.077, 237.139, 3.327, 0.346, 0.701, 5.959, cloud)
    window17(-70.148 + sg * 2.783, 237.383, 4.329, 0.684, 3.723, 1, metal)
doors(-70.148, 237.36, 0.211, 3.631, 2.91, 4, gm17, alu)
box(-70.14, 237.168, 3.248, 7.037, 0.843, 0.215, cloud)
meta17("后勤区 · 泳池北岸架空廊与绿色玻璃梯间", srcS, 0.003)
group("185 | 河苑西侧 · 两层附房与服务院落")


def auxiliary17(n, x, y, w, d, rot, cols, mt, levels=2, stepped=False):
    global T
    base0 = W @ pose(x, y, 0, rot)
    T = base0
    H = levels * 3.157 + 0.284
    box(0, 0, -0.067, w, d, H + 0.067, mt)
    box(0, 0, 0.082, w + 0.029, d + 0.029, 0.481, cement17)
    top17(0, 0, H, w, d, cement17, dark17, 0.445)
    for k in [-1, 1]:
        T = base0 @ pose(0, -k * d * 0.5, 0, 0 if k > 0 else pi)
        st = (w - 0.422) / cols
        for j in range(cols):
            x0 = (j - (cols - 1) * 0.5) * st
            for q in range(levels):
                z = 0.238 + 3.157 * q
                if q == 0 and j == cols // 2 and k > 0:
                    doors(x0, -0.079, 0.225, st * 0.704, 2.546, 2, "外窗5", alu)
                    box(x0, -0.491, 2.854, st * 0.975, 1.213, 0.141, bstr)
                else:
                    window17(
                        x0,
                        -0.014,
                        z + 0.892,
                        st * (0.48 if stepped else 0.644),
                        1.523,
                        2,
                        metal,
                        q == 0,
                        0.766,
                    )
            box(x0 - st * 0.486, -0.063, 0.051, 0.196, 0.201, H - 0.163, cement17 if stepped else off17)
            if j % 4 == 1:
                gutter17(x0 + st * 0.392, -0.19, H + 0.064)
        if stepped:
            for j in range(cols):
                u = (j + 0.5 - cols * 0.5) * st
                pts = [
                    (u - st * 0.5, -0.009),
                    (u + st * 0.5, -0.009),
                    (u + st * 0.5, -0.884),
                    (u, -0.46),
                    (u - st * 0.5, -0.884),
                ]
                poly(pts, 3.209, 0.124, bstr)
                for a, b in zip(pts[2:4], pts[3:]):
                    line9(a, b, 0.085, 3.279, 0.29, cloud)
                    line9(a, b, 0.05, 3.748, 0.067, alu)
        box(0, -0.116, H - 0.225, w + 0.178, 0.318, 0.171, cloud)
    for k in [-1, 1]:
        T = base0 @ pose(k * w * 0.5, 0, 0, k * pi / 2)
        for z in range(levels):
            window17(0, -0.011, 1.134 + 3.157 * z, 1.545, 1.474, 2)
    T = W
    meta17(n, srcS, 0.003)


auxiliary17(
    "河苑西 · 泳池侧两层白房和折线窗台", -42.558, 207.188, 29.897, 7.351, -pi / 2, 9, off17, 2, True
)
auxiliary17("河苑西 · 南侧两层设备用房", -21.731, 194.469, 28.831, 9.754, 0, 9, off17)
auxiliary17("河苑西 · 院落北面米色小楼", -13.694, 220.478, 12.022, 12.189, 0, 4, cream)
auxiliary17("河苑西 · 配楼与转角用房", -17.894, 212.318, 8.904, 4.218, 0, 3, cream, 1)
for x, y, w, d, z in [
    (-3.386, 193.13, 7.916, 7.965, 3.661),
    (-14.032, 209.394, 6.02, 3.051, 3.381),
    (-1.029, 241.024, 12.867, 5.571, 3.376),
]:
    for k in [-1, 1]:
        for t in [-1, 1]:
            box(x + k * (w * 0.5 - 0.18), y + t * (d * 0.5 - 0.18), 0.087, 0.106, 0.106, z - 0.084, alu)
    track17(x, y, z, w, d, sheet17)
for x, y, w, d in [(-20.104, 194.732, 27.437, 7.021), (-42.437, 207.196, 5.11, 28.112)]:
    for k in [-1, 1]:
        rod((x - w * 0.391, y + k * 0.601, 7.129), (x + w * 0.391, y + k * 0.601, 7.129), 0.07, gm)
        rod((x + 0.287 * k, y - d * 0.416, 7.011), (x + 0.287 * k, y + d * 0.416, 7.011), 0.064, alu)
box(-31.155, 194.591, 6.636, 4.305, 4.114, 1.671, cement17)
box(-31.155, 194.591, 8.298, 4.511, 4.34, 0.177, slab)
for j in range(3):
    box(-43.889, 218.582 + j * 0.437, 6.798, 4.911, 0.283, 0.214, cement17)
meta17("河苑西 · 彩钢雨棚、出屋面梯厅与成排管道", srcS, 0.003)
T = W
