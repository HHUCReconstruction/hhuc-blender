group("141 | 工程训练中心 · 门厅、楼梯与楼层图")
T = HT
run_part("circulation")
slab12(-3.806, 3.803, -0.042, 8.836, 0.551, floor12, 0.524)

for u in np.arange(-3.68, 3.7, 0.914):
    box(u, 4.418, 0.551, 0.004, 8.657, 0.002, base12)
for y in np.arange(0.119, 8.61, 0.915):
    box(-0.053, y, 0.551, 7.36, 0.005, 0.002, base12)
for u in [-1.769, 1.689]:
    for y in ([1.938, 4.875, 7.421] if u < 0 else [7.421]):
        box(u, y, 4.187, 0.609, 0.606, 0.047, alu)
        for xx in [-0.176, -0.061, 0.061, 0.176]:
            box(u + xx, y, 4.178, 0.073, 0.523, 0.017, dim)
# Reverse doors face the two workshops through the open courtyard.
T = HT @ pose(0, 8.712, 0, pi)
for a, b in [(-3.77, 0.226), (3.507, 3.786)]:
    rect10(a, b, -0.001, 0.17, 0.548, 3.884, warm)
    rect10(a, b, -0.006, 0.183, 0.547, 1.257, base12)
rect10(0.18, 3.56, -0.002, 0.18, 3.469, 0.893, warm)
entry12(1.863, 0.048, 0.554, 3.212, 2.932, False)
stairs(1.863, -0.983, 0.111, 3.64, 3, 0.32, 0.147)
T = HT
# The long north wall, dark timber doors and eight individually mounted enamel characters.
T = HT @ pose(-3.768, 0, 0, pi / 2)
wall_openings12(.155,8.577,[(1.145,1.453),(7.688,1.241)],.551,3.694,True)


def wooddoor(x, y, z, w, h, openleaf=False):
    global T
    tm = T
    if not openleaf:
        box(x, y, z, w, .1, h, shadow)
    for xx in [-1, 1]:
        box(x + xx * (w / 2 + 0.018), y - 0.051, z, 0.073, 0.169, h + 0.047, wood)
    box(x, y - 0.041, z + h, w + 0.118, 0.174, 0.091, wood)
    box(x, y - 0.129, z + 0.01, w + 0.043, 0.251, 0.034, stone)
    if openleaf:
        T = tm @ pose(x - w / 2 + 0.015, y - 0.009, z + 0.026, .263 if x<3 else 1.28)
        q = w * (.30 if x<3 else .44)
    else:
        T = tm @ pose(x - w / 2, y - 0.095, z + 0.026)
        q = w * 0.5
    if openleaf:
        # Raised metal hinge barrels and the wood grain at the door leaf edge.
        for dz in (.186,1.176,2.176):
            cyl(0,0,dz,.014,.113,zinc,9)
    box(q, 0, 0.016, q * 2 - 0.011, 0.063, h - 0.066, wood)
    for u in [q * 0.134, 1.859 * q]:
        box(u, -0.033, 0.157, 0.022, 0.015, h - 0.297, rwood)
    box(q * 1.759, -0.055, 0.901, 0.061, 0.033, 0.263, metal)
    box(q * 1.759 - 0.056, -0.105, 1.051, 0.171, 0.076, 0.023, steel)
    T = tm


wooddoor(1.145, -0.113, 0.555, 1.453, 2.464, True)
wooddoor(7.688, -0.109, 0.555, 1.241, 2.467, True)
for i in range(10):
    box(.489+i*.145,-.217,.602,.074,.094,.003,joint)
# Projecting sign seen edge-on beside the rear doorway.
box(7.018,-.282,2.878,.033,.391,.19,zinc)
box(7.018,-.283,2.878,.035,.372,.161,iv)

surface12(1.093, -0.088, 3.116, 0.604, 0.316, "work12")
surface12(4.901, -0.079, 2.046, 3.279, 1.088, "plan12", 0.013, 0.029)
surface12(2.751, -0.079, 2.046, 0.697, 1.091, "intro12", 0.012, 0.026)
for j, (ch, u) in enumerate(
    zip(letters["text"], [1.425, 2.008, 2.945, 3.576, 4.614, 5.251, 6.248, 6.897], strict=True)
):
    memo = letters["P"]
    try:
        letters["P"] = [memo[j]]
        sign9(ch, u, -0.082, 3.512, 0.334, 0.337, 0, enam, 0.033, True)
    finally:
        letters["P"] = memo
