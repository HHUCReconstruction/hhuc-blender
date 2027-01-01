random.seed(91073)
leaves19 = []
for j, (lo, hi, tr) in enumerate(
    [
        ("264029", "56863d", "7f9f41"),
        ("2f4824", "74933c", "9cb749"),
        ("354c22", "719641", "99ac43"),
        ("244627", "5a7930", "86a338"),
        ("3d5b21", "93a84d", "aaba51"),
        ("25472c", "4e7737", "7f9c43"),
        ("556927", "a6b653", "bbca54"),
        ("364327", "748252", "9fa04e"),
    ]
):
    leaf = living("行道 · 盛夏叶色 %02d" % j, lo, hi, tr, 0.36, 0.626, 22)
    M[leaf].node_tree.nodes.get("Principled BSDF").inputs["Specular IOR Level"].default_value = 0.217
    leaves19.append(leaf)


def palm19(m, o, d, n, l, w, mt, low=False):
    side = d.cross(n).normalized()
    lift = d.cross(side).normalized()
    tip = o + d * l + lift * l * R(-0.14, 0.16)
    mid = o + d * l * 0.477
    if low:
        m.polygon([o, mid + side * w, tip, mid - side * w], mt)
        return
    row = [o]
    for sign in (1, -1):
        edge = [
            o + d * l * x + side * (y * w * sign) + lift * (z * l)
            for x, y, z in [
                (0.107, 0.52, 0.046),
                (0.331, 1.04, -0.031),
                (0.38, 0.738, 0.028),
                (0.714, 0.901, 0.005),
                (0.58, 0.402, 0.046),
                (0.78, 0.29, 0.032),
            ]
        ]
        if sign == 1:
            row += edge + [tip]
        else:
            row += edge[::-1]
    m.fill(row + [mid - lift * l * 0.064], [(14, i, (i + 1) % 14) for i in range(14)], mt)


def spraymesh(key, west, cheap):
    m = Mesh13()
    base = vv(0, 0, 0)
    axis = xy(R(0, tau), R(0.087, 0.248), R(1.134, 1.62))
    lean = R(0, tau)
    shoot = branch19(m, base, axis, 0.014, 0.0039, 8, 4, 0.04, 0.021, tw19)
    shadepool = (
        ([0, 1, 2, 3, 4, 2, 4, 6] if not west else [0, 0, 3, 3, 1, 5, 5, 7])
        if key % 3
        else ([0, 1, 3, 3, 5, 5, 7] if not west else [2, 4, 2, 7, 6, 1])
    )
    n = 0
    for j in range(10 if not cheap else 7):
        az = lean + j * 2.39 + R(-0.46, 0.46)
        st = along19(shoot, 0.09 + j * (0.089 if not cheap else 0.13))
        v = xy(az, R(0.398, 0.834), R(0.199, 0.702))
        pp = branch19(m, st, st + v, 0.0068, 0.0021, 4, 4, 0.022, 0.025, tw19)
        for k in range(4 if not cheap else 2):
            pt = along19(pp, 0.274 + 0.234 * k if not cheap else 0.47 + 0.48 * k)
            d = xy(az + (-1) ** k * R(0.46, 1.523), R(0.159, 0.409), R(0.014, 0.283))
            end = pt + d
            if not cheap:
                m.tube([pt, pt + d * 0.53 + jitter(0.019), end], [0.0037, 0.0027, 0.001], tw19, 3)
            basecol = choice(shadepool)
            phase = R(0, tau)
            for l in range((7 if west else 6) if not cheap else 3):
                t = (l + 0.56) / (7 if west else 6) if not cheap else 0.3 + l * 0.33
                o = pt + d * t
                aa = phase + l * 2.4
                dr = (xy(aa, R(0.54, 1.2), R(-0.84, 0.59)) + d.normalized() * 0.55).normalized()
                size = R(0.132, 0.214) if not west else R(0.116, 0.185)
                if cheap:
                    size *= 1.97
                mt = choice(shadepool) if l % 3 == 0 else basecol
                col = leaves19[mt]
                n += 1
                if west and not cheap:
                    blade13(m, o, dr, size, 0.301 * size, col, 0.125)
                else:
                    palm19(
                        m,
                        o,
                        dr,
                        up + jitter(0.52),
                        size,
                        size * (0.518 if not west else 0.37),
                        col,
                        cheap,
                    )
    return m, n


graphs = []
nleaves = []
for west0 in [False, True]:
    title = "西路 · 阔叶" if west0 else "若水路 · 掌状叶"
    lib = bpy.data.collections.new(title + " 枝叶库")
    lite = bpy.data.collections.new(title + " 预览库")
    for col, low in [(lib, False), (lite, True)]:
        for j in range(8):
            tag19 = title + (" 预览" if low else " 完整") + " %02d" % j
            ms, count19 = spraymesh(j, west0, low)
            assign13(tag19, ms.mesh(tag19, False), Matrix.Identity(4), col)
        if not low:
            nleaves.append(count19)
    graphs.append(instance13(title + " · 枝梢分布", lib, lite))
    if not west0:
        plane_preview19 = lite

run_part("planes")
plane_graph19, plane_models19 = plane_assets19(plane_preview19, trees)
n19 = 0
sites19 = 0
for j, (loc, side, x, y, z, idx, sx, sy, sz, ang) in enumerate(trees):
    west0 = loc == "W"
    group("194 | 西门 · 球场与西园行道树" if west0 else "193 | 若水路 · 双排行道梧桐")
    xf = W @ pose(x, y, z, ang) @ Matrix.Diagonal((sx, sy, sz, 1))
    label = (
        ("西门阔叶" if west0 else "若水路梧桐")
        + (" · 北排 " if side > 0 else " · 南排 ")
        + "%03d" % (j + 1)
    )
    graph19 = graphs[int(west0)]
    if not west0 and j + 1 in plane_models19:
        g, pts, num, aligned19 = plane_models19[j + 1]
        graph19 = plane_graph19
        # The fitted forks are already in campus axes. The eastern templates
        # retain their original local rotation and non-uniform scale.
        if aligned19:
            xf = W @ pose(x, y, z)
    else:
        g, pts, num = frames19[idx]
    trunk = assign13(label + " · 枝干", g, xf)
    crown = scatter(label + " · 叶冠", pts, graph19, xf)
    trunk["树位（校区米制）"] = [x, y, z]
    if graph19 == plane_graph19:
        trunk["照片依据"] = "若水路 · P1804503、P1045855，分叉和冠幅按搬迁前影像估算"
        trunk["行道树编号"] = j + 1
    else:
        trunk["照片依据"] = "全景 1、6、7、68" if west0 else "全景 48、49、56 及若水路夏季和落叶期照片"
    crown.modifiers[0].name = "当年枝与叶 · 视口减面"
    crown["叶片数"] = num * nleaves[int(west0)]
    n19 += crown["叶片数"]
    sites19 += num
    # Keep both parts editable by moving the trunk alone.
    crown.parent = trunk
    crown.matrix_parent_inverse = xf.inverted()
    crown.matrix_world = xf
print("Leaves", n19, "shoots", sites19, flush=True)
