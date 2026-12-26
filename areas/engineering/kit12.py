component("engineering_palette")
for na, lo, hi, ro, frq, bu, mt in [
    (pl, "b8ad9a", "eee5d3", 0.82, 1.14, 0.0015, 0),
    (base12, "696867", "a8a6a0", 0.81, 2.1, 0.001, 0),
    (iv, "bba78e", "ecdcc8", 0.59, 4, 0.001, 0),
    (eave, "212122", "39383a", 0.91, 0.86, 0.0017, 0),
    (steelblue, "0375b6", "3196c9", 0.47, 2.04, 0.0008, 0.27),
    (oldblue, "3e81a3", "80bbcf", 0.63, 1.8, 0.0012, 0.21),
    (joint, "363434", "4b4944", 0.68, 0.88, 0.0007, 0.07),
    (pav, "827c72", "bab3a5", 0.87, 0.49, 0.003, 0),
    (warm, "c2beb6", "f4efe8", 0.83, 1.54, 0.0008, 0),
    (zinc, "7e7e79", "dedcd2", 0.31, 7, 0.0004, 0.62),
    (enam, "10224c", "22457a", 0.21, 29, 0.00023, 0.33),
    (rub, "121213", "272727", 0.84, 2, 0.0006, 0),
    (och, "a67626", "e5be54", 0.73, 14, 0.001, 0),
    (strips, "bfb9aa", "ece6db", 0.76, 4, 0.001, 0),
]:
    p = shade(na, lo, hi, ro, frq, bu, mt)
    if na in (pl, base12, warm, iv, pav):
        dif = p.inputs[0].links[0].from_socket
        v = node("TexCoord", -1761, -799).outputs["Object"]
        sc = node("VectorMath", -1511, -701)
        sc.operation = "MULTIPLY"
        link(v, sc.inputs[0])
        sc.inputs[1].default_value = (3.52, 3.52, 0.34) if na != pav else (0.19, 0.19, 0.19)
        ff = noise(sc.outputs[0], 1.7, -1345, -725, 5)
        marks = ramp(ff, "564431", "ffffff", -991, -768, 0.264, 0.51)
        link(mult(dif, marks, 0.37 if na in (base12, pav) else 0.22, -391, -704), p.inputs[0])
    if na == enam:
        p.inputs["Coat Weight"].default_value = 0.55
tile("工训 · 老面砖", "c6c5bf", "e5e1d7", "8d8c88", 0.223, 0.079, 0.0029)
tile("工训 · 吊顶", "bfbdb4", "e3e1da", "585653", 0.607, 0.607, 0.005)
tile("工训 · 旧屋顶", "968878", "c0b4a4", "675e52", 0.58, 0.58, 0.006)
tile("工训 · 地砖", "b1a390", "cbbda8", "716653", 0.601, 0.601, 0.002)
for nm in [
    "left12",
    "right12",
    "drip12",
    "drip13",
    "post12",
    "blinds12",
    "intro12",
    "plan12",
    "work12",
    "show12",
    "badge12",
    "medals12",
    "bin12",
]:
    photo(
        "工训实拍 · " + nm,
        nm,
        0.013
        if nm in ["blinds12", "drip12", "drip13"]
        else (0.38 if nm in ["medals12", "left12", "right12"] else 0.113),
    )
    pm = N.get("Principled BSDF")
    if nm in ("left12", "right12"):
        pm.inputs["Metallic"].default_value = 0.39
        pm.inputs["Roughness"].default_value = 0.354
    if nm in ["drip12", "drip13"]:
        orig0 = pm.inputs[0].links[0].from_socket
        hsc = node("HueSaturation", -278, 280)
        hsc.inputs[1].default_value = 0.49
        hsc.inputs[2].default_value = 0.855
        link(orig0, hsc.inputs["Color"])
        link(hsc.outputs[0], pm.inputs[0])


run_part("teaching")
glazing(pane12, "f3f7fa", .028, .057)
mat(cloth12, "d1cec0", .88)
mat(tread12, "b0aba1", .75)
mat(floor12, "b3ab9c", .44)


def pic(x, y, z, w, h, n):
    plane(x, y, z, w, h, "工训实拍 · " + n)


