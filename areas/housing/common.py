# Coordinates refer to the aligned campus axis, x east and y north.
wall = "公寓 · 风化米白墙"
bal = "公寓 · 灰白水刷石"
strip = "公寓 · 槽缝"
stu = "公寓 · 浅驼粉刷"
numblue = "公寓 · 搪瓷蓝"
beige = "公寓 · 浅砂屋面"
booth = "公寓 · 管理室"
storm = "公寓 · 旧防水"
railmt = "公寓 · 黑漆铁艺"
dormtile = "公寓 · 小方砖"
brown = "公寓 · 暖木"
windowmt = "公寓 · 银灰铝框"
moss = "公寓 · 勒脚"
vinyl = "公寓 · 旧地板"
ename = "公寓 · 旧蓝色床架"
for n, c, d, r, j, b, mt in [
    (wall, "b3a999", "f3eade", 0.82, 0.69, 0.001, 0),
    (bal, "a6a299", "e1e0d9", 0.75, 7, 0.002, 0),
    (strip, "484743", "5f5d5a", 0.61, 10, 0.001, 0.08),
    (stu, "bcac99", "eadac3", 0.78, 1.1, 0.0014, 0.0),
    (beige, "a99681", "e2cfb7", 0.82, 1.22, 0.001, 0),
    (booth, "c7b9a7", "eee7da", 0.67, 2, 0.001, 0),
    (storm, "353534", "74726d", 0.85, 0.91, 0.002, 0.01),
    (railmt, "171818", "343331", 0.38, 3, 0.0006, 0.57),
    (brown, "97623e", "e9ba75", 0.39, 12, 0.0007, 0.02),
    (moss, "736d60", "aeaa9e", 0.89, 1.57, 0.0022, 0.0),
    (ename, "0d3264", "31639a", 0.34, 2.7, 0.00065, 0.42),
    (windowmt, "8f928f", "e5e6e0", 0.31, 7, 0.0002, 0.55),
]:
    p = shade(n, c, d, r, j, b, mt)
    if n in [wall, bal, booth, stu, moss, storm]:
        # Drip marks follow gravity, with broader variation along the facade.
        v = node("TexCoord", -1860, -828).outputs["Object"]
        sc = node("VectorMath", -1560, -744)
        sc.operation = "MULTIPLY"
        link(v, sc.inputs[0])
        sc.inputs[1].default_value = (3.41, 3.41, 0.32)
        oldc = p.inputs[0].links[0].from_socket
        f = noise(sc.outputs[0], 1.42, -1347, -802, 5)
        drip = ramp(f, "70675b", "ffffff", -970, -837, 0.225, 0.478)
        link(mult(oldc, drip, 0.51 if n in (moss, bal, storm) else 0.28, -501, -735), p.inputs[0])
mat(numblue, "1a5794", 0.286, 0.25)
tile(dormtile, "c1c0b8", "e1dfd6", "82827b", 0.053, 0.053, 0.0019)
tile("公寓 · 洁白墙砖", "cecfc8", "edede9", "99978f", 0.302, 0.305, 0.0016)
tile("公寓 · 广场浅砖", "a9a9a4", "d5d3c8", "7d7970", 0.214, 0.114, 0.003)
tile("公寓 · 旧地板", "563b2c", "926851", "291e19", 0.144, 1.13, 0.0012)
for i, c in enumerate(
    ["263844", "2d3e40", "38413e", "344248", "45565c", "525e60", "687474", "768586", "868880", "657575"]
):
    p = mat("公寓窗影" + str(i), c, 0.125 if i < 6 else 0.217, 0.27)
    p.inputs["Coat Weight"].default_value = 0.65
    p.inputs["Coat Roughness"].default_value = 0.074
for i, c in enumerate(
    [
        "f0eada",
        "bcc2b9",
        "c2ccd4",
        "4d5e72",
        "283040",
        "20202b",
        "24374e",
        "9e6e66",
        "9caaa2",
        "ddb59b",
        "aaa6a0",
        "ced6d5",
        "502e39",
        "8e3847",
        "c29b5c",
        "274655",
        "2c2c30",
        "788bab",
    ]
):
    p = mat("晾晒 · %02d" % i, c, 0.947)
    p.inputs["Sheen Weight"].default_value = 0.242
for nm in [
    "metalplate",
    "blueplate",
    "westplate",
    "fire",
    "notice11",
    "sign11",
    "info2",
    "info3",
    "info4",
    "word",
]:
    photo("楼群实拍 · " + nm, nm, 0.064)


def placard(x, y, z, w, h, n):
    plane(x, y, z, w, h, "楼群实拍 · " + n)


