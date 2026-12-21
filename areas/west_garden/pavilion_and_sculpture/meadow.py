group("173 | 西园 · 航拍树位与林下植被")
random.seed(994316)
T = W
# Stem locations are traceable to a named source. No distribution over bounding rectangles.
rec15 = []
will = []
smlgrass = []


def plot15(x, y, h, w, k, ref, srcx=None, srcy=None):
    z = val15(x, y) - 0.043
    kind = (bigtree + [spruce, spruce])[k]
    if k == 5:
        will.append(((x, y, z), (0, 0, (x + y) * 4.76), (w / 8.41, w / 8.41, h / 8.33), len(will) % 3))
        ty = "垂柳"
    else:
        ty = ["常绿阔叶", "疏冠乔木", "阔叶冠层", "小乔木", "尖塔常绿"][k]
        ob = plant(x, y, h, w * (1.09 if h > 7 else 1), z, kind, "西园 · " + ty)
        ob["树位依据"] = ref
        if h > 7 and k in (0, 1, 2):
            cp = plant(
                x + 0.065,
                y - 0.053,
                h * 0.693,
                w * 0.966,
                z + h * 0.263,
                bigtree[0 if k != 0 else 2],
                "西园 · 同株复冠",
            )
            cp["对应主干"] = ob.name
        if srcx != None:
            ob["画面像素"] = [float(srcx), float(srcy)]
    rec15.append([ref, srcx, srcy, ty, round(x, 3), round(y, 3), h, w])


# Frame coordinates in the 1550 x 872 working image. Estimated root adjustments keep visible trunks off paving.
pts15 = [
    (33, 88, 10, 7, 2),
    (132, 74, 11, 7.7, 0),
    (244, 134, 8.6, 6, 1),
    (308, 175, 7.5, 5.8, 5),
    (404, 211, 8, 4.5, 1),
    (491, 220, 7, 4.1, 3),
    (569, 210, 10.4, 5.78, 2),
    (662, 229, 11.38, 8.4, 0),
    (749, 232, 9, 4.6, 1),
    (847, 245, 9.3, 6.23, 2),
    (976, 232, 11.2, 8, 0),
    (1094, 199, 11.4, 7, 2),
    (1146, 315, 11.6, 7, 0),
    (1082, 405, 10.85, 7.3, 2),
    (1159, 492, 10.34, 6.64, 0),
    (995, 520, 11.23, 6.3, 2),
    (968, 446, 10.9, 6.3, 1),
    (901, 512, 9.3, 4.91, 1),
    (846, 386, 8.3, 3.5, 4),
    (780, 364, 9.3, 3.2, 4),
    (714, 328, 8.2, 3.1, 4),
    (681, 411, 8.2, 5.7, 1),
    (583, 381, 11.3, 7.6, 0),
    (479, 327, 10.2, 7, 2),
    (407, 358, 8.4, 6.1, 2),
    (504, 504, 12.71, 9.87, 0),
    (549, 596, 10.2, 7.85, 2),
    (302, 480, 8.3, 6.3, 1),
    (254, 354, 4.7, 3.1, 3),
    (67, 376, 7.4, 5.1, 5),
    (75, 562, 10, 6.5, 0),
    (133, 730, 7.1, 4.6, 5),
    (194, 808, 8, 6, 1),
    (596, 792, 6.7, 4.5, 5),
    (639, 705, 10, 6.8, 2),
    (727, 653, 8, 4.4, 3),
    (796, 727, 12.3, 7.9, 1),
    (936, 686, 12.4, 8.72, 2),
    (1031, 711, 10.15, 5.7, 0),
    (1110, 671, 9.4, 6.55, 2),
    (967, 818, 9.1, 6.21, 1),
    (1071, 853, 11.1, 6.4, 2),
    (855, 850, 10.71, 5.87, 0),
    (700, 841, 8.6, 4.7, 1),
    (605, 95, 7.18, 4, 5),
    (746, 100, 7.9, 4.1, 1),
    (1005, 303, 8.1, 4.26, 4),
    (251, 844, 7.2, 4.42, 5),
]


