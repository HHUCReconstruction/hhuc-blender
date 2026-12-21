T = EE
random.seed(18545)
group("191 | 东门 · 两级叠水、弧形池岸与警务室")
srcE = "正面 p545、校门外斜视 p662、地址牌 p722，校内 p528 和早期喷水照 p514。以停喷时期为主。"
for nm in [
    "东门 · 右侧分层水幕墙与停喷水池",
    "东门 · 校内侧联勤警务室与铁窗",
    "东门 · 警务室门口、防护栏和水池侧牌",
]:
    remove18(nm)
for st in ["street18", "police18", "notice18", "trace18"]:
    photo("东门 · " + st, st, 0.122)
# Keep the drive, drains and street fixtures. The two erroneous repeated blue plates and the flush box are removed.
component("east_gate/gate_drainage")
component("east_gate/gate_guardrail")
flush("东门 · 警务室门前矮护栏和既有路口排水", 0.002)
ss18 = gr("东门 · 叠水阴槽", "343431", "726e5e", 4.172, 0.864, 0.0041)
brown18 = gr("东门 · 水垢与锈迹", "584937", "88705b", 9.571, 0.818, 0.0033)
eCap = gr("东门 · 湿磨沿石", "635e55", "a89c89", 16.473, 0.46, 0.00114)
eSteel = gr("东门 · 亚光旧铜皮", "655743", "c9b18b", 12.673, 0.36, 0.0007, 0.659)
newma = gr("东门 · 棕红色侧翼", "522c29", "895752", 35.721, 0.469, 0.00108)
moss18 = gr("东门 · 池角苔藓", "222418", "54552b", 42, 0.914, 0.00218)
wallm = []
for i, (c, d) in enumerate(
    [
        ("767267", "b7b3a6"),
        ("77766e", "c4bfb4"),
        ("78776b", "a7a698"),
        ("80766b", "bfb3a4"),
        ("787369", "aea99c"),
        ("706d67", "aaa9a4"),
        ("727370", "a9a7a1"),
        ("7b7c75", "b8b6ac"),
        ("736c5e", "a29781"),
        ("5b584d", "928d79"),
    ]
):
    n = "东门 · 粗面花岗石 %02d" % i
    wallm.append(n)
    p = mat(n, c, 0.803)
    u = node("TexCoord", -1780, 0).outputs["Object"]
    v = node("VectorMath", -1577, 486)
    v.operation = "MULTIPLY"
    v.inputs[1].default_value = (6.832, 5.619, 0.713)
    link(u, v.inputs[0])
    wet = noise(v.outputs[0], 1.46, -1276, 610, 5)
    macro = noise(u, 5.871, -1295, 282, 4)
    micro = noise(u, 79.731, -1295, -324, 4)
    albedo = ramp(macro, c, d, -857, 220, 0.151, 0.831)
    fine = ramp(micro, "7c7a71", "ffffff", -874, -151, 0.26, 0.725)
    staine = ramp(wet, "524b39", "ffffff", -878, 580, 0.297, 0.639)
    q = mult(mult(albedo, fine, 0.479, -583, 118), staine, 0.627, -309, 293)
    # Older limestone and iron deposits follow the same vertical flow across adjoining blocks.
    d1 = node("VectorMath", -1570, 915)
    d1.operation = "MULTIPLY"
    d1.inputs[1].default_value = (2.28, 2.45, 0.734)
    link(u, d1.inputs[0])
    deposit = noise(d1.outputs[0], 1.089, -1270, 950, 5)
    bd = ramp(deposit, "554338", "f5f5f0", -855, 940, 0.278, 0.533)
    bd.node.color_ramp.elements.new(0.383).color = rgb("9c9e8a")
    link(mult(q, bd, 0.750, -126, 536), p.inputs[0])
    bn = bump(p, macro, 0.017, 0.74)
    bump(p, micro, 0.0061, 0.73, bn)


