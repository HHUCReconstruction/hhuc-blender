group("75 | 人文河海 · 四字黄杨叶片")
T = A
pal = many(
    "黄杨 · 日照嫩叶",
    "305f19 43791b 4a8218 568c1b 689d20 53931d 43851a 72a42a 86b138 397316 315c18 2e5410 254b0f 233e0e 162f0b 365517",
    0.672,
)
for key in pal:
    nodes(M[key])
    p = N.get("Principled BSDF")
    p.inputs["Specular IOR Level"].default_value = 0.183
    p.inputs["Subsurface Weight"].default_value = 0.0
    tr = node("BsdfTranslucent", 40, 452)
    tr.inputs[0].default_value = M[key].diffuse_color
    mix = node("MixShader", 381, 467)
    mix.inputs[0].default_value = 0.186
    link(p.outputs[0], mix.inputs[1])
    link(tr.outputs[0], mix.inputs[2])
    link(mix.outputs[0], N.get("Material Output").inputs[0])


def leafmesh(n, pts, color, lens, az, tilt, bow, sz=0.51):
    count = len(pts)
    sn = np.sin(az)
    cs = np.cos(az)
    dx = lens[:, None] * np.c_[cs * np.cos(tilt), sn * np.cos(tilt), np.sin(tilt)]
    dy = (lens * sz * rng.uniform(0.74, 1.23, count))[:, None] * np.c_[-sn, cs, bow]
    hi = pts + np.c_[sn * 0.001, cs * 0.001, rng.uniform(0.001, 0.004, count)]
    # Blades have a shallow longitudinal fold and a rounded tip.
    verts = np.stack(
        [
            pts - dx,
            pts - 0.32 * dx - dy,
            pts + 0.58 * dx - 0.813 * dy,
            pts + dx,
            pts + 0.58 * dx + 0.826 * dy,
            pts - 0.34 * dx + dy,
            hi,
        ],
        axis=1,
    ).astype("f")
    idx = (
        np.arange(count)[:, None, None] * 7
        + np.array([[0, 1, 2, 6], [6, 2, 3, 4], [0, 6, 4, 5]])[None, :, :]
    ).astype("i")
    me = bpy.data.meshes.new(n)
    me.vertices.add(count * 7)
    me.vertices.foreach_set("co", verts.ravel())
    me.loops.add(count * 12)
    me.loops.foreach_set("vertex_index", idx.ravel())
    me.polygons.add(count * 3)
    me.polygons.foreach_set("loop_start", np.arange(0, count * 12, 4, dtype="i"))
    for key in pal:
        me.materials.append(M[key])
    me.polygons.foreach_set("material_index", np.repeat(color, 3).astype("i"))
    me.update(calc_edges=True)
    ob = bpy.data.objects.new(n, me)
    collection.objects.link(ob)
    ob.matrix_world = T
    ob["叶片数量"] = count
    return ob


