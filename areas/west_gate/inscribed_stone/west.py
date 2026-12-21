group("190 | 西门 · 直基座、斜题名石与波形金属墙")
T = WW
random.seed(184571)
srcW = "西门外 23.jpg、IMG_2431.JPG、009bd1d2ce4b42a9b334e305efe9d1f0。题名石在上段斜置，下段收直。后倾角和尺寸由不同角度的边线估算。"
for o in list(s.objects):
    if o.name.startswith(
        (
            "西门 · 后倾红石",
            "西门 · 银灰曲顶",
            "西门 · 红叶矮篱",
            "西门 · 石牌左下常绿球",
            "西门 · 石牌右下常绿球",
        )
    ):
        remove18(o)
capw = gr("西门 · 香槟色折边", "8f785a", "efd59f", 22, 0.302, 0.00036, 0.65)
mback = gr("西门 · 银灰铝塑板", "71767b", "b0afa9", 1.76, 0.493, 0.0011, 0.225)
wr = [
    gr("西门 · 暗红磨光板 %d" % i, a, b, 3.1, 0.35, 0.0005, 0.05)
    for i, (a, b) in enumerate(
        [("351820", "633836"), ("341b1e", "68413d"), ("402023", "65423c"), ("331a1d", "683c3b")]
    )
]
for n in wr:
    nodes(M[n])
    p = N.get("Principled BSDF")
    p.inputs["Coat Weight"].default_value = 0.465
    p.inputs["Coat Roughness"].default_value = 0.209
xw = 11.664
wid = 9.485
L = xw - wid * 0.5
U = L + wid
plinth = 0.82
tz = 2.254
ang = radians(22.1)
slope = (tz - plinth) / cos(ang)
yt = -0.134
yf = yt - (tz - plinth) * tan(ang)
# Side caps form a solid wedge down to the distinct vertical joint visible behind the green shrub.
vprism(
    L - 0.031,
    U + 0.031,
    [
        (yf + 0.042, 0.122),
        (0.076, 0.122),
        (0.076, tz + 0.012),
        (yt + 0.027, tz + 0.012),
        (yf + 0.042, plinth),
    ],
    mah2,
)
box(xw, yf * 0.5, 0.098, wid + 0.13, -yf + 0.21, 0.145, slate)
for j in range(11):
    step = wid / 11
    x = L + (j + 0.5) * step
    box(x, yf + 0.018, 0.218, step - 0.006, 0.065, plinth - 0.224, wr[(j + 2) % 4])
box(xw, yf - 0.023, plinth - 0.019, wid + 0.071, 0.076, 0.036, gm)
for k in [-1, 1]:
    x = xw + k * (wid * 0.5 - 0.011)
    box(x, yf - 0.019, 0.196, 0.052, 0.069, plinth - 0.187, capw)
    vprism(
        xw + k * wid * 0.5 - 0.019,
        xw + k * wid * 0.5 + 0.02,
        [(yf, 0.19), (0.043, 0.19), (0.043, tz), (yt, tz), (yf, plinth)],
        wr[2],
    )
slabxf = WW @ pose(xw, yf, plinth) @ Matrix.Rotation(-ang, 4, "X")
T = slabxf
box(0, 0.049, 0, wid, 0.068, slope, mah2)
for j in range(11):
    x = (j - 5) * wid / 11
    box(x, 0.013, 0.007, wid / 11 - 0.0055, 0.034, slope - 0.013, wr[choice([0, 0, 0, 1, 2, 3])])
for k in [-1, 1]:
    x = k * (wid * 0.5 - 0.027)
    box(x, -0.024, -0.017, 0.057, 0.061, slope + 0.053, capw)
    box(x - k * 0.041, -0.023, 0, 0.012, 0.049, slope, gm)
for i in range(7):
    x = (i - 3) * wid / 7
    box(x, -0.038, slope - 0.043, wid / 7 - 0.006, 0.113, 0.059, capw)
    for k in [-1, 1]:
        box(x + k * (wid / 14 - 0.028), -0.047, slope - 0.036, 0.011, 0.117, 0.043, gm)
