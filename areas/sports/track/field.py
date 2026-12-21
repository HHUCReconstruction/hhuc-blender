T = SPD
group("98 | 操场 · 八道塑胶、足球场和球门")
random.seed(74935)
turf = "操场 · 褪色长绒草"
penalty = "操场 · 禁区草皮"
track = "操场 · 赭红胶粒"
edge0 = "操场 · 青绿塑胶"
chalk = "球场 · 白色划线"
yellowline = "跑道 · 黄漆"
greenf = "操场 · 围网绿漆"
turf2 = "操场 · 干草区"
for n, c, d, f1, f2 in [
    (turf, "364a32", "65795a", 0.071, 0.676),
    (penalty, "34552c", "607a45", 0.193, 0.445),
    (track, "97342b", "b74e40", 0.23, 0.207),
    (edge0, "337363", "539575", 0.26, 0.29),
    (turf2, "8d7541", "b7b064", 0.677, 0.41),
]:
    p = mat(n, c, 0.914)
    p.inputs["Specular IOR Level"].default_value = 0.085
    vec = node("TexCoord", -1330, -39).outputs["Object"]
    q = noise(vec, f1, -1070, 256, 7)
    q1 = noise(vec, 29, -1070, -104, 4)
    q2 = noise(vec, 282, -1070, -458, 3)
    base = ramp(q, c, d, -704, 277, 0.254, 0.718)
    micro = ramp(q1, "838677", "fffaf4", -695, -51, 0.18, 0.792)
    dd = mult(base, micro, f2, -346, 250)
    link(dd, p.inputs[0])
    bump(p, q2, 0.0034, 0.71)
shade(chalk, "c9c3ac", "fffbee", 0.82, 32, 0.001)
shade(yellowline, "c5842c", "e9c85f", 0.8, 8, 0.001)
shade(greenf, "285049", "4d7870", 0.54, 6, 0.0007, 0.35)


def mark(a, b, w=0.077, z=0.149, m=chalk):
    line(a, b, w, z, 0.004, m)


def arc10(x, y, r, a, b, w=0.076, z=0.15, m=chalk, n=100):
    p = arcpts(x, y, r, a, b, n)
    for u, v in zip(p, p[1:]):
        mark(u, v, w, z, m)


def oval(r):
    return arcpts(0, 40.47, r, 0, pi, 94) + arcpts(0, -40.47, r, pi, 2 * pi, 94)


rad = 32.234
lane = 1.219
ro = rad + 8 * lane
rect10(-48.2, 42.683, -85.715, 84.22, 0.013, 0.085, edge0)
poly(oval(ro + 0.106), 0.083, 0.032, track)
# The straights extend past the bends, and the south end has two auxiliary runways.
for k in [-1, 1]:
    box(k * (rad + lane * 4), -4.123, 0.095, lane * 8, 126.912, 0.023, track)
    for i in range(9):
        r = rad + lane * i
        mark((k * r, -49.46), (k * r, 46.02), 0.068, 0.125)
        arc10(0, k * 40.47, r, (0 if k > 0 else pi), (pi if k > 0 else tau), 0.069, 0.126, chalk, 164)
    for j in range(8):
        a = rad + lane * (j + 0.5)
        for y in [-38.82 + j * 1.52, -4.48, 39.30 - j * 1.554]:
            mark(
                (k * (a - 0.541), y),
                (k * (a + 0.54), y),
                0.044,
                0.128,
                chalk if y == -4.48 else yellowline,
            )
        for ang0 in [0.243, 0.841, 1.388, 2.297, 2.764]:
            u = ang0 + (0 if k == 1 else pi) + j * 0.037
            mark(
                ((a - 0.553) * cos(u), k * 40.47 + (a - 0.553) * sin(u)),
                ((a + 0.553) * cos(u), k * 40.47 + (a + 0.553) * sin(u)),
                0.049,
                0.129,
                yellowline,
            )
    for i in range(16):
        y = -64.25 + 8.227 * i
        for x in [k * (rad - 0.207), k * (ro + 0.281)]:
            box(x, y, 0.131, 0.164, 0.771, 0.016, dark)
            for l in range(13):
                box(x, y + (l - 6) * 0.053, 0.147, 0.16, 0.011, 0.003, alu)
    for j in range(4):
        mark((k * rad, 32.01 + j * 2.556), (k * ro, 32.01 + j * 2.556), 0.041, 0.128)
