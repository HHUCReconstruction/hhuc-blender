run_part("north")


def capsule(x, y, a, z, h, r, d, num, name):
    global T
    T = Y @ pose(x, y, 0, a)
    pp = [(-r, d), (-r, 0)] + [(r * cos(i), r * sin(i)) for i in np.linspace(pi, tau, 43)[1:]] + [(r, d)]
    poly(pp, z, h, wt)
    poly(pp, z + h, 0.069, bm)
    rim(pp, z + h + 0.067, 0.32, 0.146, wt)
    for i in range(num):
        zz = z + 1.03 + i * 3.53
        win(0, zz, 1.116, 1.819, 2, False, 0.041, -r - 0.083)
        for xx in [-0.581, 0.581]:
            box(xx, -r + 0.019, zz, 0.083, 0.323, 1.819, iv)
        box(0, -r + 0.02, zz + 1.82, 1.24, 0.319, 0.118, iv)
    flush(name)
    T = Y


group("42 | 英才楼 · 南翼、外楼梯与集热器")
run_part("south")
at(-18.96, -45.83)
for j in range(26):
    x = j * 0.3
    box(x, 0, 0.045 + j * 0.156, 0.306, 2.41, 0.157, co)
    if j % 2 == 0:
        for k in [-1, 1]:
            cyl(x, 1.117 * k, 0.194 + j * 0.156, 0.019, 0.946, steel)
for k in [-1, 1]:
    for z in [0.265, 0.579, 1.133]:
        rod((0, k * 1.117, z), (7.75, k * 1.117, z + 4.019), 0.024, steel)
    box(8.175, k * 1.109, 0.03, 0.41, 0.436, 4.07, iv)
box(9.44, 0, 3.85, 3.94, 2.49, 0.26, co)
T = T @ pose(3.89, 0, 1.84) @ Matrix.Rotation(-atan(0.52), 4, "Y")
box(0, 0, -0.19, 8.802, 2.372, 0.213, ze)
flush("西南转角 · 室外直跑梯与栏杆", 0.004)
at()
group("43 | 英才楼 · 四座切角实验楼及连桥")


def hall(n, a, b, c, d, side=0, ch=1.86, entry=False):
    global T
    p = (
        [(a + ch, c), (b, c), (b, d), (a + ch, d), (a, d - ch), (a, c + ch)]
        if side == 0
        else [(a, c), (b - ch, c), (b, c + ch), (b, d - ch), (b - ch, d), (a, d)]
        if side == 1
        else rect(a, b, c, d)
    )
    cx = (a + b) / 2
    cy = (c + d) / 2

    def wide(v):
        return [(x + v * (1 if x > cx else -1), y + v * (1 if y > cy else -1)) for x, y in p]

    poly(wide(-0.56), 0.015, N3 - 0.19, "暗部")
    inner = wide(0.31)
    outer = wide(0.967)
    poly(outer, N3 - 0.334, 0.256, "檐底 | 灰泥")
    poly(outer, N3 - 0.079, 0.115, wt)
    for i, (e, f) in enumerate(zip(outer, outer[1:] + outer[:1])):
        line(e, f, 0.096, N3 - 0.344, 0.392, wt)
        a1 = inner[i]
        b1 = inner[(i + 1) % len(inner)]
        build(
            [(*e, N3 + 0.021), (*f, N3 + 0.021), (*b1, N3 + 0.529), (*a1, N3 + 0.529)],
            [(0, 1, 2, 3)],
            wt,
        )
        line(a1, b1, 0.191, N3 + 0.488, 0.073, co)
        line(a1, b1, 0.17, N3 + 0.032, 0.465, bm)
    poly(inner, N3 - 0.04, 0.175, bm)
    for y in np.arange(c + 0.28, d, 0.95):
        box(cx, y, N3 + 0.136, b - a - 2.1, 0.018, 0.007, "英才 | 卷材搭边")

    for e, f in zip(p, p[1:] + p[:1]):
        dx = f[0] - e[0]
        dy = f[1] - e[1]
        L = hypot(dx, dy)
        at(*e, atan2(dy, dx))
        if entry and abs(e[0] - a) < 0.001 and abs(dx) < 0.001:
            front(L, 3, 3, "lab", 1)
            w = (L - 2.141) / 2
            for off in [0, w + 2.141]:
                T = T @ pose(off)
                front(w, 1, 1, "lab")
                T = T @ pose(-off)
            box(L * 0.5, 0.165, 3.146, 2.14, 0.36, 1.197, wt)
            box(L * 0.5, 0.189, 0.415, 2.176, 0.148, 2.731, "为学 | 湖蓝漆门")
            for q in [-1, 1]:
                box(L * 0.5 + q * 0.514, 0.092, 0.51, 0.976, 0.096, 2.59, "为学 | 湖蓝漆门")
                box(L * 0.5 + q * 0.514, 0.035, 2.01, 0.801, 0.028, 0.928, gl + "1")
            for i in range(3):
                box(L * 0.5, -0.64 + i * 0.17, 0.071 + i * 0.116, 3.62, 1.36 - i * 0.34, 0.116, st)
        else:
            front(L, max(1, round(L / 6.8)), 3, "lab")
        flush(n + " · " + str(p.index(e) + 1))
        at()


