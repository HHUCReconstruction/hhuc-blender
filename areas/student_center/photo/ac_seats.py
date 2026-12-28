"""The photograph shows blue upholstery wrapping a dark moulded rear shell."""
AC_BLUE = "礼堂 · 靛蓝织物"
AC_GREY = "礼堂 · 石墨背壳"
grain(AC_BLUE, "233758", "3c5476", .86, 42, .00058).inputs["Sheen Weight"].default_value = .32
grain(AC_GREY, "333439", "424346", .61, 30, .00029)
AC_ROWS = "蓝绒包顶、石墨背壳和浅色座号片按礼堂照片。22 排、每排 8+12+8 沿用已有估算，座号顺序示意。"


def ac_back(x, y, z, half, bottom, top, offset, thickness, fabric):
    # A rounded rectangle swept across the raked back, with a shallow crown.
    prof = []
    for cx, cz, a, r in ((half-.041, bottom+.041, -pi/2, .041),
                         (half-.091, top-.091, 0, .091),
                         (.091-half, top-.091, pi/2, .091),
                         (.041-half, bottom+.041, pi, .041)):
        for i in range(6):
            prof.append((cx+r*cos(a+i*pi/10), cz+r*sin(a+i*pi/10)))
    pts = []
    for scale, v in ((.928, 0), (1, .016), (1, thickness-.009), (.95, thickness)):
        for a, b in prof:
            h = (b-.7)*scale+.7
            pts.append((x+a*scale, y+offset+v-(h-.39)*.161+.014*(a/half)**2, z+h))
    count = len(prof)
    polys = [tuple(range(count)), tuple(reversed(range(count*3, count*4)))]
    for j in range(3):
        for i in range(count):
            a, b = count*j+i, count*j+(i+1)%count
            polys.append((a, a+count, b+count, b))
    build(pts, polys, fabric)


def ac_number(x, y, z, num):
    box(x, y, z, .073, .007, .032, cream)
    # Tiny numerals are baked into the seat batch instead of hundreds of font objects.
    for i, ch in enumerate(str(num)):
        u = x + (i-(len(str(num))-1)/2)*.018
        for bit in ("abcdef","bc","abged","abgcd","fgbc","afgcd","afgecd","abc","abcdefg","abcdfg")[int(ch)]:
            dx, dz, vertical = {"a":(0,1,0),"b":(1,.5,1),"c":(1,-.5,1),"d":(0,-1,0),
                                "e":(-1,-.5,1),"f":(-1,.5,1),"g":(0,0,0)}[bit]
            box(u+dx*.005, y-.0043, z+.016+dz*.01-(.005 if vertical else .001),
                .0022 if vertical else .011, .0016, .01 if vertical else .0022, seal)


T = AC
for j in range(22):
    y = 30.63-j*.926-(1.209 if j >= 12 else 0)
    z = AC_Z
    for n, xc, start in ((8, -6.74, 1), (12, 0, 9), (8, 6.74, 21)):
        for i in range(n):
            x = xc+(i-.5*(n-1))*.562
            box(x, y, z+.025, .098, .277, .414, dark)
            box(x, y, z, .356, .292, .03, AC_GREY)
            box(x, y+.035, z+.387, .473, .421, .081, AC_GREY)
            box(x, y+.04, z+.451, .477, .406, .067, AC_BLUE)
            ac_back(x, y, z, .252, .372, 1.031, -.16, .132, AC_BLUE)
            ac_back(x, y, z, .245, .391, .979, -.192, .061, AC_GREY)
            ac_number(x, y-.276, z+.891, start+i)
            for k in ((-1,1) if i == n-1 else (-1,)):
                box(x+k*.281, y-.018, z+.162, .045, .377, .428, AC_GREY)
                box(x+k*.281, y+.007, z+.578, .064, .443, .046, wood)
    if j%4 == 3 or j == 21:
        ob_ac = survey_batch("礼堂 · 观众席至第 %02d 排"%(j+1), AC_ROWS, 0, True)
        ob_ac["席数"] = 28*(2 if j == 21 else 4)
        ob_ac["每排分区"] = "8 + 12 + 8"
        for face_ac in ob_ac.data.polygons:
            if len(face_ac.vertices) == 4:
                face_ac.use_smooth = abs(face_ac.normal.y) > .001 and abs(face_ac.normal.y) < .99999
T = W
