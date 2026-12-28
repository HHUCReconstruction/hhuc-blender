"""馆南折角三层楼。保留实测的斜排管、屋面分仓与东端设备棚。"""
RS_SOUTH = "文体馆南 · 三层灰墙、横向白线、回翼和门斗"
rs_outline = [(-229.31, -63.73), (-150.18, -63.73), (-150.18, -52.34),
              (-219.74, -52.34), (-219.74, -32.372), (-229.31, -32.372)]
rs_ash = "文体馆南 · 银灰色水刷石"
rs_band = "工训 · 乳白粉刷"
rs_rand.seed(20762165)


def rs_annex_face(idx, a, b):
    global T
    count = (24, 0, 22, 6, 0, 9)[idx]
    length = dist(a, b)
    T = W @ pose(*a, 0, atan2(b[1]-a[1], b[0]-a[0]))
    box(length/2, .126, -.121, length, .252, .351, RS_BASE)
    for floor in range(3):
        z = .23+floor*3.321
        holes = []
        for j in range(count):
            pitch = (length-.32)/count
            x = .16+pitch*(j+.5)
            stair = j in {0:(4, 18), 2:(5, 19), 3:(4,)}.get(idx, ())
            if idx==2 and j<2 and floor==0:
                continue
            if not floor and ((idx==2 and j==18) or (idx==3 and j==2) or (idx==0 and j in (5, 20))):
                cut = (x, z, 1.904, 2.563)
                rs_entry(*cut, 2, RS_TRIM)
                box(x, -.571, z+2.664, 2.449, 1.248, .109, rs_band)
                box(x, -.591, z+2.773, 2.474, 1.267, .035, RS_EDGE)
                for h in range(2):
                    box(x, -.39-.329*h, .001, 2.398, .831, .229-h*.108, "台阶 | 火烧花岗岩")
            elif stair:
                cut = (x, z+.818, pitch-.32, 1.941)
                rs_glaze(*cut, 4, .393, RS_TRIM, .143)
                box(x, -.013, z+.012, pitch-.097, .054, .793, rs_band)
                box(x, -.013, z+2.76, pitch-.097, .054, .56, rs_band)
                for v in (-1, 1):
                    box(x+v*(pitch/2-.092), -.013, z+.792, .134, .054, 1.976, rs_band)
            else:
                cut = (x, z+.947, 1.626 if idx!=0 else 1.501, 1.577)
                rs_window(*cut, 3, .391, floor==0)
            holes.append(cut)
            if not floor and j%5==2:
                rs_pipe(x-pitch*.446, -.112, .067, 10.399)
        rs_wall(0, length, z, z+3.321, holes, rs_ash, .246)
    for z, h, mt in ((.163, .229, RS_BASE), (3.432, .145, rs_band), (6.753, .146, rs_band),
                      (10.073, .15, rs_band), (10.223, .061, rs_ash)):
        box(length/2, .011, z, length+.051, .073, h, mt)
    if idx==4:
        # The blue disc is visible from the west lane. No legible number.
        rs_disc(length*.59, 2.377, .359)
        for u in (length*.292, length*.741):
            rs_pipe(u, -.093, .133, 10.377)
    T = W


for rs_i, (rs_a, rs_b) in enumerate(zip(rs_outline, rs_outline[1:]+rs_outline[:1])):
    rs_annex_face(rs_i, rs_a, rs_b)
for rs_i in range(3):
    rs_z = .23+3.321*rs_i
    poly(rs_outline, rs_z-.172, .171, "窗内 · 旧水磨石")
    # Dim reveals behind both ranges, without inventing a room schedule.
    box(-189.67, -58.402, rs_z, 78.482, .163, 3.15, "窗内 · 灰白粉刷")
    box(-224.521, -45.542, rs_z, .164, 25.71, 3.15, "窗内 · 灰白粉刷")
T = W @ pose(-154.106, -50.292, 0, pi)
rs_cuts = [(0, .229, 3.044, 2.572)]
rs_entry(*rs_cuts[0], 4, RS_TRIM)
for rs_sign in (-1, 1):
    rs_cuts.append((rs_sign*2.765, 1.047, 1.166, 1.544))
    rs_window(*rs_cuts[-1], 2, .332, True)
    box(rs_sign*3.796, 1.034, .034, .217, 2.068, 3.346, rs_ash)
rs_wall(-3.904, 3.904, .015, 3.377, rs_cuts, rs_ash)
box(0, 1.032, 3.377, 7.959, 2.155, .144, RS_EDGE)
box(0, -.541, 2.923, 3.668, 1.242, .119, RS_TRIM)
for rs_i in range(2):
    box(0, -.426-.398*rs_i, .009, 3.863, .877, .218-.11*rs_i, "台阶 | 火烧花岗岩")
T = W
rs_save(RS_SOUTH, "文体馆东上空、旧校区航拍 2076 / 2165 帧及东西两端全景。三层折角、灰山墙、两道白带、蓝圆牌。遮挡门位推定",
        retain=lambda m, x, y, z, dx, dy, dz: z>10.247 and dz<1.2,
        影像层数=3, 外墙轮廓="南侧长楼，西端向北回折", 窗框退入毫米=127)
