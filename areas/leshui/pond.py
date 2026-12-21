group("161 | 三处水面 · 驳岸、睡莲与小桥")
water14 = "滨水 · 天光倒影与双向细波"
p = mat(water14, "30463b", 0.091, 0.156)
p.inputs["IOR"].default_value = 1.336
p.inputs["Coat Weight"].default_value = 0.247
p.inputs["Coat Roughness"].default_value = 0.064
tex = node("TexCoord", -1513, 160).outputs["Object"]
fq = node("VectorMath", -1307, -58)
fq.operation = "MULTIPLY"
fq.inputs[1].default_value = (1.4, 4.1, 1)
link(tex, fq.inputs[0])
f0 = noise(fq.outputs[0], 1.79, -1111, -93, 3)
f1 = noise(tex, 0.31, -1128, 410, 4)
link(ramp(f1, "182c24", "455242", -640, 368), p.inputs[0])
n0 = bump(p, f0, 0.017, 0.317)
bump(p, noise(tex, 28.6, -984, -432, 2), 0.0022, 0.16, n0)
lilies = [
    living("水面 · 睡莲叶 %d" % i, b, e, e, 0.17, 0.43)
    for i, (b, e) in enumerate(
        [
            ("254525", "67853e"),
            ("394e1f", "7d9638"),
            ("455e2d", "9d9e42"),
            ("3e4621", "646932"),
            ("4f3021", "83573a"),
        ]
    )
]
reed14 = []
waterleaf = []
wateritems = []
reeditems = []
for h in range(7):
    mm = Mesh13()
    mt = choice(lilies)
    rr = R(0.074, 0.151)
    nn = 22
    for j in range(nn):
        a = 0.143 + (tau - 0.286) * j / nn
        b = 0.143 + (tau - 0.286) * (j + 1) / nn

        def lp(t, r):
            return (
                cos(t) * rr * 1.124 * r,
                sin(t) * rr * r,
                rr * r**2 * (0.044 + 0.038 * sin(t * 4) + 0.016 * cos(t * 7)),
            )

        mm.polygon([(0, 0, -0.003), lp(a, 1), lp(b, 1)], mt)
        if j % 2 == 0:
            mm.tube(
                [vv(0, 0, -0.002), Vector(lp(a, 0.71)) + up * 0.001], [0.00114, 0.00025], lilies[2], 3
            )
    waterleaf.append(mm)
    mm = Mesh13()
    for j in range(21):
        a = R(0, tau)
        r = R(0.005, 0.106)
        p = xy(a, r, 0)
        l = R(0.21, 0.68)
        w = R(0.005, 0.018)
        d = xy(a + pi / 2, w)
        u = xy(a, R(0.065, 0.26))
        pts = []
        for t in [0, 0.36, 0.72, 1.0]:
            o = p + up * l * (t - 0.367 * t**3) + u * t * t
            pts.extend([o - d * (1 - t * t), o + d * (1 - t * t)])
        mm.fill(pts, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], choice(verts14))
    reed14.append(mm)