flush("工训门厅 · 实拍楼层示意图、吊顶和内侧玻璃门", 0.002)
# Return wall and the shallow glazed showcases underneath the flight.
T = HT @ pose(2.44, 8.672, 0, -pi / 2)
box(1.715, 0, 0.541, 3.448, 0.195, 3.88, warm)
box(1.715, -0.103, 0.557, 3.448, 0.017, 1.246, base12)
box(1.715, -0.122, 0.553, 3.448, 0.052, 0.105, joint)
surface12(1.766, -0.111, 1.962, 3.222, 0.774, "show12")
surface12(2.532, -0.113, 2.853, 1.34, 0.481, "badge12")
for x in [1.165, 2.123]:
    box(x, -0.425, 0.568, 0.952, 0.517, 0.989, iv)
    box(x, -0.695, 0.628, 0.889, 0.021, 0.412, cloud)
    box(x, -0.696, 1.136, 0.889, 0.018, 0.34, joint)
    for dx in [-0.319, -0.107, 0.119, 0.321]:
        box(x + dx, -0.711, 1.151, 0.148, 0.019, 0.288, brass)
        box(x + dx, -0.725, 1.18, 0.129, 0.012, 0.253, iv)
        for j in range(4):
            box(x + dx, -0.732, 1.31 + j * 0.019, 0.086, 0.003, 0.005, wood)
    for dx in [-.45,0,.45]:
        box(x+dx,-.757,1.122,.017,.026,.39,zinc)
    for zz in [1.112,1.488,.585]:
        box(x,-.754,zz,.932,.029,.024,zinc)
    for dx in [-.042,.042]:
        rod((x+dx,-.71,1.015),(x+dx,-.79,1.015),.012,zinc)
    plane(x, -0.753, 1.126, 0.914, 0.353, clear9)
    pic(x, -0.741, 1.157, 0.862, 0.306, "medals12")
    box(x, -0.454, 1.521, 0.956, 0.638, 0.039, iv)
T = HT @ pose(0, 8.525)
wooddoor(1.19, 0, 0.552, 1.184, 2.317)
T = HT
rect10(.23, 2.464, 5.289, 8.391, 4.104, .12, warm)
rect10(.214, 2.467, 5.26, 5.422, 3.767, .449, warm)
rect10(.218, 2.467, 8.316, 8.622, 3.765, .46, warm)
for v in [0.178, 0.255]:
    rod((-3.67, v, 3.793), (3.52, v, 3.793), 0.016, alu, 8)
for u in [-.025]:
    box(u, 8.201, 0.563, 0.54, 0.308, 0.747, "画面红")
    box(u, 8.04, 0.954, 0.451, 0.014, 0.028, white)
    for v in [-0.178, 0.178]:
        cyl(u + v, 8.141, 1.319, 0.061, 0.038, metal, 8)
T = HT @ pose(-3.206, 6.355, 0, 1.43)
box(0, 0, 0.558, 0.551, 0.448, 0.696, navy)
box(0, 0, 1.178, 0.597, 0.477, 0.117, rub)
box(0.011, 0.002, 1.287, 0.647, 0.499, 0.073, blue)
pic(0, -0.227, 0.837, 0.284, 0.159, "bin12")
for xx in [-0.215, 0.215]:
    rod((xx, 0.162, 0.632), (xx + 0.036, 0.162, 0.632), 0.071, rub, 12)
flush("工训门厅 · 水磨石、双联证书柜和楼梯底展板", 0.002)
T = HT
for x, y, r in [(-1.763, 2.91, 74), (-1.253, 6.173, 55), (1.195, 6.54, 94)]:
    light12("工训门厅 · 灯盘反射", (x, y, 4.152), r, 1.682, (0.962, 0.978, 1))
light12(
    "工训门厅 · 门外散射", (-1.461, 0.408, 2.465), 96, 1.907, (0.841, 0.928, 1), (-1.701, 6.611, 1.288)
)
T = W
