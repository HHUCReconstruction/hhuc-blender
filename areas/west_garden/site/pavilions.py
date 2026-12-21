group("162 | 师泽亭 · 六角攒尖、回纹和师泽亭匾")
T = SZ
# Six red columns frame the four bench bays. The entrance is aligned with the pond walk.
component("west_garden/pavilion_frame")
for j in range(3):
    box(0, -4.901 + j * 0.438, 0.071, 4.791 - j * 0.274, 0.51, 0.219 + j * 0.142, gran2)
    box(0, -4.901 + j * 0.438, 0.27 + j * 0.142, 4.827 - j * 0.274, 0.495, 0.038, greys[2])
box(0, -3.713, 0.069, 3.951, 0.729, 0.519, greys[3])
for j in range(4):
    box(0, -3.23 + j * 0.354, 0.083, 2.244, 0.365, 0.647 + 0.157 * j, gran2)
    box(0, -3.23 + j * 0.354, 0.72 + 0.157 * j, 2.28, 0.38, 0.047, gran)
for j in range(2):
    box(0, 2.141 + 0.335 * j, 0.072, 2.245, 0.378, 1.315 + 0.156 * j, gran)
component("west_garden/pavilion_brackets")


# Continuous double curved roof slopes with glazed pan tiles, raised seam rolls and raking ridge caps
def szroof(a, t, z0=0):
    r = t * 2.684
    return vv(
        a * r / sqrt(3), -r, 4.644 + 1.419 * (1 - t) ** 2.296 + 0.713 * abs(a) ** 3.21 * t**3.06 + z0
    )


for k in range(6):
    T = SZ @ pose(0, 0, 0, k * pi / 3)
    box(0, -2.204, 4.4, 2.643, 0.13, 0.148, beam)
    for j in range(16):
        u = -1 + j / 8
        v = u + 0.125
        for it in range(14):
            a = 0.021 + it * 0.979 / 14
            b = 0.021 + (it + 1) * 0.979 / 14
            pts = [szroof(t, q, -0.014) for t, q in [(u, a), (u, b), (v, b), (v, a)]]
            build(pts, [(0, 1, 2, 3)], roof14)
            build([pt - up * 0.127 for pt in pts], [(0, 3, 2, 1)], beam)
            rod(
                szroof(u, a, 0.011), szroof(u, b, 0.011), 0.029 + 0.036 * a, roof14, 9, 0.031 + 0.036 * b
            )
            rod(szroof(u, b, 0.011), szroof(u, b - 0.009, 0.011), 0.033 + 0.038 * b, roof14, 9)
            if it == 13:
                build(pts[1:3] + [q - up * 0.145 for q in pts[2:0:-1]], [(0, 1, 2, 3)], beam)
                e = szroof(u, 1, 0.004)
                rod(e, e + vv(0, -0.031, 0), 0.075, roof14, 20)
                rod(e + vv(0, -0.031, 0), e + vv(0, -0.044, 0), 0.055, roof14, 20)
                for h in range(6):
                    t = tau * h / 6
                    ctr = e + vv(0.033 * cos(t), -0.047, 0.033 * sin(t))
                    rod(ctr, ctr + vv(0, -0.008, 0), 0.012, roof14, 6)
                thick(szroof(u, 1, -0.18), szroof(v, 1, -0.18), 0.089, 0.117, beam)
        for i in range(8):
            a = 0.106 + i * 0.888 / 8
            b = a + 0.114
            thick(szroof(u, a, -0.161), szroof(u, b, -0.161), 0.057, 0.073, beam)
    for i in range(21):
        a = 0.027 + i * 0.973 / 21
        b = a + 0.973 / 21
        rod(szroof(1, a, 0.074), szroof(1, b, 0.074), 0.109, roof14, 12)
        rod(szroof(1, a, -0.11), szroof(1, b, -0.11), 0.127, beam, 12)
    e = szroof(1, 1, 0.082)
    rod(e, e + vv(0.083, -0.184, 0.274), 0.127, roof14, 12, 0.056)
T = SZ
box(0, -2.247, 4.441, 2.862, 0.091, 0.172, beam)
flush("师泽亭 · 六坡举折、翘脊与花纹瓦当")
component("west_garden/pavilion_finial")
# Model the mound rather than floating the plinth above grade
mm = Mesh13()
rr = Mesh13()
for i in range(96):
    a = tau * i / 96
    b = tau * (i + 1) / 96

    def slope(t, u):
        d = 4.14 + 2.35 * sin(t) + 0.189 * cos(4 * t)
        r = 1.941 + (d - 1.6) * u
        return (
            r * cos(t),
            r * sin(t),
            0.074 + (1 - u * u) * (0.952 + 0.41 * sin(t)) + 0.041 * cos(t * 7) * u,
        )

    for j in range(8):
        mm.polygon(
            [slope(a, j / 8), slope(a, (j + 1) / 8), slope(b, (j + 1) / 8), slope(b, j / 8)], turf14
        )
for u in [-1, 1]:
    for j in range(8):
        rock14(
            rr,
            u * (1.41 + 0.103 * j),
            -1.86 - 0.367 * j,
            0.41 - j * 0.036,
            R(0.29, 0.587),
            R(0.37, 0.58),
            R(0.54, 1.16) * (1 - j * 0.048),
        )
finish14(mm, "师泽亭 · 林间台地", True, SZ)
finish14(rr, "师泽亭 · 阶前山石", False, SZ)
group("163 | 乐水园 · 石柱方亭、折梁长廊与藤蔓")
T = SQ
box(0, 0, 0.032, 3.815, 3.815, 0.217, "水廊 · 深灰石板")


