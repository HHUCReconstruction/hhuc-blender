"""Campus side of the northern boundary, from the folded railing block to Haiyuan."""
RS_FOLDED = "北排 · 树后折线栏板楼（图上未标号）"
RS_NINE = "9 号楼 · 封闭玻璃窗带及底层服务用房"
RS_HIGH = "研究生楼 · 分段塔身、退台、玻璃挑篷和屋顶阵列"
RS_PANEL = "研究生楼 · 炭灰板"
RS_GRAN = "研究生楼 · 乳白干挂板"


def rs_north_end(P, w, d, n, base, step, mt, badge=False):
    global T
    for side in (-1, 1):
        T = P @ pose(side*w/2, d/2, 0, side*pi/2)
        box(0, .136, .019, d, .272, base-.019, mt)
        for j in range(n):
            z = base+j*step
            cut = (.17, z+1.012, .947, 1.427)
            rs_wall(-d/2, d/2, z, z+step, [cut], mt)
            rs_window(*cut, 2, .32, not j)
            box(0, -.004, z+.022, d, .015, .021, RS_EDGE)
        if badge and side==1:
            rs_disc(3.016-d/2, 6.07)
    T = P @ pose(0, d, 0, pi)
    for j in range(n+int(base>1)):
        z = base+(j-int(base>1))*step
        cnt = round(w/3.22)
        cuts = [(w*((a+.5)/cnt-.5), z+.876, 1.84, 1.638) for a in range(cnt)]
        rs_wall(-w/2, w/2, .017 if not j else z, z+step, cuts, mt)
        for cut in cuts:
            rs_window(*cut, 3, .328, not j)
    T = P


def rs_folds():
    global T
    P = W @ pose(145.74, 234.01)
    w, d, step = 55.26, 9.37, 3.161
    mt = "公寓 · 风化米白墙"
    rs_north_end(P, w, d, 6, .23, step, mt)
    centers = (-19.58, -4.644, 10.43, 23.28)
    box(0, .136, .013, w, .272, .217, RS_BASE)
    for j in range(6):
        z = .23+j*step
        cuts = []
        for u in (-26.24, -12.14, 2.96, 18.37, 26.724):
            cut = (u, z+.836, 1.86 if u<25 else 1.206, 1.693)
            cuts.append(cut)
            rs_window(*cut, 2, .364, not j)
        for a, x in enumerate(centers):
            span = 10.649 if a<3 else 5.29
            path = [(x+span*r, depth) for r, depth in [
                (-.5, -1.816), (-.247, -1.921), (0, -1.227),
                (.233, -1.921), (.5, -1.816)]]
            if a==3:
                path = [path[0], (x-.16, -1.953), path[-1]]
            poly([(x-span/2, 0), *path, (x+span/2, 0)], z-.148, .159, RS_EDGE)
            if j==5:
                poly([(x-span/2, 0), *path, (x+span/2, 0)], z+step-.162, .172, RS_FELT)
            for side in (-1, 1):
                box(x+side*(span/2-.06), -.896, z, .124, 1.819, 1.013, RS_BLUE_TILE)
            for b, (p, q) in enumerate(zip(path, path[1:])):
                line9(p, q, .139, z, .238, RS_BLUE_TILE)
                line9(p, q, .153, z+.938, .113, RS_EDGE)
                if b%2==0:
                    line9(p, q, .116, z+.223, .718, RS_BLUE_TILE)
                    continue
                for t in range(9):
                    r = (t+.5)/9
                    u, v = (p[i]*(1-r)+q[i]*r for i in (0, 1))
                    for lo, hi, r0, r1 in ((.231, .377, .063, .098), (.377, .767, .098, .043), (.767, .94, .043, .077)):
                        rod((u, v, z+lo), (u, v, z+hi), r0, RS_PIPE, 7, r1)
            for h in ((-.25, .25) if a<3 else (0,)):
                u = x+h*span
                cuts.extend([(u-1.377, z, .893, 2.44), (u+.532, z+.814, 2.478, 1.626)])
                rs_glaze(*cuts[-2], 1, .392)
                rs_glaze(*cuts[-1], 3, .392)
            if j and rs_rand.random()<.82:
                rs_ac(x+span/2+.373, -.069, z+.142)
        rs_wall(-w/2, w/2, z, z+step, cuts, mt)
        box(0, 4.68, z-.154, w-.36, 9.23, .146, "窗内 · 顶棚")
    for u in (-24.94, -10.128, 5.02, 20.434):
        rs_pipe(u, -.113, .15, 18.986)
    rs_save(RS_FOLDED, "P1046183、DJI_0118 第 553 帧和北门航拍。半实栏板与瓶形竖栏交替，楼号未见",
            retain=lambda m, x, y, z, dx, dy, dz: z>19.04 and y>233.94, 影像层数=6, 折线组数=4)


