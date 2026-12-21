group("129 | 院落 · 门柱、铁艺、门卫室与宣传栏")
T = W


def scrollpanel(a, b):
    w = b - a
    if w <= 0.1:
        return
    box((a + b) / 2, 0, 0.063, w, 0.258, 0.381, moss)
    for z in [0.421, 0.669, 1.624, 1.781, 1.939]:
        box((a + b) / 2, 0, z, w, 0.065, 0.052, railmt)
    n = max(2, round(w / 0.207))
    dl = w / n
    for j in range(n):
        x = a + dl * (j + 0.5)
        box(x, 0, 0.422, 0.028, 0.038, 1.648, railmt)
        rod((x, 0, 1.945), (x, 0, 2.057), 0.071, railmt, 6, 0.006)
        for z in [0.58, 1.701, 1.856]:
            pp = [
                (x + 0.5 * dl + dl * 0.415 * cos(t0), 0, z + 0.076 * sin(t0))
                for t0 in np.linspace(0, tau, 10)
            ]
            for u, v in zip(pp, pp[1:]):
                rod(u, v, 0.011, railmt, 4)
        for v in [-1, 1]:
            rod((x, 0, 1.946), (x + v * 0.071, 0, 1.997), 0.019, railmt, 5, 0.004)


def cnflag(x, y, z, w=0.855):
    # Slight sag between the clips and free end.
    h = w * 2 / 3

    def f(a, b):
        return (
            x + a * w,
            y + 0.079 * sin(a * 6.7 + 0.45 * b) * a,
            z - b * h - 0.138 * a + 0.055 * sin(a * 4.623),
        )

    for j in range(13):
        a = j / 13
        b = (j + 1) / 13
        build([f(a, 0), f(b, 0), f(b, 1), f(a, 1)], [(0, 1, 2, 3)], "旗帜")
    for xx, yy, r in [
        (0.1667, 0.25, 0.1),
        (0.331, 0.101, 0.032),
        (0.4, 0.201, 0.032),
        (0.4, 0.351, 0.032),
        (0.331, 0.45, 0.032),
    ]:
        pts = []
        for i in range(10):
            t = i * pi / 5
            rr = r * (0.41 if i % 2 else 1)
            px, py, pz = f(xx + rr * sin(t), yy - rr * 1.5 * cos(t))
            pts.append((px, py - 0.005, pz))
        build(pts, [tuple(range(10))], "星")


def gate11(x, y, rot, which, left, right):
    global T
    T = W @ pose(x, y, 0, rot)
    tg = T
    mn = "二号" if which == 2 else ("六号" if which == 6 else "院内")
    for k in [-1, 1]:
        u = k * 2.398
        box(u, 0, 0.068, 0.554, 0.582, 2.857, booth if which != 2 else bal)
        box(u, 0, 0.05, 0.577, 0.605, 0.471, moss)
        box(u, 0, 2.882, 0.706, 0.734, 0.162, curb)
        box(u, 0, 2.847, 0.581, 0.607, 0.047, strip)
        rod((u, -0.105, 2.984), (u, -0.284, 3.831), 0.018, steel, 7)
        cnflag(u, -0.286, 3.81, 0.777)
        # Gates swing in, leaving the centre unblocked.
        xx = k * 2.036
        box(xx, 1.024, 0.128, 0.059, 2.093, 0.095, railmt)
        for v in np.arange(0.016, 2.046, 0.146):
            box(xx, v, 0.174, 0.04, 0.033, 1.983, railmt)
        for z in [0.32, 1.861, 2.106]:
            box(xx, 1.03, z, 0.074, 2.1, 0.046, railmt)
        for pos in [left if k < 0 else right]:
            box(pos, 0, 0.064, 0.351, 0.388, 2.114, booth)
            box(pos, 0, 2.114, 0.432, 0.472, 0.122, curb)
    scrollpanel(left + 0.176, -2.67)
    scrollpanel(2.67, right - 0.173)
    if which in (2, 6, 5):
        box(-2.398, -0.305, 2.362, 0.539, 0.049, 0.407, steel)
        placard(-2.398, -0.331, 2.37, 0.536, 0.384, "westplate" if which == 2 else "metalplate")
    if which in (5, 6):
        box(-2.398, -0.312, 1.981, 0.391, 0.047, 0.261, alu)
        placard(-2.398, -0.338, 1.991, 0.376, 0.242, "blueplate")
    if which in (2, 6, 5):
        prev = None
        for i in range(23):
            u = -2.39 + 4.78 * i / 22
            z = 3.067 - 0.337 * (1 - (u / 2.39) ** 2)
            v = (u, -0.062, z)
            if prev:
                rod(prev, v, 0.008, alu, 4)
            if i % 4 == 1:
                cnflag(u, -0.065, z, 0.228)
            prev = v
    k = -1 if which != 2 else -1
    u = k * 4.175
    box(u, 1.828, 0.076, 2.961, 3.158, 2.944, booth)
    box(u, 1.828, 0.06, 3.01, 3.205, 0.861, moss)
    box(u, 1.82, 3.014, 3.125, 3.39, 0.148, bal)
    band(u, 0.209, 0.971, 2.386, 1.406, 3, alu, "外窗4", 0.779)
    T = tg @ pose(u + 1.511, 1.741, 0, pi / 2)
    band(0, -0.025, 0.946, 2.6, 1.466, 3, alu, "外窗3", 0.755)
    box(0, -0.486, 2.473, 3.21, 1.048, 0.094, mid)
    for v in [-1.417, 1.417]:
        rod((v, 0, 2.158), (v, -1.012, 2.518), 0.025, steel)
    T = tg
    for k in [-1, 1]:
        leg = k * (1.974 if which == 5 else 2.349)
        cyl(leg, -2.279, 0.097, 0.065, 3.46, metal, 8)
        rod((leg, -2.279, 3.419), (k * 1.145, -2.279, 3.419), 0.044, metal)
        box(k * 1.26, -2.264, 3.518, 0.384, 0.238, 0.224, slate)
        box(k * 1.26, -2.39, 3.543, 0.308, 0.021, 0.162, fr)
    if which == 2:
        for xx in np.arange(-1.7, 2, 0.846):
            box(xx, 0.836, 0.087, 0.146, 0.792, 1.042, steel)
            box(xx, 0.836, 1.128, 0.152, 0.79, 0.054, slate)
            box(xx, 0.428, 1.031, 0.091, 0.031, 0.088, blue)
    elif which == 5:
        pass
    for j in range(4):
        u = 3.241 + j * 0.628
        box(u, 1.263, 0.11, 0.547, 0.562, 0.815, [jade, blue, slate, blue][j])
        box(u, 1.234, 0.927, 0.596, 0.621, 0.077, slate)
        box(u, 0.974, 0.62, 0.268, 0.017, 0.165, fr)
    flush(mn + "管理站 · 门卫、铁门与廊下")
    T = W


