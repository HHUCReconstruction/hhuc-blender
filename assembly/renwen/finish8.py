# Repair the old stray sidewalk at the road junction, keeping the manholes and other sidewalk.
group("77 | 若水广场 · 校道、投光灯与铺砖")
T = A
oldpath = s.objects["沥青与路缘 · 铸铁检修井"]
m0 = local @ oldpath.matrix_world
im0 = m0.inverted()
for v0 in list(oldpath.data.vertices)[6392:]:
    pt = m0 @ v0.co
    if pt.x > -18.4:
        if v0.index < 6400:
            pt.x = -18.4
        else:
            pt.z -= 0.356
        v0.co = im0 @ pt
oldpath.data.update()
changed.append(oldpath.name)
p0, t0, col0 = scanned(soil, "park_dirt", 1.267, (0.875, 0.874, 0.844), 0.017, 0.91)
patch = noise(t0, 2.744, -1230, 936, 7)
link(mult(col0, ramp(patch, "655242", "fffaf5", -942, 973, 0.313, 0.69), 0.562, -530, 550), p0.inputs[0])
p0, t0, col0 = scanned(turf, "leafy_grass", 1.724, (0.469, 0.961, 0.253), 0.028, 0.81)
m1 = samplemap("grass_ground", scalevec(t0, (0.242, 0.242, 0.242), -2151, 918), "diff", -1821, 921)
lump = noise(t0, 1.17, -1161, 941, 6)
link(mult(col0, ramp(lump, "87954c", "faffd1", -956, 954, 0.23, 0.812), 0.65, -552, 528), p0.inputs[0])
p0, t0, col0 = scanned(wash, "gravel_embedded_concrete_02", 1.62, (1.15, 1.006, 0.85), 0.009, 0.81)
p0, t0, col0 = scanned(road, "asphalt_02", 3.933, (1.31, 1.316, 1.411), 0.006, 0.864)
g = samplemap("asphalt_06", scalevec(t0, (0.241, 0.241, 0.241), -2281, 968), "diff", -1911, 1160)
q = node("MixRGB", -481, 655)
link(col0, q.inputs[1])
link(intensity(g, (0.508, 0.548, 0.624), -1301, 1193), q.inputs[2])
track = noise(scalevec(t0, (0.178, 1.585, 1), -1850, 1583), 1.35, -1501, 1583, 7)
link(ramp(track, "d8d8d8", "ffffff", -1108, 1531, 0.363, 0.664), q.inputs[0])
grain0 = samplemap(
    "gravel_embedded_concrete_02", scalevec(t0, (0.436, 0.436, 0.436), -1901, 2051), "diff", -1580, 2109
)
link(
    mult(q.outputs[0], intensity(grain0, (3.25, 3.47, 4.24), -1105, 1925), 0.611, -245, 694),
    p0.inputs[0],
)
p0.inputs["Specular IOR Level"].default_value = 0.174
for matkey in cap + ashlar:
    nodes(M[matkey])
    pp = N.get("Principled BSDF")
    tc = node("TexCoord", -2096, 741).outputs["Object"]
    gg = samplemap(
        "gravel_embedded_concrete_02", scalevec(tc, (1.73, 1.73, 1.73), -1655, 818), "diff", -1337, 822
    )
    link(
        mult(
            pp.inputs[0].links[0].from_socket,
            intensity(gg, (2.471, 2.816, 3.334), -827, 893),
            0.64,
            -462,
            879,
        ),
        pp.inputs[0],
    )
    bump(pp, gg, 0.006, 0.631, pp.inputs["Normal"].links[0].from_socket)
# Overhanging greenery and small leaves at the waterline, individual stems in the bare areas.
group("78 | 若水广场 · 溪岸植被与行道树")
for i in range(73):
    x = R(-5.981, 5.37)
    y = 7.521 + 0.37 * sin(x * 1.066 + 0.2) + 0.165 * cos(x * 2.45 + 0.73) + R(0.067, 0.64)
    ht = R(0.421, 0.963)
    putmesh(
        "水畔 · 碧叶灌木",
        choice(thicket),
        x,
        y,
        terrain_z(x, y) + ht * 0.424,
        ht * R(0.683, 1.123),
        ht * 0.784,
        ht,
        R(0, tau),
        R(-0.382, 0.487),
        R(-0.432, 0.53),
    )
for i in range(157):
    x = R(-9.12, 9.22)
    y = R(2.54, 7.72)
    if abs(y - path_y(x)) < 0.49 * path_w(x) or falloff(x, y) < 0.63:
        continue
    ht = R(0.041, 0.14)
    putmesh(
        "草皮 · 低矮阔叶",
        choice(thicket),
        x,
        y,
        terrain_z(x, y) + ht * 0.4,
        ht * 1.316,
        ht * 1.134,
        ht,
        R(0, tau),
        R(-0.31, 0.4),
    )
for i in range(87):
    x = R(-5.374, 5.374)
    y = R(0.145, 2.265)
    h = R(0.021, 0.067)
    putmesh(
        "种植土 · 零散地被",
        choice(thicket),
        x,
        y,
        lip(y) - 0.037 + 0.454 * h,
        h * 1.35,
        h * 1.22,
        h,
        R(0, tau),
    )
T = A
