T = SEA
group("92 | 海苑餐厅 · 弧幕、玻璃雨篷与西楼")
random.seed(23721)
# Surveyed arc intersects the two end towers. The service wing is two storeys above the dining hall.
rr = 19.86
yc = 5.63
ang = radians(66)
Nbay = 28


def radial(a, r, z):
    return (r * sin(a), yc - r * cos(a), z)


def curvedrow(r, z, h, m):
    for j in range(Nbay):
        a = -ang + 2 * ang * j / Nbay
        b = a + 2 * ang / Nbay
        pts = [radial(t, r, d) for t, d in [(a, z), (b, z), (b, z + h), (a, z + h)]]
        build(pts, [(0, 1, 2, 3)], m)


for j in range(4):
    h = 0.588 + j * 4.381
    poly(
        [(-18.31, 6)]
        + [radial(t, rr - 0.054, 0)[:2] for t in np.linspace(-ang, ang, Nbay + 1)]
        + [(18.31, 6)],
        h - 0.281,
        0.281,
        cream0 if j < 3 else pave,
    )
for k in range(3):
    z = 0.595 + k * 4.381
    for i in range(3):
        z1 = z + i * 1.461
        curvedrow(rr, z1, 1.469, em)
        curvedrow(rr + 0.017, z1 - 0.032, 0.063, steel0)
    curvedrow(rr - 0.012, z + 3.908, 0.5, jade)
    curvedrow(rr + 0.023, z - 0.102, 0.13, dark)
    for side0 in [-1, 1]:
        box(18.138 * side0, 1.365, z, 0.239, 9.25, 4.389, ash)
curvedrow(rr + 0.027, 13.717, 0.262, slate)
for j, t in enumerate(np.linspace(-ang, ang, Nbay + 1)):
    rod(radial(t, rr + 0.029, 0.54), radial(t, rr + 0.029, 13.93), 0.033, steel0, 7)
    if j % 3 == 1:
        rod(radial(t, rr - 0.363, 0.55), radial(t, rr - 0.363, 13.665), 0.148, slate, 12)
    # Radial brackets and steel tiebacks.
    for u in [0, 0.135]:
        rod(radial(t, rr, 5.07 - u), radial(t, rr + 3.49, 4.863 - u), 0.046, alu, 8)
    rod(radial(t, rr, 4.72), radial(t, rr + 3.49, 4.828), 0.059, metal, 8)
    if j % 2 == 1:
        for k in [-1, 1]:
            rod(
                radial(t, rr + 0.038, 7.11),
                radial(t + k * ang / Nbay * 1.56, rr + 3.183, 4.969),
                0.028,
                steel,
                9,
            )
            rod(radial(t, rr + 0.04, 6.878), radial(t, rr + 0.04, 7.326), 0.066, steel, 8)
    if j < Nbay:
        tt = t + 2 * ang / Nbay
        for k in range(3):
            a = rr + k * 1.155
            b = a + 1.155
            build(
                [radial(q, r, 5.131 - 0.064 * (r - rr)) for q, r in [(t, a), (t, b), (tt, b), (tt, a)]],
                [(0, 1, 2, 3)],
                "海苑 · 连窗",
            )
            rod(
                radial(t, b, 5.105 - 0.064 * (b - rr)),
                radial(tt, b, 5.105 - 0.064 * (b - rr)),
                0.034,
                metal,
                6,
            )
        rod(radial(t, rr + 3.505, 4.834), radial(tt, rr + 3.505, 4.834), 0.082, alu, 9)
for j in range(3):
    ringpart(
        0,
        yc,
        rr - 0.099,
        rr + 4.307 - j * 0.367,
        -pi / 2 - ang,
        -pi / 2 + ang,
        0.107 + j * 0.16,
        0.16,
        stone,
        84,
    )
box(0, -14.427, 0.57, 6.149, 0.38, 3.361, shadow)
doors(0, -14.65, 0.596, 5.91, 3.17, 6, curtain9, metal)
box(0, -14.704, 3.241, 7.79, 0.171, 0.847, red0)
pic10(0, -14.795, 3.265, 7.75, 0.798, "entryband")
for k in [-1, 1]:
    for u in np.arange(0.37, 3.15, 0.584):
        box(k * (u + 2.988), -14.409, 0.61, 0.034, 0.078, 2.644, steel0)
    x = k * 3.16
    rod((x, -14.68, 3.674), (x + k * 0.573, -15.22, 4.367), 0.022, steel)
    build(
        [
            (x + k * 0.573, -15.22, 4.367),
            (x + k * 0.431, -15.075, 4.182),
            (x + k * 0.987, -15.117, 3.868),
            (x + k * 1.142, -15.25, 4.115),
        ],
        [(0, 1, 2, 3)],
        "旗帜",
    )