def post14(x, y, z, h, w):
    box(x, y, z, w - 0.009, w - 0.009, h, gran2)
    for i in range(12):
        box(x, y, z + i * h / 12, w, w, h / 12 - 0.005, gran)


for i in [-1, 1]:
    for j in [-1, 1]:
        post14(i * 1.676, j * 1.676, 0.239, 2.4, 0.307)
        box(i * 1.676, j * 1.676, 2.614, 0.226, 0.226, 0.719, beam)
for k in range(4):
    T = SQ @ pose(0, 0, 0, pi * k / 2)
    box(0, -1.681, 2.669, 3.938, 0.155, 0.141, beam)
    box(0, -1.681, 3.137, 4.07, 0.221, 0.166, beam)
    if k in (1, 3):
        box(0, -1.625, 0.61, 3.191, 0.37, 0.077, gran)
        for t in [-1.293, 0, 1.293]:
            box(t, -1.625, 0.23, 0.109, 0.311, 0.393, gran)
    for j in range(13):
        x1 = j / 13 * 4.58 - 2.29
        x2 = x1 + 4.58 / 13
        build([(x1, -2.29, 3.164), (x2, -2.29, 3.164), (0, 0, 4.506)], [(0, 1, 2)], roofc)
        thick((x1, -2.29, 3.078), (0, 0, 4.411), 0.087, 0.139, beam)
        thick((x1, -2.29, 3.186), (0, 0, 4.527), 0.038, 0.034, roofc)
    box(0, -2.254, 3.015, 4.53, 0.102, 0.169, beam)
    thick((-2.29, -2.29, 3.174), (0, 0, 4.55), 0.131, 0.115, roofc)
flush("乐水园 · 方亭石柱、木檩、四坡屋面与坐凳", 0.005)
T = W


# The pergola bends gently along the north shore.
def gal(t):
    return vv(222.43 + t * 3.136, 100.38 + 2.517 * sin(t * 0.247), 0)


vine = Mesh13()
for j in range(11):
    a = gal(j)
    b = gal(j + 1)
    k = atan2(b.y - a.y, b.x - a.x)
    L0 = (a - b).length
    T = W @ pose(a.x, a.y, 0, k)
    box(L0 * 0.5, 0, 0.054, L0 + 0.082, 2.853, 0.157, "水廊 · 深灰石板")
    for u in [-1, 1]:
        post14(0, u * 1.236, 0.196, 2.575, 0.286)
        if j == 10:
            post14(L0, u * 1.236, 0.196, 2.575, 0.286)
        if j not in (4, 9):
            box(L0 * 0.5, u * 1.191, 0.569, L0 - 0.219, 0.394, 0.081, gran)
            for x in [0.268, L0 * 0.5, L0 - 0.268]:
                box(x, u * 1.191, 0.21, 0.101, 0.307, 0.369, gran)
        box(L0 * 0.5, u * 1.241, 2.775, L0 + 0.073, 0.176, 0.244, gran)
        if j % 2 == 0:
            y = u * 1.025
            box(0, y, 1.742, 0.129, 0.165, 0.504, lampglass)
            box(0, y, 1.686, 0.164, 0.193, 0.066, beam)
            box(0, y, 2.241, 0.164, 0.193, 0.05, beam)
            for dx in [-0.07, 0.07]:
                for dy in [-0.08, 0.08]:
                    box(dx, y + dy, 1.724, 0.015, 0.017, 0.544, beam)
            for z in [1.791, 1.975, 2.157]:
                box(0, y, z, 0.157, 0.183, 0.019, beam)
    for h in range(5):
        x = L0 * (h + 0.1) / 5
        profile = [
            (-1.48, 3.04),
            (-0.894, 3.04),
            (-0.671, 3.342),
            (0.671, 3.342),
            (0.894, 3.04),
            (1.48, 3.04),
        ]
        for (v, z), (q, r) in zip(profile, profile[1:]):
            thick((x, v, z), (x, q, r), 0.119, 0.149, gran)
    if j in [0, 2, 3, 6, 7, 9]:
        for u in [-1, 1]:
            pts = [
                vv(R(-0.122, 0.119), u * (1.351 + 0.146 * sin(7 * t)), 0.153 + 2.89 * t)
                for t in np.linspace(0, 1, 14)
            ]
            pts.extend(
                [
                    vv(t * 3.11, u * (1.23 - 0.79 * t), 3.207 + 0.21 * sin(t * 3.6))
                    for t in np.linspace(0.03, 1, 21)
                ]
            )
            vine.tube([inv @ T @ p for p in pts], np.linspace(0.047, 0.009, len(pts)), bark14, 6)
            for l in range(12):
                p = pts[randint(14, len(pts) - 1)]
                d = xy(R(0, tau), 0.591, R(-0.833, 0.37))
                pts0 = [inv @ T @ (p + d * t + up * 0.058 * sin(t * 5)) for t in np.linspace(0, 1, 8)]
                vine.tube(pts0, np.linspace(0.009, 0.001, 8), bark14, 4)
                for pt in pts0:
                    for r in range(2):
                        blade13(vine, pt, jitter(1), R(0.089, 0.167), 0.042, choice(verts14))
flush("乐水园 · 十一跨折梁花架、壁灯和通长坐凳", 0.004)
finish14(vine, "乐水园 · 攀藤垂枝")
T = W
