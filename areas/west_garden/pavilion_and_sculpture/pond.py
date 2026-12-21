group("172 | 西园 · 池腰石桥、睡莲与驳岸")
random.seed(50216)
T = W
water15 = "西园 · 近岸细波与倒影"
p = mat(water15, "1d281b", 0.052, 0.176)
p.inputs["IOR"].default_value = 1.34
p.inputs["Coat Weight"].default_value = 0.35
p.inputs["Coat Roughness"].default_value = 0.042
tc = node("TexCoord", -1318, 44).outputs["Object"]
f = node("VectorMath", -1190, -330)
f.operation = "MULTIPLY"
f.inputs[1].default_value = (1.6, 4.4, 1.0)
link(tc, f.inputs[0])
a0 = noise(f.outputs[0], 1.28, -939, -410, 3)
d2 = noise(tc, 0.236, -932, 226, 3)
link(ramp(d2, "151c13", "3b4429"), p.inputs[0])
nm0 = bump(p, a0, 0.008, 0.39)
bump(p, noise(tc, 39.2, -836, -721, 2), 0.00134, 0.17, nm0)
poly(shore, 0.052, 0.094, water15)
flush("为学楼西 · 镜水双湾")
if sum(x * v - y * u for (x, y), (u, v) in zip(shore, shore[1:] + shore[:1])) > 0:
    nh *= -1
pads = []
reeds = []
bankgrass = []
for j, ((x, y), (dx, dy)) in enumerate(zip(shore, nh)):
    if abs(x - bx) < 0.94 and abs(y - by) < 3:
        continue
    t = atan2(dy, dx)
    for k in range(2):
        a = R(-0.07, 0.22) if k == 0 else R(0.3, 0.64)
        if k and (sin(j * 0.191) + cos(j * 0.37) < -0.27):
            continue
        w = R(0.36, 0.89) if not k else R(0.23, 0.75)
        h = R(0.25, 0.50) + 0.12 * sin(j * 0.3) ** 6
        spr(
            stonepts,
            rockpool,
            x + dx * a + R(-0.121, 0.12),
            y + dy * a + R(-0.147, 0.14),
            0.059 if k else -0.081,
            w,
            R(0.34, 0.81),
            h,
            choice([0, 1, 2, 3, 4, 5, 6, 6]),
            0.247,
            t + pi / 2 + R(-0.51, 0.51),
        )
    for k in range(4):
        a = R(0.41, 1.42)
        xx = x + dx * a + R(-0.275, 0.27)
        yy = y + dy * a + R(-0.275, 0.27)
        if not dry(xx, yy, 0.37) or not free15(xx, yy, 0.084):
            continue
        bankgrass.append(
            ((xx, yy, val15(xx, yy) - 0.006), (0, 0, R(0, tau)), (0.62, 0.57, R(0.5, 1)), randint(0, 5))
        )
        if sin(j * 0.21) > 0.46 and k < 2:
            w = R(0.23, 0.64)
            spr(frns, fern15, xx, yy, val15(xx, yy) - 0.03, w, w, R(0.183, 0.44))
# Clusters transcribed from the openings in the drone image. Keep the middle of the water clear.
for u, v, r1, r2, ct in [
    (109, 224, 42, 29, 113),
    (228, 250, 49, 25, 98),
    (295, 290, 38, 36, 87),
    (153, 314, 80, 55, 168),
    (151, 388, 43, 27, 69),
    (245, 364, 38, 28, 63),
    (208, 533, 34, 25, 74),
    (278, 640, 62, 45, 301),
    (330, 632, 30, 32, 97),
    (387, 594, 42, 34, 194),
    (477, 592, 35, 32, 143),
    (420, 687, 72, 53, 382),
    (485, 743, 39, 66, 204),
    (479, 853, 49, 41, 171),
    (324, 840, 38, 21, 64),
    (230, 707, 24, 33, 38),
]:
    for j in range(ct):
        a = R(0, tau)
        r = sqrt(R(0, 1)) * (1 + 0.163 * sin(3 * a) + 0.219 * cos(4 * a + v))
        x, y = pixelw(u + r * r1 * cos(a), v + r * r2 * sin(a))
        if val15(x, y, dist) > -0.26:
            continue
        w = R(0.40, 0.926)
        pads.append(
            (
                (x, y, 0.15 + R(0, 0.009)),
                (R(-0.061, 0.061), R(-0.054, 0.05), R(0, tau)),
                (w, w, w),
                randint(0, 6),
            )
        )
