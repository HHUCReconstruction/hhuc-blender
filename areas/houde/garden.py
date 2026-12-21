group("83 | 厚德楼 · 海阔石、步道与校道绿化")
T = HD
random.seed(17269)
box(-11, 3, -0.134, 210, 173, 0.114, grass)
box(-12, -28.41, -0.114, 180, 8.64, 0.125, "铺地 | 刷面")
box(-12, -22.841, -0.075, 168, 2.972, 0.104, "东区 · 小砖")
for i in range(-76, 69):
    box(i * 1.083, -23.318, 0.029, 0.16, 1.196, 0.013, grid)
grid9(0, -12.096, 0.037, 15.1, 18.585, 4.38, pink, grid, 0.238)
box(-28.33, -2.094, -0.058, 43.841, 3.023, 0.108, pave)
box(-20.61, -11.25, -0.06, 3.118, 20.43, 0.111, pink)
box(-37.21, -11.293, -0.06, 3.44, 20.32, 0.111, pink)
box(-13.31, -14.851, -0.064, 13.533, 3.413, 0.106, pink)
box(-26.84, -19.56, -0.06, 18.1, 3.433, 0.114, pink)
for x1, y1, x2, y2 in [(-37, -4, -54, -19), (-37, -4, -55, -11), (-37, -4, -49, -21)]:
    line9((x1, y1), (x2, y2), 1.852, -0.04, 0.092, pave)
for a, b in [(-35.4, -22.21), (-19.03, -7.68)]:
    for c, d in [(-18.013, -3.642)] if b < -21 else [(-13.13, -3.65), (-21.42, -16.647)]:
        box((a + b) / 2, (c + d) / 2, -0.073, b - a, d - c, 0.132, grass)
        for u in [a, b]:
            box(u, (c + d) / 2, 0.016, 0.108, d - c, 0.087, floor0)
        for v in [c, d]:
            box((a + b) / 2, v, 0.015, b - a, 0.095, 0.087, floor0)
for y in [-5.56, -8.19, -10.88]:
    line9((-35.41, y - 2.33), (-22.209, y), 0.955, 0.044, 0.046, pave)
for x, y in [
    (-16.945, -6.2),
    (-15.93, -12.01),
    (-15.763, -17.916),
    (-31.18, -5.521),
    (-31.22, -11.54),
    (-23.86, -6.78),
    (-42.18, -9.27),
    (-49.06, -5.99),
    (-52.15, -9.778),
    (-53.94, -15.715),
]:
    clipped(x, y, R(1.597, 2.461), R(2.17, 3.087))
for x, y, w, d in [
    (-18.337, -9.117, 2, 3.8),
    (-16.29, -14.99, 2.348, 3.079),
    (-20.046, -20.32, 2.651, 2.44),
]:
    box(x, y, 0.031, w, d, 0.33, grid)
    box(x, y, 0.347, w - 0.121, d - 0.121, 0.044, soil)
    for ii in range(11):
        bush(x + R(-0.667, 0.667), y + R(-0.86, 0.88), R(0.518, 1.084), R(0.712, 1.46), 0.361)
for x in [-7.65, 7.77]:
    for y in [-8.48, -17.421]:
        bouquet(x, y, 0.031)
for y in np.arange(-21.3, -5.9, 1.3):
    for k in [-1, 1]:
        for j in range(2):
            bush(k * (8.35 + R(-0.434, 0.394)), y, R(1.05, 2.946), R(1.83, 3.12))
for i in range(35):
    x = R(9.5, 27.6)
    y = R(-21.5, -15.13)
    bush(x, y, R(1.28, 2.82), R(2.345, 4.17))
for x, y, h, w in [
    (-12.9, -20.08, 13.728, 11.66),
    (-22.96, -20.517, 13.37, 10.75),
    (-34.32, -20.94, 14.2, 12.15),
    (-42.62, -19.144, 13.782, 11.1),
    (-54, -20, 12.98, 10.48),
    (23, -19.83, 13, 12),
    (33.58, -20.611, 14.116, 13.89),
    (14.5, -18.21, 5.55, 6),
    (-11.23, -10.67, 4.76, 4.91),
]:
    plant(x, y, h, w, 0.072, choice(bigtree))
for x in np.arange(-83, 72, 6.7):
    if not -6 < x < 7:
        plant(x, -36 + R(-1, 1), R(11, 18.54), R(8.269, 13.43))
    if x < -55 or x > 33:
        plant(x, -19.54, R(9.5, 14.43), R(9, 13.34))
for x in [-68, 38.8, 48.5]:
    for y in np.arange(-12, 74, 7.55):
        plant(x + R(-2, 2), y, R(9.43, 16.721), R(7.91, 13.374))
# The rear service lane joins the forecourt of Zhuoyue.
box(-12.1, 34.87, -0.11, 108.7, 7.41, 0.138, "铺地 | 刷面")
for y in [31.775, 38.042]:
    box(-19.38, y, 0.027, 67.3, 0.122, 0.008, "标线")
for x in np.arange(-52, 10, 6.45):
    line9((x, 31.813), (x + 6.45, 38.031), 0.113, 0.029, 0.008, "标线")
for x, y, w, h in [
    (-51, 26.997, 7.7, 10.1),
    (-42.613, 28, 6.31, 8.9),
    (-32.1, 28.98, 7.66, 10.62),
    (-25.89, 27.9, 9.717, 12.72),
    (-15.3, 26.188, 7.273, 8.921),
    (-5, 26.45, 9.71, 11.54),
    (3.683, 28.78, 9.487, 9.635),
    (14.2, 27.005, 10.348, 12.7),
    (27.172, 28.131, 10.53, 12.461),
]:
    plant(x, y, h, w, 0.014)
