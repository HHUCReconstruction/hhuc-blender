"""North side entrance between the graduate residence and Haiyuan.

Panoramas 01 and 86 and flight 2 frame 0387. The removable racks in front
of the entrance were not part of the ironwork. Separate leaves pivot at the
jambs, in the closed position seen in both reference views.
"""
group("237 | 外围 · 北二门")
gate_x, gate_y = 308.39, 244.44
T = W @ pose(gate_x, gate_y)
for side in [-1, 1]:
    x = side * 3.09
    section(x, -.25, .718, .713, .534, edge)
    section(x, .284, .667, .671, 2.298, dark)
    section(x, 2.582, .73, .731, .098, edge)
    section(x, 2.68, .799, .798, .067, dark, .026)
    section(x, 2.747, .735, .734, .076, dark, .108)
    for z in [.287, 1.779]:
        cyl(side * 2.722, -.019, z, .052, .208, steel, 10)
        box(side * 2.766, -.02, z+.062, .16, .089, .076, steel)
# A small control box on the inside of the west post. No speculative text.
box(-2.986, -.366, 1.255, .165, .073, .242, iron)
box(-2.986, -.407, 1.339, .123, .011, .107, steel)
box(-2.986, -.408, 1.282, .08, .012, .02, pale)
gate_posts = flush("北二门 · 深灰方柱、压顶与合页", .005)
built.append(gate_posts.name)

for side, title in [(-1, "西扇"), (1, "东扇")]:
    hinge = side * 2.722
    sign = -side
    width = 2.711
    def rise(t):
        return 2.0 + .371 * (1 - (1-t)**2)
    def railpoint(t, offset):
        return (hinge + sign*width*t, 0, rise(t)+offset)
    for t in [0, .5, 1]:
        box(hinge + sign * (width-.066)*t + sign*.033, 0, .161, .066, .08, rise(t)-.144, steel)
    for z in [.171, .884, .99]:
        box(hinge+sign*width/2, 0, z, width, .063, .054, steel)
    for j in range(20):
        t0, t1 = j/20, (j+1)/20
        for offset in [0, -.209]:
            rod(railpoint(t0, offset), railpoint(t1, offset), .031, steel, 8)
        t = (t0+t1)/2
        x = hinge + sign * width*t
        box(x, 0, .212, .024, .028, rise(t)-.206, steel)
        if j % 2:
            box(x, 0, rise(t)-.23, .041, .042, .042, steel)
    box(side*.067, -.051, .862, .117, .032, .233, iron)
    box(side*.085, -.098, .977, .021, .052, .026, pale)
    box(side*.085, -.131, .888, .021, .02, .116, pale)
    leaf = flush("北二门 · 铁艺拱顶" + title)
    pivot = T @ Vector((hinge, 0, .145))
    leaf.data.transform(Matrix.Translation(leaf.location - pivot))
    leaf.location = pivot
    leaf["开合"] = "按实拍闭合，绕自身竖轴旋转即可打开"
    built.append(leaf.name)

# Covered cycle parking against the white wall. An open steel canopy, a
# light-blue sheet, fascia and narrow seams following the slope of the roof.
for x in [-18.12, -14.52, -10.92, -7.32, -3.72]:
    for y in [-.32, -3.02]:
        box(x, y, -.18, .152, .152, .413, stone)
        box(x, y, .233, .068, .074, 2.19 if y > -1 else 2.38, iron)
    rod((x, -.19, 2.411), (x, -3.27, 2.624), .052, iron, 4)
    rod((x, -3.02, 2.091), (x, -2.52, 2.572), .026, iron, 6)
for y in [-.18, -1.73, -3.29]:
    box(-10.92, y, 2.45 - y * .069, 14.75, .059, .072, iron)
for j in range(15):
    x = -18.39 + j * .996
    build([(u, y, 2.513 - y*.069 + dz)
           for dz in [0, .033] for u,y in [(x, -3.354), (x+.996, -3.354),
                                             (x+.996, -.114), (x, -.114)]],
          [(3, 2, 1, 0), (4, 5, 6, 7)] +
          [(i, (i+1)%4, 4+(i+1)%4, 4+i) for i in range(4)], "工训 · 彩钢")
    for u in [x, x+.249, x+.498, x+.747]:
        rod((u, -3.35, 2.778), (u, -.115, 2.554), .014, "工训 · 彩钢", 4)
box(-10.92, -3.36, 2.659, 14.979, .055, .12, pale)
box(-10.92, -.102, 2.428, 14.98, .06, .123, iron)
built.append(flush("北二门 · 西侧车棚、方管和蓝色折板", .002).name)

# Match the existing graded approach and the photographed camera post.
box(0, 4.921, -.201, 7.64, 22.04, .332, concrete)
# Panorama 86 shows a paved lane, not a strip of lawn. The western two
# bays bend back against no. 9. Saw cuts and setting-out marks follow it.
for i in range(16):
    x = -69.84 + (i+.5)*4.125
    box(x, -3.81, -.165, 4.121, 7.39, .294, concrete)
    box(x, -.329, .129, 4.121, .39, .011, grey)
    if i % 2 == 0:
        box(x, -.356, .14, .553, .254, .009, edge)
        for j in range(12):
            box(x-.244+j*.044, -.356, .149, .019, .25, .005, iron)
    if i < 12:
        box(x, -1.94, .129, .071, 3.038, .003, "校门 · 淡黄道线")
box(-45.09, -3.493, .129, 49.49, .072, .003, "校门 · 淡黄道线")
box(-65.83, -8.421, -.143, 8.52, 2.189, .267, concrete)
# Behind the two wings, a level approach fills the gap to the existing lane.
box(.279, -8.351, -.143, 2.629, 4.56, .267, concrete)
box(-3.787, -6.855, .13, 1.144, .956, .009, "绿地 | 裸土")
for side in [-1, 1]:
    box(-3.787+side*.585, -6.855, .129, .083, 1.04, .091, stone)
    box(-3.787, -6.855+side*.5, .129, 1.088, .082, .091, stone)
box(5.61, -3.17, -.14, 3.74, 6.01, .251, stone)
for side in [-1, 1]:
    for j in range(15):
        box(side*3.824, .49+j*1.02, -.17, .145, 1.014, .419, stone)
    for j in range(6):
        box(side*2.92, -5.56+j*.978, .131, .072, .972, .003, "校门 · 淡黄道线")
for j in range(22):
    box(0, 16.44 + .999*j, .061, 5.11, .438, .005, "校门 · 白线")
for x in [-2.835, 2.835]:
    rod((x, -5.95, .135), (0, -2.079, .135), .034, "校门 · 淡黄道线", 4)
pole = "北区 · 浅灰抹面"
cyl(4.21, -2.08, .105, .114, .23, sill, 12)
cyl(4.21, -2.08, .312, .06, 3.515, pole, 12)
rod((4.21, -2.08, 3.532), (4.78, -2.08, 3.809), .042, pole, 8)
box(4.78, -2.08, 3.797, .171, .347, .141, pale)
box(4.78, -2.252, 3.814, .146, .024, .105, steel)
box(4.78, -2.109, 3.939, .196, .416, .023, pole)
built.append(flush("北二门 · 接坡、过街白线与监控杆", .002).name)