def glass11(darkened=False):
    return "公寓窗影" + str(
        random.choice([0, 1, 2, 3, 4] if darkened else [0, 1, 2, 3, 4, 4, 5, 5, 6, 7, 8, 9])
    )


def win(x, y, z, w, h, n=2, mt=windowmt, c=None, split=0.77, bar=False):
    box(x, y - 0.014, z - 0.037, w + 0.142, 0.044, h + 0.078, strip)
    band(x, y - 0.047, z, w, h, n, mt, c or glass11(), split, 0.069, 0.046)
    box(x, y - 0.058, z - 0.071, w + 0.157, 0.216, 0.061, bal)
    if bar:
        for u in np.arange(-w / 2 + 0.043, w / 2, 0.118):
            box(x + u, y - 0.137, z, 0.023, 0.027, h, metal)
        box(x, y - 0.14, z + 0.16, w, 0.027, 0.029, metal)


def badge(txt, x, y, z, color=numblue):
    # number disc and raised white rim, facing the viewer
    rod((x, y, z), (x, y - 0.061, z), 0.463, steel, 40)
    rod((x, y - 0.061, z), (x, y - 0.073, z), 0.442, white, 40)
    rod((x, y - 0.073, z), (x, y - 0.082, z), 0.41, color, 40)
    nm = str(txt) + " 号楼 · 楼号"
    f = bpy.data.curves.new(nm, "FONT")
    f.font = font9
    f.body = str(txt)
    f.align_x = "CENTER"
    f.align_y = "CENTER"
    f.size = 0.588 if len(str(txt)) > 1 else 0.677
    f.extrude = 0.006
    f.bevel_depth = 0.003
    f.offset = 0.008
    f.materials.append(M[white if color == numblue else numblue])
    o = bpy.data.objects.new(nm, f)
    collection.objects.link(o)
    o.matrix_world = T @ pose(x, y - 0.092, z + 0.028) @ Matrix.Rotation(pi / 2, 4, "X")
    o["依据"] = "手绘图 # 楼号。挂牌样式参考 22、38、63、67 号全景。"


def drip(x, y, b, h, m=bal):
    cyl(x, y, b, 0.055, h, m, 8)
    for z in np.arange(b + 0.5, b + h, 3.12):
        cyl(x, y, z, 0.073, 0.069, alu, 8)


def grille(x, y, z, w, h, dx=0.132):
    for a in np.arange(x - w / 2 + 0.01, x + w / 2, dx):
        box(a, y, z, 0.021, 0.026, h, metal)
    for t in [0.048, h * 0.72, h - 0.056]:
        box(x, y, z + t, w, 0.035, 0.035, metal)


# The top faces are UV-mapped to the corresponding roof, inset past the parapet in the orthophoto.
roofsurvey = "公寓 · 航拍屋面风化"
photo(roofsurvey, "plan", 0.0)
p = N.get("Principled BSDF")
p.inputs["Roughness"].default_value = 0.89
p.inputs["Specular IOR Level"].default_value = 0.19
qq = node("BrightContrast", -274, 424)
link(p.inputs[0].links[0].from_socket, qq.inputs[0])
qq.inputs[1].default_value = 0.005
qq.inputs[2].default_value = 0.101
link(qq.outputs[0], p.inputs[0])
roofdata = {
    2: (459, 319, 701, 389),
    3: (455, 517, 695, 582),
    4: (481, 698, 689, 769),
    6: (753, 333, 1045, 386),
    7: (746, 535, 1035, 583),
    8: (750, 715, 1029, 757),
    9: (1159, 122, 1411, 158),
    10: (1156, 350, 1379, 388),
    11: (1142, 515, 1379, 591),
    12: (1140, 709, 1370, 776),
    14: (1476, 326, 1775, 399),
    15: (1474, 521, 1774, 594),
    16: (1466, 707, 1768, 775),
}
patch11 = None


