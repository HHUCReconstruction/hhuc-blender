"""全景 55、57、58 与航拍。入口一层在台阶下，二层为通高点式玻璃。"""
T = GYM
group("85 | 体育馆 · 门厅、双跑大台阶和广场")
# Continuous stone courses. Each panel has a real circular opening.
def gym_port(x, z, w, h, r, depth=-.275):
    n = 48
    pts = []
    for y, inner in ((depth, False), (depth, True), (depth+.195, True), (depth+.195, False)):
        for j in range(n):
            a = j*tau/n
            u, v = cos(a), sin(a)
            d = r if inner else min(.5*w/max(abs(u), .0001), .5*h/max(abs(v), .0001))
            pts.append((x+u*d, y, z+v*d))
    # Rectangular panel corners are shared with adjacent courses.
    for j in (6, 18, 30, 42):
        for k in (0, 3):
            u, y, v = pts[j+n*k]
            pts[j+n*k] = (x+copysign(w/2, u-x), y, z+copysign(h/2, v-z))
    faces0 = []
    for k in range(4):
        l = (k+1)%4
        for j in range(n):
            a = (j+1)%n
            faces0.append((k*n+j, k*n+a, l*n+a, l*n+j))
    build(pts, faces0, GY_WALL)
    rod((x, depth+.081, z), (x, depth+.179, z), r-.013, seal, 48)
    rod((x, depth+.066, z), (x, depth+.08, z), r-.036, "外窗3", 48)
    for j in range(n):
        a, b = j*tau/n, (j+1)*tau/n
        rod((x+r*cos(a), depth-.008, z+r*sin(a)), (x+r*cos(b), depth-.008, z+r*sin(b)), .022, GY_GREY, 7)


for side in (-1, 1):
    x = side*14.04
    # The lifting beams span the ends of the covered walk.
    box(x, .163, .08, 7.88, .455, 13.734, GY_WALL)
    box(x, 1.559, .11, 7.895, 2.53, 6.227, "文体馆 · 墙砖")
    for j in range(7):
        for i in range(3):
            gym_port(side*(12.036 + 1.861*i), 2.759+j*1.484, 1.852, 1.476, .353)
    for xx in (10.613, 17.202):
        box(side*xx, -.177, .162, .98, .196, 13.353, GY_WALL)
    for xx in (10.234, 17.787):
        for dx in (-.107, .107):
            cyl(xx*side+dx, -.388, .13, .092, 13.31, GY_RIB, 20)
    box(x, -.196, .111, 6.265, .188, 1.896, GY_WALL)
    box(x, -.179, 12.408, 6.32, .188, 1.286, GY_WALL)
    box(x, -.37, 6.083, 7.84, .579, .369, GY_RIB)
    box(x, -.414, 6.451, 7.84, .637, .067, GY_GREY)
    for i in range(5):
        box(x, -.284, 6.518+1.484*i, 7.187, .019, .011, GY_GREY)
# Folded wall panels on the short side returns, visible under the roof.
for k in (-1, 1):
    for j in range(4):
        box(k*18.28, -1.948, 14.79+.78*j, .184, 4.0, .751, GY_WALL)
    for y in (-3.865, -.201):
        box(k*18.313, y, 14.652, .291, .241, 3.453, GY_GREY)
survey_batch("文体馆 · 双侧七层圆舷窗及洞口石饰面", GY_SOURCE, .002)

# Remove the former wall closing the underpass. Stair flights end at y=-6.466.
def gym_panes(cx, y, bottom, span, h, n, transom=False, glass=GY_GLASS):
    for j in range(n):
        x = cx+span*((j+.5)/n-.5)
        build([(x-span/n/2+.004,y,bottom), (x+span/n/2-.004,y,bottom),
               (x+span/n/2-.004,y,bottom+h), (x-span/n/2+.004,y,bottom+h)], [(0,1,2,3)], glass)
        if j:
            box(x-span/n*.5, y+.019, bottom, .016, .043, h, GY_GREY)
        if transom:
            for z in (bottom+.104, bottom+h-.104):
                for k in (-1, 1):
                    rod((x+k*(span/n/2-.079), y-.021, z), (x+k*(span/n/2-.079), y+.013, z), .021, steel, 10)


def gym_door(x, y, z, w, n, h):
    gym_panes(x, y, z+.018, w, h-.026, n)
    for j in range(n):
        a = x+(j+.5-n/2)*w/n
        p = a+(-1 if j%2 else 1)*(.5*w/n-.119)
        for offset in (-1, 1):
            v = y+offset*.087
            cyl(p, v, z+.507, .017, 1.251, steel, 12)
            for bottom in (.617, 1.644):
                rod((p, v, z+bottom), (p, y, z+bottom), .014, steel)
        for q in (z+.02, z+h-.085):
            box(a+(.5*w/n-.11)*(-1 if j%2==0 else 1), y, q, .193, .055, .065, steel)