def best15(x, y, bank=False):
    candidates = [(0, 0)] + [
        (a, b)
        for b in [0.36, 0.71, 1.1, 1.5, 1.93, 2.42, 2.95, 3.51, 4.18, 4.85]
        for a in np.linspace(0, tau, 18, endpoint=False)
    ]
    for a, r in candidates:
        xx = x + cos(a) * r
        yy = y + sin(a) * r
        lx, ly = local15(xx, yy)
        if hypot(lx, ly) < 3.74 or (abs(lx) < 2.8 and -6.2 < ly < 0.3):
            continue
        if (
            not free15(xx, yy, 0.25)
            or not dry(xx, yy, 0.35 if bank else 0.73)
            or (abs(xx - bx) < 1.3 and abs(yy - by) < 4.1)
        ):
            continue
        return xx, yy
    return x, y


for u, v, h, w, k in pts15:
    x, y = best15(*pixelw(u, v), k == 5)
    plot15(x, y, h, w, k, "常州之秋 2575 · 冠心估干", u, v)
# Vertical campus image, origin W(-190,70), 5 px/m. The eastern lawn has a conspicuous gap around the two statues.
for u, v, w, k in [
    (255, 289, 8, 0),
    (286, 276, 7, 1),
    (323, 300, 8, 2),
    (344, 283, 6, 0),
    (278, 332, 7, 1),
    (334, 344, 9, 2),
    (268, 384, 7, 0),
    (313, 393, 6, 1),
    (271, 423, 8, 2),
    (273, 496, 9, 1),
    (311, 491, 9, 2),
    (352, 492, 8, 0),
    (372, 533, 9, 2),
    (322, 537, 8, 0),
    (269, 551, 8, 2),
    (379, 373, 6, 1),
    (425, 352, 9, 2),
    (411, 400, 7, 1),
    (377, 460, 7, 2),
    (472, 382, 8, 0),
    (504, 366, 8, 2),
    (532, 350, 6, 1),
    (425, 307, 6.2, 2),
    (460, 302, 5.7, 0),
    (471, 247, 5.5, 1),
    (506, 239, 4.9, 1),
    (476, 222, 4.6, 5),
    (463, 198, 4.65, 5),
    (455, 147, 5.93, 2),
    (433, 97, 6.3, 1),
    (412, 56, 8.5, 0),
    (478, 56, 9, 2),
    (526, 55, 9.7, 0),
    (567, 56, 7.4, 2),
    (582, 93, 4.3, 1),
    (592, 164, 4.14, 1),
    (570, 250, 4.45, 3),
    (582, 289, 7, 1),
    (553, 303, 6, 2),
    (518, 291, 6, 2),
    (469, 118, 4.6, 1),
    (511, 113, 5.5, 3),
]:
    x, y = best15(-190 + u / 5, 70 - v / 5, k == 5)
    plot15(x, y, round(w * (1.18 if k != 3 else 1.05), 2), w, k, "校区正俯瞰 · west0", u, v)
newpoints("水畔 · 老柳与垂枝", will)
(D / "proof/trees.json").write_text(json.dumps(rec15, ensure_ascii=False, indent=1), encoding="utf8")
# Dwarf bamboo to either flank and behind the pavilion. No shoots on the entrance axis.
bamb = tree0("醉花樱 · 南面竹丛")
for lx, ly, k, w in [(-4.21, 0.906, 1.39, 0.182), (4.39, 0.64, 1.76, 0.175), (-0.53, 4.32, 0.16, 0.257)]:
    x, y, _ = LA @ vv(lx, ly, 0)
    o = assign13(
        "师泽亭 · 亭后与两侧青竹",
        bamb.data,
        W
        @ pose(x, y, val15(x, y) - 0.114, pa + k)
        @ Matrix.Diagonal((w, 0.661, 0.788, 1))
        @ pose(0, 23.326),
    )
    o["树位依据"] = "亭前原照，19 号亭内全景"


def planting(pts, pool, x, y, z, w, h, idx=None, dep=0.96):
    spr(pts, pool, x, y, z - 0.036, w, w * dep, h, idx, 0.037)