for k, rec in enumerate(plans):
    xy = np.load(D / ("proof/leaf%d.npy" % k))
    xx, yy = xy.T
    nt = len(xy)
    dist = np.load(D / ("proof/distance%d.npy" % k))

    def clump(x, y):
        return (
            0.016 * np.sin(7.941 * x + 4.42 * y + np.sin(13.2 * y))
            + 0.013 * np.cos(14.551 * x - 12.51 * y)
            + 0.008 * np.sin(25.514 * x + 22.63 * y)
            + 0.007 * np.cos(4.3 * x + 35.8 * y)
        )

    def clipz(x, y):
        return lip(y) + 0.331 + clump(x, y)

    z = clipz(xx, yy) + rng.normal(0.004, 0.014, nt) - 0.058 * np.exp(-dist / 0.041)
    # Interior leaves, emerging shoots and very dark lower leaves.
    top = np.c_[xy, z]
    inner = top.copy()
    inner[:, 2] -= rng.uniform(0.032, 0.213, nt)
    edge = []
    dirs = []
    tones = []
    for line0 in rec["shells"]:
        cc = np.asarray(line0)
        p = np.repeat(cc, 34, axis=0)
        m = len(p)
        u = rng.uniform(0.0, 1.0, m)
        v = (
            rng.normal(0.009, 0.018, m)
            - 0.077 * (1 - u) ** 3
            + 0.0178 * np.sin(p[:, 0] * 21 + p[:, 1] * 14)
            + 0.012 * np.sin(p[:, 1] * 19 - 7 * p[:, 0])
        )
        x = p[:, 0] + p[:, 2] * v + rng.normal(0, 0.014, m)
        y = p[:, 1] + p[:, 3] * v + rng.normal(0, 0.014, m)
        z = lip(y) + 0.02 + (0.282 + clump(x, y)) * u + rng.normal(0, 0.015, m)
        edge.append(np.c_[x, y, z])
        dirs.append(np.arctan2(p[:, 3], p[:, 2]) + rng.uniform(-1.15, 1.15, m))
        tones.append(u)
        # Shoulder between the side growth and the rounded top.
        u = rng.uniform(-0.126, 1.68, len(cc) * 9)
        a = np.repeat(cc, 9, axis=0)
        r = 0.007 + 0.037 * np.cos(u) + rng.normal(0, 0.011, len(u))
        x = a[:, 0] + a[:, 2] * r
        y = a[:, 1] + a[:, 3] * r
        edge.append(np.c_[x, y, clipz(x, y) - 0.061 + 0.045 * np.sin(u) + rng.normal(0, 0.011, len(u))])
        dirs.append(np.arctan2(a[:, 3], a[:, 2]) + rng.uniform(-1.46, 1.46, len(u)))
        tones.append(0.884 + 0.237 * np.sin(u))
    # Unequal clusters of leaves on shoots that have grown past the shears.
    sz = max(120, nt // 97)
    sel = rng.choice(nt, sz)
    org = top[sel]
    h = rng.uniform(0.016, 0.081, sz)
    u = rng.uniform(0, tau, sz)
    extra = []
    for j in range(6):
        a = u + (j % 2) * pi + (j // 2) * 1.241
        d = rng.uniform(0.007, 0.024, sz)
        extra.append(org + np.c_[np.cos(a) * d, np.sin(a) * d, h * (0.29 + j * 0.144)])
    pts = np.vstack([top, inner, *extra, *edge])
    nw = nt * 2 + 6 * sz
    m = len(pts)
    az = np.r_[rng.uniform(0, tau, nw), np.concatenate(dirs)]
    tilt = np.r_[
        rng.uniform(-0.66, 0.97, nt * 2),
        rng.uniform(0.51, 1.25, sz * 6),
        rng.uniform(-1.38, 1.35, m - nw),
    ]
    pat = 1.22 * np.sin(xx * 5.36 + yy * 4.6 + np.sin(yy * 6.1)) + 0.941 * np.sin(9 * xx - 7.335 * yy)
    col = np.r_[
        np.clip(np.round(rng.normal(4.3, 1.562, nt) + pat), 0, 9),
        rng.integers(6, 16, nt),
        rng.integers(3, 9, sz * 6),
        np.clip(np.round(13.43 - 7.18 * np.concatenate(tones) + rng.normal(0, 1.61, m - nw)), 1, 15),
    ]
    lens = np.r_[
        rng.uniform(0.012, 0.0227, nt),
        rng.uniform(0.015, 0.0263, nt),
        rng.uniform(0.008, 0.0185, sz * 6),
        rng.uniform(0.012, 0.023, m - nw),
    ]
    ob = leafmesh(
        labels[k] + " · 独立小叶及修剪边缘",
        pts,
        col,
        lens,
        az,
        tilt,
        rng.uniform(-0.573, 0.573, m),
        0.545,
    )
    ob["字形"] = labels[k]
    print(labels[k], nt, m, flush=True)
