# Keep the paths and flowerbeds outside the road intact, trim only the intrusions.
random.seed(3890)


def trim19(ob, points=False):
    me = ob.data
    n = len(me.vertices)
    xf = inv @ ob.matrix_world
    arr = np.empty(n * 3, dtype=np.float32)
    me.vertices.foreach_get("co", arr)
    arr = arr.reshape(-1, 3)
    real = arr @ np.asarray(xf)[:3, :3].T + np.asarray(xf)[:3, 3]
    x, y, z = real.T
    mask = (x > 178) & (x < 414) & (abs(y - cy(x)) < (6.705 if points else 6.522))
    if not np.any(mask):
        return
    if points:

        def vals(key):
            isint = key == "index13"
            v = np.empty(n if isint else n * 3, np.int32 if isint else np.float32)
            me.attributes[key].data.foreach_get("value" if isint else "vector", v)
            return v if isint else v.reshape(-1, 3)

        tmp = list(zip(arr[~mask], vals("rot13")[~mask], vals("size13")[~mask], vals("index13")[~mask]))
        ob.data = pointset(ob.name + " · 收至路缘", tmp)
        ob["实例数"] = len(tmp)
    else:
        use = mask & (z > 0.142)
        if not np.any(use):
            return
        me = me.copy()
        ob.data = me
        arr[use, 2] -= (z[use] - 0.141) / xf[2][2]
        me.vertices.foreach_set("co", arr.ravel())
        me.update()
    changed.append(ob.name)
    print("Trimming", ob.name, int(mask.sum()), flush=True)


for ob in list(s.objects):
    if ob.type != "MESH":
        continue
    if ob.name.startswith(
        ("水园 · 小径两侧麦冬和草尖", "水园 · 驳岸草叶与雕塑草坪", "水岸 · 菖蒲和长叶水草")
    ):
        trim19(ob, True)
    elif ob.name.startswith(
        ("水园 · 曲线步道", "乐水园 · 树荫红砖路及圆心拼花节点", "水缘 · 湿土坡岸 1", "水园 · 小径卵石")
    ):
        trim19(ob)
group("196 | 林下 · 麦冬、树池、绿篱与散叶")
T = W
# West walk, tree wells with bevelled green edging. Low planting follows the hedge and stops at entrances.
for loc, side, x, y, z, idx, *_ in trees:
    if loc != "W":
        continue
    q = 0.996 if side < 0 else 0.902
    box(x, y, 0.189, q * 2, q * 2, 0.053, soil19)
    for sg in [-1, 1]:
        for dr in [0, 1]:
            rot = T
            T = W @ pose(x, y, 0, dr * pi * 0.5)
            nseg = 16 if side < 0 else 14
            for j in range(nseg):
                sec = [
                    (-0.087, 0.191),
                    (0.091, 0.191),
                    (0.091, 0.248),
                    (0.083, 0.265),
                    (0.028, 0.35),
                    (-0.039, 0.35),
                    (-0.081, 0.316),
                ]
                pts = [
                    (
                        (q + dy) * (2 * (j + end) / nseg - 1) + (0.0018 if end == 0 else -0.0018),
                        sg * (q + dy),
                        zv,
                    )
                    for end in range(2)
                    for dy, zv in sec
                ]
                fs = [tuple(range(7))[::-1], tuple(range(7, 14))] + [
                    (l, (l + 1) % 7, (l + 1) % 7 + 7, l + 7) for l in range(7)
                ]
                build(pts, fs if sg > 0 else [f[::-1] for f in fs], choice(rim19))
            T = rot
savepart("西门 · 收边石、种植穴与护根土", "全景 7、68", 0.003)
for a, b in [(-136, -112.7), (-110.3, -86.66), (-83.9, -72.6), (-66.3, -32.2)]:
    box((a + b) / 2, 55.911, -0.068, b - a, 0.92, 0.247, "草地 | 冷季草")
    for x in np.arange(a + 0.4, b, 0.846):
        hedge18(
            "西园路边 · 常绿矮篱",
            x,
            55.781,
            0.133,
            R(0.97, 1.16),
            R(0.891, 1.074),
            R(0.586, 0.764),
            2,
            R(-0.069, 0.083),
        )
for a, b, u in [(-134, -111, 1), (-109, -88, 1), (-85, -70, 1), (-221, -195, 1), (-188, -152, 1)]:
    for x in np.arange(a + 0.5, b, 1.097):
        hedge18(
            "球场边 · 稀疏灌丛",
            x,
            78.444,
            0.083,
            R(1.18, 1.46),
            R(0.761, 1.173),
            R(0.492, 0.856),
            2,
            R(-0.097, 0.09),
        )
for a, b, sg, k in [
    (185, 196, 1, 1),
    (199, 218, 1, 1),
    (226, 248, 1, 2),
    (255, 296, 1, 2),
    (312, 342, 1, 2),
    (348, 384, 1, 2),
    (389, 410, 1, 2),
    (183, 213, -1, 2),
    (230, 267, -1, 2),
    (273, 296, -1, 2),
    (311, 339, -1, 2),
]:
    for x in np.arange(a + 0.416, b, 1.174):
        hedge18(
            "若水路 · 林带边缘",
            x,
            cy(x) + sg * 8.949,
            0.12,
            R(1.24, 1.531),
            R(0.801, 1.113),
            R(0.353, 0.626),
            k,
            -0.0165 + R(-0.065, 0.065),
        )