def gym_stripe(y, z, w):
    box(0, y, z, w, .0028, .087, "防撞条 | 蓝")


# Flush upper parapet, recessed piers visible through the full-height glass.
gz = 6.348
box(0, 4.40, gz-.222, 20.233, 8.989, .222, "门厅 · 亮面")
box(0, 4.125, 13.085, 20.43, 8.82, .264, "门厅 · 天花")
box(0, 8.19, gz, 20.36, .317, 6.75, GY_WALL)
build([(-9.795, 8.018, 7.01), (9.795, 8.018, 7.01), (9.795, 8.018, 10.12), (-9.795, 8.018, 10.12)],
      [(0, 1, 2, 3)], "文体馆 · 浮雕图案", [(0, 0), (1, 0), (1, 1), (0, 1)])
for k in (-1, 1):
    box(k*10.102, 4.275, gz, .224, 8.614, 6.759, GY_WALL)
    cyl(k*6.31, 5.742, gz, .434, 6.745, GY_WALL, 36)
    box(k*4.23, .297, gz, .603, .477, 6.741, GY_WALL)
    gym_panes(k*6.906, -.141, gz+.017, 6.04, 2.804, 5, True)
    for j in range(93):
        a, b = j/93, (j+1)/93
        rod((k*(6.71+.671*sin(a*9+.6)), a*7.9, gz-.106),
            (k*(6.71+.671*sin(b*9+.6)), b*7.9, gz-.106), .117, coal, 12)
box(0, .285, 9.233, 20.11, .406, .747, GY_WALL)
gym_panes(0, -.141, gz+2.826, 19.853, 3.367, 16, True)
box(0, -.075, 12.551, 20.16, .388, .591, GY_WALL)
for i in range(17):
    box((i-8)*1.234, -.273, 12.55, .012, .011, .552, GY_GRID)
for k in (-1, 1):
    box(3.593*k, -.214, gz, .535, .395, 2.804, GY_WALL)
box(0, -.213, gz+2.276, 6.657, .395, .528, GY_WALL)
gym_door(0, -.256, gz, 6.647, 6, 2.276)
for sign in (-1, 1):
    box(6.919*sign, -.153, gz+1.021, 6.01, .003, .091, "防撞条 | 蓝")
gym_stripe(-.269, gz+1.021, 6.643)
box(3.592, -.418, 7.795, .485, .013, .306, blue)
for j in range(13):
    x = (j-6)*1.49
    box(x, 5.62, 13.041, .311, 3.31, .044, GY_GREY)
    cyl(x, 1.855, 13.06, .073, .036, "为学正门 · 檐底筒灯", 16)
survey_batch("文体馆 · 二层通高玻璃与白石门套", GY_SOURCE, .0025, floor_space=GYM)

# Portal, return wall and canopy soffit. Clear path under the landing.
box(0, -1.01, -.06, 46, 10.586, .156, GY_SILL)
box(0, -2.85, 4.198, 23.438, 7.351, 2.12, GY_WALL)
box(0, 4.266, 4.234, 20.254, 8.541, 1.899, GY_WALL)
for a in range(27):
    box((a-13)*.893, -2.835, 4.184, .011, 7.372, .017, GY_GREY)
for j in range(9):
    box(0, -.072-j*.793, 4.183, 23.406, .012, .017, GY_GREY)
for k in (-1, 1):
    for x in (3.859, 9.743):
        for y in (-1.134, -5.942):
            box(x*k, y, .094, .672, .679, 4.107, "石材 | 浅灰")
            for j in range(1, 8):
                box(x*k, y, j*.528, .675, .682, .009, GY_GREY)
            box(x*k, y, .092, .696, .702, .223, GY_GREY)
    box(k*8.37, 4.353, .095, 3.77, 8.62, 4.21, GY_WALL)
    box(k*5.004, .264, .096, 3.704, .393, 1.246, "石材 | 浅灰")
    box(k*5.004, .264, 3.247, 3.704, .393, 1.082, GY_WALL)
    gym_panes(k*4.908, .237, 1.342, 2.811, 1.905, 4, glass="外窗2")
    frame(k*4.908, .19, 1.342, 2.841, 1.92, .061, .083, alu)
    box(k*4.908, .166, 2.697, 2.812, .055, .059, alu)
    box(k*3.228, .177, .146, .654, .309, 4.018, GY_WALL)
    box(k*6.418, .178, .127, .289, .364, 4.199, GY_WALL)
    box(k*4.405, -.318, .526, .989, .396, .653, "旧空调外壳")
    for j in range(18):
        box(k*4.405, -.522, .574+j*.031, .895, .015, .011, GY_GREY)
    for a in (-1, 1):
        box(k*4.405+.372*a, -.318, .502, .078, .415, .04, GY_GREY)
