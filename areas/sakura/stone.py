# 18.50 s in 春日河海-常州.mp4 and two independent still photographs. All dimensions in metres.
group("157 | 醉花樱 · 题名石与原笔阴刻")
T = G13
ink13 = "醉花樱 · 凹槽内朱漆"
p = shade(ink13, "a3191c", "fa322c", 0.512, 10, 0.00024, 0.051)
granite13 = "醉花樱 · 灰底斜白脉花岗石"
p = mat(granite13, "747571", 0.794)
coord13 = node("TexCoord", -1694, 210).outputs["Object"]
atr = node("Attribute", -1584, 604)
atr.attribute_name = "Veins"
basecolor = ramp(atr.outputs["Fac"], "303436", "eaeceb", -1118, 630, 0.05, 0.894)
fine = noise(coord13, 207, -1160, -363, 3)
rough = noise(coord13, 27, -1160, -647, 6)
veincolor = mult(basecolor, ramp(fine, "44494b", "ffffff", -888, 138, 0.359, 0.56), 0.625, -606, 536)
link(
    mult(veincolor, ramp(rough, "8c887a", "fffdf7", -757, -222, 0.27, 0.649), 0.225, -182, 457),
    p.inputs[0],
)
bump(p, fine, 0.0028, 0.624)
with np.load(D / "proof/inscription.npz") as sf:
    height13 = sf["depth"].astype("f")


def read13(arr, x, y):
    xx = np.clip(x - 385, 0, arr.shape[1] - 2)
    yy = np.clip(y - 240, 0, arr.shape[0] - 2)
    u = xx.astype("i")
    v = yy.astype("i")
    a = xx - u
    b = yy - v
    return (1 - a) * ((1 - b) * arr[v, u] + b * arr[v + 1, u]) + a * (
        (1 - b) * arr[v, u + 1] + b * arr[v + 1, u + 1]
    )