for kk, cont in enumerate(islands):
    mm = Mesh13()
    zt = 0.139
    poly(cont, 0.076, 0.063, water14)
    flush(["为学楼西 · 镜水", "乐水园 · 东西相连的池塘", "海苑 · 狭长河塘"][kk])
    ar = np.asarray(cont)
    nn = strip14(ar)
    ar2 = ar + 0.403 * nn
    ar3 = ar + 0.935 * nn
    if sum(x * v - y * u for (x, y), (u, v) in zip(cont, cont[1:] + cont[:1])) > 0:
        nn *= -1
    for j, (x, y) in enumerate(ar):
        k = (j + 1) % len(ar)
        a = ar[j]
        b = ar[k]
        n = nn[j]
        m = nn[k]
        w0 = 0.26 + 0.045 * sin(j * 0.113) + 0.024 * cos(j * 0.32)
        for c, d, z1, z2, mt in [
            (-0.035, 0.162, 0.124, w0, rocks[2]),
            (0.162, 0.48, w0, 0.236, turf14),
            (0.48, 1.33, 0.236, 0.107, turf14),
        ]:
            build(
                [(*(a + n * c), z1), (*(a + n * d), z2), (*(b + m * d), z2), (*(b + m * c), z1)],
                [(0, 1, 2, 3)],
                mt,
            )
        rock14(
            mm,
            x + n[0] * 0.049,
            y + n[1] * 0.049,
            0.079,
            R(0.186, 0.407),
            R(0.178, 0.412),
            R(0.174, 0.454) if not kk else R(0.125, 0.285),
        )
        if j % 6 == 0 and R(0, 1) < 0.59:
            rock14(
                mm, x + n[0] * 0.25, y + n[1] * 0.25, 0.119, R(0.34, 0.81), R(0.28, 0.7), R(0.275, 0.802)
            )
        if sin(j * 0.173) + cos(j * 0.136) > 0.097:
            for p0 in range(randint(2, 6)):
                xx, yy = a + n * R(0.15, 0.788) + np.array([R(-0.27, 0.27), R(-0.27, 0.27)])
                f = R(0.61, 1.37)
                reeditems.append(((xx, yy, 0.178), (0, 0, R(0, tau)), (f, f, f), randint(0, 6)))
        if sin(j * 0.077 + kk) + cos(j * 0.237) > 0.48:
            for u in range(16 if kk != 1 else 6):
                xx, yy = (
                    a - n * R(0.3, 4.64 if kk != 1 else 2.162) + np.array([R(-0.5, 0.5), R(-0.5, 0.5)])
                )
                if inside14(xx, yy, basins[kk]):
                    f = R(0.68, 1.236)
                    wateritems.append(
                        (
                            (xx, yy, 0.145 + R(0.0, 0.009)),
                            (R(-0.023, 0.023), R(-0.029, 0.029), R(0, tau)),
                            (f, f, f),
                            randint(0, 6),
                        )
                    )
    flush("水缘 · 湿土坡岸 %d" % kk)
    ob14 = finish14(mm, "水缘 · 错砌天然块石 %d" % kk, False)
    roundo(ob14, 0.019, 2)

    def onbridge(x, y):
        return abs(x + 116.675) < 1.54 and 9 < y < 27 or abs(x - 263.54) < 1.392 and 82 < y < 94

    bm = bmesh.new()
    bm.from_mesh(ob14.data)
    todrop = {v for v in bm.verts if onbridge(*v.co.xy)}
    for _ in range(13):
        todrop.update(e.other_vert(v) for v in list(todrop) for e in v.link_edges)
    bmesh.ops.delete(bm, geom=list(todrop), context="VERTS")
    bm.to_mesh(ob14.data)
    bm.free()
reeditems = [it for it in reeditems if not onbridge(*it[0][:2])]
grow14("水岸 · 菖蒲和长叶水草", reed14, reeditems)
grow14("水岸 · 缺刻和叶脉睡莲", waterleaf, wateritems)
# Stone crossing detailed as a very low rise slab bridge with edging and intermediate piers
for j in range(34):
    y = 10.06 + 0.479 * j
    z = 0.168 + 0.396 * sin(pi * j / 33)
    box(-116.675, y, z - 0.176, 1.665, 0.481, 0.16, gran2)
    box(-116.675, y, z - 0.023, 1.688, 0.473, 0.056, gran)
    for u in [-1, 1]:
        box(-116.675 + u * 0.811, y, z, 0.119, 0.478, 0.113, gran)
for y in [12.75, 16.44, 20.68, 24.06]:
    for u in [-1, 1]:
        cyl(
            -116.675 + u * 0.673, y, 0.06, 0.146, 0.019 + 0.39 * sin(pi * (y - 10.06) / 15.81), gran2, 12
        )
flush("西园 · 池腰石桥和压边", 0.005)
# Small footbridge over narrowed throat, reference IMG_0246
for j in range(27):
    y = 83.27 + j * 0.34
    z = 0.179 + 0.262 * sin(pi * j / 26)
    box(263.54, y, z - 0.127, 1.534, 0.341, 0.145, gran2)
    for u in range(7):
        box(263.54 + (u - 3) * 0.214, y, z, 0.21, 0.336, 0.048, choice(bricks))
    for u in [-1, 1]:
        box(263.54 + u * 0.767, y, z - 0.04, 0.086, 0.341, 0.118, gran)
for y in [85.28, 88.39, 90.4]:
    for u in [-1, 1]:
        cyl(263.54 + u * 0.592, y, 0.06, 0.132, 0.021 + 0.252 * sin(pi * (y - 83.3) / 8.83), gran2, 12)
flush("乐水园 · 池腰砖面小桥", 0.003)
pavePoints = list(pavePoints)
walk14([(263.54, 83.15), (263.58, 81.62), (264.01, 79.47)], 1.327)
walk14([(263.54, 92.09), (264.78, 95.15), (269.32, 98.31)], 1.329)
flush("乐水园 · 两端桥引道")
pavePoints = np.array(pavePoints)
