group("140 | 工程训练中心 · 西侧三层主教学楼")
T = HT
tile12 = "工训 · 老面砖"
ceil12 = "工训 · 吊顶"
pale12 = "工训 · 地砖"
wing12(N12,-3.764)
wing12(3.763,S12)
court_wall12()
# Roof deck, weathering joints and the long sloping edge along the front.
rect10(N12, S12, 0, depth12, 12.229, 0.145, "工训 · 旧屋顶")
for v in [0, depth12]:
    box(3.96, v, 12.346, 49.5, 0.151, 0.288, slate)
    box(3.96, v, 12.628, 49.51, 0.184, 0.059, zinc)
for u in [N12, S12]:
    box(u, 4.354, 12.288, 0.158, 8.862, 0.384, base12)
for u in np.linspace(N12 + 0.13, S12 - 0.13, 15):
    box(u, 4.346, 12.372, 0.182, 8.59, 0.041, joint)
for v in [2.87, 5.84]:
    box(3.963, v, 12.37, 49.037, 0.173, 0.039, joint)
for u, a in [(-4.65, 1.973), (18.32, 5.168)]:
    box(u, a, 12.361, 0.622, 0.621, 0.293, cloud)
    box(u, a, 12.648, 0.705, 0.677, 0.069, zinc)
box(3.97, -0.105, 12.33, 49.496, 0.377, 0.112, steelblue)
# A one-bay projection forms an open four-column porch. Tile ceiling and recessed lights stay above its lintel.
slab12(-7.521, 7.521, -4.114, 0.203, 0.551, tread12, 0.51)
stairs(0, -4.75, 0.106, 15.198, 3, 0.273, 0.148, tread12)
for zz in range(3):
    for gap0 in [0.05, 0.11]:
        box(0, -4.75 + 0.273 * zz + gap0, 0.255 + zz * 0.148, 15.115, 0.012, 0.004, zinc)
for u in [-7.101, -3.483, 3.483, 7.101]:
    box(u, -3.557, 0.547, 0.563, 0.575, 3.882, iv)
    for z in np.arange(1.11, 4.348, 0.618):
        box(u, -3.558, z, 0.569, 0.581, 0.005, base12)
    if abs(u) < 4:
        pier_plaque12(u, -3.557 - .575 / 2, "left12" if u < 0 else "right12")
upper_porch12()
rect10(-6.768, 6.768, -2.989, 0.077, 11.714, 0.186, base12)
for i in range(46):
    x = -6.734 + 0.294 * i
    box(x + 0.147, -1.471, 11.903, 0.293, 3.018, 0.033, roofr if i % 21 else base12)
    box(x, -1.472, 11.932, 0.023, 3.021, 0.034, roofr)
box(0, -2.979, 11.705, 13.571, 0.078, 0.242, zinc)
flush("工训 · 三层西翼、四柱门廊及两块实拍金属竖牌", 0.004)
# Keep the safety stripes and the wall display. Leave the centre pier and sidelight clear.
for u in [-3.658, 0, 3.658]:
    box(u, 0.051, 0.547, 0.382, 0.401, 3.947, pl)
box(0, 0.058, 3.46, 7.477, 0.402, 0.994, warm)
porch_band_z = .555 + .039 + .984  # Same elevation as the stripe on the opening leaves.
entry12(-1.829, 0.01, 0.555, 3.264, 2.928, True, sidelight_band_z=porch_band_z)
band(1.829, 0.018, 0.561, 3.237, 2.915, 2, zinc, clear9, 0.77, 0.132, 0.064)
box(1.829, 0.005, porch_band_z, 3.229, 0.032, 0.084, "海苑 · 湖蓝字")
surface12(-4.217, -0.038, 1.643, 0.776, 0.869, "post12")
box(4.291, -0.04, 2.606, 0.644, 0.044, 0.378, brass)
# Door leaf stops, closers, transom conduit and fittings seen from the hall.
for x in [-2.711,-.947]:
    box(x,-.038,2.712,.213,.052,.065,zinc)
    cyl(x,.008,.55,.037,.061,steel,14)
for z in (3.63,3.679):
    rod((-3.63,.283,z),(3.555,.283,z),.012,iv)
box(-.018,.279,3.479,.155,.091,.181,base12)
box(-.017,.331,3.519,.092,.016,.097,iv)
for u in (-.92,2.83):
    rod((u,.259,3.81),(u,.291,3.543),.012,iv)
    box(u,.31,3.465,.136,.095,.097,slate)
    rod((u,.343,3.51),(u,.396,3.482),.039,joint,12)
flush("工训 · 打开的玻璃门、侧窗与入口公告", 0.002)
light12("工训 · 外廊反射", (0, -1.59, 4.223), 112, 2.422, (1, 0.916, 0.794), (0, 0.249, 1.34))
T = W
