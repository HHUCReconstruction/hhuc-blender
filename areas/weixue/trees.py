T = W
group("32 | 为学楼 · 庭院乔木和花境")
random.seed(973)
# Copy only the leaves to vary the deciduous trees. Branch and trunk data are unchanged.
for key, col, blend in [
    ("枫叶", "98412a", 0.61),
    ("乌桕", "a77537", 0.48),
    ("香樟", "2d4126", 0.61),
    ("紫叶", "551f1e", 0.77),
]:
    me = plants["tree_small"][0].copy()
    me.name = "天井 · " + key
    for idx, mm in enumerate(me.materials):
        if "leaves" not in mm.name:
            continue
        mm = mm.copy()
        me.materials[idx] = mm
        mm.name = "色叶 | " + key
        nodes(mm)
        for pb in list(N):
            if pb.type not in ("BSDF_PRINCIPLED", "BSDF_TRANSLUCENT", "BSDF_DIFFUSE", "GROUP"):
                continue
            entry = pb.inputs[0]
            if not entry.links:
                continue
            base = entry.links[0].from_socket
            q = node("MixRGB", pb.location.x - 269, pb.location.y - 164)
            q.inputs[0].default_value = blend
            link(base, q.inputs[1])
            q.inputs[2].default_value = rgb(col)
            link(q.outputs[0], entry)
    plants[key] = [me]


def fall(x, y, h, i="枫叶", w=0.91, z=0.03):
    return inst(i, x, y, h / 4.56, z, w)


def tall(x, y, h, w=1):
    a = R(0, 6)
    u = R(0.12, 0.69)
    v = R(0.08, 0.37)
    rod((x, y, 0.015), (x + u, y + v, h * 0.46), h * 0.018, "树身 | 悬铃木", 10, h * 0.011)
    rod(
        (x + u, y + v, h * 0.46),
        (x + u + 0.15, y + v - 0.19, h * 0.65),
        h * 0.011,
        "树身 | 悬铃木",
        9,
        h * 0.006,
    )
    tree(x + u, y + v, h * 0.73, 0, h * 0.289, w * 1.12)


def lineb(a, b, step, h, w):
    n = max(2, round(math.dist(a, b) / step))
    for i in range(n):
        t = i / (n - 1)
        bush(
            a[0] + (b[0] - a[0]) * t + R(-0.1, 0.1),
            a[1] + (b[1] - a[1]) * t + R(-0.108, 0.108),
            w * R(0.93, 1.24),
            h * R(0.9, 1.1),
        )


# Liana canopy on the trellis, layered with drooping runners and close leaves.
T = W @ pose(34.02, -3.69, 0, 0.204)
for j in range(28):
    x = R(-2.24, 2.24)
    y = R(-1.98, 1.98)
    bush(x, y, R(1.3, 2.48), R(1.11, 1.86), R(2.67, 3.114))
for i in range(47):
    x, y = (
        (R(-2.38, 2.43), choice([-1, 1]) * 2.044) if i % 2 else (choice([-1, 1]) * 2.45, R(-2.04, 2.06))
    )
    inst("shrub", x, y, R(0.53, 1.26), R(2.422, 3.05), 0.87)
    a = Vector((x, y, 3.42))
    b = a + Vector((R(-0.36, 0.36), R(-0.3, 0.29), R(-1.39, -0.81)))
    rod(a, b, 0.007, "树身 | 悬铃木", 5)
    for j in range(15):
        root = a + (b - a) * R(0, 1)
        ang = R(0, 6.28)
        q = Vector((cos(ang), sin(ang), -0.73))
        r = Vector((-q.y, q.x, 0)) * 0.043
        mid = root + q * 0.069
        build(
            [root, mid + r, mid + Vector((0, 0, 0.02)), mid - r, root + q * 0.152],
            [(0, 2, 1), (0, 3, 2), (2, 4, 1), (2, 3, 4)],
            "绿篱叶0" + str(random.randrange(7)),
        )
flush("藤架 · 垂枝与叶片")
T = W
# Fan palm: shaggy leaf-base fibres, ribbed radial blades with bent and split tips.
for j, col in enumerate(
    ["354623", "455229", "566839", "65743a", "617548", "283d21", "644c2e", "89623f", "59422a"]
):
    mat("棕榈叶" + str(j), col, 0.77)