def rockmesh13():
    levels = np.array(
        [
            [289, 850, 916],
            [291, 813, 940],
            [302, 765, 968],
            [329, 712, 1011],
            [352, 694, 1047],
            [394, 678, 1076],
            [455, 672, 1103],
            [493, 657, 1115],
            [529, 636, 1122],
            [574, 600, 1124],
            [611, 575, 1131],
            [690, 567, 1142],
            [746, 569, 1177],
            [835, 552, 1195],
            [895, 538, 1204],
            [978, 523, 1193],
            [1055, 505, 1211],
            [1245, 476, 1232],
            [1412, 492, 1251],
            [1519, 543, 1228],
            [1573, 588, 1188],
        ],
        float,
    )
    n = 474
    side = 61
    rows = np.unique(
        np.r_[np.linspace(289, 370, 43), np.linspace(372, 1156, 540), np.linspace(1160, 1573, 65)]
    )

    def smoothed(k):
        val = np.interp(rows, levels[:, 0], levels[:, k])
        return np.convolve(
            np.pad(val, 4, mode="edge"), np.array([1, 2, 3, 5, 6, 5, 3, 2, 1]) / 28, "valid"
        )[:, None]

    l = smoothed(1)
    r = smoothed(2)
    yc = rows[:, None]
    h = 1.761 - (yc - 289) * 0.001352
    portion = np.linspace(-1, 1, n)[None, :]
    x = (l + r) * 0.5 + (r - l) * 0.5 * portion

    def bump13(x, y):
        return (
            np.sin(x * 0.0237 + y * 0.018) * 0.0027
            + np.sin(x * 0.065 - y * 0.019) * 0.0014
            + 0.00058 * np.cos(x * 0.014 + y * 0.144)
            + 0.00035 * np.sin(x * 0.182 - y * 0.15)
        )

    rel = read13(height13, x, yc)
    paint = np.clip((rel + 1.051) / 3.47, 0, 1)
    # Vary the ground colour along the surveyed direction of the quartz seams.
    streak = np.zeros_like(x)
    track = (
        x + 0.438 * (yc - 385) + 5 * np.sin(yc * 0.018 + x * 0.0081) + 3 * np.sin(0.053 * yc + 0.074 * x)
    )
    for off, wd, value in [
        (994.0, 3.7, 21),
        (1049.0, 8.7, 42),
        (1114.0, 4.6, 28),
        (1126.0, 4.8, 46),
        (1153.0, 11, -25),
        (1184.0, 3.5, 30),
        (1209.0, 8, 37),
        (1225.0, 13, -16),
        (1242.0, 4, 29),
        (1288.0, 6, 25),
    ]:
        streak += np.exp(-(((track - off + 0.0168 * (yc - 564) * sin(off * 0.081)) / wd) ** 2)) * value
    grain = 2.5 + 4.5 * np.sin(track * .081 + 1.8 * np.cos(yc * .023))
    grain += 3.8 * np.cos(.182 * track + .027 * yc) + 2.9 * np.sin(.052 * x - .032 * yc)
    grain += 2.4 * np.cos(1.61 * x + .73 * yc) * np.sin(.473 * track)
    shadeA = grain + streak * np.clip((yc - 291) / 78, 0, 1)
    cw = np.clip((yc - 289) / 104, 0, 1)
    cw = cw * cw * (3 - 2 * cw)
    xvec = (x - 882) * 0.001385 + 0.00185 * np.sin(0.067 * yc + portion * 5)
    zvec = h + np.sin(x * 0.024 + yc * 0.012) * 0.0046 + 0.002 * np.sin(x * 0.071 - yc * 0.025)
    surf = (
        0.010 * np.sin(yc * 0.0061 + x * 0.002) + bump13(x, yc) + 0.00021 * np.sin(2.39 * x + yc * 2.098)
    )
    edge = 0.084 * np.abs(portion) ** 12 + 0.027 * np.abs(portion) ** 4
    yvec = (
        surf
        + edge
        + 0.086 * (h - 0.87)
        - 0.186 * (0.671 + 0.329 * (1 - np.exp(-(yc - 289) / 46)))
        + 0.0054 * paint
        + 0.0035 * np.clip(rel / 13, 0, 1)
    )
    front = np.stack([xvec, yvec, zvec], axis=2)
    # Half-elliptic, irregular reverse side. One closed mesh, with continuous front-to-back seams.
    theta = np.linspace(0, pi, side + 2)[None, 1:-1]
    t = np.cos(theta)
    q = np.sin(theta)

    def bridge(a):
        return 0.5 * (a[:, 0:1] * (1 - t) + a[:, -1:] * (1 + t))

    xr = bridge(xvec) + q * (
        0.019 * np.sin(7 * theta + 0.02 * yc)
        + 0.009 * np.sin(yc * 0.054 + theta * 11)
        + 0.014 * np.cos(0.017 * yc)
    )
    yr = bridge(yvec) + q**0.681 * (
        0.032
        + 0.37 * cw
        + 0.025 * np.sin(yc * 0.015 + 2 * theta)
        + 0.016 * np.sin(yc * 0.023 + theta * 7)
    )
    zr = bridge(zvec) - q * 0.046 * (1 - cw) + q * 0.018 * np.cos(theta * 8 + yc * 0.025)
    back = np.stack([xr, yr, zr], axis=2)
    pts = np.concatenate((front, back), axis=1)
    k = n + side
    nr = len(rows)
    vtx = pts.reshape((-1, 3))
    j = np.arange(nr * k, dtype="i").reshape((nr, k))
    jn = np.roll(j, -1, axis=1)
    # The front faces point along local -Y, and the chisel cut recedes into the volume.
    faces = np.stack([j[:-1], j[1:], jn[1:], jn[:-1]], axis=2).reshape((-1, 4))
    me = bpy.data.meshes.new("醉花樱 · 影像采样石体与凹刻")
    me.from_pydata(vtx.tolist(), [], faces.tolist() + [list(j[0]), list(j[-1, ::-1])])
    me.materials.append(M[granite13])
    me.materials.append(M[ink13])
    mask0 = np.c_[rel, np.full((nr, side), -100.0)]
    r0 = (mask0 + np.roll(mask0, -1, axis=1)) * 0.5
    mids = np.r_[((r0[:-1] + r0[1:]) * 0.5 > -0.028).astype("i").ravel(), 0, 0].astype("i")
    me.polygons.foreach_set("material_index", mids)
    me.polygons.foreach_set("use_smooth", np.ones(len(mids), dtype=bool))
    attr = me.attributes.new("Veins", "FLOAT", "POINT")
    tint = np.c_[
        np.clip(0.353 + shadeA * 0.0077, 0.038, 0.974), 0.365 + 0.038 * np.cos(theta * 6 + yc * 0.011)
    ]
    attr.data.foreach_set("value", tint.astype("f").ravel())
    me.update()
    for title, lo, hi in [("醉", 400, 647), ("花", 648, 903), ("樱", 904, 1166)]:
        print(
            "Carving",
            title,
            int(mids[:-2].reshape(-1, k)[(rows[:-1] > lo) & (rows[:-1] < hi)].sum()),
            flush=True,
        )
    return me


sx13, sy13, az13 = -2.802, -3.103, -0.69
STONE13 = G13 @ pose(sx13, sy13, 0, az13)
tomb13 = assign13("醉花樱 · 题名石原笔阴刻", rockmesh13(), STONE13)
tomb13["来源"] = "春日河海-常州.mp4，第 1110 帧，约 18.50 秒。另以两张独立照片核对原字与斜向岩脉。"
tomb13["题字"] = "醉花樱"
tomb13["说明"] = "前两字与第三字可见的部分取自实拍。樱字下半部被绿篱遮挡，依据笔势近似续写。"
tomb13["刻深范围（毫米）"] = "约 3 至 9，依画面估计"
tomb13["位置依据"] = "外层黄绿篱与红叶灌木之间，平面位置与朝向根据实景估计。"
# Small lanceolate leaves on the hedge shoulder and variegated sprigs near the inscription.
random.seed(130415)
leafy = ["醉花樱 · 金叶 %d" % j for j in range(5)]
for key, c in zip(leafy, ["60832d", "849924", "a2b736", "6c9121", "436819"]):
    mat(key, c, 0.596)