def rough18(a, b, z0, z1, y, matname, amount=1):
    # Small uneven spalls at the dressed edges and shallow chisel facets in the stone surface.
    nx = max(6, round((b - a) * 36))
    nz = max(6, round((z1 - z0) * 37))
    pts = []
    ff = []
    amp = R(0.78, 1.23) * amount
    phase = R(0, 6.28)
    for j in range(nz + 1):
        for i in range(nx + 1):
            x = a + (b - a) * i / nx
            z = z0 + (z1 - z0) * j / nz
            dx = min(i, nx - i)
            dz = min(j, nz - j)
            e = min(dx, dz)
            if dx:
                x += R(-0.009, 0.009)
            else:
                x += R(-0.0026, 0.0026)
            if dz:
                z += R(-0.012, 0.012)
            else:
                z += R(-0.003, 0.003)
            py = y + amp * (
                0.0062 * sin(8.4 * x + phase) * cos(12.24 * z + phase)
                + 0.0028 * sin(x * 17.17 + z * 13.11)
                + R(-0.0045, 0.0055)
                + (0.013 * R(0.19, 1.375) if e == 0 else 0)
            )
            pts.append((x, py, z))
            idx = j * (nx + 1) + i
            if i < nx and j < nz:
                a0, b0, c0, d0 = idx, idx + 1, idx + nx + 2, idx + nx + 1
                ff.extend([(a0, b0, c0), (a0, c0, d0)] if (i + j) % 2 else [(a0, b0, d0), (b0, c0, d0)])
    boundary = (
        list(range(nx))
        + [j * (nx + 1) + nx for j in range(nz)]
        + [nz * (nx + 1) + i for i in range(nx, 0, -1)]
        + [j * (nx + 1) for j in range(nz, 0, -1)]
    )
    n = len(pts)
    k = len(boundary)
    for j, o in enumerate(boundary):
        x, q, z = pts[o]
        pts.append((x, y + 0.083, z))
        ff.append((o, n + j, n + (j + 1) % k, boundary[(j + 1) % k]))
    ff.append(tuple(range(n, n + k))[::-1])
    build(pts, ff, matname)


left, right = 4.898, 18.273
a, b = 7.246, 15.946
edge = 0.618
lo, hi = a + edge, b - edge
ztop = 4.391
zk = 2.687
bottom = 0.845
# Full-depth backing, the second stepped backing and continuous dark bed below individual blocks.
box((a + b) / 2, 0.68, 0.112, b - a, 1.015, ztop - 0.136, ss18)
box((lo + hi) / 2, 0.149, bottom, hi - lo, 0.308, zk - bottom, ss18)
for k, (p0, p1) in enumerate([(left, a), (b, right)]):
    x = (p0 + p1) / 2
    w = p1 - p0
    box(x, 0.577, 0.063, w, 1.251, ztop - 0.063, mah2)
    for row in range(5):
        z = 0.846 + 0.709 * row
        box(x, -0.073, z, w - 0.025, 0.079, 0.705, newma)
    for j in range(2):
        x = p0 + w * (j + 0.5) / 2
        for bx0 in range(2):
            for q0 in range(2):
                box(
                    x + (bx0 - 0.5) * w / 4,
                    -0.024,
                    0.064 + q0 * 0.389,
                    w / 4 - 0.011,
                    0.382,
                    0.382,
                    wallm[9],
                )
    box((p0 + p1) / 2, -0.189, 0.801, w, 0.383, 0.068, eCap)
    box((p0 + p1) / 2, 0.477, ztop, w + 0.028, 1.383, 0.048, eSteel)
    for xx in [p0 + 0.013, p1 - 0.013]:
        box(xx, -0.136, 0.822, 0.037, 0.061, 3.608, eSteel)
    for j in range(4):
        yy = 0.033 + j * 0.327
        box(p0 + 0.005 if not k else p1 - 0.005, yy, 0.124, 0.041, 0.323, 4.199, mah)
