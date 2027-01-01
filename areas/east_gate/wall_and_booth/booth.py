photo("校门 · booth", "booth", 0.12)
T = EE
bblue = gr("东门 · 警务蓝铝板", "17316b", "2665a2", 8, 0.401, 0.00039, 0.201)
ey = gr("东门 · 警务室粉刷墙", "b39367", "e7cda4", 4.21, 0.791, 0.0023)
wn = gr("东门 · 玻璃内侧", "222625", "3b453c", 1.121, 0.388, 0.001, 0.296)
# Recessed bay toward the gate. The side window faces south along the entry lane.
box(8.881, 2.805, 0.095, 6.771, 3.316, 3.807, ey)
box(10.046, 5.428, 0.095, 4.411, 2.055, 3.807, ey)
for x, y, w, d in [(8.881, 2.805, 6.85, 3.361), (10.046, 5.428, 4.47, 2.121)]:
    box(x, y, 0.096, w, d, 0.592, bblue)
box(8.779, 3.783, 3.747, 7.512, 5.826, 0.406, bblue)
box(8.787, 3.784, 3.662, 7.541, 5.895, 0.097, metal)
box(8.787, 3.784, 4.15, 7.556, 5.911, 0.074, alu)
box(8.885, 3.824, 4.215, 7.074, 5.295, 0.041, slate)
box(6.764, 5.321, 0.079, 2.831, 2.901, 0.156, pave)
box(5.302, 5.439, 0.156, 0.392, 2.014, 3.552, ey)
box(5.302, 5.437, 0.11, 0.414, 2.067, 0.60, bblue)
for j in range(2):
    box(6.496, 6.379 - 0.283 * j, 0.094, 2.108, 0.318, 0.063 + 0.08 * j, slab)


def officeWin(x, y, w, nn):
    box(x, y - 0.014, 1.338, w + 0.178, 0.087, 1.598, slate)
    band(x, y - 0.083, 1.363, w, 1.526, nn, alu, "外窗2", 0.687, 0.102, 0.051)
    frame(x, y - 0.181, 1.318, w + 0.116, 1.627, 0.047, 0.122, metal)
    for j in range(round(w / 0.124) + 1):
        box(x + (j / round(w / 0.124) - 0.5) * w, y - 0.225, 1.359, 0.015, 0.019, 1.535, gm)
    for z in [1.437, 2.37, 2.851]:
        box(x, y - 0.226, z, w, 0.041, 0.024, metal)
    box(x, y - 0.137, 1.247, w + 0.261, 0.338, 0.084, bstr)


T = EE @ pose(5.488, 2.765, 0, -pi / 2)
officeWin(-0.037, 0, 2.284, 3)
T = EE @ pose(8.769, 6.455, 0, pi)
for x, w in [(-2.284, 1.781), (-0.332, 1.306)]:
    officeWin(x, 0, w, 2)
box(2.683, 1.784, 1.102, 1.071, 0.436, 1.772, ey)
box(2.683, 1.556, 1.119, 0.963, 0.045, 1.722, gm)
plane(2.683, 1.529, 1.143, 0.923, 1.68, "校门 · booth")
T = EE @ pose(12.269, 3.744, 0, pi / 2)
officeWin(-0.128, 0, 1.877, 3)
box(-0.128, -0.204, 3.027, 2.285, 0.494, 0.062, slate)
for d1 in [-0.874, 0.625]:
    rod((d1, -0.006, 3.348), (d1, -0.398, 3.062), 0.016, metal, 9)
for y1 in [-1.348, 1.505]:
    box(y1, -0.022, 0.145, 0.078, 0.092, 3.521, bstr)