for i in range(58):
    x = R(-56, 30)
    if abs(x + 21.5) > 2.9:
        bush(x, R(24.91, 29.513), R(1.31, 3.71), R(2.023, 3.74))
box(-21.45, 26.633, -0.07, 4.08, 8.772, 0.106, pave)
for x in [-48, -31.5, -12.4, 7.3, 24.3]:
    cyl(x, 30.736, 0, 0.072, 4.32, metal)
    rod((x, 30.736, 4.304), (x, 30.736, 4.676), 0.084, "灯罩", 12, 0.358)
    cyl(x, 30.736, 4.676, 0.381, 0.06, slate)
flush("厚德楼 · 两侧道路、园路斜线与花池", 0.006)


# Project the original face over a continuous, strongly convex granite boulder.
def boulder(n, base9, shape, rw, rd9, rh, mt, uv=None, power=0.85):
    global T
    saveT = T
    T = base9
    k = len(shape)
    cen = np.array((0.5, 0.48))
    pp = np.array(shape)
    v = []
    f = []
    m = []
    images = []

    def point(q, r, b):
        x, z = cen + (q - cen) * r
        u = 2 * x - 1
        t = 2 * z - 1
        y = (
            b
            + (
                0.026 * sin(7 * u + 2 * t)
                + 0.027 * cos(6 * t - 3 * u)
                + 0.022 * sin(15 * u - 3 * t) * sin(10 * t + 6 * u)
                + 0.01 * cos(37 * u + 8 * t)
                + 0.007 * sin(t * 61)
            )
            * power
        )
        return ((x - 0.5) * rw, rd9 * y, z * rh)

    rows = [
        (0.004, -0.426),
        (0.11, -0.425),
        (0.226, -0.418),
        (0.37, -0.401),
        (0.514, -0.366),
        (0.636, -0.33),
        (0.747, -0.276),
        (0.852, -0.199),
        (0.938, -0.109),
        (0.982, 0.009),
        (1, 0.14),
        (0.972, 0.29),
        (0.903, 0.429),
        (0.737, 0.543),
        (0.498, 0.612),
        (0.245, 0.658),
        (0.08, 0.669),
    ]
    for j, (r, b) in enumerate(rows):
        for i, p in enumerate(pp):
            q = cen + (p - cen) * r
            v.append(point(p, r, b))
            images.append(uv(*q) if uv else (0, 0))
            if j:
                a = (j - 1) * k + i
                c = (j - 1) * k + (i + 1) % k
                f.append((a, c, c + k, a + k))
                m.append(1 if uv else 0)
    f.extend([tuple(range(k)), tuple(range(len(v) - k, len(v)))])
    m.extend([1 if uv else 0, 0])
    ob = mesh(n, v, f, [mt if not i else "厚德 · 石面实拍" for i in m], True)
    if uv:
        me = ob.data
        lay = me.uv_layers.new(name="题名照片投影")
        for l in me.loops:
            lay.data[l.index].uv = images[l.vertex_index]
        md = me.attributes.new("front_weight", "FLOAT", "POINT")
        for j, pt in enumerate(md.data):
            pt.value = min(1, max(0, (9 - j // k) / 3))
        nodes(M["厚德 · 石面实拍"])
        p0 = N.get("Principled BSDF")
        tc = node("TexCoord", -1670, 552).outputs["Object"]
        fac = node("Attribute", -963, 718)
        fac.attribute_name = "front_weight"
        v = noise(tc, 5.23, -1193, -117)
        stonecol = ramp(v, "412f28", "826356", -874, -220)
        cc = node("MixRGB", -240, 501)
        link(fac.outputs["Fac"], cc.inputs[0])
        link(stonecol, cc.inputs[1])
        link(p0.inputs[0].links[0].from_socket, cc.inputs[2])
        link(cc.outputs[0], p0.inputs[0])
        p0.inputs["Roughness"].default_value = 0.78
        bump(p0, noise(tc, 108, -952, -566), 0.0045, 0.64)
    T = saveT
    return ob


def round9():
    return [
        (
            0.5 + 0.49 * cos(a) * (1 + 0.064 * sin(3 * a + 0.4)),
            0.46 + 0.478 * sin(a) * (1 + 0.129 * cos(4 * a)),
        )
        for a in np.linspace(0, tau, 29, endpoint=False)
    ]


SH = HD @ pose(-26.71, -13.678, -0.092, 0.625)
shape9 = [
    (0, 0.256),
    (0.036, 0.358),
    (0.114, 0.445),
    (0.293, 0.765),
    (0.371, 0.9),
    (0.449, 0.975),
    (0.515, 0.986),
    (0.623, 0.89),
    (0.718, 0.813),
    (0.822, 0.766),
    (0.923, 0.723),
    (0.98, 0.603),
    (1, 0.473),
    (0.995, 0.174),
    (0.956, 0.064),
    (0.779, 0.044),
    (0.617, -0.017),
    (0.242, -0.01),
    (0.105, 0.062),
    (0.022, 0.172),
]
boulder(
    "厚德楼 · 草坪题名石与原照金字",
    SH,
    shape9,
    2.545,
    1.391,
    1.533,
    "题名石 · 褐红色花岗岩",
    lambda x, z: ((146 + 610 * x) / 870, 1 - (549 - 348 * z) / 629),
    0.65,
)
for x, y, w in [(-1.375, -0.058, 0.75), (0.981, -0.599, 0.795), (1.43, 0.36, 0.757)]:
    boulder(
        "厚德 · 散石", SH @ pose(x, y, -0.078, R(0, 5)), round9(), w, w * 0.7, 0.427, "花岗岩 | 园石"
    )
T = HD
