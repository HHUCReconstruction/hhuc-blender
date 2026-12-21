# Garden boundaries, bamboo and the tall open grove between the library and the lawn.
T = P
group("18 | 若水广场 · 绿篱与乔木")
random.seed(428)
for j, c in enumerate(["293a1e", "59622d", "384725", "475420", "6d7139", "7f7638", "374723", "7e4933"]):
    p = mat("绿篱叶%02d" % j, c, 0.75)
    p.inputs["Sheen Weight"].default_value = 0.084
grain("树身 | 悬铃木", "403429", "87715c", 0.83, 5, 0.005)
# Dense, reusable bushes with individual bent leaves on their outer canopy.
bushes = []
for j in range(3):
    blob(0, 0, 0.455, 0.444, 0.424, 0.388, "绿篱叶00", 18, 12, 0.093)
    for i in range(1720):
        a = R(0, tau)
        z = R(-0.86, 1)
        u = (1 - z * z) ** 0.5
        col = "绿篱叶%02d" % choice(
            (
                [0, 1, 1, 2, 3, 4, 4, 5, 6]
                if j == 0
                else ([0, 0, 1, 2, 2, 3, 4, 6] if j == 1 else [0, 1, 2, 2, 3, 4, 6, 7, 7])
            )
        )
        r = R(0.48, 0.59)
        x = u * r * cos(a)
        y = u * r * sin(a)
        h = 0.455 + z * r * 0.85
        b = a + R(-1.36, 1.36)
        d = R(0.03, 0.066)
        w = R(0.008, 0.021)
        v = Vector((d * cos(b), d * sin(b), R(-0.042, 0.068)))
        q = Vector((-w * sin(b), w * cos(b), R(-0.009, 0.009)))
        t = Vector((x, y, h))
        mid = t + v * 0.5 + Vector((0, 0, 0.007))
        build(
            [t, mid + q, mid + Vector((0, 0, 0.004)), mid - q, t + v],
            [(0, 2, 1), (0, 3, 2), (1, 2, 4), (2, 3, 4)],
            col,
        )
    b = flush("绿篱样株")
    me = b.data
    me.transform(P.inverted() @ Matrix.Translation(b.location.copy()))
    bushes.append(me)
    bpy.data.objects.remove(b, do_unlink=True)


def bush(x, y, w, h, j=-1, z=-0.025):
    me = bushes[j if j >= 0 else random.randrange(3)]
    ob = bpy.data.objects.new("绿篱 · 修剪灌木", me)
    collection.objects.link(ob)
    ob.matrix_world = P @ pose(x, y, z, R(0, tau)) @ Matrix.Diagonal((w, w * R(0.87, 1.07), h, 1))


for x, y, h in plan["hedges"]:
    bush(x, y, R(0.91, 1.33), h, 2 if y < 40 else 1)
for x, y, w, h in [
    (3.18, 46.66, 1.7, 1.22),
    (1.96, 46.65, 1.29, 1.06),
    (-2.18, 46.96, 1.35, 1.07),
    (4.77, 48.1, 1.88, 1.62),
    (6.46, 48.38, 2.27, 2.09),
    (8.94, 47.21, 1.81, 1.04),
    (10.37, 46.4, 2.17, 1.8),
    (11.75, 45.73, 2.16, 1.85),
]:
    bush(x, y, w, h, choice([0, 1]))
for x, y, h, j in plan["trees"]:
    if 31 < y < 65 and abs(x) < 25:
        dx = R(-0.37, 0.37)
        dy = R(-0.4, 0.4)
        rod((x, y, -0.08), (x + dx * 0.33, y + dy * 0.33, 2.78), 0.239, "树身 | 悬铃木", 13, 0.166)
        rod(
            (x + dx * 0.33, y + dy * 0.33, 2.78),
            (x + dx, y + dy, 5.51),
            0.168,
            "树身 | 悬铃木",
            16,
            0.067,
        )
        trees(x + dx, y + dy, R(6.7, 9.3), 0, 4.96)
    else:
        trees(x, y, h, j)
for x, y, r in plan["islands"]:
    if x < 0 or y > 58:
        bush(x, y, 1.6, 1.77, 1)
    else:
        rod((x, y, 0.01), (x + 0.23, y - 0.12, 6.14), 0.26, "树身 | 悬铃木", 16, 0.083)
        trees(x + 0.23, y - 0.12, 9.21, 0, 5.85)
    for j in range(24):
        a = R(0, tau)
        u = R(0.31, 0.92) * r
        plant("grass_medium_02", x + u * cos(a), y + u * sin(a), R(0.58, 1.32), 0.027)
for x, y in [
    (-8, 47.62),
    (-4.79, 48.5),
    (2.9, 48.1),
    (5.62, 48.76),
    (7.85, 48.78),
    (11.08, 47.17),
    (-12.15, 45.97),
    (14.3, 44.39),
]:
    dx = R(-0.61, 0.61)
    dy = R(-0.45, 0.45)
    rod((x, y, -0.06), (x + dx, y + dy, 5.04), R(0.19, 0.264), "树身 | 悬铃木", 16, 0.064)
    trees(x + dx, y + dy, R(7.4, 9.7), 0, 4.67)
for k in [-1, 1]:
    for j in range(22):
        x = k * R(37.25, 43.8)
        y = -17 + j * 3.5
        if not (-1 == k and y > 15) and not (k == 1 and -12 < y < -2):
            trees(x, y, R(6.2, 11.4), j % 2)
for j in range(37):
    x = -45 + j * 2.57
    trees(x, R(86, 89), R(7.6, 13.74), j % 2)
flush("林下乔木 · 主干和分杈")
group("19 | 若水广场 · 竹林与落叶")
for j in range(65):
    x = R(24.26, 28.91)
    y = R(28.42, 35.56)
    a = Vector((x, y, -0.06))
    u = Vector((R(-0.9, 1.16), R(-1.26, 1.23), R(3.5, 6.96)))
    rod(a, a + u, 0.033, "竹叶 · 1", 8, 0.013)
    for k in range(7):
        b = a + u * R(0.35, 0.98)
        ang = R(0, tau)
        sprig(b, b + Vector((cos(ang) * 0.54, sin(ang) * 0.54, R(-0.04, 0.48))), R(0.78, 1.25))
flush("竹林 · 细枝")
for i in range(1670):
    x = R(-21, 30)
    y = R(32, 66)
    if ((x / 12.6) ** 2 + ((y - 38.86) / 7.8) ** 2) < 1 and i % 17:
        continue
    litter(x, y, R(0.044, 0.048))
for i in range(95):
    x = R(2.4, 10.1)
    y = R(45.55, 47.5)
    litter(x, y, 0.011)
for j in range(35):
    x = R(2.38, 10.94)
    y = R(45.4, 46.54)
    if ((x / 12.5) ** 2 + ((y - 38.86) / 7.76) ** 2) > 1:
        plant("grass_medium_02", x, y, R(0.28, 0.56))
flush("树下零散落叶")
T = pose()
