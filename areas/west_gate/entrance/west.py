group("177 | 西门 · 波形银墙、斜石牌与传达室")
T = WW
random.seed(52601)
# Flat canopy with seams and soffit downlights. Walk-in door faces the pedestrian bay.
box(-9.299, 2.051, 0.058, 6.172, 4.945, 3.388, ash)
box(-9.307, 2.063, 0.059, 6.211, 4.998, 0.517, slate)
band(-9.479, -0.458, 1.124, 4.743, 1.937, 6, metal, "外窗2", 0.734, 0.099, 0.049)
box(-9.467, -0.581, 1.042, 5.046, 0.427, 0.09, bstr)
T = WW @ pose(-6.19, 2.047, 0, pi / 2)
band(-0.934, -0.056, 1.043, 2.343, 1.987, 3, metal, "外窗5", 0.734)
band(1.209, -0.074, 0.177, 1.431, 2.84, 2, metal, "外窗1", 0.767)
box(-0.899, -0.183, 0.986, 2.566, 0.449, 0.082, slab)
T = WW
box(-8.546, 1.615, 3.39, 8.441, 6.765, 0.711, wpanel)
for j in range(10):
    box(-12.743 + (j + 0.5) * 0.841, -1.795, 3.381, 0.832, 0.073, 0.713, sides)
for x in [-12.392, -5.058]:
    for y in [-1.316, 4.171]:
        box(x, y, 0.054, 0.404, 0.393, 3.439, metal)
        for j in range(5):
            box(x, y, 0.122 + j * 0.651, 0.417, 0.407, 0.643, sides)
        box(x, y, 0.091, 0.452, 0.446, 0.193, slate)
        box(x, y, 3.212, 0.485, 0.47, 0.183, gm)
box(-8.546, 1.61, 4.094, 8.58, 6.855, 0.081, alu)
box(-8.546, 1.598, 3.329, 8.47, 6.772, 0.069, metal)
for j in range(6):
    x = -12.298 + j * 1.447
    cyl(x, -1.201, 3.296, 0.116, 0.043, lampglass, 16)
for j in [-1, 1]:
    box(-4.594 + j * 0.093, -1.857, 3.47, 0.171, 0.064, 0.211, lampblue if j < 0 else rojo)
for x in [-4.711, -4.409]:
    cyl(x, -1.112, 3.021, 0.033, 0.324, gm)
    cyl(x, -1.112, 2.961, 0.093, 0.106, metal, 16)
    rod((x, -1.112, 2.985), (x, -1.282, 2.865), 0.069, seal, 14)
for j in range(3):
    box(-5.058, -1.533, 1.267 + j * 0.514, 0.366, 0.029, 0.197, metal)
    box(-5.058, -1.553, 1.409 + j * 0.514, 0.359, 0.012, 0.042, lampblue)
box(-8.491, 1.57, 0.018, 8.344, 6.501, 0.132, bstr)
flush("西门 · 传达窗、平顶雨棚和方柱", 0.005)


# Facade follows the wave separately on either side of the return joint.
def crest(x):
    return (
        2.604 + 0.514 * cos((x - 7.816) * pi / 8.19)
        if x <= 16.01
        else 2.09 + 0.311 * ((x - 16.01) / 2.49) ** 1.42
    )


def offsetW(x):
    return max(0, x - 15.427) * 0.402


for j in range(15):
    xa = 5.34 + j * 0.88
    xb = xa + 0.88
    for k in range(3):
        a = xa + 0.88 * k / 3
        b = a + 0.88 / 3
        if k == 0:
            a += 0.006
        if k == 2:
            b -= 0.006
        for lo, hi in [(0.119, 0.873), (0.888, 1.656), (1.672, 0)]:
            fa = hi or crest(a)
            fb = hi or crest(b)
            top = [(a, offsetW(a), lo), (b, offsetW(b), lo), (b, offsetW(b), fb), (a, offsetW(a), fa)]
            build(
                top + [(x, y + 0.726, z) for x, y, z in top],
                [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)],
                wpanel,
            )
        for v in [-0.04, 0.777]:
            rod(
                (a, offsetW(a) + v, crest(a) + 0.025),
                (b, offsetW(b) + v, crest(b) + 0.025),
                0.032,
                gm,
                9,
            )
        a -= 0.006 if k == 0 else 0
        b += 0.006 if k == 2 else 0
        q = [
            (a, offsetW(a) - 0.051, crest(a)),
            (b, offsetW(b) - 0.051, crest(b)),
            (b, offsetW(b) + 0.792, crest(b)),
            (a, offsetW(a) + 0.792, crest(a)),
        ]
        build(
            q + [(x, y, z + 0.047) for x, y, z in q],
            [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)],
            metal,
        )
        build(
            [
                (a, offsetW(a) + 0.021, 0.085),
                (b, offsetW(b) + 0.021, 0.085),
                (b, offsetW(b) + 0.021, crest(b)),
                (a, offsetW(a) + 0.021, crest(a)),
            ],
            [(0, 1, 2, 3)],
            seal,
        )
