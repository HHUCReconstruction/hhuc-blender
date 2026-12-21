T = HD
group("80 | 厚德楼 · 五层主翼与两侧教学楼")


def facade9(x, y, w, z=0, n=4, cols=8, solid=ice):
    box(x, y + 0.39, z, w, 0.52, 4.02 * n + 0.47, solid)
    for i in range(n):
        for j in range(cols):
            u = x - w / 2 + (j + 0.5) * w / cols
            dz = z + 0.99 + 4.02 * i
            band(u, y + 0.015, dz, w / cols * 0.732, 2.34, 2, jade, None, 0.48)
            box(u, y + 0.054, dz - 0.077, w / cols * 0.76, 0.25, 0.08, metal)
        box(x, y + 0.122, z + 0.24 + i * 4.02, w, 0.03, 0.022, seam)
    for j in range(2, cols, 3):
        cyl(x - w / 2 + j * w / cols, y - 0.061, z + 0.16, 0.067, 4.02 * n + 0.26, metal, 10)


def drape(a, b, y, z, h):
    for k in range(int((b - a) / 0.102)):
        u = a + k * 0.102
        r = 0.046 * cos(2.31 * k)
        box(u, y + r, z, 0.112, 0.046, h, "帘" + str(choice([2, 3, 3, 4])))


def school(x, y, z, w, h, n=12, front=True):
    plane(x, y + 2.12, z - 0.13, w + 0.09, h + 0.48, shadow)
    for k in [-1, 1]:
        box(x + k * (w / 2 + 0.014), y + 1.03, z, 0.105, 2.12, h, ash)
    box(x, y + 1.06, z - 0.148, w, 2.4, 0.15, ice)
    box(x, y + 1, z + h, w, 2.2, 0.14, cloud)
    band(x, y, z, w, h, n, jade, curtain9, 0.463, 0.098, 0.054)
    for k in range(n):
        u = x - w / 2 + w / n * (k + 0.5)
        rr = R(0, 1)
        if rr < 0.54:
            drape(u - w / n * 0.49, u + w / n * R(-0.18, 0.48), y + 0.25, z + 0.01, h - 0.018)
        if rr > 0.94:
            plane(u, y - 0.03, z + 0.078, w / n - 0.09, h * 0.419, shadow)
        if k % 4 == 0:
            for l in [-1, 0, 1]:
                box(u + l * 0.113, y + 1.2, z + h - 0.28, 0.06, 1.06, 0.038, "东区 · 背光")
    if front:
        for zz in [0.18, 0.39, 0.6, 0.81]:
            box(x, y + 0.11, z + zz, w, 0.027, 0.025, steel)
        for u in np.linspace(x - w / 2, x + w / 2, n + 1):
            box(u, y + 0.11, z, 0.029, 0.038, 0.825, steel)
    box(x, y - 0.04, z - 0.05, w + 0.1, 0.227, 0.06, alu)


hx = -22.8
box(hx, 13.1, -0.08, 31.2, 17.8, 20.82, ice)
for a in [-38.22, -7.38]:
    box(a, 1.77, 0.06, 0.364, 5.52, 20.81, ice)
for k in [-1, 1]:
    u = hx + k * 14.565
    box(u, -0.842, 4.4, 2.08, 0.55, 14.74, ice)
    for i in range(15):
        box(u, -1.124, 4.64 + i * 0.962, 2.05, 0.027, 0.019, seam)
    box(u, -0.61, 0, 0.54, 0.67, 4.4, ice)
for i in range(3):
    z = 4.38 + 4.1 * i
    box(hx, -0.59, z, 27.155, 0.59, 1.595, mid)
    box(hx, -0.91, z, 27.32, 0.38, 0.15, ice)
    box(hx, 0.82, z, 27.2, 2.66, 1.59, mid)
    for dx, ww, ct in [(-8.393, 10.088, 11), (0, 6.51, 7), (8.393, 10.088, 11)]:
        school(hx + dx, -0.746, z + 1.59, ww, 2.516, ct)
    flush("北翼 · 第%d层长窗、纱帘与护栏" % (i + 2))