T = EE
box(12.506, 6.659, 3.666, 0.166, 0.143, 0.082, metal)
cyl(12.524, 6.713, 3.553, 0.062, 0.126, white, 12)
cyl(12.524, 6.713, 3.504, 0.052, 0.053, burn, 12)
T = EE @ pose(7.838, 5.418, 0, -pi / 2)
doors(0.071, -0.017, 0.229, 1.413, 2.726, 2, "外窗3", alu)
T = EE
for j in range(3):
    x = 7.637 + j * 1.72
    cyl(x, 6.535, 3.621, 0.067, 0.047, alu, 16)
    cyl(x, 6.535, 3.604, 0.048, 0.019, lampglass, 16)
for x in [5.113, 12.453]:
    box(x, 6.717, 3.735, 0.046, 0.033, 0.413, gm)
for j in range(4):
    x = 5.336 + j * 0.224
    cyl(x, 5.919, 0.213, 0.036, 0.443, gm)
box(10.607, 8.741, -0.051, 11.513, 4.369, 0.156, asph)
box(13.612, 4.091, -0.074, 3.336, 6.104, 0.221, asph)
# Reverse of the screen, partly visible past the police office.
for j in range(6):
    for row0 in range(5):
        box(12.765 + j * 1.002, 1.202, 0.15 + row0 * 0.835, 0.992, 0.063, 0.826, ey)
box(15.274, 1.285, 0.106, 6.014, 0.128, 0.477, bstr)
savepart("东门 · 警务室凹入式门廊、转角双窗与双向蓝檐", srcE, 0.0038)
# Vegetation visible along the outer cheek and behind the room in the street and courtyard views.
for x, y, h, w, k in [
    (19.227, 0.648, 10.443, 9.185, 0),
    (18.952, 4.979, 11.017, 10.521, 2),
    (16.888, 8.108, 13.148, 11.28, 0),
    (-19.93, 1.992, 13.93, 11.675, 1),
    (-8.992, 10.961, 12.967, 10.483, 1),
]:
    ob = plant(x, y, h, w, -0.047, bigtree[k], "东门 · 树冠与墙端")
    ob["树位依据"] = srcE

for j in range(5):
    hedge18(
        "东门 · 水池以北绿篱", 18.927 + 0.858 * j, -0.541, 0.123, 1.812, 1.535, 0.851 + 0.218 * cos(j), 0
    )
for j in range(2):
    hedge18("东门 · 池旁常绿球", 18.137 + 0.877 * j, -0.529, 0.122, 1.216, 1.309, 1.125 + j * 0.882, 0)
for ob in list(s.objects):
    if ob.name.startswith("东门 · 校界与警务室后林冠 · 冠内枝叶"):
        a0, b0, c0 = EE.inverted() @ ob.matrix_world.translation
        if 7 < a0 < 15 and 7 < b0 < 15:
            remove18(ob)
for suffix, tx, ty in [("008", 14.105, 5.437), ("009", 8.587, 16.191)]:
    ob = s.objects["东门 · 校界与警务室后林冠." + suffix]
    changed.append(ob.name)
    local = EE.inverted() @ ob.matrix_world
    local.translation = (tx, ty, local.translation.z)
    ob.matrix_world = EE @ local
    ob["位置依据"] = "校内照片 p528 可见主干位于警务室侧窗以北，位置为估计。"
# Both rails are seated on the pavement beside the office.
for x in [4.669, 5.901, 7.122, 8.407, 9.657]:
    box(x, 6.905, 0.098, 0.055, 0.062, 0.516, metal)
    box(x, 6.905, 0.102, 0.182, 0.279, 0.062, slate)
box(7.152, 6.902, 0.19, 5.091, 0.056, 0.042, metal)
# Narrow kerb and tree pits line the inside of the gate.
for j in range(9):
    box(6.49 + j * 1.16, 10.691, 0.043, 1.154, 0.178, 0.135, bstr)
for x, y in [(14.105, 5.437), (16.888, 8.108), (-8.992, 10.961)]:
    cyl(x, y, 0.049, 1.164, 0.134, bstr, 32)
    cyl(x, y, 0.172, 1.053, 0.038, soil, 32)
savepart("东门 · 警务室后场及树池", srcE, 0.003)
T = W