flush("海苑 · 二十八跨弧幕、环形台阶、拉杆和雨篷")
# West stair tower and the perforated screen beside its vertical inscription
rect10(-30.95, 30.1, 5.91, 22.21, 0.072, 21.78, tea)
parapet(-0.425, 14.06, 61.53, 16.527, 21.89, 0.791, ash)
rect10(-30.971, -18.175, -5.47, 6.12, 0.107, 21.728, tea)
parapet(-24.57, 0.27, 12.924, 11.63, 21.884, 0.512, tea)
rect10(-30.961, -23.136, -10.14, -4.63, 0.106, 23.882, tea)
parapet(-27.07, -7.44, 8.04, 5.71, 23.91, 0.404, cloud)
band(-28.077, -10.197, 0.657, 1.929, 22.181, 1, alu, "外窗3", 0)
for j in range(15):
    box(-28.08, -10.264, 0.736 + j * 1.471, 1.983, 0.047, 0.051, alu)
for j in range(6):
    for k in range(4):
        x = -26.25 + k * 0.742
        z = 15.983 + j * 0.898
        box(x, -10.158, z, 0.403, 0.075, 0.399, slate)
        box(x, -10.201, z + 0.025, 0.351, 0.024, 0.32, shadow)
T = SEA @ pose(-30.96, -10.128, 0, -pi / 2)
# coordinate along west wall runs south, the inscription reads down the south-west arris
band(-3.813, -0.036, 0.648, 3.136, 22.23, 4, alu, "外窗2", 0)
for j in range(16):
    box(-3.813, -0.105, 0.772 + j * 1.429, 3.166, 0.071, 0.059, alu)
for j in range(18):
    u = -14.67 - j * 0.955
    box(u, -0.224, 1.127, 0.128, 0.44, 19.664, "海苑 · 陶板")
    for k in range(26):
        if random.random() < 0.74:
            box(u + 0.46, -0.268, 1.235 + k * 0.749, 0.942, 0.113, 0.09, "海苑 · 陶板")
for z in [3.02, 7.29, 11.55, 15.874, 19.93]:
    band(-10.24, -0.061, z, 1.34, 1.931, 2, alu)
T = SEA
upright("海苑餐厅", -29.98, -10.205, 10.069, 1.388, 1.981, 3.002, "海苑 · 湖蓝字", 0.138)
box(-24.88, -10.261, 0.598, 3.395, 0.195, 2.993, shadow)
doors(-24.88, -10.409, 0.609, 3.13, 2.903, 4, curtain9)
for k in range(7):
    box(-26.824 + 0.658 * k, -11.227, 3.841, 0.051, 2.375, 0.151, metal)
box(-24.929, -11.196, 3.921, 4.127, 2.395, 0.051, clear9)
stairs(-24.942, -12.919, 0.11, 4.647, 3, 0.396, 0.161)
box(-24.944, -10.971, 0.086, 4.64, 1.564, 0.498, stone)
for j in range(15):
    x = -16.275 + j * 3.141
    for z in [14.103, 18.2]:
        band(x, 5.844, z, 1.022, 3.117, 2, alu, None, 0.757)
        box(x, 5.773, z - 0.037, 1.088, 0.283, 0.093, slab)
    if j % 3 == 0:
        roofpipe(x - 1.12, 5.764, 21.71)
rect10(18.04, 26.92, -4.56, 6.07, 0.11, 14.32, tea)
parapet(22.48, 0.778, 8.914, 10.631, 14.464, 0.56, cloud)
band(20.25, -4.64, 1.295, 4.116, 11.269, 5, jade, "外窗3")
for z in np.arange(1.23, 12.91, 1.403):
    box(20.25, -4.735, z, 4.19, 0.086, 0.076, jade)
for z in np.arange(0.97, 14.02, 2.46):
    band(25.589, -4.64, z, 1.273, 1.806, 2, fr)
T = SEA @ pose(30.11, 5.919, 0, pi / 2)
for j in range(5):
    for i in range(4):
        band(2.21 + i * 3.89, -0.026, 1.394 + j * 4.061, 2.07, 2.656, 3, fr)
T = SEA @ pose(-0.19, 22.22, 0, pi)
for j in range(5):
    for i in range(17):
        band(-26.79 + i * 3.36, -0.026, 1.553 + j * 4.12, 2.157, 2.414, 3, fr)
T = SEA
for x in np.arange(-15.1, 17, 3.122):
    box(x, 2.43, 13.743, 0.039, 6.89, 0.023, curb)
for x in [-26.812, 25.42]:
    box(x, 19.859, 21.91, 7.805, 0.317, 2.786, cloud)
    for k in [-1, 0, 1]:
        box(x + 3.632 * k, 17.983, 21.88, 0.293, 3.77, 2.83, cloud)
    box(x, 18.02, 24.66, 7.918, 4.534, 0.276, cloud)
    for k in [-1, 1]:
        cyl(x + k * 2.474, 18.379, 24.913, 0.271, 1.96, metal)
for x, y, n, k in [
    (-11.46, 9.09, 10, 3),
    (12.8, 17.15, 6, 2),
    (-21.555, 12.173, 4, 2),
    (20.116, -2.182, 4, 1),
]:
    services(x, y, n, k, 14.477 if y < 0 else 21.932)
for j in range(6):
    box(-0.89, 15.537 + j * 0.316, 22.036, 43.227, 0.203, 0.184, alu)
for k in [-1, 1]:
    box(3.871 * k, 13.772, 21.926, 2.142, 5.308, 0.959, slate)
    box(3.871 * k, 13.772, 22.88, 2.252, 5.37, 0.091, alu)
flush("海苑 · 塔楼、陶板格栅、开孔立面与屋面机组")
