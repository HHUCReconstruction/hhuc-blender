"""Level foyer and side entrances confirmed by an alumnus. Exact widths inferred."""
AC_ROUTE = "校友确认门厅平进、左右入场。侧门开间按全景 48 推定，门厅净宽、楼上分隔及标高未测量。"
AC_CARPET = "礼堂 · 暖灰地毯"
AC_OAK = "礼堂 · 淡桦吸声饰面"
AC_STRIPE = "礼堂 · 蜜色吸声饰带"
grain(AC_OAK, "d8bd92", "e3cda9", .73, 1.38, .00024)
grain(AC_STRIPE, "ac865d", "bb996d", .68, 1.05, .0003)
T = AC
box(0, 3.886, .044, 22.305, 7.22, AC_Z-.044, AC_BASE)
for z in (5.91, 9.215):
    box(0, 3.859, z, 22.267, 7.124, .176, frost)
    for x in (-5.35, 5.35):
        box(x, 3.882, z+.176, .17, 7.05, 2.75, AC_PAINT)
box(0, 7.42, 5.84, 21.57, .184, 6.3, AC_PAINT)
# Neither the display wall nor the inner doors intrude into the two side paths.
for a, b in ((-10.74, -10.26), (-8.46, 8.46), (10.26, 10.74)):
    ac_wall(a, b, 7.423, AC_Z, 5.91, AC_PAINT, .228)
    ac_wall(a, b, 7.299, AC_Z, AC_Z+.137, curb, .025)
for k in (-1, 1):
    x = k*9.36
    ac_wall(x-.9, x+.9, 7.423, 4.07, 5.91, AC_PAINT, .228)
    for u in (-.914, .914):
        box(x+u, 7.423, AC_Z, .061, .268, 2.452, wood)
    box(x, 7.423, 4.041, 1.88, .265, .064, wood)
    for t in (-1, 1):
        T = AC @ pose(x+t*.876, 7.321, AC_Z, t*radians(87))
        box(-t*.431, 0, .012, .86, .049, 2.394, AC_DOOR)
        ac_pull(-t*.761, 0, .789, .418)
    T = AC
    box(x, 7.275, 4.219, .62, .044, .212, jade)
    survey_caption("入场", AC @ pose(x, 7.248, 4.328), .334, .127, white)
    # Wall base and skirting only. No guessed exhibition boards.
    for j in range(8):
        u = k*(.525+j*1.05)
        box(u, 7.296, AC_Z+.13, 1.046, .036, .913, "窗内 · 暖灰墙裙")
    box(k*4.2, 7.289, AC_Z+1.041, 8.4, .052, .021, alu)
    for x0 in (4.43, 8.07):
        box(k*x0, 3.96, 5.806, .56, 6.61, .109, frost)
for x in (-8.07, -4.43, 0, 4.43, 8.07):
    for y in (1.42, 3.72, 6.00):
        cyl(x, y, 5.777, .123, .035, alu, 20)
        cyl(x, y, 5.772, .095, .014, "为学 · 乳白荧光灯管", 20)
        if x == 0:
            cyl(x, y, 5.809, .121, .103, frost, 20)
    survey_light("礼堂门厅 · 筒灯", AC, (x, 3.84, 5.705), 63, 114, 3.32, (1, .895, .763))
survey_batch("活动中心 · 同层门厅与双侧入场口", AC_ROUTE, .003, floor_space=AC)

# Keep the tower, its service wing, the blue roof, pipes and the original survey piers.
ac_shell = "活动中心 · 蓝色双坡屋面、后台高跨与北侧安全出口"
def ac_old_exit(m, x, y, z, w, d, h):
    # Retire the service box with its outside-mounted frames and artificial window bays.
    if 20.53 < y < 30.87 and z < 4.04 and x > 11.61:
        return True
    if abs(x) < 10.5 or z > 9.95:
        return False
    if d > 27 and w < .5:
        return True
    return (min(abs(y-u) for u in (10.225, 18.45, 31.426)) < 1.23
            and z < 4.02 and abs(x) < 13.75 and h < 3.4 and d < 2.32
            and not (x > 11 and 20.72 < y < 30.74))
survey_remove(ac_shell, AC, ac_old_exit)
# The low block on the north has a pair of unbarred high windows and a glass door.
T = AC @ pose(14.278, 25.73, 0, pi/2)
for k in (-1,1):
    box(k*4.913,1.66,.051,.194,3.36,3.961,AC_SKIN)
    box(k*4.914,1.66,.052,.206,3.36,1.42,foot)
for a,b in ((-5.01,-4.375),(-3.003,-2.579),(-1.207,1.236),(2.514,5.01)):
    ac_wall(a,b,.126,.052,4.013,AC_SKIN,.252)
    ac_wall(a,b,-.003,.052,1.472,foot,.014)
for x in (-3.689,-1.893):
    ac_wall(x-.686,x+.686,.126,.052,2.627,AC_SKIN,.252)
    ac_wall(x-.686,x+.686,-.003,.052,1.472,foot,.014)
    ac_wall(x-.686,x+.686,.126,3.478,4.013,AC_SKIN,.252)
    band(x,.135,2.627,1.372,.851,2,slate,AC_GLASS,0,.064,.04)
    box(x,.064,2.591,1.428,.178,.036,curb)