for k in [-1, 1]:
    for j in range(42):
        a = R(-4.81, 2.99)
        u = k * (R(2.36, 3.96) + max(0, -a - 3) * 0.32)
        x, y, _ = LA @ vv(u, a, 0)
        if not free15(x, y, 0.32) or (abs(u) < 2.92 and -2.7 < a < 2.71):
            continue
        planting(
            shrubpts, shr15, x, y, val15(x, y), R(0.52, 1.31), R(0.35, 1.14), choice([1, 3, 4, 5, 6])
        )
    for j in range(114):
        a = R(-5.17, 2.57)
        u = k * (R(1.64, 3.75) + max(0, -a - 3) * 0.32)
        x, y, _ = LA @ vv(u, a, 0)
        if abs(u) < 2.66 and a < -3.42 or hypot(u, a) < 2.89:
            continue
        planting(frns, fern15, x, y, val15(x, y), R(0.27, 0.88), R(0.18, 0.39))
for x, y, w, d, h in [
    (-131, 39, 7, 2, 0.64),
    (-126.7, 42.7, 4, 1.24, 0.86),
    (-115.5, 40.7, 4, 1.25, 0.69),
    (-135.46, 22.55, 3, 6, 0.93),
    (-113.81, 36.6, 4, 1.15, 0.64),
    (-105.72, 36.8, 3.4, 3, 0.57),
    (-101.61, 10.8, 4, 1.52, 0.71),
    (-132.71, -5.97, 4, 3, 0.79),
    (-122.09, -9.78, 4, 3, 0.83),
    (-89.72, 45.35, 3, 2, 0.56),
    (-94.56, 26.6, 0.64, 6, 0.52),
]:
    for j in range(int(w * d * 3)):
        xx = x + R(-w, w)
        yy = y + R(-d, d)
        if not free15(xx, yy, 0.44) or not dry(xx, yy, 0.9):
            continue
        planting(shrubpts, shr15, xx, yy, val15(xx, yy), R(0.54, 1.64), h * R(0.56, 1.29))
field15("西园 · 蕨类与坡脚地被", fern15, frns)
field15("西园 · 林下阔叶灌丛", shr15, shrubpts)
# Low two-tone hedge from the front photograph. Clipped spherical Photinia behind it to the south.
pale15 = [
    living("西园 · 黄绿篱叶 %d" % i, c, b, b, 0.192)
    for i, (c, b) in enumerate(
        [("41631b", "acbc52"), ("576b1b", "b7c960"), ("43621b", "9aad3e"), ("5e711a", "cbce5d")]
    )
]
wine15 = [
    living("西园 · 红叶石楠 %d" % i, c, b, b, 0.201)
    for i, (c, b) in enumerate(
        [("671e13", "aa3420"), ("902b21", "ce4324"), ("5f2219", "a83b22"), ("6b2214", "b44727")]
    )
]


def hedge15(choices, ball=False):
    m = Mesh13()
    for i in range(390):
        if ball:
            a = R(0, tau)
            v = R(-0.91, 1)
            p = vv(cos(a) * sqrt(1 - v * v) * 0.48, sin(a) * sqrt(1 - v * v) * 0.48, 0.5 + 0.49 * v)
            rad = (p - vv(0, 0, 0.5)).normalized()
        else:
            x, y, z = R(-0.49, 0.49), R(-0.46, 0.46), R(0.13, 0.972)
            if i % 3 == 0:
                z = R(0.91, 1)
            elif i % 3 == 1:
                y = choice([-1, 1]) * R(0.39, 0.49)
            p = vv(x, y, z)
            rad = vv(x, y, 0.53).normalized()
        m.tube([p - rad * 0.27, p], [0.004, 0.0015], bark14, 3)
        for j in range(7):
            blade13(
                m,
                p + jitter(0.029),
                rad + jitter(1.27),
                R(0.058, 0.136),
                R(0.016, 0.041),
                choice(choices),
            )
    return m


inst15 = []
for j in range(28):
    x, y, _ = inv @ statbase @ vv(-6.35 + j * 0.474, 4.47 + 0.21 * sin(j * 0.19), 0)
    z = val15(x, y)
    inst15.append(((x, y, z), (0, 0, 1.53), (0.563, 0.71, R(0.381, 0.478)), j % 2))
    if j > 5:
        inst15.append(((x - 0.69, y, z), (0, 0, 1.53), (0.538, 0.61, R(0.503, 0.589)), 2 + j % 2))