gate11(114.94, 209.689, pi, 2, -4.119, 4.248)
gate11(238.605, 157.319, 0, 5, -6.664, 6.453)
gate11(238.605, 145.423, pi, 6, -6.615, 6.831)
T = W
# South and north fences do not cross the main walkways.
for x, y, a, l in [
    (171.615, 145.05, pi / 2, 27.92),
    (183.36, 157.024, pi / 2, 20.08),
    (183.49, 143.163, pi / 2, 15.45),
    (118.727, 210.043, 0, 12.334),
    (66.839, 210.02, 0, 40.941),
]:
    T = W @ pose(x, y, 0, a)
    if x == 171.615:
        T = W @ pose(x, y - l, 0, a)
    if x == 183.49:
        T = W @ pose(x, y - l, 0, a)
    for j in range(ceil(l / 4.6)):
        xx = j * 4.6
        box(xx, 0, 0.088, 0.343, 0.361, 2.038, bal)
        box(xx, 0, 2.137, 0.436, 0.441, 0.123, curb)
        scrollpanel(xx + 0.16, min(xx + 4.44, l))
    if x == 171.615:
        placard(l - 5.422, -0.276, 0.792, 10.618, 0.886, "fire")
    flush("公寓院界 · 铁花、方柱和横幅")
T = W
placard(227.084, 157.831, 1.415, 7.963, 0.789, "sign11")
for u in [223.16, 230.973]:
    cyl(u, 157.839, 0.118, 0.035, 2.156, railmt, 7)
# Existing bulletin rack across Heyuan, photographed obliquely in panorama 22.
T = W @ pose(66.867, 193.071, 0, -pi / 2)
for j in range(7):
    x = (j - 3) * 2.114
    box(x, -0.011, 0.843, 2.09, 0.115, 1.499, alu)
    placard(x, -0.075, 0.931, 1.929, 1.251, "info" + str(2 + j % 3))
    for u in [-1.021, 1.021]:
        box(x + u, -0.049, 0.118, 0.092, 0.176, 2.633, steel)
    if j in [0, 2, 4, 6]:
        placard(x + 0.946, -0.166, 0.822, 0.26, 1.661, "word")
    for u in [-0.645, 0.094, 0.776]:
        rod((x + u, 0, 2.317), (x + u, -0.863, 2.758), 0.028, steel)
T = W @ pose(235.328, 163.844, 0, pi / 2)
for j in range(3):
    u = (j - 1) * 1.469
    box(u, 0, 0.743, 1.436, 0.151, 1.352, slate)
    placard(u, -0.078, 0.785, 1.341, 1.256, "info" + str(2 + j))
for u in [-2.202, 0, 2.202]:
    box(u, 0, 0.075, 0.081, 0.117, 2.537, steel)
box(0, 0, 2.553, 4.963, 1.444, 0.13, slate)
flush("公寓 · 校道实拍宣传栏与告示")
T = W
for i in range(9):
    bike11("11 号楼 · 停放单车", 213.04 + i * 1.219, 152.836 + R(-0.3, 0.28), R(0.817, 2.121))
for i in range(9):
    bike11("学生宿舍 · 门旁单车", 244.842 + i * 0.84, 146.39 + R(-0.15, 0.15), R(0.8, 1.949))
# A lower directional sun gives the dorms' south-facing balconies contact shadows.
lsun = bpy.data.lights.new("生活区 · 上午斜射", "SUN")
lsun.color = (1, 0.922, 0.831)
lsun.angle = 0.065
osun = bpy.data.objects.new(lsun.name, lsun)
collection.objects.link(osun)
osun.matrix_world = (
    W @ pose(0, 0, 180) @ vv(-0.51, 0.836, -1.064).to_track_quat("-Z", "Y").to_matrix().to_4x4()
)
lsun.energy = 0
