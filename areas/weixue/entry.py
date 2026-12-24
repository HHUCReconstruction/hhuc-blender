T = F
group("21 | 为学楼 · 正门与花岗岩阶")
# Northeast entrance court and four cut-corner risers
box(0, -8.2, -0.12, 38, 21.4, 0.143, "路面 | 沥青")
for j in range(4):
    w = 14.35 - 0.37 * j
    d = 6.42 - 0.365 * j
    pts = [(-w, 1.07), (w, 1.07), (w, -d + 2.21), (w - 3.68, -d), (-w + 3.68, -d), (-w, -d + 2.21)]
    poly(pts, 0.023 + j * 0.157, 0.136, "石材 | 青灰")
    poly([(x * 1.003, y * 1.005) for x, y in pts], 0.159 + j * 0.157, 0.021, rd)
flush("为学正门 · 四级折角台阶", 0.008)
for x in [-10.63, 10.63]:
    box(x, 1.75, 0.65, 0.3, 6.63, 4.57, iv)
    box(x, 2.43, 0.648, 0.68, 4.22, 0.39, gr)
box(0, 3.65, 0.48, 21.18, 7.33, 0.174, "内厅 | 磨光花岗岩")
box(0, 4.06, 4.43, 21.15, 8.12, 0.246, pl)
box(0, 3.27, 4.68, 21.56, 9.96, 0.208, "屋面 | 灰色隔热板")
box(0, -0.89, 4.423, 21.33, 1.81, 0.275, "檐底 | 灰泥")
box(0, -1.776, 4.405, 21.72, 0.25, 1.814, iv)
box(0, -1.847, 4.4, 21.77, 0.214, 0.052, "暖灰石檐")
box(0, -1.776, 6.216, 21.82, 0.345, 0.075, "暖灰石檐")
box(0, -1.942, 6.206, 21.8, 0.035, 0.035, gr)
for x in [-10.72, 10.72]:
    box(x, 3.24, 4.612, 0.219, 9.95, 1.61, iv)
    box(x, 3.24, 6.219, 0.29, 10, 0.069, sc)
box(0, 8.14, 4.68, 21.6, 0.211, 0.63, iv)
for x in [-9.3, -7.5, -5.5, -3.38, -0.86, 1.35, 3.59, 5.82, 8.25, 9.66]:
    cyl(x, -1.101, 4.387, 0.124, 0.038, steel)
    cyl(x, -1.101, 4.38, 0.088, 0.012, "灯罩")
flush("为学正门 · 面砖女儿墙与外挑雨篷", 0.008)
for x, w in [(-10.19, 1.02), (-6.97, 0.45), (-2.34, 2.12), (5.97, 0.72), (10.19, 1.02)]:
    box(x, 0.025, 0.65, w, 0.635, 3.76, sc)
    box(x, 0.025, 0.65, w + 0.019, 0.654, 0.402, gr)
    for z, h in [(2.033, 0.076), (2.307, 0.099), (3.84, 0.103)]:
        box(x, 0.025, z, w + 0.016, 0.651, h, gr)
    for z in [1.547, 2.885, 3.369, 4.24]:
        box(x, -0.295, z, w, 0.012, 0.007, "勒脚 | 旧水泥")
    for i in [-1, 1]:
        box(x + i * (w * 0.5 - 0.016), -0.295, 0.67, 0.024, 0.024, 3.71, steel)