palm_origin = W
component("palm")
for x, y, h, r in [
    (47.43, -9.07, 6.23, 1.19),
    (42.25, -9.21, 7.07, 1.15),
    (36.05, -9.54, 5.59, 1.04),
    (46.21, -7.23, 3.43, 0.98),
    (-17.94, 5.28, 4.97, 1.05),
    (-16.39, 6.19, 4.18, 0.91),
    (16.7, -7.65, 5.4, 1.11),
    (-49.2, -11.5, 4.16, 0.88),
]:
    palm(x, y, h, r)
for x, y, h, w in [
    (28.1, -7.91, 6.61, 1.12),
    (30.15, -8.07, 6.12, 0.88),
    (30.38, 3.71, 6.88, 0.86),
    (38.61, 3.09, 3.61, 0.75),
    (42.33, 6.76, 4.02, 0.8),
    (31.1, 9.3, 6.15, 1.07),
    (23.93, 11.6, 4.9, 0.78),
    (25.95, -6.92, 5.76, 0.96),
    (27.49, -9.6, 6.07, 0.84),
    (40.18, -3.8, 3.64, 0.67),
    (47.83, 1.63, 5.17, 0.81),
    (4.12, 7.04, 6.8, 1.03),
    (4.72, 9.25, 5.6, 1.11),
    (1.6, 6.68, 5.3, 1.12),
    (-5.56, -7.48, 5.28, 1.3),
    (-3.4, -6.27, 5.47, 1.12),
    (-2.57, -7.38, 5.7, 1.11),
    (-18.44, 5.39, 4.84, 1.12),
    (18.41, -6.52, 5.88, 0.98),
    (17.78, -7.74, 5.15, 1.1),
    (-49.4, 4.11, 7.42, 1.14),
    (-45.48, 0.31, 6.44, 1.07),
    (-51.09, -11.49, 6.91, 1.11),
    (-34.5, -10.96, 7.7, 1.27),
    (-29.14, -8.91, 9.18, 1.15),
    (-25.33, -10.41, 6.3, 1.21),
    (-41.6, -12.41, 5.2, 0.94),
]:
    fall(x, y, h, choice(["香樟", "香樟", "tree_small"]), w)
for x, y, h in [
    (-10.1, -5.88, 5.13),
    (-8.89, -6.55, 4.38),
    (-15.89, -8.51, 4.3),
    (-5.93, 5.96, 5.22),
    (10.62, -7.74, 5.24),
    (12.35, -8.44, 4.73),
    (18, 8.28, 4.08),
    (18.76, 7.89, 3.75),
    (26.18, -2.52, 3.83),
    (-46.56, -10.23, 4.73),
    (-48.08, -9.71, 5.81),
    (-50.89, 2.18, 5.41),
    (-44.59, -2.46, 5.01),
    (-1.77, 0.4, 2.21),
    (2.47, 1.44, 2.34),
]:
    fall(x, y, h, choice(["枫叶", "乌桕", "tree_small"]), R(0.66, 0.97), 0.37 if abs(x) < 4 else 0.033)
for x, y, w, h in [
    (-15, 4, 2.22, 1.54),
    (-17.4, 3.61, 2.21, 1.54),
    (-19.13, 5.22, 2.21, 1.87),
    (3.17, 5.41, 3.65, 3.04),
    (5.33, 7.2, 4.29, 3.51),
    (-6.31, -7.92, 3.49, 2.94),
    (-3.32, -7.12, 3.78, 3.8),
    (15.53, -6.32, 3.43, 1.94),
    (17.68, -4.61, 2.26, 1.74),
    (-25.81, 4.81, 1.84, 1.72),
    (-26.66, -5.73, 2.33, 1.45),
    (27.66, -7.15, 2.22, 1.85),
    (39.83, 7.1, 2.32, 1.5),
    (-50.82, 5.17, 2.66, 2.91),
    (-47.79, 4.11, 3.43, 2.58),
    (-46.75, 2.92, 2.68, 2.6),
]:
    bush(x, y, w, h)