def tilecap(x, y, w, d, h, mt=beige, edge=strip, idx=0):
    box(x, y, h - 0.14, w + 0.12, d + 0.119, 0.167, mt)
    for j in [-1, 1]:
        box(x + j * (w / 2 - 0.054), y, h, 0.156, d + 0.07, 0.345, edge)
        box(x, y + j * (d / 2 - 0.057), h, w + 0.094, 0.159, 0.345, edge)
    for j in np.arange(-w / 2 + 3.7, w / 2, 3.7):
        box(x + j, y, h + 0.028, 0.055, d - 0.22, 0.016, strip)
    for v in np.arange(-d / 2 + 3.23, d / 2, 3.23):
        box(x, y + v, h + 0.029, w - 0.21, 0.06, 0.017, strip)
    if patch11 and h > 14:
        lx, ly, lw, ld, seq0, ww0, rr0, rf0 = plans[patch11]
        a, b, c, d0 = roofdata[patch11]
        ext0 = 5.624 if patch11 == 4 else 6.514 if patch11 == 14 else 7.23 if ww0[0] else 0
        walltop = [
            (x + uu * (w * 0.5 - 0.136), y + vv1 * (d * 0.5 - 0.133), h + 0.029)
            for uu, vv1 in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        ]
        uv = []
        for u, v, t0 in walltop:
            wx, wy, wz = (inv @ T) @ Vector((u, v, t0))
            tx = max(0, min(1, 0.5 + (wx - lx) / lw))
            ty = max(0, min(1, (wy - ly) / (ld + ext0)))
            uv.append(((a + (c - a) * tx) / 1950, 1 - (d0 - (d0 - b) * ty) / 917))
        build(walltop, [(0, 1, 2, 3)], roofsurvey, uv)
    if idx:
        for j in range(idx):
            u = x + R(-w * 0.43, w * 0.43)
            v = y + R(-d * 0.39, d * 0.39)
            box(u, v, h + 0.025, 0.522, 0.488, 0.206, curb)
            cyl(u, v, h + 0.222, 0.08, 0.337, alu, 9)
            cyl(u, v, h + 0.554, 0.131, 0.064, slate, 10)


def ac(x, y, z):
    box(x, y, z, 0.716, 0.339, 0.493, fr)
    rod((x - 0.102, y - 0.168, z + 0.247), (x - 0.102, y - 0.19, z + 0.247), 0.206, slate, 12)
    for j in [-0.149, -0.084, -0.02, 0.044, 0.108, 0.164]:
        box(x - 0.102, y - 0.195, z + 0.242 + j, 0.395, 0.015, 0.013, alu)
    box(x + 0.218, y - 0.173, z + 0.326, 0.119, 0.021, 0.06, blue)


def area11(n, pt, en, size, col=(1, 0.96, 0.9), dest=None):
    area(n, pt, en, size, col, dest)
    ob = collection.objects[-1]
    ob.visible_glossy = False


# Linked garment meshes use folds along the hanging direction. The upper edge stays on the rod.
samples = {}


def laundry(x, y, z, level):
    global T
    if level == 0 or random.random() < 0.12:
        return
    width = R(1.08, 2.31)
    a = x + R(-0.31, 0.31)
    rod((x - 1.366, y, z), (x + 1.366, y, z), 0.014, alu, 6)
    for u in [-1.275, 1.275]:
        box(x + u, y, z, 0.022, 0.024, 0.355, alu)
    for k in range(random.randint(2, 6)):
        xx = a + R(-width / 2, width / 2)
        yy = y + R(-0.026, 0.026)
        ht = R(0.539, 1.017)
        ww = R(0.298, 0.57)
        clothm = "晾晒 · %02d" % random.randrange(18)
        typ = random.randrange(5)
        phase = R(0, 6)
        tw = R(-0.236, 0.236)
        lo = R(-0.09, 0.09)
        if typ == 4:
            ht *= 1.19
        pts = []
        faces0 = []
        cols = 7
        for j, b in enumerate([0, 0.091, 0.274, 0.407, 0.752, 1.0]):
            for i in range(cols):
                t = i / (cols - 1) - 0.5
                fac = (
                    [0.19, 0.97, 1.29, 1.21, 0.959, 0.962][j]
                    if typ < 3
                    else [0.8, 0.96, 1, 1, 0.95, 0.92][j]
                )
                if typ < 3 and j in [3, 4, 5] and i not in [0, 6]:
                    fac *= 0.91
                side = typ < 3 and i in [0, 6] and j >= 3
                dz = [0, 0.091, 0.274, 0.407, 0.752, 1.0][j] if not side else 0.39 + 0.022 * (j - 3)
                pts.append(
                    (
                        xx + ww * t * fac + lo * dz,
                        yy + tw * t * ww + 0.028 * sin(t * 21 + phase + 0.683 * b) + 0.042 * b * b,
                        z - 0.038 - ht * dz + 0.019 * cos(12 * t + phase) * b,
                    )
                )
                if i and j:
                    if (typ < 3 and j > 3 and i in [1, 6]) or (typ == 4 and j >= 4 and i == 3):
                        continue
                    p = j * cols + i
                    faces0.append((p - cols - 1, p - cols, p, p - 1))
        build(pts, faces0, clothm)
        if typ < 3:
            for a0 in [-1, 1]:
                rod((xx, y, z), (xx + a0 * ww * 0.42, yy, z - 0.127), 0.005, alu, 4)