for u in [-13.57, -3.37, 3.37, 13.57]:
    box(hx + u, -1.04, 4.38, 0.224, 0.46, 13.65, ice)
box(hx, -0.58, 16.674, 27.11, 0.58, 1.18, mid)
box(hx, -0.958, 17.84, 27.6, 0.56, 0.215, ice)
box(hx, 0.33, 17.8, 31, 1.21, 3.062, ice)
for i in range(5):
    x = hx + (i - 2) * 5.76
    band(
        x,
        -0.378,
        18.204,
        5.12 if i in [1, 2, 3] else 3.71,
        1.99,
        6 if i in [1, 2, 3] else 4,
        jade,
        None,
        0.4,
    )
    box(x - 2.88, -0.821, 20.14, 0.23, 1.48, 0.33, mid)
box(hx, -0.61, 20.41, 31.78, 2.23, 0.235, ice)
box(hx, -1.738, 20.398, 31.84, 0.134, 0.417, ice)
box(hx, 0.94, 4.163, 31.23, 4.05, 0.242, ice)
for u in [-12, -6, 6, 12]:
    box(hx + u, 0.375, -0.05, 5.92, 0.47, 1.05, mid)
    school(hx + u, 0.107, 1.0, 5.34, 2.73, 6, False)
    box(hx + u, 0.36, 3.729, 5.92, 0.51, 0.463, ice)
for u in [-15, -9, -3, 3, 9, 15]:
    box(hx + u, 0.36, -0.02, 0.509, 0.94, 4.32, ice)
box(hx, 1.092, -0.08, 6.19, 4.75, 1.34, floor0)
box(hx, 2.975, 1.26, 6.19, 0.55, 3.0, cloud)
box(hx - 1.2, 2.673, 1.26, 2.45, 0.14, 2.24, shadow)
box(hx + 0.94, 2.64, 3.42, 2.42, 0.1, 0.38, seal)
rail((hx - 3.02, -1.283, 1.26), (hx + 3.02, -1.283, 1.26), 1.093, 0.153, 0.014)
for k in [-1, 1]:
    for j in range(8):
        box(hx + k * (3.16 + 0.32 * j), -0.275, -0.018, 0.322, 2.02, 1.278 - j * 0.1575, floor0)
    rail((hx + 3 * k, -1.28, 1.26), (hx + 5.56 * k, -1.28, 0), 1.093, 0.169, 0.013)
flush("北翼 · 首层内凹平台、双侧梯与顶层出檐", 0.009)
# East classroom wing and glazed semicircular stair.
box(-48.25, 13.405, -0.06, 19.70, 16.95, 16.51, ice)
facade9(-48.25, 4.61, 19.7, cols=9)
T = HD @ pose(-58.15, 13.415, 0, -pi / 2)
facade9(0, 0, 17.07, cols=6)
T = HD


def curved9(px, py, rx, ry, a0, a1, seg, levels, m=tinted, strip=metal):
    global T
    t = T
    for j in range(seg):
        a = a0 + (a1 - a0) * j / seg
        b = a0 + (a1 - a0) * (j + 1) / seg
        x = px + rx * cos(a)
        y = py + ry * sin(a)
        u = px + rx * cos(b)
        v = py + ry * sin(b)
        w = hypot(x - u, y - v)
        T = t @ pose((x + u) / 2, (y + v) / 2, 0, atan2(v - y, u - x))
        for z, zt in zip(levels, levels[1:]):
            plane(0, 0, z, w + 0.003, zt - z, m)
            box(0, -0.016, z, w + 0.01, 0.061, 0.047, strip)
        box(-w / 2, -0.024, levels[0], 0.053, 0.094, levels[-1] - levels[0], strip)
    T = t