box((a + b) / 2, 0.472, 4.287, b - a, 1.363, 0.095, eCap)
box((lo + hi) / 2, 0.042, 4.046, hi - lo, 0.469, 0.252, wallm[2])
box((lo + hi) / 2, 0.026, 4.012, hi - lo, 0.446, 0.045, ss18)
savepart("东门 · 两翼红石、上层后壁与下层台身", srcE, 0.0046)
# Three complete courses and a partial strip are visible above the tray in the front close-up.
for k, (low, high, y, rows, fac) in enumerate(
    [(0.866, 2.587, -0.063, 5, 0.93), (2.739, 4.003, 0.092, 4, 0.63)]
):
    for j in range(rows):
        h = (high - low) / rows
        z = low + h * j
        if k:
            seams = [2.739, 2.943, 3.297, 3.654, 4.003]
            z = seams[j]
            h = seams[j + 1] - z
        n = 11 if k == 0 else 10
        step = (hi - lo) / n
        for i in range(n + 1):
            x = lo + (i - (0.5 if j % 2 else 0)) * step
            u = max(x, lo)
            v = min(x + step, hi)
            if v - u < 0.081:
                continue
            m = choice(wallm[0:8] if k else [wallm[j] for j in (2, 5, 6, 7, 6, 5, 4, 6)])
            if j == 0 and not k:
                m = choice(wallm[4:8])
            rough18(u + 0.006, v - 0.006, z + 0.005, z + h - 0.005, y + R(-0.012, 0.009), m, fac)
for sideA in [a, b - edge]:
    box(sideA + edge * 0.5, -0.013, 0.171, edge, 0.474, 4.16, ss18)
    for j in range(10):
        z = 0.848 + j * 0.355
        rough18(
            sideA + 0.006,
            sideA + edge - 0.006,
            z + 0.006,
            z + 0.349,
            -0.288 + R(-0.008, 0.008),
            choice(wallm[:8]),
            1.072,
        )
    box(sideA + edge * 0.5, -0.054, 4.383, edge + 0.032, 0.659, 0.062, eCap)
    for k in range(10):
        box(sideA + edge * 0.5, -0.045, 0.862 + k * 0.353, edge - 0.006, 0.396, 0.343, wallm[k % 8])
ow = savepart("东门 · 上下错缝毛石和两侧凸出石垛", srcE, 0)
ow["上层石面 Y"] = 0.092
ow["下层石面 Y"] = -0.063
ow["中间挑沿标高"] = zk
# Recessed water outlet and lip, an open continuous trough across the change in level.
cx = (lo + hi) / 2
cw = hi - lo
box(cx, -0.015, 2.594, cw, 0.451, 0.076, eCap)
box(cx, -0.288, 2.637, cw, 0.058, 0.097, ss18)
box(cx, -0.079, 2.663, cw, 0.343, 0.018, ss18)
box(cx, 0.009, 2.713, cw, 0.336, 0.033, slate)
for zz, yy in [(2.701, -0.291), (4.012, -0.201), (0.873, -0.302)]:
    for j in range(9):
        st = cw / 9
        x = lo + (j + 0.5) * st
        box(x, yy, zz - 0.031, st - 0.008, 0.093, 0.051, gm)
        box(x, yy - 0.047, zz - 0.021, st - 0.019, 0.013, 0.018, burn)
        for k in [-1, 1]:
            box(x + k * (st * 0.361), yy + 0.03, zz - 0.057, 0.021, 0.129, 0.082, alu)
    for j in range(36):
        cyl(lo + (0.5 + j) * cw / 36, yy - 0.01, zz + 0.017, 0.018, 0.026, gm, 8)
box(cx, -0.049, 0.162, cw, 0.344, 0.712, ss18)
box(cx, -0.252, 0.781, cw, 0.359, 0.066, eCap)
for k in [-1, 1]:
    rod(
        (cx + k * (cw * 0.5 - 0.133), -0.092, 0.449),
        (cx + k * (cw * 0.5 - 0.133), -0.092, 0.793),
        0.047,
        gm,
        10,
    )
    for j in range(3):
        box(cx + k * (cw * 0.5 - 0.138), -0.099, 0.492 + 0.107 * j, 0.149, 0.131, 0.034, burn)