flush("正厅 · 浅石门柱与三道深色嵌缝", 0.007)
for xa, xb, n, nd in [
    (-9.69, -7.195, 3, 0),
    (-6.746, -3.401, 4, 2),
    (-1.28, 5.61, 6, 4),
    (6.329, 9.68, 4, 0),
]:
    w = xb - xa
    mid = (xb + xa) / 2
    if nd:
        for u in [xa + 0.095, xb - 0.095]:
            box(u, -0.131, 0.65, 0.187, 0.3, 3.75, steel)
        box(mid, -0.112, 3.03, w, 0.216, 0.293, steel)
        box(mid, -0.016, 3.931, w, 0.18, 0.452, gr)
        box(mid, 0.023, 3.318, w, 0.02, 0.613, "大厅玻璃")
        for j in range(n // 2 + 1):
            box(xa + (w - 0.044) * j / (n // 2) + 0.022, -0.016, 3.315, 0.039, 0.056, 0.618, fr)
    else:
        box(mid, -0.08, 0.653, w, 0.205, 0.471, gr)
        box(mid, -0.08, 4.21, w, 0.182, 0.205, gr)
    u = (w - (0.379 if nd else 0)) / n
    for j in range(n):
        x = mid + (j - (n - 1) / 2) * u
        z = 0.665 if nd else 1.124
        hi = 3.028 if nd else 4.215
        leaf = nd and abs(j - (n - 1) / 2) < nd / 2
        box(x, 0.014, z, u - 0.018, 0.016, hi - z, "大厅玻璃")
        box(x - u / 2, -0.006, z, 0.014 if leaf else 0.038, 0.055, hi - z, steel)
        for zz in [z, hi - 0.04]:
            box(x, 0, zz, u, 0.06, 0.041, steel)
        if nd and not leaf:
            box(x, -0.006, 1.565, u - 0.012, 0.019, 0.112, "防撞条 | 蓝")
        if leaf:
            sg = 1 if j % 2 == 1 else -1
            xx = x + sg * (u * 0.5 - 0.132)
            for y in [-0.105, 0.115]:
                for zz in [1.422, 1.927]:
                    rod((xx, 0, zz), (xx, y, zz), 0.014, steel)
                cyl(xx, y, 1.29, 0.017, 0.768, steel)
    for x in [xa, xb]:
        box(x, 0, 0.65, 0.039, 0.12, 3.77, fr)
flush("正厅 · 落地玻璃与不锈钢拉手", 0.003)
group("22 | 为学楼 · 蓝字与角钢支架")
for x, han, paths in zip(
    [-3.84, 0, 3.84], "为学楼", json.loads((D / "refs/manual.json").read_text(encoding="utf-8-sig"))
):
    cu = bpy.data.curves.new("门楣 · " + han, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = 0.046
    cu.bevel_depth = 0.006
    cu.bevel_resolution = 2
    cu.materials.append(M["蓝色烤漆楼名"])
    for points in paths:
        sp = cu.splines.new("POLY")
        sp.points.add(len(points) - 1)
        sp.use_cyclic_u = True
        for pt, (a, b) in zip(sp.points, points):
            pt.co = ((a - 226) * 0.00487, (427 - b) * 0.00497, 0, 1)
    ob = bpy.data.objects.new("为学楼原字 · " + han, cu)
    collection.objects.link(ob)
    ob.matrix_world = F @ pose(x, -1.68, 6.673) @ Matrix.Rotation(pi / 2, 4, "X")
    iron = "字架 | 角钢"
    for sg in [-1, 1]:
        xx = x + sg * 0.932
        box(xx, -1.594, 6.29, 0.045, 0.059, 2.309, iron)
        box(xx, -0.617, 4.893, 0.225, 0.35, 0.157, sc)
        rod((xx, -0.624, 5.028), (xx, -1.59, 8.431), 0.027, iron, 6)
        rod((xx, -0.624, 5.028), (xx, -1.59, 6.697), 0.027, iron, 6)
    for z in [6.699, 7.175, 7.955, 8.558]:
        box(x, -1.593, z, 1.896, 0.047, 0.032, iron)
    box(x, -1.971, 6.037, 0.187, 0.22, 0.075, iron)
    box(x, -2.007, 6.108, 0.317, 0.208, 0.088, gr)
    box(x, -2.02, 6.196, 0.266, 0.162, 0.009, "灯罩")
flush("三组角钢 · 后斜撑与投光灯", 0.003)
group("23 | 为学楼 · 门厅与壁画")
# Stone insets and backlit, radiused ceiling
for i in range(-3, 5):
    box(1 + i * 1.48, 2.85, 0.6535, 0.18, 4.22, 0.004, "深色嵌带")
for y in [0.29, 5.31]:
    box(0.22, y, 0.654, 19.85, 0.112, 0.005, "深色嵌带")
for sg in [-1, 1]:
    box(sg * 7.08, 4.07, 0.651, 0.67, 0.69, 3.78, sc)
    box(sg * 7.08, 4.07, 0.652, 0.74, 0.76, 0.65, gr)
    for i in [-1, 1]:
        box(sg * 7.08 + 0.282 * i, 3.72, 1.26, 0.047, 0.021, 3.1, gr)
    box(sg * 9.14, 7.15, 0.655, 2.95, 0.225, 3.78, pl)
    for x in [5.27, 7.58]:
        box(sg * x, 7.104, 0.654, 0.154, 0.266, 3.27, sc)
    box(sg * 6.433, 7.132, 3.8, 2.365, 0.27, 0.6, sc)
box(0, 7.176, 0.655, 10.534, 0.49, 3.79, sc)
box(0, 6.914, 0.674, 10.55, 0.055, 0.14, gr)
for z in [1.22, 1.46, 2.41, 2.69, 3.82]:
    box(0, 6.923, z, 10.544, 0.023, 0.022, steel)
# UVs are surveyed from the original panoramic wall. The lower left behind temporary stands uses matched colours.
p = mat("陶板画 | 河润万物 海纳百川", "89a7a2", 0.32)
tex = node("TexImage", -780, 572)
tex.image = imagefile(D / "proof/mural.jpg")
tex.extension = "EXTEND"
p.inputs["Coat Weight"].default_value = 0.18
link(tex.outputs[0], p.inputs[0])
p.inputs["Emission Strength"].default_value = 0.155
link(tex.outputs[0], p.inputs["Emission Color"])
# Perspective-correct texture coordinates on the mural only.
import numpy.linalg as la

U = [(487, 236), (1107, 280), (1116, 455), (492, 505)]
A1 = []
B1 = []
for (u, v), (x, y) in zip([(0, 1), (1, 1), (1, 0), (0, 0)], U):
    A1.extend([[u, v, 1, 0, 0, 0, -x * u, -x * v], [0, 0, 0, u, v, 1, -y * u, -y * v]])
    B1.extend([x, y])
hom = np.append(la.solve(A1, B1), 1).reshape(3, 3)


def muralpt(u, v):
    a, b, c = hom @ [u, v, 1]
    x = a / c
    y = b / c
    if x < 760 and y > 402:
        yy = (y - 402) / (500 - 0.077 * (x - 492) - 402)
        x = 785 + (x - 492) * 0.51
        y = 402 + yy * max(20, 478 - (x - 785) * 0.083 - 402)
    return (x / 1600, 1 - y / 795)


for i in range(80):
    for j in range(32):
        pts = [
            (i / 80, j / 32),
            ((i + 1) / 80, j / 32),
            ((i + 1) / 80, (j + 1) / 32),
            (i / 80, (j + 1) / 32),
        ]
        build(
            [((u - 0.5) * 8.456, 6.857, 1.483 + 2.218 * v) for u, v in pts],
            [(0, 1, 2, 3)],
            "陶板画 | 河润万物 海纳百川",
            [muralpt(u, v) for u, v in pts],
        )
frame(0, 6.875, 1.394, 8.638, 2.406, 0.094, 0.111, "亮白钢")
for j in range(1, 8):
    box(-4.22 + j * 1.055, 6.852, 1.487, 0.008, 0.008, 2.212, "铝窗")
flush("大厅 · 陶板画、柱脚和黑石嵌带")
for i in [-1, 1]:
    box(i * 10.14, 3.64, 4.175, 0.9, 7.23, 0.26, pl)
    box(i * 9.55, 3.64, 4.284, 0.32, 7.2, 0.158, pl)
for x in [-8.5, -6.31, -4.25, -2.12, 0, 2.12, 4.25, 6.31, 8.5]:
    for y in [1.07, 3.41, 5.79]:
        cyl(x, y, 4.389, 0.114, 0.049, steel, 20)
        cyl(x, y, 4.384, 0.084, 0.012, "顶灯", 20)
for x in [-6.8, -4.4, -2.1, 0, 2.1, 4.4, 6.8]:
    for u in [-1, 1]:
        line((x * 1.13 + u * 0.185, 0.79), (x * 0.76 + u * 0.185, 5.54), 0.131, 4.299, 0.135, pl)
    line((x * 1.13, 0.79), (x * 0.76, 5.54), 0.241, 4.41, 0.028, "檐底 | 灰泥")
for r in [13.65, 14.24]:
    arc(0, -7.79, r, 1.021, 2.12, 0.24, 4.248, 0.19, pl)
for x in [-6, 0, 6]:
    area("门厅 · 柔光", (x, 3.2, 4.205), 155, 3.8)
area("陶板画 · 洗墙", (0, 5.63, 4.106), 96, 4.9, (1, 0.94, 0.9), (0, 6.82, 2.46))
# 72: dark recessed slots behind the white returns, narrow inner light diffusers.
for x in [-6.8,-4.4,-2.1,0,2.1,4.4,6.8]:
    line((x*1.13,.79),(x*.76,5.54),.228,4.386,.024,"内檐阴影")
    line((x*1.13,.91),(x*.76,5.42),.067,4.379,.008,"灯罩")
box(2.16,-.817,.651,4.52,1.51,.015,"为学 · 防尘垫")
flush("大厅 · 弧形吊顶、放射灯槽与筒灯", 0.005)
# Entry urns with moulded flared bowls and picket borders
group("24 | 为学楼 · 门前花钵与灌木")
for sign in [-1, 1]:
    x = sign * 7.14
    y = -4.05
    for z, r1, r2, h in [
        (0, 0.52, 0.565, 0.079),
        (0.079, 0.535, 0.452, 0.075),
        (0.154, 0.45, 0.287, 0.098),
        (0.252, 0.288, 0.277, 0.12),
        (0.372, 0.298, 0.409, 0.035),
        (0.407, 0.38, 0.783, 0.216),
        (0.623, 0.783, 0.884, 0.099),
        (0.722, 0.896, 0.899, 0.054),
    ]:
        rod((x, y, z + 0.651), (x, y, z + 0.651 + h), r1, "石材 | 浅灰", 48, r2)
    cyl(x, y, 1.428, 0.821, 0.017, "绿地 | 裸土", 44)
    for i in range(24):
        a = R(0, tau)
        r = R(0.02, 0.71)
        inst("shrub", x + cos(a) * r, y + sin(a) * r, R(0.152, 0.373), 1.44, 1.3)
    for i in range(2):
        a, b = (
            [(6.31 * sign, -1.96), (11.47 * sign, -1.96)]
            if i == 0
            else [(6.31 * sign, -1.96), (6.31 * sign, -0.061)]
        )
        for z in [0.732, 0.861]:
            line(a, b, 0.032, z, 0.032, "白漆")
        for j in np.arange(0, 1.001, 0.038 if not i else 0.1):
            xx = a[0] + (b[0] - a[0]) * j
            yy = a[1] + (b[1] - a[1]) * j
            box(xx, yy, 0.653, 0.058, 0.055, 0.271, "白漆")
            rod((xx, yy, 0.924), (xx, yy, 0.977), 0.043, "白漆", 4, 0.002)
    box(9.08 * sign, -1.021, 0.655, 5.35, 1.764, 0.047, "绿地 | 裸土")
    for j in range(16):
        inst("麦冬", sign * R(6.65, 10.96), R(-1.7, -0.2), R(0.92, 1.69), 0.706)
    for j in range(8):
        inst("shrub", sign * R(10.02, 12.22), R(-1.3, 0.3), R(1.08, 2.12), 0.672, 1.32)
flush("正门 · 石花钵与白色花境栏", 0.003)
T = W