for a, b in [
    ((19.42, -10.54), (19.42, -8.85)),
    ((25.1, -10.1), (25.1, -6.25)),
    ((25.2, -3.6), (25.2, -1.3)),
    ((28.81, 3.6), (30.14, 9.12)),
    ((-25.28, 1.28), (-25.28, 6.87)),
    ((-20.12, -15.14), (-20.16, -3.45)),
    ((-25.02, -13), (-25.02, -5.92)),
    ((-49, 7.24), (-43.4, 7.44)),
]:
    lineb(a, b, 0.71, 0.85, 1.49)
# Low flowering borders at the deck
for i, c in enumerate(["b52935", "e45758", "a4182d", "e99475", "c46146"]):
    mat("蔷薇花" + str(i), c, 0.59)
for sx in [-1, 1]:
    for j in range(21):
        x = -36.1 + sx * 5.09 + R(-0.18, 0.27)
        y = -1.23 + 0.432 * j
        h = R(0.43, 1.03)
        inst("shrub", x, y, h * 1.67, 0.038, 1.71)
        bush(x, y, 1.065, h * 0.61)
        for k in range(15):
            a = R(0, tau)
            rr = R(0.08, 0.52)
            xx = x + cos(a) * rr
            yy = y + sin(a) * rr
            z = R(0.35, 0.92) * h + 0.153
            rod((x, y, 0.064), (xx, yy, z), 0.0051, "绿篱叶01", 4)
            m = "蔷薇花" + str(random.randrange(5))
            for t in range(5):
                ang = t * pi * 0.4 + a
                u = Vector((cos(ang), sin(ang), 0.54))
                v = Vector((-sin(ang), cos(ang), 0.04))
                pt = Vector((xx, yy, z))
                build(
                    [pt, pt + 0.024 * u - 0.015 * v, pt + 0.036 * u, pt + 0.024 * u + 0.015 * v],
                    [(0, 1, 2, 3)],
                    m,
                )
flush("西院 · 平台两侧月季")
for j in range(80):
    a = R(0, tau)
    r = R(0.19, 2.31)
    inst("麦冬", cos(a) * r * 1.63, sin(a) * r * 0.86, R(0.37, 0.76), 0.379)
for i in range(164):
    x = R(-50, 49)
    y = R(-10.25, 8.72)
    if (
        abs(y) < 1.95
        or (x > 27 and y > -7.5)
        or (abs(x) < 8 and abs(y) < 5.7)
        or (-42 < x < -30 and y > -1.6)
    ):
        continue
    inst("草甸", x, y, 0.295, 0.024, 2.37)
for i in range(3200):
    x, y = choice(
        [
            (-10, -6.84),
            (-7, -5.84),
            (12, -7.11),
            (16.49, 7.3),
            (-44, -2),
            (-40, -7),
            (33.68, -4.03),
            (32, -2.06),
            (43.6, -6.52),
        ]
    )
    x += random.gauss(0, 2.18)
    y += random.gauss(0, 1.76)
    if -41.03 < x < -31 and y > -1.25:
        continue
    litter(x, y, 0.0635 if x > 29 and -8 < y < 2 else 0.0325)
flush("天井 · 林下落叶")
# West walk and tree-lined southeastern verge from 68, 69, 70 and 72.
group("33 | 为学楼 · 西侧人行道与东南林地")


def tall(x, y, h, w=1):
    tree(x, y, h, 0, 0.012, w)


for j in range(24):
    yy = 51.22 - j * 4.32
    for side in [-1, 1]:
        xx = -69.08 + side * R(3.23, 5.11)
        if j % 3 == 1:
            fall(xx, yy, R(3.71, 6.23), choice(["乌桕", "枫叶", "tree_small"]), 0.81)
        else:
            tree(xx, yy, R(4.8, 8.48), 0, 0.02, 0.81)
for j in range(49):
    x = R(-92, -74)
    y = R(-31, 56)
    if y < -19 and x < -78 or (21 < y < 34 and x > -86):
        continue
    tree(x, y, R(6.8, 14.86), j % 2)
for j in range(42):
    x = R(-63, -28)
    y = R(22, 47)
    if x < -39 and y > 34.79:
        continue
    tree(x, y, R(5.6, 12.06), j % 2)
for y in [45, 27, 9, -9, -27, -44]:
    box(-66.66, y, 0.03, 0.113, 0.114, 3.924, dark)
    box(-66.99, y, 3.908, 0.78, 0.193, 0.086, dark)
    box(-67.16, y, 3.872, 0.431, 0.146, 0.032, "灯罩")