def rs_service():
    global T
    P = W @ pose(210.14, 232.46)
    w, d, step = 47.86, 9.464, 2.969
    mt = "公寓 · 风化米白墙"
    rs_north_end(P, w, d, 6, 3.646, step, mt, True)
    for j in range(6):
        z = 3.646+step*j
        cuts = []
        for a in range(6):
            u = (a-2.5)*7.88+(.417 if not a else -.417 if a==5 else 0)
            span = 5.269 if a!=2 else 4.994
            box(u, -.774, z-.175, span, 1.628, 1.223, RS_WALL)
            box(u, -1.569, z+.989, span+.04, .131, .073, RS_EDGE)
            if a<5:
                cuts.append((u+3.823, z+.893, 1.36, 1.613))
                rs_window(*cuts[-1], 2)
                if (a+j)%3:
                    rs_ac(u+2.782, -.044, z+.22)
            # Glass turns the corner on the enclosed bays. The back wall is recessed.
            rs_glaze(u, z+1.057, span-.107, 1.757, 6, .348, RS_ALU, -1.511)
            for side in (-1, 1):
                T = P @ pose(u+side*span/2, -.787, 0, side*pi/2)
                rs_glaze(0, z+1.057, 1.571, 1.757, 2, .348, RS_ALU, .057, False)
                T = P
            if j==5:
                box(u, -.822, z+2.798, span+.239, 1.824, .179, RS_EDGE)
        rs_wall(-w/2, w/2, z, z+step, cuts, mt)
        box(0, 4.737, z-.172, w-.014, d, .171, "窗内 · 顶棚")
    for u in (-21.96, -15.45, -7.612, 0, 7.91, 15.57, 23.58):
        rs_pipe(u, -.169, 3.64, 17.681)
    # Lower single-storey service wing, rising external steps and short clerestory.
    T = P @ pose(.672, -2.19)
    door = 6.47-.672
    cuts = [(door, .144, 4.24, 2.61)]
    rs_entry(*cuts[0], 4)
    for j in range(14):
        x = (j-6.5)*3.238
        if abs(x-door)<3.14:
            continue
        cuts.append((x, 1.047, 1.771, 1.632))
        rs_window(*cuts[-1], 2, .387, True)
    rs_wall(-22.999, 22.999, .018, 3.646, cuts, RS_WALL)
    box(0, 1.122, 3.491, 46.193, 2.369, .162, RS_EDGE)
    for a in (-1, 1):
        box(a*22.881, 1.116, .018, .233, 2.219, 3.489, RS_WALL)
    box(door, -.589, 2.815, 5.042, 1.293, .293, RS_DARK)
    box(door, -1.251, 2.81, 5.071, .083, .496, RS_BLUE)
    rs_glaze(door, 3.648, 7.921, 1.594, 10, .284, y=.094, blind=False)
    box(door, .638, 5.24, 8.051, 1.334, .119, RS_EDGE)
    T = P
    rs_save(RS_NINE, "40、E87、DJI_0118，六列封窗转角和底层服务用房。楼号沿用原图索引，店名未辨清",
            retain=lambda m, x, y, z, dx, dy, dz: (z>21.394 and y>232) or x>234.183,
            影像层数=7, 封窗列数=6)


