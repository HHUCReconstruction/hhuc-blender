group("152 | 醉花樱 · 外环红砖路与四条汀步")
T = W
# Keep all unrelated roads, wall sections and service lights from V12. Replace only the provisional lawn paths.
component("campus_walk_east")
component("campus_walk_south")
for x, y in [(238.533, -40.531), (302.846, -36.43), (238.623, 36.166)]:
    lamp(x, y)
component("south_fence")
flush("工训 · 保留北侧校道、南通道、边墙和路灯")
T = G13
bed13 = "醉花樱 · 草地微地形"
pathbase = "醉花樱 · 灰缝"
# The entry paths are the first users. Blender drops unused materials at a checkpoint.
if tr not in M:
    shade(tr, "776b5b", "beb09d", 0.32, 49, 0.0004, 0)
bricks = []
A = D.parent / "assets"
pbr(bed13, "leafy_grass", "596135", 2.089, "a6cb8a", 0.834)
p = M[bed13].node_tree.nodes.get("Principled BSDF")
v = node("TexCoord", -1318, -793).outputs["Object"]
g = noise(v, 0.27, -1132, -889, 7)
link(
    mult(
        p.inputs[0].links[0].from_socket,
        ramp(g, "86673d", "feffe9", -801, -582, 0.302, 0.514),
        0.409,
        -477,
        -664,
    ),
    p.inputs[0],
)
shade(pathbase, "453936", "786255", 0.861, 4, 0.002)
for i, (lo, hi) in enumerate(
    [
        ("8f4836", "bd7d69"),
        ("985747", "c18271"),
        ("854531", "b87461"),
        ("975444", "b96e52"),
        ("884330", "ae725a"),
        ("774630", "a36656"),
        ("7b4635", "b68068"),
    ]
):
    name = "醉花樱 · 红砖 %02d" % i
    bricks.append(name)
    p = shade(name, lo, hi, 0.832, 6, 0.0021)
lay = [
    (-25.4, 2.1),
    (-24.72, -10.105),
    (-18.12, -18.175),
    (-9.88, -23.074),
    (0.71, -24.316),
    (11.782, -22.87),
    (22.78, -16.14),
    (23.97, -2.319),
    (24.774, 13.935),
    (21.017, 23.486),
    (12.673, 28.14),
    (-13.577, 27.03),
    (-23.121, 21.56),
    (-25.23, 11.03),
]
poly(lay, -0.057, 0.143, bed13)
for j, a in enumerate(lay):
    b = lay[(j + 1) % len(lay)]
    build(
        [
            (x * f, y * f, z)
            for (x, y), f, z in [(a, 1, 0.086), (a, 1.154, -0.032), (b, 1.154, -0.032), (b, 1, 0.086)]
        ],
        [(0, 1, 2, 3)],
        bed13,
    )
flush("醉花樱 · 草坪和林缘地面")
component("path_samples")
loop13 = [
    (-18.279, 19.392),
    (-17.762, 14.882),
    (-20.598, 7.375),
    (-20.977, 1.685),
    (-19.424, -5.945),
    (-17.266, -11.233),
    (-13.173, -15.91),
    (-6.755, -19.39),
    (0.426, -20.585),
    (7.151, -19.782),
    (14.389, -16.97),
    (20.001, -13.334),
    (19.33, -7.241),
    (18.695, 1.173),
    (19.045, 7.728),
    (17.641, 13.335),
    (12.619, 17.834),
    (6.376, 20.041),
    (-0.897, 21.147),
    (-8.732, 21.17),
    (-13.175, 20.494),
]
looppts = sampled13(loop13, 0.211, True)