for u, v, n in [
    (58, 266, 16),
    (209, 201, 12),
    (327, 276, 17),
    (276, 411, 8),
    (150, 523, 10),
    (339, 518, 14),
    (542, 684, 27),
    (547, 803, 18),
    (288, 891, 22),
    (213, 735, 17),
    (187, 660, 9),
]:
    a, b = pixelw(u, v)
    j = int(np.argmin(np.sum((sh - [a, b]) ** 2, axis=1)))
    for i in range(n):
        k = (j + randint(-3, 3)) % len(sh)
        x, y = sh[k] + nh[k] * R(-0.43, 0.12) + np.array([R(-0.17, 0.17), R(-0.17, 0.17)])
        f = R(0.64, 1.35)
        reeds.append(((x, y, 0.141), (0, 0, R(0, tau)), (f, f, f), randint(0, 6)))
newpoints("水岸 · 菖蒲和长叶水草", reeds)
newpoints("水岸 · 缺刻和叶脉睡莲", pads)
# Narrow slab bridge, stepped abutments, inset tread edges. The axis follows the paths.
T = W @ pose(bx, by, 0, ba)
side15 = material14("西园 · 润湿的桥侧石", "353531", "686662", 17, 0.76, 0.007)
box(0, 0, 0.554, 1.553, 4.04, 0.219, side15)
for i in [-1, 1]:
    box(0, i * 2.117, 0.045, 1.716, 0.733, 0.607, side15)
    for j in range(4):
        y = i * (3.067 - 0.324 * j)
        z = 0.432 + j * 0.104
        box(0, y, 0.162, 1.49, 0.33, z - 0.147, gran2)
        box(0, y, z + 0.009, 1.474, 0.331, 0.043, gran)
        for l in range(3):
            box(0, y + i * (0.14 - l * 0.014), z + 0.052, 1.377, 0.006, 0.002, slit)
    for side in [-1, 1]:
        thick((side * 0.801, i * 3.22, 0.536), (side * 0.801, i * 1.648, 0.956), 0.143, 0.183, side15)
        thick((side * 0.801, i * 3.22, 0.634), (side * 0.801, i * 1.648, 1.054), 0.152, 0.02, slit)
    box(i * 0.799, 0, 0.763, 0.141, 3.342, 0.273, side15)
    box(i * 0.799, 0, 1.034, 0.152, 3.359, 0.022, slit)
for j in range(8):
    y = -1.497 + j * 0.428
    box(0, y, 0.769, 1.452, 0.424, 0.068, gran)
flush("西园 · 池腰石桥与两端踏步", 0.004)
T = W
# Stepped masonry water feature visible at the foot of the wooded slope.
j = int(np.argmin(np.sum((sh - [-125, 21.8]) ** 2, axis=1)))
a, b = sh[j]
ang = atan2(-nh[j, 0], nh[j, 1])
T = W @ pose(a, b, 0, ang)
box(0, 0.353, 0.06, 3.49, 1.04, 1.276, side15)
for j in range(5):
    for i in range(9):
        pt = (
            inv
            @ T
            @ vv(-1.66 + i * 0.415 + (0.125 if j % 2 else 0), -0.11 + R(-0.09, 0.036), 0.067 + 0.246 * j)
        )
        spr(
            stonepts,
            rockpool,
            *pt,
            R(0.317, 0.681),
            R(0.289, 0.485),
            R(0.23, 0.51),
            choice([0, 1, 4, 6]),
            0.21,
            ang + R(-0.65, 0.56),
        )
for j in range(7):
    box(-1.49 + j * 0.496, 0.324, 1.327, 0.484, 1.172, 0.132, gran2)
for side in [-1, 1]:
    box(1.621 * side, 0.268, 1.374, 0.197, 1.181, 0.285, side15)
flush("西园 · 对岸叠石水台与压顶", 0.014)
T = W
for cob in rockpool[0].objects:
    for mt0 in cob.data.materials:
        if not mt0 or "西园调整" in mt0:
            continue
        mt0["西园调整"] = 1
        nodes(mt0)
        p0 = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None)
        if p0 and p0.inputs[0].links:
            hue0 = node("HueSaturation", -352, 337)
            hue0.inputs["Saturation"].default_value = 0.435
            hue0.inputs["Value"].default_value = 0.822
            link(p0.inputs[0].links[0].from_socket, hue0.inputs["Color"])
            link(hue0.outputs[0], p0.inputs[0])
field15("西园 · 天然岸石和亭前立石", rockpool, stonepts)
