# Six different irregular mossy stones, plates and locally weathered standing stones.
stones8 = getmesh("rock_moss_set_01", lambda n: True)
flats8 = getmesh("rock_09", lambda n: n.endswith("LOD1"))
thicket = getmesh("shrub_04", lambda n: n.endswith("LOD1"))


def stone_look(orig, label, scale8, saturation):
    mt = orig.copy()
    mt.name = label
    nodes(mt)
    pr = N.get("Principled BSDF") or next(o for o in N if o.type == "BSDF_PRINCIPLED")
    v = pr.inputs[0].links[0].from_socket
    hs = node("HueSaturation", -446, 529)
    hs.inputs["Saturation"].default_value = saturation
    link(v, hs.inputs["Color"])
    c = intensity(hs.outputs[0], scale8, -215, 522)
    # Capillary dark zone just above the waterline, in world metres.
    pos = node("NewGeometry", -954, -890).outputs["Position"]
    sep = node("SeparateXYZ", -671, -966)
    link(pos, sep.inputs[0])
    m = ramp(sep.outputs[2], "757264", "fffefa", -448, -794, 0.121, 0.228)
    link(mult(c, m, 0.932, -72, 658), pr.inputs[0])
    return mt


coats = []
for i, src8 in enumerate([stones8[0], flats8[0]]):
    for f in [1.12, 2.13, 3.78] if not i else [1.64, 2.5, 3.3]:
        coats.append(
            stone_look(
                src8.materials[0], "太湖石 · 水痕 " + str(len(coats)), (f * 0.94, f * 0.967, f), 0.39
            )
        )


def shore(label, x, y, z, w, d, h, a, j=0, flat=False, rx=0, ry=0, ix=None):
    me = choice(flats8 if flat else stones8) if ix is None else stones8[ix]
    ob = putmesh(label, me, x, y, z, w, d, h, a, rx, ry)
    ob.material_slots[0].link = "OBJECT"
    ob.material_slots[0].material = coats[j + 3 * int(flat)]
    return ob


# Long scarp in the shade, broken stepping stones and interrupted white outcrops at the near bank.
for i in range(39):
    t = R(0.132, 3.27)
    x, y = pool_edge(t)
    w = R(0.31, 1.251)
    d = R(0.398, 0.81)
    h = R(0.34, 0.869)
    shore(
        "池后 · 压岸青石",
        x,
        y - 0.061,
        0.041,
        w,
        d,
        h,
        R(-0.56, 0.45),
        choice([0, 0, 1]),
        i % 3 == 0,
        R(-0.32, 0.31),
        R(-0.19, 0.17),
    )
for x, y, w, d, h, angle in [
    (-4.96, 5.448, 1.197, 0.52, 0.248, -0.19),
    (-4.34, 5.22, 0.482, 0.614, 0.399, 0.137),
    (-3.46, 5.189, 0.918, 0.442, 0.292, -0.068),
    (-2.82, 5.043, 0.343, 0.381, 0.277, 0.3),
    (-1.41, 5.222, 1.399, 0.411, 0.161, -0.112),
    (-0.654, 5.356, 0.619, 0.38, 0.259, 0.484),
    (-0.373, 5.727, 0.736, 0.391, 0.251, 0.22),
    (0.348, 5.982, 1.034, 0.328, 0.231, 0.156),
    (1.371, 5.711, 0.886, 0.422, 0.221, -0.35),
    (2.088, 5.405, 0.812, 0.46, 0.13, 0.33),
    (3.524, 5.661, 0.624, 0.402, 0.215, 0.04),
    (4.19, 5.718, 0.72, 0.471, 0.331, 0.76),
    (4.58, 6.358, 0.67, 0.629, 0.19, 1.2),
]:
    shore(
        "水线 · 薄石护脚",
        x,
        y,
        0.002,
        w,
        d,
        h,
        angle,
        choice([1, 2, 2]),
        False,
        R(-0.13, 0.17),
        R(-0.24, 0.18),
    )
    for j in range(random.randint(1, 4)):
        w0 = w * R(0.16, 0.57)
        h0 = h * R(0.34, 0.98)
        shore(
            "岸边 · 斜生碎石",
            x + R(-w * 0.5, w * 0.5),
            y + R(-0.13, 0.213),
            0.011,
            w0,
            R(0.146, 0.362),
            h0,
            R(-0.45, 0.78),
            choice([0, 1, 1, 2]),
            j % 3 == 1,
            R(-0.22, 0.41),
            R(-0.21, 0.18),
        )