o = savepart("西门 · 后仰题名石、三角侧封和竖直基座", srcW, 0.0027)
o["后倾角估计 度"] = 22.1
o["变坡处离地 m"] = plinth - 0.147
# Preserve the official outline and the spacing from the original monument. Change its mounting plane only.
oldxf = WW @ pose(11.664, -0.963, 0.137) @ Matrix.Rotation(-0.293, 4, "X")
for c in "河海大学":
    ob = s.objects["西门 · 官网页眉原字 " + c]
    changed.append(ob.name)
    rel = oldxf.inverted() @ ob.matrix_world
    rel.translation.y = -0.0052
    rel.translation.z += slope - 0.623 - 0.932
    ob.matrix_world = slabxf @ rel
    ob["安装面"] = "上段后倾石面，四字共面"
    ob["后倾角估计 度"] = 22.1
T = WW
for o in list(s.objects):
    if o.name.startswith("西门 · 文体馆前雪松") and (WW.inverted() @ o.matrix_world.translation).x > 20:
        changed.append(o.name)
        o.matrix_world = WW @ pose(3.697, 0) @ WW.inverted() @ o.matrix_world
# The seam at plaque head is continuous. Raised coping has short straight runs, and a folded return at the right.
profile = [
    (5.192, 3.568),
    (6.543, 3.656),
    (7.979, 3.739),
    (9.366, 3.672),
    (10.748, 3.536),
    (12.142, 3.286),
    (13.417, 3.016),
    (14.787, 2.786),
    (16.387, 2.738),
    (17.543, 2.881),
    (18.903, 3.118),
]


def height18(x):
    return float(np.interp(x, [q[0] for q in profile], [q[1] for q in profile]))


def return18(x):
    return max(x - 16.362, 0) * 0.358


def wallpanel(a, b, l, ha, hb, m, f=0.0, back=1.12):
    pts = [
        (a, return18(a) + f, l),
        (b, return18(b) + f, l),
        (b, return18(b) + f, hb),
        (a, return18(a) + f, ha),
    ]
    build(
        pts + [(x, y + back, z) for x, y, z in pts],
        [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)],
        m,
    )


for j in range(16):
    a = 5.193 + j * 0.857
    b = a + 0.857
    wallpanel(a, b, 0.071, height18(a) - 0.024, height18(b) - 0.024, seal, 0.025, 1.068)
    for lo, high in [(0.103, 1.161), (1.179, 2.259), (2.273, 3.321), (3.337, 5)]:
        left = a + 0.007
        right = b - 0.007
        if min(height18(left), height18(right)) < lo:
            if max(height18(left), height18(right)) <= lo:
                continue
            xx = left + (lo - height18(left)) * (right - left) / (height18(right) - height18(left))
            if height18(left) > lo:
                right = xx - 0.002
            else:
                left = xx + 0.002
        wallpanel(left, right, lo, min(high, height18(left)), min(high, height18(right)), mback)
for (a, ha), (b, hb) in zip(profile, profile[1:]):
    pts = [
        (a, return18(a) - 0.047, ha),
        (b, return18(b) - 0.047, hb),
        (b, return18(b) + 1.143, hb),
        (a, return18(a) + 1.143, ha),
    ]
    build(
        pts + [(x, y, z + 0.048) for x, y, z in pts],
        [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)],
        capw,
    )
    box(a, return18(a) - 0.017, ha - 0.003, 0.034, 0.094, 0.062, capw)
photo("西门 · 蓝色监控告示", "wstreet", 0.062)
box(5.627, -0.022, 2.57, 0.63, 0.06, 0.414, lampblue)
plane(5.627, -0.058, 2.57, 0.628, 0.413, "西门 · 蓝色监控告示")
savepart("西门 · 银灰分格板、波形金属压顶与回折翼墙", srcW, 0.002)
for j in range(12):
    x = 8.652 + j * 0.821
    hedge18(
        "西门 · 题名石前红叶篱",
        x,
        -1.844 + 0.079 * sin(j * 0.42),
        0.139,
        1.039,
        1.456,
        1.26 + 0.045 * sin(j * 0.802),
        1,
        R(-0.036, 0.036),
    )
for x, y, w, h in [(7.662, -1.994, 1.734, 0.868), (17.941, -1.462, 1.733, 1.125)]:
    hedge18("西门 · 修剪常绿球", x, y, 0.13, w, 1.471, h, 0)
T = WW
for x, y, h, w, j in [
    (13.882, 10.311, 5.895, 5.452, 0),
    (16.445, 9.104, 5.956, 5.547, 1),
    (11.562, 12.86, 7.535, 3.653, 4),
    (29.956, 13.555, 10.821, 5.369, 4),
]:
    tr = plant(x, y, h, w, -0.027, (bigtree + [spruce])[j], "西门 · 校名墙后树列")
    tr["树位依据"] = srcW
T = W
