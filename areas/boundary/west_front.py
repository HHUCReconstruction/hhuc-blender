"""The west grandstand abuts the public pavement. No rail across the shops.

DJI_0616–0619 and 0676 (flight 2) show the fascia breaks, a canopy
and a strip of sidewalk. Number and widths of individual units, shutters
and colour assignments are estimated. No shop names or numbers invented.
"""
group("238 | 外围 · 西看台沿街面")
T = W @ pose(-249.63, 100.61, 0, pi/2)
trim = "东区 · 氧化铝"
inside = "东区 · 室内暗处"
aluminium = "北门 · 银灰干挂墙板"
glass = "门厅 · 无色夹胶"
threshold = "东区 · 芝麻灰踏步"
signs = [edge, iron, "看台 · 暗红压顶", "校门 · 蓝漆", dark, aluminium, "北门 · 深灰磨光板"]
pitch = 130.22 / 30
for index in range(30):
    x = (index+.5) * pitch
    w = pitch - .31
    # Recess behind the shutter plane, return walls, shared tiled columns.
    box(x, -.919, .115, pitch, .181, 3.408, inside)
    box(x, -.336, .104, pitch, 1.112, .115, threshold)
    box(x, -.32, 2.973, pitch, 1.196, .146, grey)
    u = x-pitch/2
    box(u, -.376, .114, .315, 1.126, 3.731, render)
    box(u, .19, .117, .319, .045, .537, sill)
    box(u, .207, .654, .325, .034, .051, stone)
    for side in [-1, 1]:
        box(x+side*(w/2-.038), .086, .212, .073, .088, 2.744, iron)
    if index in (0, 4, 5, 9, 14, 19, 24, 25, 27):
        box(x, .036, .218, w-.128, .06, 2.733, aluminium)
        for row in range(34):
            box(x, .071, .243 + row*.0794, w-.139, .021, .011, trim)
        box(x, .097, .218, w-.135, .045, .083, dark)
        box(x, .132, .344, .365, .061, .034, steel)
    else:
        frame_mat = iron if index % 3 else trim
        # Actual recessed glazing, door seam and paired pull handles.
        for j in range(4):
            ux = x + (j-1.5)*(w-.13)/4
            box(ux, .024, .265, (w-.13)/4-.024, .014, 2.067, glass)
            box(ux, .028, 2.38, (w-.13)/4-.024, .014, .527, "外窗1")
            box(ux, .054, .22, (w-.13)/4, .057, .098, frame_mat)
        for j in [-1, 0, 1]:
            box(x+j*(w-.13)/4, .029, .219, .054, .085, 2.707, frame_mat)
        for z in [.288, 2.322, 2.903]:
            box(x, .031, z, w-.143, .069, .062, frame_mat)
        for side in [-1, 1]:
            cyl(x+side*.103, .143, .976, .014, .558, pale, 8)
            for z in [1.009, 1.498]:
                rod((x+side*.103, .046, z), (x+side*.103, .153, z), .013, pale, 7)
            box(x+side*(w*.378), -.49, .219, .787, .462, .574, dark)
            box(x+side*(w*.378), -.49, .793, .799, .483, .036, stone)
        box(x, -.774, .219, w-.146, .031, .414, grey)
        for j in range(6):
            box(x, -.751, .726+j*.337, w-.442, .142, .029, iron)
    tone = signs[(index*5+index//3) % len(signs)]
    box(x, -.328, 3.074, pitch, 1.143, .72, grey)
    box(x, .26, 3.072, pitch-.041, .111, .678, tone)
    for z in [3.068, 3.732]:
        box(x, .306, z, pitch-.012, .075, .032, trim)
    box(x, .203, 3.771, pitch, .602, .079, stone)
    # Narrow upper openings below the highest terrace, aligned with the
    # concrete stools. The central press box retains its original envelope.
    if index < 12 or index >= 18:
        box(x, -.803, 3.795, pitch, .195, 5.987, grey)
        box(x, -.674, 5.267, w-.243, .087, 1.568, inside)
        for j in range(4):
            box(x+(j-1.5)*(w-.254)/4, -.612, 5.339, (w-.254)/4-.044, .021, 1.442, "外窗3")
        for j in range(5):
            box(x+(j-2)*(w-.254)/4, -.593, 5.29, .048, .091, 1.561, trim)
        for z in [5.29, 6.339, 6.798]:
            box(x, -.598, z, w-.196, .094, .049, trim)
        box(x, -.591, 5.218, w-.122, .323, .079, stone)
        box(u, -.69, 3.838, .23, .258, 5.954, stone)
        box(x, -.669, 9.749, pitch, .445, .103, stone)
    if index in (11, 17, 29):
        if index == 29:
            box(x+pitch/2, -.379, .114, .315, 1.126, 3.718, render)
        part = flush("西看台临街 · " + {11:"南段门窗与卷帘",17:"主席台下门面",29:"北段门窗与卷帘"}[index], .003)
        part["识别依据"] = "西看台临街营业用房。商户更替、门宽、卷帘开合、檐下细节均为推定。"
        built.append(part.name)

# The narrow walkway between the shop thresholds and the kerb has tree
# openings. Use the actual authored trunk locations instead of a new row.
box(65.11, 2.568, -.143, 130.22, 4.818, .273, concrete)
for i in range(130):
    box((i+.5)*130.22/130, 4.877, .093, .996, .187, .107, stone)
    box((i+.5)*130.22/130, 2.212, .13, .994, .273, .008, "工训 · 刷白")
    for j in [-1,0,1]:
        box((i+.5)*130.22/130, 2.212+j*.077, .138, .943, .024, .006, "工训 · 刷白")
for tree in s.objects:
    if not tree.name.startswith(("北区 · 行道树", "运动场 · ", "看台 · ")):
        continue
    tx, ty, tz = T.inverted() @ tree.matrix_world.translation
    if not 0 < tx < 130.22 or not 2.9 < ty < 5.05 or abs(tz) > .3:
        continue
    ty = min(ty, 4.19)
    box(tx, ty, .13, 1.106, 1.113, .014, "绿地 | 裸土")
    for k in [-1,1]:
        box(tx+k*.571,ty,.13,.072,1.218,.061,stone)
        box(tx,ty+k*.571,.13,1.075,.072,.061,stone)
built.append(flush("西看台临街 · 树池、盲道及人行铺装", .0018).name)
