T = W
group("35 | 为学楼 · 林下地被及连廊节点")
# Attachment of bridging decks to the exterior corridors and gardens.
for x, y, length in [
    (-22.51, 9.37, 3.12),
    (-22.51, -17.02, 3.05),
    (22, -12.12, 3.05),
    (27.45, 15.1, 3.05),
]:
    box(x, y, 4.03, length, 0.366, 0.063, "为学 · 连廊蓝色防滑层")
    box(x, y, 0.035, length, 0.757, 0.151, rd)
    box(x, y, 0.182, length, 0.467, 0.104, rd)
    box(x, y, 0.284, length, 0.276, 0.115, rd)
for x, y in [(-23.78, 9.28), (-20.93, 9.24), (23.754, -12.03), (20.316, -12.07)]:
    box(x, y, 4.04, 0.183, 0.289, 1.17, iv)
for x, y in [(-24.04, -1.1), (-20.98, 3.87), (23.49, -8.12), (23.5, -3.4)]:
    for k in range(6):
        a = R(0, tau)
        p = (x + 0.207 * cos(a), y + 0.209 * sin(a), 0.201)
        for j in range(18):
            a += R(-0.46, 0.46)
            q = (x + 0.251 * cos(a), y + 0.249 * sin(a), 0.361 + j * 0.187)
            rod(p, q, 0.014, "树身 | 悬铃木", 5)
            for u in range(6):
                v = Vector(q) + Vector((R(-0.065, 0.066), R(-0.065, 0.066), R(-0.061, 0.068)))
                rr = R(0.037, 0.092)
                t = R(0, tau)
                v1 = Vector((cos(t), sin(t), -0.61)) * rr
                v2 = Vector((-sin(t), cos(t), 0.05)) * rr * 0.747
                build(
                    [v, v + v1 + v2, v + v1 + Vector((0, 0, 0.021)), v + v1 - v2, v + v1 * 1.87],
                    [(0, 1, 2), (0, 2, 3), (1, 4, 2), (3, 2, 4)],
                    "绿篱叶0" + str(choice([1, 2, 3, 4, 5, 7])),
                )
            p = q
flush("连廊 · 入户收口、石阶及爬藤")
for y in [53.21, 42.33, 35.11, 28.84]:
    fall(-65.69, y, R(3.16, 5.53), "枫叶" if y > 40 else "香樟", 0.73)
    fall(-72.23, y - 1.29, R(3.42, 5.4), "tree_small", 0.79)
for j in range(4):
    y = R(-3, 43)
    for i in range(9):
        inst("麦冬", R(-67.19, -65.8), y + R(-1.2, 1.22), R(0.73, 1.4), 0.03)
for j in range(105):
    x = R(29.3, 59.1)
    y = R(-47.2, -22.44)
    inst("草甸", x, y, 0.394, 0.027, 2.06)
for j in range(115):
    x = R(-6.8, 6.73)
    y = R(-9.33, 8.45)
    if abs(y) > 5.67:
        inst("草甸", x, y, 0.314, 0.028, 1.763)
for i in range(150):
    x = R(-68.8, -64.55)
    y = R(-39, 47.81)
    if x > -67.39:
        inst("草甸", x, y, 0.386, 0.027, 1.668)
for x, y, z, pow, w in [
    (48, -31, 6.8, 1120, 13),
    (40, -28, 6.5, 875, 10),
    (-70, 14, 6.24, 730, 13),
    (-69.04, -10, 6.9, 634, 14),
    (-69.03, 48, 7.6, 950, 12),
]:
    area("林下漫射", (x, y, z), pow, w, (0.86, 0.926, 1))
# Reflected daylight under the dense shade of the western courtyard.
for px, py, pz, watts, size in [
    (-36, -5.2, 5.47, 1280, 11),
    (-38, 2.67, 4.48, 470, 7),
    (-28, -6.83, 5.2, 632, 8),
]:
    area("西院 · 林下反射光", (px, py, pz), watts, size, (0.835, 0.905, 1))
# Move individual shrubs clear of the narrow path on the southeastern verge.
for o in list(s.objects):
    if not o.name.startswith(("为学 · 绿篱", "为学 · shrub")):
        continue
    x, y, z = W.inverted() @ o.location
    if 45 < x < 59 and -34 < y < -21:
        a = Vector((46.03, -33.97)) if x < 51.2 else Vector((51.2, -27.96))
        b = Vector((51.2, -27.96)) if x < 51.2 else Vector((56.78, -23.5))
        side = Vector((a.y - b.y, b.x - a.x)).normalized()
        d = (Vector((x, y)) - a).dot(side)
        if abs(d) < 2.366:
            q = Vector((x, y)) + (copysign(2.485, d) - d) * side
            o.location = W @ Vector((q.x, q.y, z))
# Framing vegetation outside the photographic crop
for j in range(27):
    tree(R(-109, -98), R(-51, 59), R(8.12, 16.88), j % 2)
for j in range(21):
    tree(R(-103.1, -90.95), R(-82, -57.5), R(8.12, 16.88), j % 2)
# Low flowering plants in the stone urns
T = F
for sg in [-1, 1]:
    for k in range(66):
        a = R(0, tau)
        r = R(0.12, 0.741)
        x = sg * 7.14 + r * cos(a)
        y = -4.05 + r * sin(a)
        z = 1.51 + R(0, 0.15)
        cyl(x, y, 1.44, 0.006, z - 1.432, "绿篱叶03", 5)
        blob(x, y, z, 0.032, 0.038, 0.023, "蔷薇花" + str(choice([0, 2, 3, 4])), 6, 3, 0.17)
flush("石钵 · 小花")
T = W