ac_wall(1.236,2.514,.126,2.958,4.013,AC_SKIN,.252)
band(1.875,.104,.135,1.278,2.823,2,slate,AC_GLASS,.79,.074,.051)
for x in (1.563,2.187):
    box(x,.087,.116,.621,.073,1.191,slate)
    ac_pull(1.875+.25*(x-1.875),.089,.981,.516)
box(0,1.651,.055,9.909,3.324,.082,curb)
for x in (-.076,3.42):
    cyl(x,-.139,.099,.059,4.027,alu,12)
    for z in (.44,2.23,3.93):
        cyl(x,-.139,z,.073,.038,steel,12)
survey_batch("活动中心 · 北侧小附房、内嵌高窗和对开门", "全景 48 反向与附房平视。窗下为连续灰墙裙，窗不设外栏。",.0025)
T = AC
group("95 | 活动中心 · 礼堂、舞台与观众席")
# Retain the wall bay containing the service annex. The openings sit between buttresses.
AC_EXITS = (9.53, 17.36, 33.12)
for k in (-1, 1):
    T = AC @ pose(k*10.91, 0, 0, k*pi/2)
    for a, b in ((7.24, 8.66), (10.40, 16.49), (18.23, 32.25), (33.99, 35.57)):
        a, b = sorted((k*a, k*b))
        ac_wall(a, b, .167, .06, 10.38, AC_SKIN, .334)
        ac_wall(a, b, -.041, .058, 1.554, foot, .084)
        for z in (1.58, 3.789, 6.735, 9.88):
            ac_wall(a, b, -.006, z, z+.012, seam, .012)
    for y in AC_EXITS:
        x = k*y
        ac_wall(x-.87, x+.87, .167, 4.12, 10.38, AC_SKIN, .334)
        box(x, .132, AC_Z+.008, 1.732, .069, 2.478, AC_DOOR)
        for a in (-.847, 0, .847):
            box(x+a, .128, AC_Z, .041 if a else .012, .104, 2.494, wood)
        for t in (-1, 1):
            ac_pull(x+t*.116, .132, 2.122, 1.279)
        box(x, .138, 4.084, 1.752, .128, .056, wood)
        box(x, -.532, .063, 2.215, 1.19, AC_Z-.063, curb)
        stairs(x, -3.341, .095, 2.215, 8, .277, (AC_Z-.095)/8, AC_STONE)
        for t in (-1, 1):
            u = x+t*1.023
            for yy, h in ((-3.275, .279), (-1.194, AC_Z), (-.177, AC_Z)):
                cyl(u, yy, h, .034, 1.03, steel, 10)
                globe(u, yy, h+1.048, .063, steel)
            for ht in (.12, .912, 1.002):
                rod((u, -3.275, .279+ht), (u, -1.194, AC_Z+ht), .023, steel)
                rod((u, -1.194, AC_Z+ht), (u, -.177, AC_Z+ht), .023, steel)
            for j in range(13):
                p = (j+1)/14
                cyl(u, -3.275+2.081*p, .393+(AC_Z-.279)*p, .011, .798, steel, 7)
            for j in range(6):
                cyl(u, -1.04+.141*j, AC_Z+.119, .011, .8, steel, 7)
    # Inside face. Bands and jambs terminate at the opening, never across the leaf.
    for a, b in ((7.532, 8.66), (10.40, 16.49), (18.23, 32.25), (33.99, 35.4)):
        a, b = sorted((k*a, k*b))
        ac_wall(a, b, .423, AC_Z, 9.8, AC_OAK, .178)
        ac_wall(a, b, .518, AC_Z, AC_Z+.116, wood, .021)
        for z in (2.242, 3.618, 4.994, 6.37, 7.746):
            ac_wall(a, b, .516, z, z+.308, AC_STRIPE, .012)
    for y in AC_EXITS:
        x = k*y
        ac_wall(x-.87, x+.87, .423, 4.12, 9.8, AC_OAK, .178)
        for z in (4.994, 6.37, 7.746):
            ac_wall(x-.87, x+.87, .516, z, z+.308, AC_STRIPE, .012)
        box(x, .551, 4.189, .463, .058, .173, jade)
        survey_caption("安全出口", T @ pose(x, .585, 4.279, pi), .37, .103, white)
        for t in (-1, 1):
            box(x+t*.863, .307, AC_Z, .04, .46, 2.491, wood)
T = AC
box(0, 21.512, 1.093, 21.156, 28.026, AC_Z-1.093, AC_CARPET)
for a, b in ((-10.38, -10.26), (-8.46, 8.46), (10.26, 10.38)):
    ac_wall(a, b, 7.56, AC_Z, 9.92, AC_OAK, .044)
for k in (-1, 1):
    ac_wall(*sorted((k*8.46, k*10.26)), 7.56, 4.07, 9.92, AC_OAK, .044)
    box(k*9.36, 7.61, 4.18, .503, .045, .196, jade)
    survey_caption("安全出口", AC @ pose(k*9.36, 7.636, 4.273, pi), .409, .121, white)
survey_batch("礼堂 · 平进侧通道、浅木吸声带与疏散阶梯", AC_ROUTE, .0025, floor_space=AC)