def curvedpts(w, depth, bow, N=12):
    return [(u * w / 2, -depth - bow * (1 - u * u)) for u in np.linspace(-1, 1, N + 1)]


def curvelip(pp, z, h, d, m):
    poly(pp + [(x, y + d) for x, y in reversed(pp)], z, h, m)


def balcony(w, mode, high=6, full=False):
    arc = mode in ["arc", "small"]
    h = 3.12
    A = w / 2
    lead = 1.421 if arc else 1.63
    bow = 0.836 if arc else 0
    pp = curvedpts(w - 0.114, lead, bow, 14 if arc else 2)
    footpts = [(-A + 0.057, 0.015)] + pp + [(A - 0.057, 0.015)]
    for u in [-A + 0.072, A - 0.072]:
        box(u, -lead * 0.43, 0.11, 0.145, lead * 0.906, high * h + 0.216, wall)
        if arc:
            drip(u, -lead + 0.068, 0.08, h * high + 0.344)
    for u in [-1, 1] if w > 5 else [0]:
        for j in range(high):
            z = 0.312 + j * h
            xx = u * w * 0.25
            win(
                xx + 0.456 * (u or 1),
                -0.018,
                z + 0.79,
                min(w * 0.232, 1.745),
                1.636,
                2,
                windowmt,
                glass11(True),
                0.769,
            )
            box(xx - 0.887 * (u or 1), -0.055, z, 0.902, 0.106, 2.424, choice([jade, strip, windowmt]))
            band(
                xx - 0.887 * (u or 1),
                -0.114,
                z + 0.82,
                0.831,
                1.547,
                1,
                fr,
                glass11(True),
                0.79,
                0.035,
                0.042,
            )
            if full and random.random() < 0.94:
                laundry(xx, -lead + 0.048, z + 2.586, j + 1)
    if w > 5:
        box(0, -lead * 0.428, 0.302, 0.116, lead * 0.931, h * high - 0.08, wall)
    for j in range(high + 1):
        z = 0.303 + h * j
        poly(footpts, z - 0.168, 0.183, bal)
        if j == high:
            curvelip(pp, z, 0.177, 0.135, bal)
            continue
        curvelip(pp, z, 0.214, 0.129, bal)
        curvelip(pp, z + 0.36, 0.614, 0.133, bal)
        curvelip(pp, z + 0.969, 0.035, 0.148, windowmt)
        if j == 0:
            curvelip(pp, z + 0.196, 0.195, 0.118, moss)
            curvelip(pp, 0.026, 0.283, 0.126, moss)
            for (x0, y0), (x1, y1) in zip(pp, pp[1:]):
                for u in np.linspace(0, 1, max(1, round((x1 - x0) / 0.126)), endpoint=False):
                    box(
                        x0 * (1 - u) + x1 * u,
                        y0 * (1 - u) + y1 * u + 0.054,
                        z + 0.996,
                        0.022,
                        0.024,
                        1.966,
                        metal,
                    )
            curvelip(pp, z + 2.61, 0.045, 0.06, metal)
        for v in [-A + 0.081, A - 0.081]:
            box(v, -lead * 0.49, z, 0.14, lead * 0.992, 0.978, bal)
        for t in [-0.62, 0, 0.62]:
            yy = -lead - bow * (1 - t * t)
            box(t * (A - 0.07), yy + 0.042, z + 0.115, 0.13, 0.221, 0.332, alu)
        if j > 0:
            for u in [-A + 0.1, A - 0.1, 0]:
                cyl(u, -lead - bow * (1 - (u / A) ** 2) + 0.073, z + 0.987, 0.022, 0.118, steel, 6)
            curvelip(pp, z + 1.096, 0.036, 0.043, steel)
        if j > 0 and (j + round(w)) % 2 == 1:
            ac(-A + 0.104, -lead - 0.093, z + 0.537)
    for v in [-A + 0.084, A - 0.084]:
        box(v, -lead * 0.459, h * high + 0.216, 0.132, lead * 0.936, 0.232, bal)


def linkunit(label, key, at, fn):
    global T
    assert not verts
    before = T
    if key not in samples:
        T = Matrix.Identity(4)
        fn()
        ob = flush(label)
        samples[key] = (ob.data, ob.location.copy())
    else:
        me, orig = samples[key]
        ob = bpy.data.objects.new(label, me)
        collection.objects.link(ob)
    ob.matrix_world = at @ Matrix.Translation(samples[key][1])
    T = before
    return ob