def rs_canopy(x, z, w, reach):
    n = max(2, round(w/.943))
    for j in range(n+1):
        u = x+w*(j/n-.5)
        box(u, -reach/2, z, .062, reach+.063, .133, RS_ALU)
        if j<n:
            box(u+w/(2*n), -reach/2, z+.139, w/n-.019, reach, .026, "英才 | 门厅净玻")
    for y in (-reach, -reach*.5, -.051):
        box(x, y, z+.012, w+.085, .063, .099, RS_DARK)


def rs_tower():
    global T
    P = W @ pose(280.075, 220.81)
    for width, centre, d, levels, cols in ((54.42, 0, 16.11, 10, 15), (4.283, -29.351, 14.43, 6, 1)):
        top = 4.932+(levels-1)*3.217
        st = width/cols
        for hand in (-1, 1):
            T = P @ pose(centre, 0 if hand<0 else d, 0, pi if hand>0 else 0)
            for j in range(cols):
                u = st*(j+.5-cols/2)
                screen = j in (1, 4, 7, 10, 13) and cols>1
                gap = .849 if screen else 0
                pier = .671
                a = u-st/2
                box(a+pier/2, -.121, .024, pier, .602, top-.024, RS_GRAN)
                for i in range(levels):
                    z = 4.932+(i-1)*3.217 if i else .036
                    h = 3.217 if i else 4.896
                    entry = not i and hand<0 and cols>1 and 6<=j<=8
                    if screen and not entry:
                        gx = a+pier+gap/2
                        box(gx, .393, z, gap, .132, h, RS_BACK)
                        if i:
                            rs_ac(gx, .302, z+.49)
                        for r in range(17):
                            box(a+pier+gap*(r+.5)/17, -.241, z, .019, .173, h, RS_DARK)
                        box(gx, -.243, z+.061, gap, .163, .059, RS_ALU)
                    ww = st-pier-(0 if entry else gap)
                    x = a+st-ww/2
                    sill = .742 if i else .215
                    cut = (x, z+sill, ww-.146, 1.93 if i else 4.121)
                    rear_door = not i and hand>0 and cols>1 and j in (12, 13, 14)
                    side_door = not i and hand<0 and cols==1
                    if rear_door or side_door:
                        steel_door = rear_door and j==12
                        cut = (x, .389, ww-.121 if not side_door else 1.836, 2.707 if steel_door else 3.816)
                        rs_entry(*cut, 4 if steel_door else 2, RS_PANEL if steel_door else RS_DARK, not steel_door)
                        if steel_door:
                            box(x, .036, 3.131, ww-.039, .182, .997, RS_PANEL)
                        if not steel_door:
                            box(x, .091, 1.217, cut[2]-.08, .019, .058, "公寓 · 搪瓷蓝")
                        rs_canopy(x, 3.272 if steel_door else 4.321, ww+.663, 1.13 if steel_door else 1.728)
                        for a0 in range(3):
                            box(x, -.447-a0*.352, .025, ww+.473, .947, .364-a0*.119, "台阶 | 火烧花岗岩")
                        if steel_door:
                            for edge in (-1, 1):
                                u0 = x+edge*(ww*.5-.037)
                                for step in (0, 1):
                                    cyl(u0, -.754-step*.629, .377-step*.218, .019, .871, RS_CAP, 8)
                                rod((u0, -.754, 1.248), (u0, -1.383, 1.03), .024, RS_CAP)
                    elif entry:
                        cut = (x, .514, ww-.082, 3.793)
                        rs_entry(*cut, 2, RS_DARK)
                    else:
                        rs_glaze(*cut, 2 if i else 3, 1.454 if i else 1.145, RS_DARK, .122)
                        if i:
                            box(x, -.038, z+1.379, ww, .042, .053, RS_CAP)
                            for t in range(1, 14):
                                box(x+ww*(t/14-.5), -.038, z+.748, .012, .019, .634, RS_TRIM)
                    rs_wall(x-ww/2, x+ww/2, z, z+h, [cut], RS_PANEL, .441)
                    box(a+pier/2, -.426, z+.071, pier-.004, .014, .013, RS_EDGE)
            for i in range(2, levels+1, 2):
                z = 4.932+(i-1)*3.217
                box(0, -.42, z-.21, width+.109, .643, .204, RS_DARK)
                box(0, -.439, z-.006, width+.134, .687, .033, RS_TRIM)
        for side in (-1, 1):
            if (cols==1 and side==1):
                continue
            T = P @ pose(centre+side*width/2, d/2, 0, side*pi/2)
            for i in range(levels):
                z = 4.932+(i-1)*3.217 if i else .023
                h = 3.217 if i else 4.909
                if cols>1 and side==-1 and i<6:
                    continue
                cuts = []
                for j in range(5):
                    u = d*((j+.5)/5-.5)
                    if j==2:
                        cuts.append((u, z+.77, 1.764, 1.878))
                        rs_glaze(*cuts[-1], 2, 1.367, RS_DARK)
                    else:
                        box(u, -.074, z, d*.092, .173, h, RS_GRAN)
                rs_wall(-d/2, d/2, z, z+h, cuts, RS_PANEL)
                if i and not i%2:
                    box(0, -.211, z-.196, d+1.419, .514, .217, RS_DARK)
        T = P
        for j in range(levels):
            z = 4.932+(j-1)*3.217 if j else .201
            box(centre, d/2, z-.165, width-.38, d-.283, .154, "窗内 · 顶棚")
    # E86 looks south at the back elevation. The external stair on No.9 is to the right.
    T = P @ pose(-5.391, 16.11, 0, pi)
    box(0, -.659, .061, 5.692, 1.194, .159, RS_BASE)
    for j in range(4):
        u = (j-1.5)*1.353
        box(u, -.658, .221, 1.276, 1.073, 1.551, "旧空调外壳")
        box(u, -1.211, .323, 1.145, .047, 1.32, RS_PANEL)
        for a in range(15):
            box(u, -1.244, .363+a*.087, 1.13, .043, .021, RS_TRIM)
        for a in (-.48, 0, .48):
            box(u+a, -1.263, .321, .023, .035, 1.331, RS_TRIM)
    T = P
    rs_canopy(.27, 4.382, 12.83, 3.872)
    box(.27, -1.439, .02, 11.311, 2.946, .496, "台阶 | 火烧花岗岩")
    for j in range(3):
        box(.27, -3.116-.409*j, .024, 11.31, .418, .369-.125*j, "台阶 | 火烧花岗岩")
    for x in (-5.21, 5.76):
        rod((x, -4.041, 1.107), (x, -2.823, 1.461), .026, RS_CAP)
        for j in range(7):
            y, z = -4.041+1.218*j/6, .149+.354*j/6
            cyl(x, y, z-.056, .014, 1.017, RS_CAP, 7)
    rs_save(RS_HIGH, "E86、E87、40、41 及海苑航拍。南面十五开间、玻璃雨篷。E86 以 9 号楼外梯和校墙定向，北侧西段钢门及外机。遮挡窗位推定",
            retain=lambda m, x, y, z, dx, dy, dz: z>(20.889 if x<252.89 else 33.733) and dz<4,
            影像层数=10, 正面开间数=15, 退台层数=6, 钢门位置="北侧偏西")


rs_rand.seed(118086)
rs_folds()
rs_service()
rs_tower()
T = W