savepart("东门 · 上下出水口、中部挑沿和底部检修灯槽", srcE, 0.0021)
# The granite front coping rounds back to the side walls. Each segment follows the actual plan curve.
xc = 11.767
xb0 = 5.924
xb1 = 17.718
front = -2.394
rc = 1.073
yp = front + rc


def ring18(rr):
    p = [(xb0 + rc - rr, -0.162), (xb0 + rc - rr, yp)]
    for j in range(1, 12):
        ang = pi + j * pi / 22
        p.append((xb0 + rc + cos(ang) * rr, yp + sin(ang) * rr))
    for j in range(16):
        p.append((xb0 + rc + (xb1 - xb0 - 2 * rc) * (j + 1) / 16, yp - rr))
    for j in range(1, 12):
        ang = 1.5 * pi + j * pi / 22
        p.append((xb1 - rc + cos(ang) * rr, yp + sin(ang) * rr))
    p.append((xb1 - rc + rr, -0.162))
    return p


poly(ring18(rc - 0.02), 0.074, 0.239, ss18)
poly(ring18(rc - 0.15), 0.308, 0.028, burn)


def strip18(r0, r1, z, h, mat0, pad):
    pts = ring18(r0)
    qs = ring18(r1)
    for j in range(len(pts) - 1):
        A, B, C0, D0 = [np.array(v) for v in [pts[j], pts[j + 1], qs[j + 1], qs[j]]]
        d = (B - A) / np.linalg.norm(B - A)
        poly(
            [tuple(p + sg * d * pad) for p, sg in zip([A, B, C0, D0], [1, -1, -1, 1])],
            z,
            h,
            mat0 if type(mat0) == str else choice(mat0),
        )


strip18(rc - 0.005, rc - 0.212, 0.061, 0.494, ss18, 0)
strip18(rc, rc - 0.052, 0.067, 0.471, [wallm[k] for k in [4, 5, 7, 8, 8, 9]], 0.003)
strip18(rc + 0.039, rc - 0.223, 0.54, 0.065, eCap, 0.0031)
strip18(rc + 0.042, rc + 0.024, 0.594, 0.021, eSteel, 0.003)
strip18(rc - 0.045, rc - 0.177, 0.602, 0.021, bstr, 0.004)
for j in range(37):
    x = 6.821 + j * 0.276
    if j % 4 == 0:
        box(x, -1.064, 0.318, 0.105, 0.876, 0.118, slate)
        cyl(x, -1.504, 0.393, 0.053, 0.106, gm, 12)
        cyl(x, -1.504, 0.488, 0.031, 0.014, burn, 10)
    if j % 2 == 0:
        rod((x, -0.593, 0.337), (x, -1.534, 0.337), 0.031, slate, 6)
for y in [-0.64, -1.497]:
    rod((6.773, y, 0.373), (16.96, y, 0.373), 0.044, alu, 10)
savepart("东门 · 深色干池、弧形回边和停喷水管", srcE, 0.0023)
seed_o = random.getstate()
random.seed(662545)
blade18 = [
    gr("东门 · 池边细草 %d" % j, c, d, 28, 0.8, 0.0004)
    for j, (c, d) in enumerate(
        [("243017", "74823e"), ("354326", "96a749"), ("423a1e", "a99956"), ("212611", "526b23")]
    )
]
# Individual arching leaves along the foot of the coping, in three small groups visible in the close view.
for x0, sz0, count in [
    (7.33, 0.8, 72),
    (10.447, 0.655, 77),
    (11.814, 0.433, 43),
    (12.216, 0.954, 83),
    (13.455, 0.63, 61),
    (15.97, 0.471, 37),
]:
    for j in range(count):
        a0 = R(0, tau)
        h0 = R(0.043, 0.235) * sz0
        w0 = R(0.002, 0.012) * sz0
        ux = Vector((cos(a0), sin(a0), 0))
        uy = Vector((-sin(a0), cos(a0), 0))
        basept = Vector((x0 + R(-0.19, 0.19) * sz0, front - R(0.008, 0.077), 0.086))
        pts0 = []
        faces0 = []
        reach = R(0.32, 1.17)
        fall = R(0.3, 1.049)
        for ii in range(6):
            t = ii / 5
            hint = basept + ux * (reach * t**1.71 * h0) + Vector((0, 0, h0 * (1.66 * t - fall * t**2)))
            wd = uy * w0 * (0.58 + 0.57 * sin(t * 3.12) - 0.52 * t)
            pts0.extend([tuple(hint + wd), tuple(hint - wd)])
            if ii:
                faces0.append((2 * ii - 2, 2 * ii - 1, 2 * ii + 1, 2 * ii))
        build(pts0, faces0, choice(blade18))