box(5.598, -0.027, 1.954, 0.441, 0.059, 0.419, lampblue)
for i in range(4):
    box(5.598, -0.061, 2.066 + i * 0.056, 0.308, 0.019, 0.015, metal)
flush("西门 · 银灰曲顶、压边与回折翼墙", 0.002)
# Continuous wedge bearing, tilted slab and lettering share one matrix.
slabxf = WW @ pose(11.664, -0.963, 0.137) @ Matrix.Rotation(-0.293, 4, "X")
T = WW
box(11.664, -0.239, 0.062, 9.34, 0.713, 1.458, mah2)
box(11.664, -0.476, 0.058, 9.55, 1.031, 0.152, slate)
T = slabxf
box(0, 0.152, 0, 9.485, 0.306, 1.569, wine)
frame(0, -0.014, 0.008, 9.46, 1.548, 0.044, 0.039, brong)
frame(0, -0.012, 0.065, 9.348, 1.437, 0.011, 0.024, gm)
for j in [-1, 1]:
    box(j * 4.713, 0.224, 1.521, 0.076, 0.515, 0.046, brong)
for x in [-3.168, -1.056, 1.056, 3.168]:
    box(x, 0.036, 0.859, 0.246, 0.083, 0.33, wine)
flush("西门 · 后倾红石、楔座与金属压边", 0.004)
title16("西门", slabxf @ pose(0, 0.002, 0.932), 2.049, 1.004, 0.086)
T = WW
gate16(-1.389, 5.346, -0.017, 24, "西门 · 半开伸缩门和机轮", 0.092, 1.543)
# Rounded stainless steel booth on the median.
x = -1.827
y = 1.735
cyl(x, y, 0.063, 1.028, 0.161, bstr, 24)
cyl(x, y, 0.194, 0.837, 1.084, gm, 24)
for z in [0.243, 1.217, 2.456, 2.537]:
    cyl(x, y, z, 0.876, 0.067, slate, 32)
for j in range(12):
    T = WW @ pose(x, y, 0, j * tau / 12)
    box(0, -0.819, 1.273, 0.441, 0.019, 1.204, "外窗3" if j % 4 else "外窗1")
    box(0.217, -0.818, 1.23, 0.037, 0.062, 1.276, gm)
    box(0.214, -0.816, 0.321, 0.014, 0.012, 0.883, alu)
    box(0, -0.834, 2.17, 0.454, 0.026, 0.03, alu)
T = WW
cyl(x, y, 2.574, 1.038, 0.194, gm, 36)
cyl(x, y, 2.766, 1.066, 0.049, slate, 36)
barrier16(-1.167, 2.935, 6.136, 1, 0.104)
barrier16(-2.665, -0.021, 1.979, -1, 0.091)
for x in [-4.611, -3.089, -2.301]:
    for z in [0, 0.081]:
        cyl(x, -0.548, 0.087 + z, 0.153 - 0.083 * bool(z), 0.108 if not z else 1.013, gm, 14)
    if x < -3.2:
        box(-3.85, -0.548, 1.026, 1.507, 0.046, 0.065, rojo)
for x in [10.972, 14.005, 17.029]:
    for j in [-1, 1]:
        cyl(x + j * 1.244, -4.532, 0.115, 0.036, 0.341, burn)
        for i in range(6):

            def bend(q):
                u = q * pi / 12
                return (x + j * (1.099 + 0.145 * cos(u)), -4.532, 0.456 + 0.145 * sin(u))

            rod(bend(i), bend(i + 1), 0.036, burn)
    for j in range(9):
        rod(
            (x - 1.1 + j * 0.2445, -4.532, 0.601),
            (x - 1.1 + (j + 1) * 0.2445, -4.532, 0.601),
            0.036,
            burn if j % 2 == 0 else fresh,
        )
pad16(5.405, 18.613, -4.919, -0.025, 0.147, grass)
curb16(5.45, 18.613, -4.945, 0.128, 0.208)
line9((5.444, -4.959), (5.444, 0.021), 0.134, 0.084, 0.125, bstr)
flush("西门 · 圆岗亭、拦车杆和黄黑防停车架", 0.003)
T = W
