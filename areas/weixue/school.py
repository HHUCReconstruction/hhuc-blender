# North entrance | 商院门口 / 大厅 / 向里左、右天井
SCHO = W @ pose(-20.13, 39.88, 0, pi)
T = SCHO
group("37 | 商学院 · 北门及大厅")
# Keep stems off the hard surfaces and overhead shelter.
for o in list(s.objects):
    if o.type != "MESH" or not o.name.startswith(
        ("树冠 ", "复冠 ·", "为学 · tree", "为学 · 绿篱", "为学 · jacaranda", "为学 · shrub")
    ):
        continue
    x, y, z = SCHO.inverted() @ o.location
    if -6.02 < x < 6.02 and -20.35 < y < 0.12:
        if o.name.startswith("树冠 "):
            o.location = SCHO @ Vector((copysign(7.34, x), y, z))
        else:
            bpy.data.objects.remove(o, do_unlink=True)
    if -3.44 < x < 2.11 and 7.61 < y < 18.81 and o.name.startswith("树冠 "):
        o.location = SCHO @ Vector((-5.32, y, z))
# Checkerboard tile floor
tile("商院米白花岗岩", "dedacc", "e2e1d6", "807f72", 0.65, 0.65, 0.0027)
tile("商院浅灰花岗岩", "969b94", "afb4a9", "83857d", 0.65, 0.65, 0.0027)
for m in ["商院米白花岗岩", "商院浅灰花岗岩"]:
    M[m].node_tree.nodes.get("Principled BSDF").inputs["Roughness"].default_value = 0.329
for k in range(4):
    box(0, -2.64 + k * 0.333, 0.048, 10.69 - k * 0.158, 3.099 - k * 0.599, 0.14 * (k + 1), rd)
    box(0, -4.184 + k * 0.632, 0.168 + 0.14 * k, 10.7 - k * 0.158, 0.096, 0.031, sc)
box(0, -1.099, 0.441, 10.37, 2.359, 0.174, rd)
for i in range(16):
    for j in range(12):
        box(
            (i - 7.5) * 0.646,
            (j + 0.5) * 0.647,
            0.481,
            0.646,
            0.647,
            0.131,
            ["商院米白花岗岩", "商院浅灰花岗岩"][(i + j) % 2],
        )
for x in [-5.043, 5.043]:
    box(x, 3.945, 0.029, 0.254, 7.889, 7.908, iv)
    box(x * 0.971, 3.864, 0.612, 0.105, 7.668, 3.421, pl)
    box(x * 0.962, 3.801, 0.612, 0.106, 7.596, 0.136, gr)
box(0, 3.937, 3.851, 10.31, 7.863, 0.311, pl)
box(0, 3.893, 4.162, 10.27, 7.792, 3.858, iv)
box(0, 3.83, 8.023, 10.363, 8.041, 0.085, "屋面 | 灰色隔热板")
for x in [-2.27, 2.27]:
    sash(x, 0.011, 5.085, 2.91, 1.955)
box(0, -1.751, 3.724, 12.163, 3.727, 0.278, "檐底 | 灰泥")
box(0, -3.549, 3.689, 12.342, 0.244, 0.837, iv)
box(0, -3.529, 4.502, 12.373, 0.297, 0.054, sc)
for x in [-6.07, 6.07]:
    box(x, -1.786, 3.721, 0.169, 3.54, 0.77, iv)
for x, w in [(-4.684, 0.734), (0, 1.102), (4.684, 0.734)]:
    box(x, -0.013, 0.6, w, 0.453, 3.194, sc)
    for z in [1.52, 1.861]:
        box(x, -0.018, z, w + 0.009, 0.463, 0.078, gr)
    box(x, -0.013, 0.591, w + 0.012, 0.468, 0.246, gr)
for sg in [-1, 1]:
    x = sg * 2.436
    box(x, -0.006, 3.187, 3.78, 0.258, 0.573, sc)
    frame(x, -0.01, 0.616, 3.755, 2.61, 0.071, 0.156, fr)
    for k in range(4):
        xx = x + (k - 1.5) * 0.906
        box(xx, -0.025, 0.622, 0.895, 0.018, 2.481, "大厅玻璃")
        box(xx, -0.046, 1.567, 0.888, 0.031, 0.092, "防撞条 | 蓝")
        for z in [0.631, 3.064]:
            box(xx, -0.022, z, 0.898, 0.043, 0.041, steel)
        if k in (1, 2):
            cyl(xx + (0.318 if k == 1 else -0.318), -0.107, 1.31, 0.015, 0.600, steel)
for xx in [-4.751, -2.411, 0.125, 2.71, 4.761]:
    box(xx, 7.608, 0.591, 0.393, 0.401, 3.242, sc)
box(0, 7.632, 3.375, 10.181, 0.437, 0.479, sc)
for xx in [-3.565, 3.691]:
    box(xx, 7.632, 0.599, 2.056, 0.431, 0.57, sc)