for j in range(8):
    x = -rad - (j + 0.5) * lane
    cu = bpy.data.curves.new("终点道次", "FONT")
    cu.font = font9
    cu.body = str(j + 1)
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    cu.size = 1.359
    cu.extrude = 0.0013
    cu.materials.append(M[chalk])
    ob = bpy.data.objects.new("跑道 · 第 %d 道" % (j + 1), cu)
    collection.objects.link(ob)
    ob.matrix_world = SPD @ pose(x, -38.03, 0.134, pi)
for i in [0, 1]:
    y = -84.956 + i * 1.305
    box(-0.7, y, 0.115, 84, 0.983, 0.01, track)
    for k in [-1, 1]:
        mark((-42.7, y + k * 0.498), (41.3, y + k * 0.498), 0.029, 0.127)
poly(oval(rad - 0.266), 0.114, 0.014, track)
poly(
    [
        (-31.948, -40.43),
        (-31.154, -49.913),
        (31.154, -49.913),
        (31.948, -40.43),
        (31.948, 40.43),
        (31.154, 49.913),
        (-31.154, 49.913),
        (-31.948, 40.43),
    ],
    0.121,
    0.022,
    turf,
)
for k in [-1, 1]:
    poly(
        [
            (k * x, y)
            for x, y in [
                (3.145, 52.3),
                (24.136, 52.3),
                (18.671, 57.12),
                (12.186, 61.543),
                (6.322, 64.98),
                (3.94, 64.884),
            ]
        ],
        0.126,
        0.015,
        turf2,
    )
    for j in [-1, 1]:
        mark((j * 30.361, 0), (j * 30.361, k * 48.569))
        arc10(
            30.361 * j,
            k * 48.569,
            0.976,
            atan2(-k, -j) - pi / 4,
            atan2(-k, -j) + pi / 4,
            0.062,
            0.151,
            chalk,
            20,
        )
    box(0, k * 40.664, 0.143, 36.859, 15.638, 0.004, penalty)
    mark((-30.361, 48.569 * k), (30.361, 48.569 * k), 0.095, 0.156)
    for w, l in [(18.455, 15.786), (8.644, 5.107)]:
        mark((-w, k * (48.569 - l)), (w, k * (48.569 - l)), 0.099, 0.157)
        for j in [-1, 1]:
            mark((j * w, k * 48.569), (j * w, k * (48.569 - l)), 0.095, 0.157)
    cyl(0, 38.251 * k, 0.149, 0.138, 0.007, chalk)
    arc10(
        0,
        38.251 * k,
        8.684,
        (pi if k > 0 else 0) + 0.687,
        (tau if k > 0 else pi) - 0.687,
        0.091,
        0.15,
        chalk,
        54,
    )
    for x in [-8.433, 8.433, -13.052, 13.052]:
        mark((x, -64.131), (x, -53.362), 0.051, 0.134)
for y in [-64.131, -53.362]:
    mark((-13.052, y), (13.052, y), 0.051, 0.135)
mark((-30.362, 0), (30.362, 0), 0.111)
mark((0, -64.131), (0, -53.362), 0.052, 0.134)
arc10(0, 0, 8.655, 0, tau, 0.105)
cyl(0, 0, 0.148, 0.164, 0.006, chalk)
flush("操场 · 八条跑道、弯道起跑标、两片投掷区与足球场")