savepart("东门 · 池边石缝里的草叶", srcE, 0)
random.setstate(seed_o)
# Street plaque, projecting police lightbox and the weathered patch at the old plaque location.
for x, z, w, h, m in [
    (6.181, 2.084, 0.631, 0.341, "street18"),
    (5.373, 1.348, 0.595, 0.846, "notice18"),
]:
    box(x, -0.139, z - 0.022, w + 0.026, 0.056, h + 0.036, gm if m == "street18" else metal)
    plane(x, -0.17, z, w, h, "东门 · " + m)
trace0 = gr("东门 · 原牌边缘的砂浆与浅色遗迹", "574840", "c7ba9e", 11.21, 0.796, 0.0027)
nodes(M[trace0])
surf = N.get("Principled BSDF")
u = node("TexCoord", -1250, 530).outputs["Object"]
f = ramp(noise(u, 18, -970, 610, 4), "4d3e3c", "ac9d8b", -750, 710, 0.313, 0.701)
link(
    mult(f, ramp(noise(u, 115, -978, 978, 3), "55443a", "fcf7ed", -705, 1010), 0.775, -436, 569),
    surf.inputs[0],
)
# Remnant of the former plaque. A slightly uneven edge and narrow drips are visible in the road-side close-up.
seed_o = random.getstate()
pts0 = []
for p0, p1 in [
    ((6.244, 2.846), (6.787, 2.846)),
    ((6.787, 2.846), (6.787, 3.426)),
    ((6.787, 3.426), (6.244, 3.426)),
    ((6.244, 3.426), (6.244, 2.846)),
]:
    for j in range(47):
        t = j / 47
        pts0.append(
            (
                p0[0] + t * (p1[0] - p0[0]) + R(-0.005, 0.005),
                -0.1144,
                p0[1] + t * (p1[1] - p0[1]) + R(-0.005, 0.005),
            )
        )
build(pts0, [tuple(range(len(pts0)))], trace0)
for j in range(17):
    x = R(6.251, 6.778)
    length = R(0.007, 0.108) if j % 4 else R(0.106, 0.223)
    build(
        [
            (x - 0.004, -0.114, 2.85),
            (x + R(-0.012, 0.012), -0.114, 2.85 - length),
            (x + 0.006, -0.114, 2.85),
        ],
        [(0, 1, 2)],
        trace0,
    )
random.setstate(seed_o)
for zz in [3.36, 3.988]:
    box(4.763, 0.093, zz, 0.416, 0.088, 0.047, gm)
box(4.509, 0.081, 3.268, 0.626, 0.297, 0.881, metal)
frame(4.509, -0.072, 3.25, 0.618, 0.898, 0.032, 0.031, gm)
plane(4.509, -0.095, 3.287, 0.567, 0.814, "东门 · police18")
T = EE @ pose(4.509, 0.233, 0, pi)
plane(0, -0.007, 3.287, 0.567, 0.814, "东门 · police18")
T = EE
for j in [0, 1]:
    x = 4.801 - 0.282 * j
    y = 0.004 + 0.081 * j
    z = 4.317 - 1.111 * j
    cyl(x, y, z, 0.042, 0.181, metal, 10)
    rod((x, y, z + 0.117), (x - 0.115, y - 0.16, z + 0.082), 0.074, metal, 12)
    rod((x - 0.102, y - 0.143, z + 0.086), (x - 0.129, y - 0.18, z + 0.076), 0.048, burn, 12)
savepart("东门 · 外挑警务灯箱、晋陵北路门牌和摄像头", srcE, 0.002)
T = EE