for i in range(4):
    for j in range(3):
        x = (i - 1.5) * 2.426
        y = 1.072 + 2.547 * j
        box(x, y, 3.803, 0.633, 0.642, 0.048, fr)
        box(x, y, 3.795, 0.582, 0.591, 0.014, "顶灯")
        for k in range(6):
            box(x - 0.248 + 0.1 * k, y, 3.788, 0.012, 0.592, 0.018, steel)
# Lockers and granite flight as seen through the portal
for sgn in [-1, 1]:
    for i in range(8):
        for j in range(4):
            box(4.564 * sgn, 1.186 + i * 0.437, 0.623 + 0.424 * j, 0.41, 0.427, 0.41, "暖灰石檐")
            box(4.352 * sgn, 1.186 + i * 0.437, 0.821 + 0.424 * j, 0.019, 0.157, 0.116, "亮白钢")
            box(4.34 * sgn, 1.186 + i * 0.437, 0.856 + 0.424 * j, 0.023, 0.052, 0.048, gr)
for j in range(11):
    box(0.398 + j * 0.269, 8.864, 0.233, 0.284, 1.445, 0.374 + 0.168 * (j + 1), rd)
    if j % 2 == 0:
        cyl(0.398 + j * 0.269, 8.133, 0.633 + 0.168 * (j + 1), 0.019, 0.925, steel)
rod((0.398, 8.133, 1.726), (3.207, 8.133, 3.486), 0.031, steel)
# The return stair is recessed behind the stone portal. A half landing turns towards the upper gallery.
box(3.742, 9.634, 0.414, 1.107, 2.998, 2.041, rd)
for j in range(10):
    x = 3.063 - j * 0.269
    z = 2.452 + j * 0.158
    box(x, 10.409, z, 0.277, 1.492, 0.158, rd)
    if j % 2 == 0:
        cyl(x, 9.661, z + 0.146, 0.016, 0.845, steel)
rod((3.062, 9.661, 3.428), (0.638, 9.661, 4.851), 0.028, steel)
box(4.378, 9.658, 0.449, 0.121, 3.258, 7.136, pl)
box(0.03, 10.396, 3.865, 0.777, 1.484, 0.166, rd)
box(2.771, 7.852, 3.847, 4.439, 0.109, 3.865, iv)
box(3.361, 9.363, 7.447, 3.762, 3.291, 0.213, pl)
box(2.262, 11.253, 0.442, 4.229, 0.12, 7.162, pl)
box(2.26, 11.17, 0.442, 4.228, 0.046, 1.089, ye)
box(2.411, 9.581, 0.047, 4.362, 3.702, 0.553, rd)
box(-0.838, 12.92, 0.036, 2.243, 10.391, 0.518, rd)
box(-0.847, 12.888, 3.697, 2.53, 10.283, 0.369, pl)
for y in [8.108, 12.507, 16.83]:
    box(-1.934, y, 0.431, 0.193, 0.208, 3.29, iv)
for i in range(7):
    bush(-3.151, R(8.34, 14.789), 1.735, R(1.26, 2.45))
for x in [-2.14, 2.14]:
    area("商院 · 室内天光", (x, 3.608, 3.731), 142, 3.25, (1, 0.973, 0.911))
area("商院 · 北立面漫射", (0, -12.28, 9.5), 1840, 14, (0.94, 0.969, 1), (0, 0.056, 3.714))
area("商院 · 廊下天光", (-0.885, 10.2, 3.51), 96, 1.88, (0.84, 0.906, 1))
area("商院 · 过厅庭院", (-3.72, 11.47, 7.91), 793, 5.6, (0.87, 0.94, 1))
area("商院 · 楼梯顶光", (0.935, 8.089, 3.672), 46, 1.34, (0.947, 0.974, 1))
for light in s.objects:
    if light.type == "LIGHT" and light.name.startswith("商院 · "):
        light.visible_glossy = False
flush("商院北门 · 玻璃入口、棋盘地面、灯盘和梯段", 0.004)
mat("商院楼名 · 藏蓝", "1d2a73", 0.55, 0.041).inputs["Specular IOR Level"].default_value = 0.13
font = bpy.data.fonts.load(os.environ["HHUC_FONT_ZH"])
for k, han in enumerate("商学院"):
    x = (k - 1) * 2.285
    cu = bpy.data.curves.new("商院北门 · " + han, "FONT")
    cu.body = han
    cu.font = font
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.size = 1.05
    cu.extrude = 0.032
    cu.bevel_depth = 0.004
    cu.materials.append(M["商院楼名 · 藏蓝"])
    o = bpy.data.objects.new("商学院 · " + han, cu)
    collection.objects.link(o)
    o.matrix_world = T @ pose(x, -3.585, 5.14) @ Matrix.Rotation(pi / 2, 4, "X")
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    ob = bpy.data.objects.new("商院蓝字 · " + han, me)
    collection.objects.link(ob)
    ob.matrix_world = o.matrix_world.copy()
    bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.curves.remove(cu)
    for sg in [-1, 1]:
        box(x + sg * 0.419, -3.528, 4.538, 0.031, 0.041, 1.065, dark)
        rod((x + sg * 0.419, -3.519, 5.374), (x + sg * 0.419, -2.809, 4.004), 0.016, dark, 7)
    for zz in [4.687, 5.005, 5.491]:
        box(x, -3.528, zz, 0.86, 0.04, 0.031, dark)