savepart("西园 · 绿篱根床", "全景 7、68", 0.003)
# Arching narrow leaves of Ophiopogon, with broken tips and older straw at ground level.
blades = []
for k, (lo, hi) in enumerate(
    [
        ("233f1c", "6a8238"),
        ("344723", "839447"),
        ("27391a", "65742d"),
        ("314720", "7c943c"),
        ("455529", "95a74c"),
        ("5c522a", "aa955e"),
    ]
):
    blades.append(living("校道 · 麦冬 %d" % k, lo, hi, "95ab43", 0.254, 0.74, 16))
lib = bpy.data.collections.new("林带 · 麦冬实叶")
lq = bpy.data.collections.new("林带 · 麦冬预览")
for k in range(8):
    m = Mesh13()
    lp = Mesh13()
    for j in range(86):
        o = xy(R(0, tau), sqrt(R(0, 1)) * 0.123, -0.026)
        a = R(0, tau)
        v = xy(a, R(0.096, 0.348))
        l = R(0.16, 0.391)
        d = xy(a + 1.57, R(0.0051, 0.0108))
        co = choice(blades[:5]) if j % 13 else blades[5]
        end = o + v + up * l * R(0.187, 0.912)
        mid = o + v * 0.438 + up * l * 0.815
        u = o + v * 0.138 + up * l * 0.585
        pts = []
        e = 2 * mid - (o + end) * 0.5
        for a0 in range(7):
            t = a0 / 6
            b = o * (1 - t) ** 2 + e * 2 * t * (1 - t) + end * t * t
            w = d * (1 - t**3 * 0.976)
            pts.extend((b - w, b + w))
        m.fill(pts, [(t, t + 1, t + 3, t + 2) for t in range(0, 12, 2)], co)
        if j % 6 == 0:
            lp.polygon([o - d * 2.7, o + d * 2.7, mid + v * 0.206], co)
    for col, asset in [(lib, m), (lq, lp)]:
        assign13("路缘麦冬 %02d" % k, asset.mesh("路缘麦冬 %02d" % k), Matrix.Identity(4), col)
points = []


def tuft(x, y, z, sc):
    points.append(((x, y, z), (0, 0, R(0, tau)), (sc, sc, R(0.86, 1.17) * sc), randint(0, 7)))


for sg, bands in eastbands.items():
    for a, b in bands:
        for x in np.arange(a + 0.142, b - 0.086, 0.244):
            for j in range(7):
                u = x + R(-0.113, 0.11)
                o = 6.74 + j * 0.258 + R(-0.129, 0.125)
                q = 0.695 + 0.142 * sin(x * 0.691 + j * 0.347) + R(-0.119, 0.224)
                tuft(u, cy(u) + sg * o, 0.173, q)
for loc, sg, x, y, z, *other in trees:
    if loc != "W":
        continue
    for j in range(59):
        a = j * 2.4
        r = 0.251 + 0.614 * sqrt((j + 0.5) / 59)
        tuft(x + cos(a) * r, y + sin(a) * r, 0.241, R(1.055, 1.47) if r < 0.667 else R(0.281, 0.603))
for x in np.arange(-135.7, -72.11, 0.218):
    if -113.52 < x < -110.16 or -86.44 < x < -83.85:
        continue
    tuft(x, 56.177 + R(-0.103, 0.134), 0.187, R(0.48, 1.06))
obj = scatter(
    "两侧林缘 · 麦冬丛", pointset("校道 · 麦冬分布", points), instance13("行道树 · 麦冬分布", lib, lq), W
)
obj["丛数"] = len(points)
dry19 = []
for j, (c, d) in enumerate(
    [
        ("6a4b31", "ae814a"),
        ("6a592b", "bc9d52"),
        ("49382a", "896949"),
        ("6c612a", "a59f46"),
        ("76633a", "d7b97a"),
    ]
):
    dry19.append(gr("校道 · 散落叶 %d" % j, c, d, 45, 0.833))
m = Mesh13()
for j in range(2688):
    e = j < 2048
    x = R(182, 411.7) if e else R(-219, -33)
    sg = choice([-1, 1])
    y = (cy(x) if e else 67.313) + sg * ((6.4 if e else 7.051) - R(0.075, 1) ** 3.92 * 6.224)
    a = R(0, tau)
    l = R(0.051, 0.157) * (0.74 if not e else 1)
    start = vv(x, y, 0.157 if e else 0.13)
    palm19(m, start, xy(a, 1, R(0.017, 0.107)), up, l, 0.474 * l, choice(dry19))
for zone, sg, x, y, z, idx, *_ in trees:
    if zone != "W":
        continue
    for j in range(74):
        ang = R(0, tau)
        q = R(0.625, 0.875 if sg < 0 else 0.781) / max(abs(cos(ang)), abs(sin(ang)))
        o = vv(x, y, 0.245) + xy(ang, q)
        az = R(0, tau)
        l = R(0.026, 0.091)
        palm19(m, o, xy(az, 1, R(0.041, 0.171)), up, l, l * 0.393, choice(dry19))
        if j % 3 == 0:
            for ij in range(4):
                blade13(
                    m,
                    o,
                    xy(az + ij * 1.57, 1, R(0.3, 1.533)),
                    R(0.034, 0.108),
                    R(0.006, 0.017),
                    choice(blades[:4]),
                )
    for i in range(19):
        o = vv(x + R(-1.166, 1.166), y + R(-1.136, 1.136), 0.202)
        if abs(x - o.x) < 1.079 and abs(y - o.y) < 1.079:
            continue
        l = R(0.037, 0.084)
        palm19(m, o, xy(R(0, tau), 1, 0.1), up, l, l * 0.45, choice(dry19))
assign13("校道 · 路缘与板缝间的落叶", m.mesh("校道 · 卷曲的落叶", False), W)
print("Grass", len(points), flush=True)