def goal(x, y, ang, w, h, small=False):
    global T
    T = SPD @ pose(x, y, 0.155, ang)
    d = 1.383 if not small else 1.004
    ex = 0.59 if not small else 0.31
    for k in [-1, 1]:
        s0 = k * w / 2
        for a, b, r in [
            ((s0, 0, 0), (s0, 0, h), 0.048),
            ((s0, 0, 0), (s0, d, 0), 0.033),
            ((s0, d, 0), (s0, ex, h), 0.034),
            ((s0, 0, h), (s0, ex, h), 0.034),
        ]:
            rod(a, b, r, white, 9)
        for z in np.arange(0.089, h, 0.119):
            rod((s0, 0.005, z), (s0, d + (ex - d) * z / h, z), 0.0043, fr, 4)
        for q in np.arange(0.085, d, 0.111):
            rod((s0, q, 0), (s0, q, min(h, h * (d - q) / (d - ex))), 0.0043, fr, 4)
    for v, z, r in [(0, h, 0.054), (d, 0.03, 0.032), (ex, h, 0.024)]:
        rod((-w / 2, v, z), (w / 2, v, z), r, white, 10)
    for u in np.linspace(-w / 2, w / 2, round(w / 0.128)):
        rod((u, 0.016, h), (u, ex, h), 0.0035, fr, 4)
        rod((u, ex, h), (u, d, 0.033), 0.0035, fr, 4)
    for z in np.arange(0.165, h, 0.108):
        v = d + (ex - d) * z / h
        rod((-w / 2, v, z), (w / 2, v, z), 0.0037, fr, 4)
    T = SPD


for k in [-1, 1]:
    goal(0, k * 48.631, 0 if k > 0 else pi, 7.32, 2.44)
    for y in [-23, 23]:
        goal(30.49 * k, y, -pi / 2 * k, 4.331, 1.865, True)
for y in [-32, 31.036]:
    goal(-30.91, y, pi / 2, 2.878, 1.517, True)
flush("操场 · 八组焊管球门与绳网")


# Bars, fence, jumping pit and the run-up along the east side.
def fence10(a, b, h):
    global T
    base = T
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    l = hypot(dx, dy)
    T = base @ pose(*a, 0.089, atan2(dy, dx))
    for x in np.linspace(0, l, round(l / 3.37) + 1):
        cyl(x, 0, 0, 0.05, h + 0.065, greenf, 8)
    for z in [0.161, h * 0.497, h]:
        box(l / 2, 0, z, l, 0.052, 0.049, greenf)
    for z in np.arange(0.21, h, 0.146):
        box(l / 2, 0, z, l, 0.006, 0.006, greenf)
    for x in np.arange(0.19, l, 0.141):
        box(x, 0, 0.19, 0.006, 0.008, h - 0.19, greenf)
    T = base


for x1, x2 in [(-45, -1.6), (2.2, 42.718)]:
    fence10((x1, -85.77), (x2, -85.77), 3.211)
fence10((-43.16, 83.62), (42.79, 83.62), 4.774)
for k in [-1, 1]:
    fence10((42.737, 2.346 * k), (42.737, 83.703 * k), 3.485)
    for i in range(11):
        y = k * (5.12 + i * 3.348)
        x = 46.34
        for r in [-1, 1]:
            cyl(x, y + 0.872 * r, 0.08, 0.05, 2.42, greenf, 8)
            cyl(x, y + 0.872 * r, 2.449, 0.059, 0.123, metal, 8)
            if i % 3 == 0:
                cyl(x + 1.169, y + 0.872 * r, 0.08, 0.038, 1.358, greenf, 8)
        rod((x, y - 0.89, 2.442), (x, y + 0.89, 2.442), 0.031, alu, 8)
        if i % 3 == 0:
            rod((x + 1.169, y - 0.896, 1.402), (x + 1.169, y + 0.896, 1.402), 0.028, alu)
rect10(43.27, 49.138, -78.873, -41.784, 0.069, 0.038, stone)
for x in [44.13, 46.54, 48.113]:
    box(x, -59.67, 0.111, 0.052, 36.762, 0.012, chalk)
flush("操场 · 边网、双杠、单杠及东侧通道")