for x, y, r, h, ang in [
    (-0.48, 6.201, 0.648, 0.169, -0.323),
    (-1.122, 6.505, 0.558, 0.147, 0.119),
    (-1.913, 6.727, 0.802, 0.165, -0.187),
    (0.639, 6.88, 0.803, 0.139, 0.237),
]:
    shore("水中 · 露出水面的矮石", x, y, -0.028, r, 0.661 * r, h, ang, 1, True)
for x, y, h, w, r in [
    (-3.09, 7.59, 1.821, 0.957, 0.152),
    (-3.98, 7.466, 1.135, 0.814, 0.032),
    (-1.911, 7.98, 0.798, 1.265, -0.45),
    (1.568, 8.371, 1.916, 1.387, 0.18),
    (2.702, 8.153, 1.271, 1.011, 0.192),
    (3.499, 8.034, 0.877, 0.812, -0.27),
    (-5.312, 6.823, 0.941, 0.81, 0.21),
]:
    shore("石壁 · 纵裂立石", x, y, h * 0.347, w, 0.769 * w, h * 1.26, R(-0.44, 0.33), 0, False, 0.083, r)
    for j in range(5):
        k = R(0.247, 0.723)
        a = R(0, tau)
        ht = h * k
        shore(
            "石壁 · 错落次峰",
            x + 0.427 * w * cos(a),
            y + 0.393 * w * sin(a),
            0.31 * ht,
            w * R(0.23, 0.59),
            0.5 * w,
            1.221 * ht,
            a,
            choice([0, 0, 1]),
            False,
            R(-0.32, 0.33),
            r,
        )
# Split, pale standing rock at the path bend. No continuous border of identical stones.
for n, (x, y, z, w, d, h, a, t, ix) in enumerate(
    [
        (2.911, 5.417, 0.347, 0.504, 0.624, 1.011, -0.143, 0.328, 2),
        (2.731, 5.352, 0.247, 0.242, 0.42, 0.717, 0.212, -0.19, 5),
        (3.228, 5.291, 0.134, 0.369, 0.436, 0.514, 0.135, -0.07, 3),
        (3.052, 5.209, 0.048, 0.541, 0.337, 0.232, 0.61, 0.05, 0),
        (3.273, 5.44, 0.339, 0.211, 0.235, 0.766, -0.43, -0.22, 1),
        (2.867, 5.312, 0.663, 0.52, 0.433, 0.267, 0.914, 0.438, 1),
        (3.02, 5.47, 0.834, 0.174, 0.228, 0.464, -0.23, 0.399, 2),
    ]
):
    shore("近岸孤峰 · 竖向纹理", x, y, z, w, d, h, a, 2, False, 0.05, t, ix)
for i in range(28):
    x = R(-4.5, 4.4)
    y = 6.688 - 0.37 * 0 + 0.37 * sin(x * 1.066 + 0.2) + 0.165 * cos(x * 2.45 + 0.73) - 1.265
    if i % 4:
        y += R(-0.11, 0.143)
    shore(
        "临水 · 石缝小岩块",
        x,
        y,
        0.001,
        R(0.136, 0.446),
        R(0.159, 0.32),
        R(0.09, 0.247),
        R(-0.37, 0.39),
        choice([0, 1, 2]),
        True,
    )