def pier_plaque12(x, wall, artwork):
    """A single printed face with narrow folded metal returns against the pier."""
    front = wall - .012
    half_width, bottom, top = .185, 1.037, 3.776
    fold = .0015

    def rim(y, inset):
        w = half_width - inset
        return [(x-w, y, bottom+inset), (x+w, y, bottom+inset),
                (x+w, y, top-inset), (x-w, y, top-inset)]

    # Leave the middle open behind the lettering. No second face to shimmer at a distance.
    rings = rim(front, fold) + rim(front + fold, 0) + rim(wall, 0)
    quads = []
    for start in (0, 4):
        for i in range(4):
            a, b = start + i, start + (i + 1) % 4
            quads.append((a, a+4, b+4, b))
    build(rings, quads, zinc)
    pic(x, front, bottom+fold, 2*(half_width-fold), top-bottom-2*fold, artwork)
    for dx in (-.148, .148):
        for z in (bottom+.038, top-.038):
            rod((x+dx, front, z), (x+dx, front-.002, z), .006, zinc, 12, .0045)


def surface12(x, y, z, w, h, n, rim=0.017, depth=0.036):
    box(x, y - depth * 0.5, z, w + rim, h * 0 + depth, h + rim * 0.5, zinc)
    pic(x, y - depth - 0.001, z + 0.004, w, h - 0.007, n)


def w12(x, y, z, w, h, n=3, m=zinc, glass=None, bar=False, split=0.745):
    box(x, y - 0.011, z - 0.04, w + 0.113, 0.029, h + 0.085, joint)
    band(
        x,
        y - 0.039,
        z,
        w,
        h,
        n,
        m,
        glass or "公寓窗影" + str(choice([0, 1, 2, 3, 3, 4, 5, 5, 6, 9])),
        split,
        0.076,
        0.043,
    )
    box(x, y - 0.089, z - 0.068, w + 0.163, 0.23, 0.073, cloud)
    if bar:
        for u in np.arange(x - w / 2 + 0.04, x + w / 2, 0.129):
            box(u, y - 0.125, z, 0.016, 0.024, h, metal)
        for zz in [0.192, h * 0.68, h - 0.109]:
            box(x, y - 0.128, z + zz, w, 0.029, 0.027, metal)


component("slabs")


def grille12(x, y, z, w, h, m):
    box(x, y, z, w, 0.073, h, joint)
    for dz in np.arange(0.025, h, 0.073):
        box(x, y - 0.047, z + dz, w - 0.021, 0.052, 0.041, m)


def glassleaf(x, y, z, w, h, angle, hinge, nominal=True):
    global T
    tm = T
    T = tm @ pose(x, y, z, angle)
    u = hinge * w * 0.5
    plane(u, 0, 0, w, h, clear9)
    box(u, 0, 0.984, w, 0.017, 0.084, "海苑 · 湖蓝字")
    for v in [-1, 1]:
        for k in [0.753, 1.479]:
            rod((hinge * (w - 0.112), 0, k), (hinge * (w - 0.112), v * 0.097, k), 0.013, steel)
        cyl(hinge * (w - 0.112), v * 0.097, 0.658, 0.015, 0.923, steel, 10)
    T = tm


def entry12(x, y, z, w, h, opened=True, sidelight_band_z=None):
    global T
    a = w * 0.5
    if sidelight_band_z is None:
        sidelight_band_z = z + .984
    for u in [-a, a]:
        box(x + u, y, z, 0.069, 0.155, h, zinc)
    for v in [0, h - 0.067, 2.181]:
        box(x, y, z + v, w, 0.142, 0.081, zinc)
    box(x, y, z + 2.262, w, 0.018, h - 2.31, clear9)
    for k in [-1, 1]:
        width = a - 0.882
        xx = x + k * (0.882 + width * 0.5)
        box(xx, y, z + 0.07, width, 0.019, 2.111, clear9)
        box(xx, y, sidelight_band_z, width, 0.029, 0.084, "海苑 · 湖蓝字")
        glassleaf(x + k * 0.882, y, z + 0.039, 0.876, 2.138, -k * 1.445 if opened else 0, -k)


def patch(x, y, z, w, h, m, axis=0):
    box(x, y, z, w, 0.018, h, m)


def vents12(x, y, z):
    box(x, y, z, 0.759, 0.339, 0.549, cloud)
    rod((x - 0.086, y - 0.168, z + 0.27), (x - 0.086, y - 0.181, z + 0.27), 0.222, slate, 16)
    for k in range(6):
        box(x - 0.088, y - 0.189, z + 0.076 + k * 0.077, 0.383, 0.021, 0.021, alu)
    box(x + 0.228, y - 0.172, z + 0.377, 0.138, 0.012, 0.048, blue)


def pipe12(x, y, z, h):
    cyl(x, y, z, 0.054, h, metal, 12)
    for dz in np.arange(0.49, h, 2.42):
        cyl(x, y, z + dz, 0.071, 0.044, zinc, 10)