for j in range(3):
    box(0, -1.53+j*.337, .09, 7.094, .347, .138*(j+1), GY_SILL)
box(0, 3.724, .062, 12.941, 9.521, .442, "门厅 · 亮面")
box(0, -.661, .504, 3.382, .735, .013, "英才 · 门前红毡")
for k in (-1, 1):
    box(k*2.883, .039, .501, .126, .213, 3.582, steel)
    gym_panes(k*2.246, .082, .51, 1.134, 2.528, 1)
    box(k*6.26, 4.251, .505, .18, 8.256, 3.746, "窗内 · 灰白粉刷")
    box(k*6.138, 4.251, .505, .074, 8.256, 1.192, "窗内 · 暖灰墙裙")
box(0, .051, 3.028, 5.862, .199, .195, steel)
gym_panes(0, .072, 3.217, 5.72, .943, 4)
gym_door(0, .046, .505, 3.343, 4, 2.527)
gym_stripe(.031, 1.598, 5.662)
box(0, 8.278, .496, 12.558, .28, 3.701, "窗内 · 灰白粉刷")
# Recessed ceiling coffers and skirting behind the lower glass doors.
for x in (-3.2, 0, 3.2):
    for y in (2.719, 5.936):
        box(x,y,4.12,2.82,2.78,.108,"窗内 · 顶棚")
        for k in (-1,1):
            box(x+k*1.42,y,4.016,.103,2.928,.163,GY_WALL)
            box(x,y+k*1.42,4.016,2.913,.108,.163,GY_WALL)
        cyl(x,y,4.054,.303,.068,"馆内 | 回廊筒灯",28)
box(0,8.127,.513,12.18,.049,.137,GY_DARK)
box(0,8.119,1.593,12.214,.031,.09,"防撞条 | 蓝")
for k in (-1,1):
    box(k*6.085,4.411,1.594,.026,7.439,.088,"防撞条 | 蓝")
    box(k*6.083,4.411,.506,.076,7.439,.138,GY_DARK)
    box(k*4.503,8.079,.514,1.094,.065,2.431,"门厅 · 胡桃木")
    frame(k*4.503,8.035,.519,1.135,2.475,.053,.091,GY_DARK)
    box(k*3.377,.009,2.379,.472,.026,.194,blue)
for i in range(7):
    for y in (-4.467, -2.036, 2.04, 5.843):
        cyl((i-3)*2.669, y, 4.156, .097, .031, steel, 16)
        cyl((i-3)*2.669, y, 4.148, .076, .014, "为学正门 · 檐底筒灯", 16)
# Wall under the stair. Doors face the glass lobby.
box(0, -6.616, .086, 23.173, .398, 4.141, "窗内 · 灰白粉刷")
box(0, -6.39, .095, 23.173, .065, 1.082, "石材 | 浅灰")
box(0, -6.351, 1.163, 23.173, .041, .045, GY_GREY)
for x, width in ((1.62, .971), (-.384, 1.549)):
    box(x, -6.297, .113, width, .111, 2.396, "英才内装 · 红木漆")
    frame(x, -6.265, .104, width+.085, 2.465, .056, .137, "门厅 · 胡桃木")
    if x < 0:
        box(x, -6.23, .111, .021, .061, 2.339, coal)
        for k in (-1, 1):
            box(x+k*.39, -6.226, 2.154, .577, .027, .169, cream)
    cyl(x+.289, -6.186, 1, .023, .241, steel)
box(3.406, -6.346, 1.323, 1.231, .11, 1.18, "外窗4")
frame(3.406, -6.25, 1.31, 1.36, 1.26, .063, .082, alu)
box(3.406, -6.207, 1.31, .042, .043, 1.231, alu)
for i in range(7):
    box(0, -i*.966, .094, 44.7, .008, .004, GY_GRID)
for i in range(-21, 22):
    box(i, -3.154, .094, .009, 6.244, .004, GY_GRID)
survey_batch("文体馆 · 架空横廊、方柱和下层玻璃门厅", "全景 58、57 · 柱网间距和门后进深为推定", .003, floor_space=GYM)

# Diffused ceiling fixtures in panorama 58. Energy is spread over each group.
GY_LAMPS = []
for index, position in enumerate(((-8,-3.5,4.095), (-2.7,-3.5,4.095), (2.7,-3.5,4.095),
                                  (8,-3.5,4.095), (0,3.45,4.086))):
    key = "文体馆架空层 · 顶灯组 %02d" % (index+1)
    survey_light(key, GYM, position, 81 if index!=4 else 124, 74, 3.26, (.966,.981,1))
    GY_LAMPS.append(key)