mm = Mesh13()
for j in range(16032):
    a = R(0, tau)
    ang = a + R(-0.69, 0.69)
    rad = R(5.752, 5.868)
    z = 0.72 - 0.739 * (rad - 5.775) + R(-0.091, 0.015)
    p = xy(a, rad, z)
    for k in range(4):
        d = xy(ang + R(-1.069, 1.069), R(0.53, 1.152), R(0.05, 1.116))
        blade13(mm, p, d, R(0.058, 0.128), R(0.014, 0.033), choice(leaf13), 0.133)
assign13("醉花樱 · 环坛外缘弧肩叶丛", mm.mesh("环形灌木肩部"))


def oval13(mm, p, d, l, w, key):
    d = d.normalized()
    t = d.orthogonal().normalized()
    u = d.cross(t).normalized()
    a = R(-1.52, 1.52)
    e = w * (sin(a) * u + cos(a) * t)
    up13 = d.cross(e)
    rows = [p]
    for a0, wd in [(0.194, 0.625), (0.494, 0.99), (0.774, 0.849)]:
        pt = p + d * (a0 * l) + up13 * (0.16 * a0 * a0)
        rows.extend([pt - e * wd + up13 * 0.22, pt, pt + e * wd + up13 * 0.22])
    rows.append(p + d * l + up13 * 0.58)
    mm.fill(
        rows,
        [
            (0, 2, 1),
            (0, 3, 2),
            (1, 2, 5, 4),
            (2, 3, 6, 5),
            (4, 5, 8, 7),
            (5, 6, 9, 8),
            (7, 8, 10),
            (8, 9, 10),
        ],
        key,
    )


mm = Mesh13()
for j in range(6680):
    a = R(-3.03, -1.547) if j % 3 != 0 else R(0, tau)
    rad = R(4.304, 4.93)
    p = xy(a, rad, 0.674 + 0.024 * sin(17 * a) - 0.081 * exp(-(((a + 2.315) / 0.191) ** 2)))
    v = xy(a + R(-1.5, 1.5), R(0.002, 0.048), R(0.098, 0.166))
    mm.tube([p, p + v], [0.002, 0.0012], leaf13[3], 4)
    for k in range(6):
        d = xy(a + k * 2.405 + R(-0.31, 0.31), R(0.7, 1.48), R(0.45, 1.04))
        oval13(mm, p + v * (0.47 + 0.088 * k), d, R(0.038, 0.082), R(0.012, 0.021), choice(leafy))
assign13("醉花樱 · 题石前的黄绿新梢", mm.mesh("金边叶丛"))
shades13 = []
for j, c in enumerate(
    ["834434", "793924", "9e3f21", "b25c35", "896023", "a37a2b", "6c3621", "562e1d", "5f5922", "757225"]
):
    key = "醉花樱 · 红叶梢 %02d" % j
    mat(key, c, 0.677)
    shades13.append(key)
mm = Mesh13()
for j in range(10960):
    a = R(-3.46, -1.078) if j % 2 else R(0, tau)
    rad = R(3.393, 3.952) if j % 3 else R(1.14, 3.89)
    if rad > 3.695 and abs(a + 2.318) < 0.147:
        continue
    p = xy(a, rad, 0.801 + 0.03 * cos(8 * a + rad * 11))
    d = xy(a + R(-1.22, 1.22), R(0.016, 0.105), R(0.086, 0.172))
    if j % 4 == 0:
        mm.tube([p, p + d], [0.0031, 0.0018], heath, 4)
    for k in range(5):
        ang = a + 2.39 * k
        u = xy(ang, R(0.44, 1.12), R(0.13, 0.94))
        oval13(
            mm,
            p + d * (0.46 + 0.117 * k),
            u,
            R(0.047, 0.112),
            R(0.012, 0.027),
            choice(shades13[:7] if rad < 3.48 else shades13[4:]),
        )
assign13("醉花樱 · 石后红叶枝梢", mm.mesh("石后红叶枝梢"))
T = G13

# Irregular, paired leaves over the top of the hedge in front of the stone.
random.seed(37583)
mm = Mesh13()
for j in range(5311):
    a = R(-2.76, -1.92)
    r = R(4.766, 5.81)
    p = xy(a, r, 0.731 + R(-0.017, 0.018) + 0.014 * sin(16 * a + 6 * r))
    for k in range(5):
        d = xy(a + 2.399 * k, R(0.4, 1.25), R(0.25, 1.34))
        oval13(
            mm, p + up * (k * 0.008), d, R(0.04, 0.082), R(0.012, 0.024), choice(leafy[:3] + leaf13[1:])
        )
assign13("醉花樱 · 前沿成对新叶", mm.mesh("前沿常绿叶丛"))