hall("中央天井 · 双切角实验室", 29.11, 45.63, -25.63, -8.18, 0, 1.97, True)
hall("西南实验室", -22.62, -6.65, -37.67, -21.69, 0, 1.868)
hall("东天井实验室", 56.22, 70.26, -34.49, -19.94, 1, 1.631)
hall("东南实验室", 49.39, 64.43, -53.36, -41.363, 2)


# two enclosed stories over a real street-level passage, side lights and four slender piers
def linkblock(a, b, c, d, openbase, name):
    global T
    z = floorz(1) if openbase else 0
    body(a, b, c, d, 3, rf, z)
    if openbase:
        rt(a, b, c, d, z - 0.309, 0.345, "檐底 | 灰泥")
    for x, y, A in [(a, d, -pi / 2), (b, c, pi / 2)]:
        at(x, y, A)
        l = d - c
        if openbase:
            for xx in [0.185, l * 0.245, l * 0.755, l - 0.185]:
                box(xx, 0.223, 0.046, 0.408, 0.461, z - 0.062, iv)
            for edge, ll in [(0, l * 0.245), (l * 0.245, l * 0.51), (l * 0.755, l * 0.245)]:
                T = T @ pose(edge)
                front(ll, 1, 3, "west", 1)
                T = T @ pose(-edge)
            for xx in [l * 0.245, l * 0.755]:
                box(xx, -0.077, 4.008, 0.328, 0.261, 7.655, wt)
                for k in [4.082, 7.894]:
                    box(xx, -0.107, k, 0.35, 0.27, 0.124, co)
            for xx in [l * 0.327, l * 0.522, l * 0.658]:
                for k in [7.11, 10.75]:
                    box(xx, 0.001, k, 0.049, 0.012, 1.602 if k < 10 else 0.804, "英才 | 窗下积灰")
        else:
            front(l, max(1, round(l / 3.75)), 3, "west")
        at()
    flush(name)


linkblock(45.57, 49.38, -8.18, 0, True, "北连桥 · 底层架空车道、双层封闭走廊")
linkblock(45.57, 49.38, -25.63, -8.18, False, "连廊中段")
linkblock(45.57, 49.38, -34.17, -25.63, True, "南连桥 · 架空通道")
linkblock(45.57, 49.38, -41.31, -34.17, False, "南端梯间")
for a, b, c, d in [(49.3, 56.23, -27.6, -20.2), (49.3, 56.23, -40.8, -34.17)]:
    body(a, b, c, d, 3)
    face("横向过厅 · 南", a, c, 0, b - a, 3, 2, "west")
    face("横向过厅 · 北", b, d, pi, b - a, 3, 2, "west")
capsule(53.32, -10.878, pi / 2, 0.04, N3 + 0.91, 1.839, 4.07, 3, "东天井 · 东向胶囊形梯间")
capsule(41.27, -30.28, -pi / 2, 0.04, N3 + 0.91, 1.839, 4.43, 3, "南通道 · 西向胶囊形梯间")
body(65.5, 86.36, -54.21, -40.42, 2)
grid(65.69, 86.16, -53.96, -40.68, N2 + 0.046, 4, 6, 0.233)
for xx in np.arange(65.67, 86.2, 3.47):
    box(xx, -47.32, N2 + 0.016, 0.039, 13.455, 0.021, ds)
for yy in np.arange(-53.88, -40.7, 3.28):
    box(75.94, yy, N2 + 0.012, 20.23, 0.041, 0.021, ds)
face("东附楼 · 南窗", 65.5, -54.21, 0, 20.86, 2, 5, "plain")
face("东附楼 · 北窗", 86.36, -40.42, pi, 20.86, 2, 5, "plain")
face("东附楼 · 端窗", 86.36, -54.21, pi / 2, 13.79, 2, 3, "end")
at()
