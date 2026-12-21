# A11. The ridge runs E-W, with clipped corners at the west gable.
drop(s.objects["红灰两坡附房 · 外墙和用途未考证"])
group("130 | 图书馆与活动中心之间 · 削角附房")
T = W
random.seed(512)
red11 = "附房 · 旧砖红盖板"
rib11 = "附房 · 褪色板肋"
paper11 = "附房 · 实拍压型板"
shade(red11, "7d3028", "af5948", 0.56, 3.21, 0.001, 0.2)
shade(rib11, "965e55", "ce9583", 0.61, 2.7, 0.001, 0.15)
photo(paper11, "d672_6", 0.006)
p = N.get("Principled BSDF")
link(mult(p.inputs[0].links[0].from_socket, "c5a8a0", 0.90, -230, 380), p.inputs[0])
p.inputs["Roughness"].default_value = 0.79
p.inputs["Specular IOR Level"].default_value = 0.19
pp = [
    (-30.433, 106.036),
    (-23.143, 101.743),
    (-12.681, 101.743),
    (-12.681, 118.45),
    (-22.427, 118.45),
    (-30.433, 113.995),
]


def pitch11(y):
    return 8.948 - abs(y - 110.48) * 0.060


poly(pp, 0.018, 8.03, bal)
# Project the two slopes separately, retaining the streaks of paint on the north-facing one.
for pts, px in [
    (
        [(-30.433, 110.48), (-12.681, 110.48), pp[3], pp[4], pp[5]],
        [(1415, 427), (1381, 340), (1306, 340), (1323, 386), (1375, 427)],
    ),
    (
        [pp[0], pp[1], pp[2], (-12.681, 110.48), (-30.433, 110.48)],
        [(1452, 427), (1490, 386), (1463, 340), (1390, 340), (1428, 427)],
    ),
]:
    build(
        [(x, y, pitch11(y)) for x, y in pts],
        [tuple(range(len(pts)))],
        paper11,
        [(u / 1920, 1 - v / 1080) for u, v in px],
    )
for i in range(1, 27):
    x = -30.433 + 17.752 * i / 27
    for y2, m0 in [
        (max(101.745, 106.036 - (x + 30.433) * 0.589), red11),
        (min(118.446, 113.995 + (x + 30.433) * 0.55645), rib11),
    ]:
        rod((x, 110.48, 8.95), (x, y2, pitch11(y2) + 0.006), 0.034, m0, 6)
for n, (a, b) in enumerate(zip(pp, pp[1:] + pp[:1])):
    x, y = a
    dx = b[0] - x
    dy = b[1] - y
    ll = hypot(dx, dy)
    T = W @ pose(x, y, 0, atan2(dy, dx))
    cuts = [0, ll]
    if (y - 110.48) * (b[1] - 110.48) < 0:
        cuts.insert(1, ll * (110.48 - y) / dy)
    for aa, bb in zip(cuts, cuts[1:]):
        za, zb = [8.984, 8.984]
        build(
            [(aa, 0, 8.04), (bb, 0, 8.04), (bb, 0, zb + 0.126), (aa, 0, za + 0.126)], [(0, 1, 2, 3)], bal
        )
        rod((aa, 0, za + 0.137), (bb, 0, zb + 0.137), 0.102, slate, 4)
        rod((aa, 0, za + 0.195), (bb, 0, zb + 0.195), 0.073, curb, 4)
    box(ll / 2, -0.028, 0.048, ll, 0.078, 0.424, moss)
    for j in range(2):
        for a0 in np.linspace(ll * 0.252, ll * 0.748, 2 if ll < 11 else 4):
            win(
                a0,
                0,
                1.606 + j * 3.693,
                1.878 if ll < 11 else 2.15,
                1.509,
                2,
                slate,
                "公寓窗影0",
                0.753,
                False,
            )
    if n in [0, 3, 4]:
        drip(0.333, -0.099, 0.058, 7.99)
T = W
for k in [-1, 1]:
    build(
        [
            (x, 110.48 + v * k, 9.035 - v * 0.095)
            for x, v in [(-30.446, 0), (-12.664, 0), (-12.664, 0.514), (-30.446, 0.514)]
        ],
        [(0, 1, 2, 3)],
        red11,
    )
    for x in np.linspace(-30.3, -12.79, 8):
        rod((x, 110.48, 9.043), (x, 110.48 + k * 0.51, 8.997), 0.024, rib11, 5)
for x in [-30.2, -29.911, -29.623]:
    build(
        [
            (xx, y, pitch11(y) + 0.042)
            for xx, y in [(x - 0.149, 110.486), (x + 0.149, 110.486), (x + 0.149, 114), (x - 0.149, 114)]
        ],
        [(0, 1, 2, 3)],
        red11,
    )
attic = flush("附房 · 西北削角、双坡板肋和砖红脊盖")
attic["依据"] = "d672_6 航拍屋面投影。层高与背面开窗估计，房屋用途不详。"
for x, y, h, w in [
    (-36.834, 105.492, 9.714, 8.36),
    (-34.685, 100.122, 11.249, 7.847),
    (-35.697, 110.103, 8.98, 7.786),
    (-33.937, 115.531, 8.042, 6.968),
    (-11.936, 119.884, 8.437, 6.039),
    (-8.865, 115.463, 9.951, 7.467),
    (-7.532, 109.107, 7.435, 6.921),
    (-9.957, 122.589, 6.72, 5.632),
]:
    tree11(x, y, h, w)
for x, y, h, w in [
    (-40.29, 115.64, 11.64, 10.05),
    (-37, 112.55, 10.344, 8.88),
    (-35.91, 119.24, 10, 9.31),
    (-38.73, 107.46, 11.4, 9.738),
    (-36.16, 97.624, 12.112, 9.428),
    (-10.338, 111.54, 11.87, 8.73),
    (-8.75, 105.21, 11.057, 8.388),
    (-18.54, 120.923, 7.775, 5.675),
]:
    tree11(x, y, h, w)
for i in range(14):
    bush(R(-39, -32.65), R(100.8, 117), R(0.87, 2.017), R(1.419, 2.8))
# The high roof has a wide oxide-red patch toward the camera and thinner replacement strips.
actroof = s.objects["活动中心 · 蓝色双坡屋面、后台高跨与北侧安全出口"]
changed.append(actroof.name)
me = actroof.data
ma = (W @ pose(9.76, 138.61, 0, pi / 2)).inverted() @ actroof.matrix_world
az11 = "活动中心 · 天蓝彩钢"
alt11 = "活动中心 · 旧红彩钢"
milk11 = "活动中心 · 浅蓝透光板"
for n0, a0, b0 in [
    (az11, "008cc5", "00ade2"),
    (alt11, "90402c", "bc7252"),
    (milk11, "479ebf", "89cbe1"),
]:
    shade(n0, a0, b0, 0.493, 3, 0.001, 0.14)
    me.materials.append(M[n0])
idx11 = {m.name: i for i, m in enumerate(me.materials)}
for face in me.polygons:
    name = me.materials[face.material_index].name
    if name == tin:
        face.material_index = idx11[az11]
        continue
    if name not in [roofr, "浅蓝采光带"]:
        continue
    x, y, z = ma @ face.center
    oldred = (
        (-6.599 < x < 3.31 or 4.201 < x < 5.922)
        if y < 41.4
        else (-0.76 < x < 13.49 or -2.87 < x < -1.871 or -7.98 < x < -6.927 or -12.599 < x < -12.09)
    )
    face.material_index = idx11[alt11 if oldred else milk11]
me.update()
T = W