for j in range(33):
    x = -90.92 + j * 3.58
    if abs(x + 69) < 3:
        continue
    tall(x, R(50.54, 53.1), R(9.1, 15.63), 0.91)
    if j % 3 == 0:
        tree(x + R(-2, 2), R(67.57, 71.9), R(8.1, 13.36), 0)
for x, y in [(-72.4, 54.76), (-72.6, 54.71)]:
    box(x, y, 0.077, 1.14, 0.47, 0.701, dark)
    box(x, y, 0.99, 1.161, 0.51, 0.083, steel)
    for dx in [-0.546, 0, 0.546]:
        box(x + dx, y, 0.718, 0.058, 0.485, 0.297, steel)
    break
for k in range(34):
    x = R(27, 57)
    y = R(-47, -24)
    if abs(x - 45.4) < 2.14 and y < -31 or abs(y + 27) < 1.7 and x > 39:
        continue
    if k % 2:
        tall(x, y, R(8.18, 13.28), R(0.8, 1.15))
    else:
        tree(x, y, R(4.82, 8.65), 0, 0.035, 0.72)
for k in range(16):
    x = R(29.5, 54.41)
    y = R(-46, -23)
    if abs(y + 28) < 2 and x > 35:
        continue
    bush(x, y, R(1.18, 2.64), R(0.68, 2.34))
for j in range(23000):
    x = R(24.87, 58.4)
    y = R(-45, -21.7)
    litter(x, y, 0.034)
for j in range(7900):
    x = R(-75.87, -62.26)
    y = R(-45, 52)
    litter(x, y, 0.086 if -70.56 < x < -67.55 else 0.034)
flush("林下树干、路灯、落叶与分类箱")
for i in range(40):
    y = R(-18.5, 29)
    x = R(58.01, 59.32)
    if i % 4 == 1:
        tree(x, y, R(6.45, 10.82), 0, 0.032, 0.94)
    else:
        inst("shrub", x, y, R(1.46, 2.48), 0.036, 1.53)
for i in range(22):
    x = R(-20.2, 25)
    y = R(25.51, 29.08)
    tree(x, y, R(5.46, 9.36), i % 2, 0.034, 0.73)
for i in range(18):
    x = R(-51, 17)
    y = R(-33.17, -26.84)
    tree(x, y, R(5.16, 9.36), 0, 0.034, 0.79)
for i in range(57):
    x = R(-102, 72)
    y = R(-68.35, -52.54)
    tree(x, y, R(6.3, 16.46), i % 2)
for i in range(18):
    tree(R(-115, -98), R(-58, 64), R(12, 18), i % 2)
# Entrance: clipped evergreen shrubs, the small canopied island and shade trees.
T = F
for sg in [-1, 1]:
    for j in range(9):
        x = sg * R(10.19, 12.76)
        y = R(-1.97, -0.31)
        bush(x, y, R(1.58, 2.86), R(1.28, 2.14), 0.654)
    for j in range(18):
        x = sg * R(12.83, 16.41)
        y = R(-3.11, 0.49)
        inst("shrub", x, y, R(1.98, 3.25), 0.038, 1.53)
    for j in range(7):
        x = sg * R(14.57, 18.9)
        y = R(-6.78, -2.16)
        tree(x, y, R(6.84, 12.2), j % 2, 0.041, 0.86)
    for j in range(30):
        litter(sg * R(7.4, 16.24), R(-10, -6.88), 0.026)
    for j in range(11):
        x = sg * 7.14 + R(-0.48, 0.48)
        y = -4.05 + R(-0.421, 0.4)
        inst("麦冬", x, y, R(0.52, 0.8), 1.438)
# Frontage fill from the open paved street
area("入口 · 天空漫射", (7.5, -18.26, 14.05), 2450, 22, (0.89, 0.928, 1), (0, 0, 4.29))
flush("门前零散落叶")
T = W
for j in range(12):
    x = R(-18, 23)
    y = R(45.22, 51.62)
    tree(x, y, R(8.77, 15.48), j % 2)
for j in range(36):
    bush(R(-15, 23), R(44.8, 48.97), R(1.35, 3), R(1.16, 2.97))