for u, v, w, h in [(-2.26, 6.22, 1.97, 1.58), (-2.87, 6.47, 1.38, 1.12), (4.11, 5.88, 1.22, 1.05)]:
    x, y, _ = inv @ statbase @ vv(u, v, 0)
    z = val15(x, y)
    for j in range(5):
        a = tau * j / 5
        inst15.append(
            (
                (x + 0.22 * w * cos(a), y + 0.22 * w * sin(a), z + 0.19),
                (0, 0, a),
                (0.7 * w, 0.73 * w, h * 0.87),
                4,
            )
        )
    cyl(x, y, z, 0.043, h * 0.67, bark14, 10)
grow14(
    "师生 · 照片后排红球与双色矮篱",
    [hedge15(pale15), hedge15(pale15), hedge15(wine15), hedge15(wine15), hedge15(wine15, True)],
    inst15,
)
flush("师生 · 球形红叶木主干")
# Locations of small trees on either side of the figure and on the reverse-angle lawn
for u, v, h, w in [
    (-1.96, 2.88, 4.83, 2.16),
    (1.67, 2.53, 4.54, 2.28),
    (3.72, 2.98, 5.14, 2.53),
    (-4.22, 1.55, 4.37, 3.51),
    (-5.41, 5.19, 5.63, 4.67),
    (-0.52, 7.94, 6.91, 4.41),
    (2.44, 8.41, 7.1, 4.96),
    (-4.91, 9.25, 6.14, 4.68),
    (-4.35, -4.04, 4.7, 4.1),
    (4.71, -2.87, 4.4, 3.71),
]:
    x, y, _ = inv @ statbase @ vv(u, v, 0)
    plot15(x, y, h, w, 3, "师生正背照 · 小乔木")
# Blue bollards, camera pole, lampposts, dressed stone benches
T = statbase
cyl(2.84, 3.68, 0.091, 0.061, 4.76, white, 16)
box(3.194, 3.68, 3.56, 0.813, 0.072, 0.087, white)
cyl(3.53, 3.68, 3.411, 0.099, 0.17, white, 16)
cyl(3.53, 3.68, 3.38, 0.087, 0.063, seal, 16)
T = W
blamp = "乐水园 · 蓝色庭院矮灯"
for x, y in [
    (-118.03, 35.72),
    (-124.68, 31.81),
    (-113.03, 31.43),
    (-104.07, 30.24),
    (-109.72, 11.25),
    (-126.84, 18.93),
    (-136.53, 15.12),
]:
    z = val15(x, y)
    cyl(x, y, z - 0.052, 0.076, 0.478, blamp, 14)
    cyl(x, y, z + 0.422, 0.068, 0.236, lampglass, 14)
    cyl(x, y, z + 0.652, 0.081, 0.046, blamp, 14)
    for i in range(4):
        cyl(x + 0.065 * cos(i * pi / 2), y + 0.065 * sin(i * pi / 2), z + 0.413, 0.009, 0.257, blamp, 6)
for x, y, a in [
    (-124.62, 30.03, 0.973),
    (-116.24, 35.49, -0.296),
    (-107.39, 33.15, -0.24),
    (-104.94, 12.122, 0.756),
    (-132.7, 18.872, 0.44),
    (-93.97, 33.49, 0.22),
    (-108, -20.04, 0.22),
]:
    z = val15(x, y)
    T = W @ pose(x, y, z, a)
    if x == -124.62:
        box(0, 0, -0.187, 2.09, 0.704, 0.211, gran2)
    for dx in [-0.671, 0.671]:
        box(dx, 0, -0.225, 0.127, 0.365, 0.628, gran2)
        box(dx, 0.166, 0.365, 0.073, 0.097, 0.451, gran2)
    box(0, 0, 0.37, 1.941, 0.414, 0.078, gran)
    box(0, 0.173, 0.632, 1.937, 0.07, 0.312, gran)
flush("西园 · 水边靠背石凳与庭院灯", 0.006)
T = W
for x, y in verges:
    if free15(x, y, 0.031) and dry(x, y, 0.3):
        smlgrass.append(
            ((x, y, val15(x, y) - 0.003), (0, 0, R(0, tau)), (0.46, 0.48, R(0.24, 0.64)), randint(0, 5))
        )
newpoints("水园 · 小径两侧麦冬和草尖", smlgrass)
newpoints("水园 · 驳岸草叶与雕塑草坪", bankgrass)
(D / "proof/trees.json").write_text(json.dumps(rec15, ensure_ascii=False, indent=1), encoding="utf8")
