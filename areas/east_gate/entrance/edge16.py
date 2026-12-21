group("175 | 校界 · 三处路口与接道")
T = WW
random.seed(751)
# Thin lawn beneath the red hedge with a lower, irregular cut along the concrete edge.
lawnMat = [
    living("西门 · 草尖%d" % j, u, v, v, 0.21, 0.72, 28)
    for j, (u, v) in enumerate(
        [("424924", "9b9e5c"), ("41451d", "838944"), ("283716", "526224"), ("665735", "a09357")]
    )
]
gl = Mesh13()
for j in range(18261):
    x = R(5.536, 18.496)
    y = R(-4.833, -0.132)
    if 6.72 < x < 16.51 and y > -0.926:
        continue
    root = vv(x, y, 0.143)
    th = R(0, tau)
    len0 = R(0.026, 0.074)
    for q in range(3):
        ang = th + q * 2.096
        v = xy(ang, R(0.009, 0.042), len0 * R(0.755, 1.024))
        w = xy(ang + pi * 0.5, R(0.002, 0.005))
        gl.polygon([root - w, root + w, root + v], choice(lawnMat))
for j in range(168):
    a = R(0, tau)
    o = vv(R(5.67, 18.284), R(-4.714, -1.139), R(0.158, 0.171))
    u = xy(a, R(0.052, 0.114))
    v = xy(a + pi / 2, R(0.016, 0.036))
    gl.polygon(
        [o - u * 0.5, o - v * 0.53 + up * 0.014, o + u * 0.5, o + v * 0.5],
        choice([bark16, lawnMat[3], soot]),
    )
finish14(gl, "西门 · 草皮与零落枯叶", False, WW)
# Three staggered planting strips remain visible between the wall and the gym.
for x, y, h, w, k in [
    (22.316, 26.934, 6.45, 5.22, 2),
    (28.96, 26.038, 7.15, 4.81, 0),
    (32.39, 26.611, 6.79, 4.18, 1),
    (12.43, 24.211, 5.1, 4.33, 2),
    (9.774, 30.046, 6.155, 4.33, 2),
]:
    tree16("西门 · 文体馆广场西侧疏冠", x, y, h, w, k, srcW, 0.015)
for k in [-1, 1]:
    curb16(min(k * 8.71, k * 17), max(k * 8.71, k * 17), -16.762, 0.121, 0.194)
    line9((k * 8.71, -16.782), (k * 8.71, -5.04), 0.117, 0.083, 0.111, bstr)
for j in [-1, 1]:
    for c in range(2):
        x = j * (4.314 + c * 0.454)
        y = -4.924
        box(x, y, 0.085, 0.39, 0.669, 0.012, slate)
        for q in range(11):
            box(x, y - 0.29 + q * 0.057, 0.096, 0.332, 0.024, 0.007, burn)
flush("西门 · 草坪外缘与排水篦", 0.002)
for x in [44.26, 50.7, 57.09, 63.794, 69.673]:
    tree16("西门 · 校界外侧延续树列", x, -13.885, 10.43 + sin(x), 8.81, 2, srcW, 0.021)
component("east_gate/gate_drainage")
for x in [5.464, 15.509]:
    box(x, -0.094, 1.93, 0.391, 0.092, 0.238, lampblue)
    for j in [0, 1]:
        box(x, -0.146, 1.989 + j * 0.083, 0.272, 0.013, 0.022, metal)
box(5.036, -0.103, 3.235, 0.464, 0.095, 0.516, metal)
box(5.036, -0.159, 3.255, 0.431, 0.029, 0.195, lampblue)
rod((5.036, -0.164, 3.593), (5.036, -0.182, 3.593), 0.121, brong, 24)
component("east_gate/gate_guardrail")
flush("东门 · 警务室门口、防护栏和水池侧牌", 0.002)
T = NN
# Short piers and patches of exposed stone between the two sides of the portal.
for k in [-1, 1]:
    for j in range(3):
        x = k * (5.206 + 0.466 * j)
        cyl(x, -3.274, 0.13, 0.09, 0.119, slate, 16)
    for x in [4.719, 5.58, 6.416]:
        plant(k * x, -2.791, 0.398, 0.73, 0.372, choice(smalls), "北门 · 花池小叶灌丛")
for q in [-1, 1]:
    border16(
        "北门 · 对街前景绿篱",
        min(q * 2.986, q * 8.56),
        max(q * 2.986, q * 8.56),
        -34.821,
        0.149,
        0.976,
        0.813,
        2,
        srcN,
    )
    tree16("北门 · 对街行道树", q * 7.991, -35.218, 11.417, 10.511, 2, srcN, 0.103)
for i in range(5):
    for j in range(2):
        x = 12.795 + (j - 0.5) * 1.58
        box(x, -4.201, 0.144 + i * 0.939, 1.562, 0.096, 0.924, sides)
for k in [-1, 1]:
    x = 12.806 + k * 1.567
    box(x, -4.238, 0.155, 0.128, 0.153, 4.829, metal)
box(12.809, -4.208, 4.969, 3.336, 0.196, 0.169, slate)
flush("北门 · 临街石板、花坛及墙角分缝", 0.003)
T = W