curved9(
    -51.98,
    4.22,
    3.067,
    3.23,
    pi,
    2 * pi,
    18,
    [0, 1.17, 3.46, 4.07, 5.23, 7.48, 8.11, 9.24, 11.47, 12.16, 13.31, 15.55, 16.72],
    tinted,
    jade,
)
for z in [0, 4.02, 8.04, 12.06, 16.26]:
    cyl(-51.98, 4.223, z, 3.106, 0.183, dark, 56)
for x in [-54.9, -49.06]:
    box(x, 4.55, 0, 0.24, 1.25, 16.61, jade)
cyl(-51.98, 4.225, 0.04, 0.33, 16.42, ice)
for j in range(92):
    a = j * pi / 11
    T = HD @ pose(-51.98, 4.22, 0.173 * j, a)
    box(1.45, 0, 0, 2.46, 0.455, 0.139, ash)
T = HD
parapet(-48.25, 13.39, 19.93, 17.53, 16.48)
flush("东翼 · 四层教室与半圆玻璃楼梯间")
box(10.84, 14.966, 8.22, 36.08, 14.07, 8.315, ice)
box(17.972, 14.966, 0.005, 21.816, 14.07, 8.217, ice)
box(-0.09, 17.777, 0.005, 14.22, 8.448, 8.217, ice)
for i in range(4):
    z = i * 4.02 + 1
    for x in [-5.7, -4.68, 21.89, 22.912, 27.91] if i >= 2 else [21.89, 22.912, 27.91]:
        band(x, 7.829, z, 0.49, 2.36, 1, jade, None, 0.48)
    for j in range(4):
        if i < 2 and j < 2:
            continue
        x = 0.057 + j * 6.066
        band(x, 7.806, z, 5.28, 2.42, 5, jade, None, 0.49)
for j in range(13):
    box(-7.1 + j * 2.958, 7.825, 16.43, 0.251, 0.312, 1.27, ice)
box(10.72, 7.82, 17.627, 36.1, 0.39, 0.23, ice)
for x in [-6.68, 5.806, 21.103, 26.21]:
    cyl(x, 7.64, 8.24 if x < 7 else 0.18, 0.075, 8.46 if x < 7 else 16.52, metal, 12)
parapet(10.839, 14.917, 36.07, 14.23, 16.54, 0.272)
box(-0.1, 16.63, 16.55, 14.34, 10.74, 4.16, ice)
for i in range(7):
    band(-6.34 + i * 2.057, 11.19, 17.185, 1.46, 2.68, 2, jade, None, 0.47)
parapet(-0.1, 16.63, 14.46, 10.79, 20.735)
T = HD @ pose(28.898, 14.93, 0, pi / 2)
facade9(0, 0, 14, cols=5)
T = HD
flush("西翼 · 楼梯窄窗、屋顶透空框架和退台")
# The southern elevation visible opposite Zhuoyue in panorama 53.
T = HD @ pose(0, 22.22, 0, pi)
facade9(48.25, 0, 19.7, cols=8)
facade9(-18, 0, 21.6, cols=9)
for j in range(5):
    z = j * 4.085
    box(22.8, 0.218, z, 31.2, 0.265, 0.96, ice)
    band(22.8, -0.033, z + 1, 26.35, 2.54, 29, jade, None, 0.45)
    for u in np.arange(10, 36, 1.97):
        if R(0, 1) < 0.65:
            for jj in range(random.randrange(3, 10)):
                box(
                    u - 0.408 + jj * 0.087,
                    -0.055 + 0.015 * cos(jj * 2.2),
                    z + 1.08,
                    0.091,
                    0.036,
                    2.39,
                    "帘" + str(choice([1, 1, 5])),
                )
    box(22.8, 0.22, z + 3.53, 31.2, 0.29, 0.57, mid)
    for u in [8.06, 37.54]:
        band(u, -0.011, z + 1.04, 0.502, 2.422, 1)
    for u in [7.34, 9.41, 36.18, 38.26]:
        box(u, -0.09, z, 0.29, 0.337, 4.1, ice)
    for u in [-5, -1, 3.239]:
        band(u, 0.033, z + 1.64, 3.3, 1.21, 3, jade, None, 0.484)