bpy.data.fonts.remove(font)
flush("商院门楣 · 角钢支架")
group("38 | 商院 · 双排自行车棚")
box(0, -12.771, -0.023, 10.518, 19.621, 0.091, "路面 | 沥青")
for sg in [-1, 1]:
    for x in [2.977, 5.663]:
        for j in range(5):
            y = -4.33 - 3.522 * j
            cyl(x * sg, y, 0.068, 0.054, 2.921, fr, 12)
            cyl(x * sg, y, 0.054, 0.093, 0.156, gr)
            for d0 in [-1, 1]:
                rod((x * sg, y, 2.294), (x * sg, y + d0 * 0.639, 2.937), 0.036, fr, 6)
            box(sg * 4.307, y, 2.891, 3.377, 0.079, 0.118, dark)
        box(x * sg, -11.386, 2.928, 0.074, 14.957, 0.095, dark)
    box(sg * 4.304, -11.373, 3.014, 3.462, 15.093, 0.066, "暖灰石檐")
    for j in range(76):
        box(sg * 4.3, -18.78 + j * 0.198, 3.076, 3.471, 0.029, 0.023, fr)
    for q in [-1, 1]:
        box(sg * 4.306 + q * 1.717, -11.373, 2.992, 0.035, 15.133, 0.115, "铝窗")
flush("两排挑棚 · 立柱、斜撑、檩条和压型板", 0.003)
# Light campus bicycles and e-bikes. Paired wheel rims, spoked hubs, fork and frame are modelled from both sides.
mat(seal, "1c1d1e", 0.69)
for j, c in enumerate(["39444c", "1d7384", "9e312c", "dab555", "ccc8bb", "405679"]):
    mat("车漆" + str(j), c, 0.32, 0.49)
for sg in [-1, 1]:
    for j in range(17):
        if j in (5, 12) or (sg == 1 and j in [3, 10]):
            continue
        T = SCHO @ pose(
            sg * R(3.85, 4.31), -4.716 - j * 0.833, 0.069, (pi if sg < 0 else 0) + R(-0.26, 0.33)
        )
        paint = "车漆" + str(choice([0, 0, 0, 1, 2, 3, 4, 5]))
        r = R(0.248, 0.315)
        step = r * 1.816
        scoot = j % 3 != 2
        for x in [-step, step]:
            for k in range(17):
                a = k * tau / 17
                b = (k + 1) * tau / 17
                rod(
                    (x + r * cos(a), 0, r + 0.032 + r * sin(a)),
                    (x + r * cos(b), 0, r + 0.032 + r * sin(b)),
                    0.042 if scoot else 0.024,
                    seal,
                    6,
                )
                if k % 2 == 0:
                    rod((x, 0, r + 0.033), (x + r * cos(a), 0, r + 0.033 + r * sin(a)), 0.006, fr, 4)
            rod((x, -0.078, r + 0.032), (x, 0.078, r + 0.032), 0.058 if scoot else 0.029, dark, 8)
        for a, b in [
            ((-step, 0, r + 0.03), (-0.241, 0, 0.708)),
            ((-0.241, 0, 0.708), (-0.098, 0, 0.286)),
            ((-0.098, 0, 0.286), (0.363, 0, 0.669)),
            ((0.342, 0, 1.122), (step, 0, r + 0.029)),
            ((-step, 0, r + 0.03), (-0.098, 0, 0.286)),
        ]:
            rod(a, b, 0.026 if not scoot else 0.041, paint, 7)
        if scoot:
            box(-0.19, 0, 0.341, 0.504, 0.267, 0.316, paint)
            box(0.353, 0, 0.493, 0.115, 0.328, 0.446, paint)
            box(0.53, 0, 0.739, 0.275, 0.341, 0.166, dark)
        blob(-0.258, 0, 0.792, 0.289 if scoot else 0.142, 0.148, 0.071, seal, 9, 5, 0.027)
        rod((0.336, -0.316, 1.107), (0.336, 0.316, 1.107), 0.021, gr, 7)
        for v in [-1, 1]:
            rod((0.331, 0.226 * v, 1.111), (0.234, 0.308 * v, 1.108), 0.026, seal, 6)
        if scoot:
            rod((0.315, 0.18, 1.136), (0.307, 0.29, 1.347), 0.009, dark, 6)
            blob(0.31, 0.308, 1.365, 0.034, 0.068, 0.046, steel, 7, 4)
        rod((-0.076, 0.015, 0.289), (-0.096, 0.138, 0), 0.014, dark, 6)
    flush("商院停车棚 · 非机动车 " + str(sg))
T = W
for ob in s.objects:
    if ob.name.startswith("树冠 ") and "航拍中心 px" in ob:
        x, y, z = W.inverted() @ ob.location
        ob["树干坐标 m"] = [x, y]