def run13(arr, width, mt, loop=False, tiletop=0.121):
    t0 = np.roll(arr, -1, axis=0) - np.roll(arr, 1, axis=0)
    if not loop:
        t0[0] = arr[1] - arr[0]
        t0[-1] = arr[-1] - arr[-2]
    t0 /= np.linalg.norm(t0, axis=1)[:, None]
    normal = np.c_[-t0[:, 1], t0[:, 0]]
    if loop:
        normal[0] = normal[-1] = (normal[0] + normal[-1]) * 0.5

    def block(i, t, u, off1, off2, z, h, m):
        def pt(f, off):
            return tuple(
                arr[i] * (1 - f) + arr[i + 1] * f + (normal[i] * (1 - f) + normal[i + 1] * f) * off
            )

        poly([pt(t, off1), pt(u, off1), pt(u, off2), pt(t, off2)], z, h, m)

    w = width * 0.5
    rows = round(width / 0.107)
    for i in range(len(arr) - 1):
        block(i, -0.006, 1.006, -w - 0.092, w + 0.092, 0.075, tiletop - 0.082, pathbase)
        for j in range(rows):
            y1 = -w + j * width / rows + 0.002
            y2 = -w + (j + 1) * width / rows - 0.002
            block(i, 0.012, 0.988, y1, y2, tiletop - 0.03, 0.03, choice(mt))
        for k in [-1, 1]:
            block(
                i,
                0.006,
                0.994,
                k * (w + 0.003),
                k * (w + 0.09),
                tiletop - 0.054,
                0.057,
                choice([curb, base12, tr]),
            )


run13(looppts, 1.033, bricks, True)
run13(
    sampled13(
        [(-18.286, 19.457), (-21.18, 21.265), (-26.017, 22.371), (-31.17, 24.754), (-37.46, 27.156)]
    ),
    1.293,
    bricks,
)
run13(
    sampled13(
        [(19.986, -13.367), (22.414, -14.872), (24.34, -17.276), (28.431, -22.078), (32.804, -26.178)]
    ),
    1.187,
    bricks,
)
flush("醉花樱 · 逐砖铺设的外围园路与两处入口", 0.0015)
ringpts = np.array([(6.614 * cos(a), 6.614 * sin(a)) for a in np.linspace(0, tau, 199)])
run13(ringpts, 1.088, bricks, True)
flush("醉花樱 · 绕花坛的环形砖路", 0.002)
spokes13 = [
    [
        (-5.263, 4.953),
        (-7.579, 6.918),
        (-9.794, 9.728),
        (-10.963, 12.551),
        (-12.516, 14.567),
        (-14.933, 16.249),
        (-17.18, 18.7),
    ],
    [(5.334, 4.864), (7.872, 6.989), (10.978, 8.492), (13.749, 10.284), (16.914, 13.027)],
    [(5.024, -5.182), (7.819, -7.362), (11.723, -8.111), (15.628, -10.473), (19.405, -13.058)],
    [
        (-5.824, -4.278),
        (-7.556, -7.018),
        (-8.877, -9.496),
        (-11.309, -11.638),
        (-13.989, -13.972),
        (-14.998, -14.268),
    ],
]
steppts = []
for j, path in enumerate(spokes13):
    pts = sampled13(path, 0.704)
    for i, (x, y) in enumerate(pts):
        dx, dy = pts[min(i + 1, len(pts) - 1)] - pts[max(0, i - 1)]
        rot = atan2(dy, dx)
        T = G13 @ pose(x, y, 0, rot + R(-0.032, 0.032))
        steppts.append((x, y, rot))
        box(0, 0, 0.077, 0.441, 0.611, 0.041, pathbase)
        for k in range(4):
            for h in range(3):
                box((k - 1.5) * 0.109, (h - 1) * 0.203, 0.105, 0.105, 0.197, 0.019, choice(bricks))
    T = G13
flush("醉花樱 · 四向汀步与草缝", 0.002)
for tx, ty, *_ in inst13:
    dl = min(np.linalg.norm(looppts - np.array([tx, ty]), axis=1))
    ds = min(hypot(tx - x, ty - y) for x, y, r in steppts)
    if dl < 0.835 or ds < 0.545:
        print("ADJUST tree", tx, ty, dl, ds, flush=True)
print("Stepping stones", len(steppts), flush=True)