for x in [6.9, 38.519, -7.738]:
    cyl(x, -0.269, 0, 0.079, 20.49, metal)
flush("南立面 · 53 号全景长窗、开间与雨落管")
T = HD
parapet(hx, 10.802, 31.43, 22.787, 20.835, 0.796)
for j in range(10):
    a = j * pi / 10
    b = (j + 1) * pi / 10
    y = 10.15 + 2.15 * cos(a)
    v = 10.15 + 2.15 * cos(b)
    z = 20.986 + 0.69 * sin(a)
    k = 20.986 + 0.69 * sin(b)
    build(
        [(-38.24, y, z), (-7.24, y, z), (-7.24, v, k), (-38.24, v, k)], [(0, 1, 2, 3)], "东区 · 透光顶"
    )
    for x in np.linspace(-38.24, -7.24, 22):
        rod((x, y, z + 0.028), (x, v, k + 0.028), 0.034, metal, 7)
for y in [3.15, 7.68, 12.56, 17.61]:
    box(hx, y, 20.836, 30.79, 0.087, 0.036, seam)
for x in np.arange(-36.62, -6.45, 4.57):
    box(x, 16.91, 20.842, 0.129, 9.36, 0.036, seam)
services(8.373, 14.28, 7, 4, 16.553)
services(-41.436, 10.66, 2, 6, 16.5)
flush("厚德楼 · 纵向弧形采光带、机组和卷材屋面")
# The west pavilion has a rotated elliptical plan and a broken ring at the link.
T = HD @ pose(18.41, -3.02, 0, -0.7)
rx, ry = 12.37, 8.136


def ellipse9(a, r=0):
    return ((rx + r) * cos(a), (ry + r) * sin(a))


for z, h, m in [(-0.054, 0.402, slate), (4.32, 0.459, slate), (9.136, 0.33, roof)]:
    poly([ellipse9(a) for a in np.linspace(0, tau, 108, endpoint=False)], z, h, m)
for h in [0.296, 4.2, 4.466, 4.716, 8.66, 8.903, 9.156, 9.397]:
    for i in range(84):
        line9(ellipse9(i * tau / 84, 0.076), ellipse9((i + 1) * tau / 84, 0.076), 0.084, h, 0.081, metal)
curved9(0, 0, rx, ry, 0, tau, 60, [0.305, 3.985, 4.49, 5.023, 8.598, 9.343], tinted, alu)
for j in range(19):
    x, y = ellipse9(j * tau / 19, -0.62)
    cyl(x, y, 0.24, 0.15, 9.04, seam)
for j in range(82):
    a = 2.99 + j * 5.658 / 82
    b = 2.99 + (j + 1) * 5.658 / 82
    poly(
        [ellipse9(a, -1.614), ellipse9(a, 0.26), ellipse9(b, 0.26), ellipse9(b, -1.614)],
        10.738,
        0.15,
        metal,
    )
    line9(ellipse9(a, 0.272), ellipse9(b, 0.272), 0.05, 10.714, 0.203, alu)
    if j % 4 == 0:
        x, y = ellipse9(a, -0.66)
        cyl(x, y, 9.409, 0.118, 1.343, alu, 12)
        line9(ellipse9(a, -1.63), ellipse9(a, 0.21), 0.119, 10.662, 0.1, alu)
cyl(0, 0, 0, 4.16, 9.254, shadow, 42)
flush("西侧附楼 · 椭圆玻璃幕墙、横向饰带与弧形冠檐")
T = HD
