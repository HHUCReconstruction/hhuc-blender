"""文体馆门厅和二层场地。以本地大厅全景及校方 2016 至 2023 报道为据。"""
import random

component("survey_detail")
GI = W @ pose(-183.05, 9.8, 0, pi)
T = GI
group("85 | 体育馆 · 门厅、双跑大台阶和广场")
GI_REF = "常州校区 2018 届毕业生招聘会全景、2017 届主席台、2019 迎新晚会、2023 年 6 月 20 日场内照片。场地轴向、排数及设施尺寸为推定"
GI_HALL = "体育馆一楼大厅、体育馆一楼大厅向左、体育馆二楼大厅全景。通道长度与二层入场位置推定"
GI_CASE = "文体馆 · 下檐金字支座、侧面弧窗与圆窗"
GI_LOWER = "文体馆 · 架空横廊、方柱和下层玻璃门厅"
GI_UPPER = "文体馆 · 二层通高玻璃与白石门套"
GI_WHITE = "窗内 · 灰白粉刷"
GI_TRIM = "文体馆复核 · 氟碳灰管"
GI_DARK = "东区 · 灰黑铝板"
GI_AL = "不锈钢 · 横向拉丝"
GI_GLASS = "英才 | 门厅净玻"
GI_WOOD = "门厅 · 胡桃木"
GI_WALL = "文体馆复核 · 暖白石面"
GI_CEIL = "窗内 · 顶棚"
GI_STEP = "英才内装 · 前厅灰水磨石"
GI_Z = 6.348
GI_LAMPS = []
GI_SHADE = "文体馆内 · 浅米透光卷帘"
p = mat(GI_SHADE,"e4dfce",.83)
p.inputs["Alpha"].default_value = .54
M[GI_SHADE]["HHUC_window"] = "roller"
M[GI_SHADE]["HHUC_tint"] = list(rgb("e4dfce"))[:3]
M[GI_SHADE]["HHUC_roughness"] = .83
M[GI_SHADE]["HHUC_opacity"] = .54
GI_MAPLE = ["文体馆内 · 金色枫木条 %d" % j for j in range(5)]
GI_CLAD = "文体馆内 · 胡桃色吸音板"
GI_TILE = "文体馆内 · 门厅象牙砖"
GI_NET = "文体馆内 · 白色编绳"
GI_ORANGE = "文体馆内 · 深橘座壳"
GI_TAN = "文体馆内 · 金橙座壳"
GI_RED = "文体馆内 · 边线胭脂红"
GI_LENS = "文体馆内 · 暖白高棚灯"
GI_BLUE = "文体馆内 · 篮架包垫"
GI_SOUND = "文体馆内 · 浅灰吸声墙"
GI_CHALK = "文体馆内 · 漆白球线"
GI_SEAM = "文体馆内 · 弹性拼缝"
gi_rnd = random.Random(20180319)
for key, low, high in zip(GI_MAPLE, ["ac721e","b97d25","bf852b","bb802a","b57b23"],
                          ["e9af44","ebb952","f1bd60","eab854","ebb74f"]):
    p = mat(key, high, .299)
    p.inputs["Coat Weight"].default_value = .29
    p.inputs["Coat Roughness"].default_value = .32
    uv = node("TexCoord", -1550, 0)
    stretch = node("VectorMath", -1220, 0)
    stretch.operation = "MULTIPLY"
    stretch.inputs[1].default_value = (1.5, 59, 1)
    link(uv.outputs["UV"], stretch.inputs[0])
    f = noise(stretch.outputs[0], 1.1, detail=3)
    link(ramp(f, low, high, lo=.12, hi=.91), p.inputs["Base Color"])
    bump(p, f, .000075, .24)
grain(GI_CLAD, "76432e", "995c3c", .51, 3.5, .00019)
grain(GI_SOUND, "bcb9b1", "e0ddd7", .79, 16, .00031)
grain(GI_BLUE, "0d4147", "21646a", .52, 9, .00029)
tile(GI_TILE, "d6cbbb", "e1d8ca", "aaa093", .8, .8, .00125)
M[GI_TILE].node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .245
for k, tone, rough in ((GI_NET,"efebe2",.73), (GI_ORANGE,"e35111",.4), (GI_TAN,"ef681d",.41),
                       (GI_RED,"9c3b28",.41), (GI_CHALK,"fff9ed",.46), (GI_SEAM,"815432",.55)):
    mat(k, tone, rough)
p = mat(GI_LENS, "fff1d0", .29)
p.inputs["Emission Color"].default_value = rgb("ffe0a6")
p.inputs["Emission Strength"].default_value = 9


def gi_lamp(x, y, z, watts, size):
    name = "文体馆内场 · 灯组 %02d" % (len(GI_LAMPS)+1)
    survey_light(name, GI, (x,y,z), watts, round(watts*1.09), size, (1,.937,.846))
    GI_LAMPS.append(name)


def gi_clear_hull(m, x, y, z, w, d, h):
    # Replace the old opaque mass and blind window backing, retain all exterior framing.
    return ((m.startswith("窗内 · ") and (z>6.69 or abs(x)<18.05 and y<8.6)) or
            (abs(w-35.886)<.01 and abs(d-40.99)<.01) or
            (abs(abs(x)-17.715)<.01 and abs(h-10.42)<.01 and abs(w-.721)<.01) or
            (m.startswith("外窗") and abs(abs(x)-18.136)<.01 and abs(h-3.336)<.01))


def gi_clear_hall(m, x, y, z, w, d, h):
    return ((6.04<abs(x)<6.31 and 4<y<4.5 and d>7) or
            (abs(abs(x)-8.37)<.01 and d>8) or
            (abs(abs(x)-4.503)<.64 and 7.91<y<8.13) or
            (8.11<y<8.13 and w>12 and z>1) or
            (abs(y-3.724)<.01 and w>12))


survey_remove(GI_CASE, GI, gi_clear_hull)
survey_remove(GI_LOWER, GI, gi_clear_hall)
survey_remove(GI_UPPER, GI, lambda m,x,y,z,w,d,h: abs(abs(x)-10.102)<.01 and d>8)
# Preserve the original lobby relief and keep the two short routes around its ends clear.
# Keep a full perimeter and the slab. The room reached from the west
# passage occupies only the front part of the undercroft.
for a,b,c,d in ((-17.94,.83,8.465,49.495),(17.45,17.94,8.465,49.495),
                (.83,17.45,24.67,49.495)):
    box((a+b)/2,(c+d)/2,.008,b-a,d-c,6.059,"文体馆 · 墙砖")
box(0, 28.97, 6.067, 35.932, 41.058, .243, GI_CEIL)
box(0, 49.309, GI_Z-.047, 36.216, .367, 15.813, "文体馆 · 墙砖")
box(0, 8.585, 13.02, 36.23, .279, 6.684, GI_WALL)
for side in (-1, 1):
    # Upper hall side passage, 3.04 m wide at the spectator stands.
    x = side*13.997
    box(x, 4.40, GI_Z-.224, 7.759, 8.99, .224, "门厅 · 亮面")
    box(x, 4.47, 13.085, 7.769, 8.751, .264, GI_CEIL)
    for a, b in ((.18,2.67), (6.14,8.41)):
        box(side*10.102, (a+b)/2, GI_Z, .224, b-a, 6.759, GI_WALL)
    box(side*10.102, 4.405, 9.504, .224, 3.47, 3.602, GI_WALL)
    box(side*12.38, 8.423, GI_Z, 4.41, .273, 6.75, GI_WALL)
    box(side*16.32, 8.423, 9.503, 3.47, .273, 3.595, GI_WALL)
    box(side*16.33, 8.423, GI_Z-.038, 3.49, .982, .038, GI_STEP)
    box(side*16.33, 8.258, 9.346, 3.46, .221, .16, GI_WOOD)
    for a in (14.604,17.93):
        box(side*a, 8.26, GI_Z, .11, .22, 3, GI_WOOD)
    # Glazing spans the full height between mullions. No opaque face behind the pane.
    box(side*17.964, 24.697, 6.268, .28, 49.17, 2.349, GI_WALL)
    box(side*17.964, 24.697, 11.953, .28, 49.17, .321, GI_WALL)
    box(side*17.964, 24.697, 15.61, .28, 49.17, .493, GI_WALL)
    for j in range(13):
        y = 2.023+j*3.78
        for z in (8.617,12.274):
            box(side*18.125, y, z, .012, 3.56, 3.336, GI_GLASS)
        for z in (8.617,12.274):
            for offset in (-.587,.587):
                box(side*18.073,y+offset,z,.063,.047,3.336,GI_TRIM)
            box(side*18.071,y,z+1.526,.063,3.538,.041,GI_TRIM)
        if 3<=j<=11:
            for top, drop in ((15.59,1.72+.16*(j%3)),(11.93,.96+.26*((j+1)%4))):
                u = side*17.778
                rod((u,y-1.731,top),(u,y+1.731,top),.042,GI_TRIM,10)
                v = top-drop
                build([(u,y-1.719,v),(u,y+1.719,v),(u,y+1.719,top),(u,y-1.719,top)],
                      [(0,1,2,3) if side<0 else (3,2,1,0)],GI_SHADE)
                box(u,y,v,.022,3.451,.031,GI_CEIL)
        box(side*17.965, y-1.89, GI_Z, .34, .28, 9.704, GI_TRIM)
    box(side*17.952, 49.209, GI_Z, .53, .383, 9.705, GI_TRIM)
    box(side*17.967, 24.69, 15.986, .237, 49.16, .312, GI_WALL)
    for i in range(3):
        box(side*(10.85+i*2.561), 4.4, 13.02, .55, .55, .071, GI_LENS)
    gi_lamp(x, 4.5, 12.92, 215, 4.8)
# Recessed light over the main glass doors, stone jambs and paired ceiling spots.
box(0,.028,8.982,6.66,.485,.262,GI_WALL)
box(0,.067,8.951,6.594,.347,.032,GI_LENS)
for side in (-1,1):
    box(side*3.569,.023,GI_Z,.504,.574,2.719,GI_WALL)
    for j in range(6):
        x = side*(1.655+1.392*j)
        cyl(x,2.548,13.041,.066,.045,GI_LENS,12)
    gi_lamp(4.02*side,4.86,12.98,435,4.91)
# Thin black stone ribbon in the upper lobby. Follow the arc visible in the panorama.
for i in range(96):
    pts = []
    for j in (i,i+1):
        t = j/96
        a = sin(2*pi*t-1.42)
        for dx in (-.13,.13):
            pts.append((-3.93+7.83*t,4.55+1.69*a+dx,GI_Z+.002))
    build(pts, [(0,2,3,1)], GI_DARK)
survey_batch("文体馆内 · 两翼入口及端窗洞口", GI_HALL, .002, floor_space=GI)

# Panorama 58. All depths are measured from the finished face at y = -6.382.
# Rebuild the masonry, dado and sill together so there is no wall through the apertures.
def gi_stair_cut(m,x,y,z,w,d,h):
    if not -6.87 < y < -6.119 or z>4.16:
        return False
    return (w>23 and d>.025 or -1.25<x<4.16 and z<3 and h<2.51)


survey_remove(GI_LOWER, GI, gi_stair_cut)
GI_DOOR = "文体馆内 · 栗色木门"
GI_FRAME = "文体馆内 · 深栗色窄门套"
GI_LITE = "文体馆内 · 门扇暗玻璃"
grain(GI_DOOR,"552823","874635",.49,4.6,.00013)
grain(GI_FRAME,"342220","5e382c",.46,5.3,.00011)
mat(GI_LITE,"1e2425",.18)
gi_openings = ((-.384,1.634,.096,2.561),(1.62,1.056,.096,2.561),(3.406,1.36,1.31,2.57))


def gi_infill(a,b,z,h):
    if b-a < .0001 or h<=0:
        return
    box((a+b)/2,-6.5985,z,b-a,.433,h,GI_WHITE)
    if z<.1 and h>.5:
        box((a+b)/2,-6.39,.095,b-a,.065,1.082,"石材 | 浅灰")
        box((a+b)/2,-6.351,1.163,b-a,.041,.045,GI_TRIM)
        for j in range(1,3):
            box((a+b)/2,-6.356,.095+.354*j,b-a,.003,.004,GI_TRIM)
        for j in range(1,ceil((b-a)/.609)):
            box(a+.609*j,-6.356,.10,.004,.003,1.06,GI_TRIM)


end = -11.5865
for x,width,bottom,top in gi_openings:
    a,b = x-width/2,x+width/2
    gi_infill(end,a,.086,4.141)
    gi_infill(a,b,.086,bottom-.086)
    gi_infill(a,b,top,4.227-top)
    end=b
    if bottom>1:
        frame(x,-6.428,bottom,width,top-bottom,.043,.066,GI_AL)
        box(x,-6.428,bottom+.041,.036,.057,top-bottom-.082,GI_AL)
        for side in (-1,1):
            box(x+side*.327,-6.438,bottom+.041,.622,.012,top-bottom-.082,"外窗4")
        box(x,-6.404,bottom-.025,width+.032,.171,.025,GI_STEP)
        continue
    # A three-sided, recessed jamb. The face trim projects just 7 mm from the plaster.
    for side in (-1,1):
        box(x+side*(width/2-.018),-6.42,bottom,.036,.074,top-bottom-.039,GI_FRAME)
        box(x+side*(width/2+.008),-6.38,bottom,.043,.010,top-bottom,GI_FRAME)
    box(x,-6.42,top-.039,width,.074,.039,GI_FRAME)
    box(x,-6.38,top-.029,width+.059,.010,.038,GI_FRAME)
    box(x,-6.46,bottom+.003,width-.064,.008,top-bottom-.042,GI_DARK)
    if x>0:
        box(x,-6.436,.103,width-.079,.037,2.414,GI_DOOR)
        box(x+.158,-6.416,.104,.006,.004,2.41,GI_AL)
        for j in range(3):
            box(x-.165,-6.416,1.791+.103*j,.636,.004,.005,GI_AL)
        box(x+.391,-6.414,1.027,.056,.013,.263,GI_AL)
        rod((x+.391,-6.42,1.187),(x+.391,-6.358,1.187),.014,GI_AL,10)
        rod((x+.391,-6.358,1.187),(x+.272,-6.358,1.187),.011,GI_AL,10)
    else:
        for side in (-1,1):
            def gi_leaf(a,b,z,h,material=GI_DOOR):
                box(x+side*(a+b)/2,-6.436,z,b-a,.037,h,material)
            gi_leaf(.004,.137,.103,2.414)
            gi_leaf(.315,.776,.103,2.414)
            gi_leaf(.137,.315,.103,.173)
            gi_leaf(.137,.315,2.371,.146)
            box(x+side*.226,-6.439,.276,.178,.01,2.095,GI_LITE)
            frame(x+side*.226,-6.43,.277,.178,2.094,.01,.025,GI_FRAME)
            box(x+side*.061,-6.415,1.007,.057,.014,.364,GI_AL)
            cyl(x+side*.061,-6.357,1.053,.012,.276,GI_AL,12)
            for h in (1.066,1.316):
                rod((x+side*.061,-6.36,h),(x+side*.061,-6.417,h),.011,GI_AL,10)
        # The second sheet and the room plates are too small to read.
        box(x+.536,-6.416,2.159,.438,.002,.27,GI_NET)
        for j,words in enumerate(("机房重地","闲人免进")):
            survey_caption(words, GI @ pose(x+.536,-6.412,2.35-j*.112,pi),.384,.087,GI_RED,.001)
gi_infill(end,11.5865,.086,4.141)
survey_batch("文体馆 · 梯下嵌门、窄窗与分段墙裙", "全景 58，门框埋入墙内，单门浅线、双门窄玻璃及机房告示。框深推定",.0013)

# Ground-floor T-junctions. The elevators and back rooms are not visible in the panoramas.
def gi_door(centre, y, width, label=""):
    h = 2.396
    n = 2 if width>1.3 else 1
    for side in (-1,1):
        box(centre+side*(width/2-.024),y,.506,.048,.062,h-.047,GI_FRAME)
    box(centre,y,.506+h-.047,width,.062,.047,GI_FRAME)
    for j in range(n):
        x = centre+(width-.09)*((j+.5)/n-.5)
        box(x,y,.513,width/n-(.052 if n==2 else .079),.042,h-.047,GI_WOOD)
        if n==2:
            box(x,y-.023,1.088,.146,.007,1.542,GI_DARK)
        for v in (1.81,1.878,1.946) if n==1 else (.68,):
            box(x, y-.024, v, width/n-.033, .008, .009, GI_AL)
        cyl(x+(.31 if not j else -.31), y-.071, 1.322, .014, .297, GI_AL, 8)
        for z in (1.345,1.6):
            u = x+(.31 if not j else -.31)
            rod((u,y-.071,z),(u,y-.018,z),.01,GI_AL,8)
    if label:
        box(centre, y-.025, 2.925, .446, .02, .142, GI_WHITE)
        survey_caption(label, T @ pose(centre, y-.037, 2.986), .258, .079, GI_DARK)


box(0, 3.725, .062, 12.94, 9.52, .442, GI_TILE)
for side in (-1, 1):
    for a, b in ((.178,4.792),(8.072,8.409)):
        box(side*6.26, (a+b)/2, .504, .18, b-a, 3.748, GI_WHITE)
        box(side*6.15, (a+b)/2, .504, .049, b-a, .138, GI_DARK)
    box(side*8.396, 2.516, .092, 4.197, 4.536, 4.14, GI_WHITE)
    box(side*8.396, 4.79, .505, 4.197, .043, .138, GI_DARK)
    box(side*12.18, 6.425, .261, 11.431, 3.55, .243, GI_TILE)
    box(side*12.1, 6.438, 4.115, 11.595, 3.51, .211, GI_CEIL)
    if side<0:
        box(-12.083, 8.278, .236, 11.709, .28, 4.037, GI_WHITE)
        box(-12.081, 8.127, .505, 11.72, .047, .138, GI_DARK)
    else:
        for a,b in ((6.2285,9.975),(11.685,15.09),(16.77,17.9375)):
            box((a+b)/2,8.268,.236,b-a,.28,4.037,GI_WHITE)
            box((a+b)/2,8.127,.505,b-a,.047,.138,GI_DARK)
        for centre,w in ((10.83,1.71),(15.93,1.68)):
            box(centre,8.268,2.902,w,.28,1.371,GI_WHITE)
    # Return the plaster just inside the curved window lining (x = ±16.884).
    # Keep the exposed ends of both corridors flush from the skirting to the soffit.
    box(side*16.96, 6.411, .129, .233, 3.632, 4.24, GI_WHITE)
    box(side*16.823, 6.411, .504, .044, 3.442, .139, GI_DARK)
    box(side*14.573, 4.817, .504, 4.521, .033, .139, GI_DARK)
    box(side*14.98, 3.477, .171, 5.33, 2.665, 4.034, GI_WHITE)
    box(side*11.381, 3.771, .283, 1.883, 2.526, .221, GI_TILE)
    box(side*11.381, 3.807, 4.114, 1.883, 2.544, .169, GI_CEIL)
    box(side*11.381, 2.782, .269, 1.883, .211, 4.06, GI_WHITE)
    T = GI @ pose(side*6.155, 3.595, 0, -side*pi/2)
    gi_door(0, 0, 1.057)
    T = GI
    gi_door(side*10.83, 8.118, 1.71, "工会" if side<0 else "")
    if side<0:
        gi_door(side*15.93, 8.118, 1.68)
    T = GI @ pose(side*11.381, 2.902, 0, pi)
    gi_door(0, 0, 1.59)
    T = GI
    for x in (7.72, 11.566, 15.42):
        box(x*side, 6.394, 4.061, .61, .61, .059, GI_TRIM)
        box(x*side, 6.394, 4.053, .552, .552, .012, GI_LENS)
        gi_lamp(side*x, 6.396, 4.021, 84, 2.57)
# Wooden junk on a stepped plinth, battened sails, gunwales and rigging.
for z, w, d, h in ((.504,.684,.492,.061),(.565,.571,.447,.067),(.632,.442,.397,.749),
                    (1.381,.564,.478,.046),(1.427,.73,.511,.053),(1.48,.622,.37,.065)):
    box(0, 7.699, z, w, d, h, GI_WOOD)
for i in (-1,1):
    box(.19*i,7.492,.635,.031,.031,.735,GI_WOOD)
    box(.154*i,7.482,.705,.014,.017,.61,GI_CLAD)
# A keel curving up at both ends, flared deck and fine gunwales.
for i in range(28):
    def gi_rib(j):
        t = j/14-1
        return (.409*t, 7.7, 1.562+.203*abs(t)**3, .148*(1-.94*abs(t)**3))
    x,y,z,w = gi_rib(i)
    u,v,h,r = gi_rib(i+1)
    for sign in (-1,1):
        pts = [(x,y+sign*w*.32,z),(u,v+sign*r*.32,h),(u,v+sign*r,h+.162),(x,y+sign*w,z+.162)]
        build(pts,[(0,1,2,3) if sign<0 else (3,2,1,0)],GI_WOOD)
        rod((x,y+sign*w,z+.163),(u,v+sign*r,h+.163),.013,GI_WOOD,7)
        rod((x,y+sign*w,z+.221),(u,v+sign*r,h+.221),.008,GI_WOOD,6)
        if i%2==0:
            cyl(x,y+sign*w,z+.159,.007,.065,GI_WOOD,6)
    build([(x,y-w,z+.159),(u,v-r,h+.159),(u,v+r,h+.159),(x,y+w,z+.159)],[(0,1,2,3)],GI_CLAD)
box(0,7.697,1.706,.539,.207,.149,GI_WOOD)
box(0,7.697,1.854,.601,.239,.031,GI_WOOD)
for i in range(9):
    box((i-4)*.056,7.591,1.759,.036,.012,.062,GI_DARK)
for x, height, width in ((-.244,.468,.223),(0,.593,.291),(.246,.483,.223)):
    cyl(x,7.7,1.786,.013,height+.218,GI_WOOD,9)
    cyl(x,7.7,2.004+height,.019,.026,GI_WOOD,9)
    for j in range(3):
        def gi_sail(u,t):
            v = (j+t)/3
            return (x+u*width*(1-.092*v)+.024*sin(v*5),7.64-.071*sin(pi*t)+u*.076,
                    1.935+v*height+.027*u)
        for k in range(7):
            t = k/7
            a,b,c,d = gi_sail(-.5,t),gi_sail(.5,t),gi_sail(.5,t+1/7),gi_sail(-.5,t+1/7)
            build([a,b,c,d],[(0,1,2,3)],GI_CLAD)
            for v,w in ((a,d),(b,c)):
                rod(v,w,.005,GI_WOOD,6)
        for h in (0,1):
            rod(gi_sail(-.55,h),gi_sail(.55,h),.009,GI_WOOD,7)
    for k in (-1,1):
        rod((x,7.701,1.996+height),(.38*k,7.646,1.904),.0024,GI_WOOD,5)
for x in (.8,1.329):
    box(x, 8.128, 1.912, .43, .008, .897, GI_RED)
    for i in range(3):
        box(x,8.122,2.117+i*.183,.368,.005,.007,GI_WALL)
survey_batch("文体馆内 · 一楼帆船、工会与侧廊", GI_HALL, .0018, floor_space=GI)

# Daily use floor. Narrow, staggered maple lengths track the court axes, not world X/Y.
T = GI @ pose(0,29,GI_Z)
box(0,0,-.042,35.72,20.14,.039,GI_SEAM)
for j in range(206):
    v = (j-102.5)*.097
    x = -17.83
    while x < 17.828:
        end = min(17.83, x+gi_rnd.uniform(.31 if x==-17.83 else 1.13, 2.29))
        if 17.83-end < .19:
            end = 17.83
        box((x+end)/2,v,-.007,end-x-.00075,.0965,.007,gi_rnd.choice(GI_MAPLE))
        x = end
survey_batch("文体馆内 · 错缝枫木运动地板", GI_REF, floor_space=GI)


def gi_arc(x, y, r, a, b, width=.05, z=.0024, mt=GI_CHALK):
    n = max(16, round(39*(b-a)))
    pts = []
    for j in range(n+1):
        t = a+(b-a)*j/n
        for radius in (r+width/2,r-width/2):
            pts.append((x+radius*cos(t),y+radius*sin(t),z))
    build(pts, [(i,i+2,i+3,i+1) for i in range(0,2*n,2)], mt)


box(0,0,.0005,.05,15,.001,GI_CHALK)
gi_arc(0,0,1.8,0,tau)
for side in (-1,1):
    box(0,side*7.736,.0002,28.9,.421,.0009,GI_RED)
    box(side*14.236,0,.0002,.421,15.051,.0009,GI_RED)
    box(0,side*7.5,.0006,28.05,.05,.001,GI_CHALK)
    box(side*14,0,.0006,.05,15.01,.001,GI_CHALK)
    for k in (-1,1):
        box(side*11.1,k*2.45,.0009,5.8,.05,.001,GI_CHALK)
        for dx in (1.75,2.6,3.0,3.85,4.7):
            box(side*(14-dx),k*2.533,.0009,.05,.166,.001,GI_CHALK)
    box(side*8.2,0,.0009,.05,4.90,.001,GI_CHALK)
    offset = pi if side>0 else 0
    gi_arc(side*8.2,0,1.8,offset-pi/2,offset+pi/2)
    gi_arc(side*12.425,0,1.25,offset-pi/2,offset+pi/2)
    gi_angle = asin(6.6/6.75)
    gi_arc(side*12.425,0,6.75,offset-gi_angle,offset+gi_angle)
    reach = 1.575+6.75*cos(gi_angle)
    for k in (-1,1):
        box(side*(14-reach/2),6.6*k,.001,reach,.05,.001,GI_CHALK)
    for j in range(24):
        a = offset+pi/2+j*pi/24
        if j%2==0:
            gi_arc(side*8.2,0,1.8,a,a+pi/24)
survey_batch("文体馆内 · 中圈、三分弧与红褐边带", GI_REF)

# Two banks, split horizontally by the cross-aisle. Each flight has two half-steps per row.
def gi_chair(x, y, z, mt):
    # Front lip, dished seat, radiused return and tapered back as one continuous shell.
    path = [(-.235,.409),(-.197,.393),(.117,.377),(.202,.406),(.252,.737),
            (.247,.784),(.214,.801),(.19,.765),(.14,.492),(.102,.45),
            (-.013,.436),(-.192,.449),(-.237,.436)]
    pts, fs = [], []
    n = len(path)
    for j, t in enumerate((-1,-.83,-.43,0,.43,.83,1)):
        for v, h in path:
            back = max(0,(h-.48)/.32)
            edge = abs(t)**4
            pts.append((x+t*(.218-.013*back),y+v-edge*.047*back,
                        z+h+edge*(.027-.061*back)))
        if j:
            for i in range(n):
                a = (j-1)*n+i
                b = (j-1)*n+(i+1)%n
                fs.append((a,b,b+n,a+n))
    build(pts, fs + [tuple(reversed(range(n))), tuple(range(6*n,7*n))], mt)
    box(x,y+.084,z+.024,.076,.103,.367,GI_DARK)
    box(x,y+.084,z+.002,.161,.19,.026,GI_TRIM)
    box(x,y+.039,z+.364,.334,.165,.043,GI_DARK)


def gi_rail(a, b, y, z):
    n = ceil((b-a)/1.38)
    for j in range(n+1):
        u = a+(b-a)*j/n
        cyl(u,y,z,.021,.931,GI_AL,9)
        cyl(u,y,z,.049,.049,GI_AL,10)
    for h in (.192,.431,.672,.938):
        rod((a,y,z+h),(b,y,z+h),.029 if h>.9 else .015,GI_AL,10)


# 2017 frontal photograph, 2023 roof view. The exterior flight lands behind the north bank.
GI_WINE = "文体馆内 · 主席台枣红绒面"
GI_RUNNER = "文体馆内 · 台阶红毯"
GI_BLACK = "文体馆内 · 黑色电声设备"
GI_PANEL = "文体馆内 · 米白吊片"
GI_UPHOLSTERY = "文体馆内 · 深红软包"
grain(GI_WINE, "540f22", "802137", .88, 14, .00017)
grain(GI_RUNNER, "a21419", "d53e2c", .91, 23, .00019)
grain(GI_UPHOLSTERY, "421c1a", "692321", .69, 12, .00021)
mat(GI_BLACK,"222322",.61)
grain(GI_PANEL,"cec8b6","eae5d9",.84,18,.00026)


def gi_rostrum():
    # Two short decks replace the first three rows only. Keep four behind the tables.
    for tier, z in enumerate((.505,1.015)):
        y = -1.125+tier*1.6875
        box(0,y+.84375,0,14.50,1.6875,z-.016,GI_CLAD)
        box(0,y+.84375,z-.016,14.50,1.6875,.016,GI_RUNNER)
        box(0,y-.014,z-.065,14.49,.027,.064,GI_WOOD)
        box(0,y-.013,.017 if not tier else .505,14.48,.024,z-(.57 if tier else .082),GI_WINE)
        # Separate tables and a soft, pleated front modesty skirt.
        for j in range(7):
            x = (j-3)*1.884
            box(x,y+.64,z+.714,1.882,.698,.053,GI_WINE)
            for k in (-1,1):
                box(x+k*.845,y+.684,z,.053,.536,.714,GI_WOOD)
                box(x+k*.935,y+.645,z+.043,.012,.692,.678,GI_WINE)
            pts = []
            for i in range(49):
                t = i/48
                for h in (.029,.353,.757):
                    fall = (1-h/.77)
                    pts.append((x+1.882*(t-.5),y+.29-.014*fall*(1+sin(20*pi*t))-.003*sin(6*pi*t),
                                z+h+.009*fall*cos(14*pi*t)))
            build(pts,[(i,i+3,i+4,i+1) for i in range(144) if i%3!=2],GI_WINE)
            for k in (-1,1):
                u = x+k*.471
                for dx in (-.208,.208):
                    for dy in (-.194,.194):
                        box(u+dx,y+1.357+dy,z,.035,.035,.439,GI_WOOD)
                    box(u+dx,y+1.562,z+.43,.032,.044,.515,GI_WOOD)
                box(u,y+1.355,z+.403,.473,.453,.074,GI_UPHOLSTERY)
                box(u,y+1.56,z+.485,.448,.067,.457,GI_UPHOLSTERY)
                # Table microphone, gooseneck and windscreen.
                if (j+k*tier)%2==0 or k<0:
                    box(u-.184,y+.743,z+.767,.114,.152,.024,GI_BLACK)
                    rod((u-.184,y+.75,z+.785),(u-.184,y+.77,z+.986),.006,GI_BLACK,7)
                    rod((u-.184,y+.77,z+.986),(u-.135,y+.918,z+1.04),.006,GI_BLACK,7)
                    rod((u-.135,y+.918,z+1.04),(u-.127,y+.971,z+1.059),.018,GI_BLACK,8)
    ob = survey_batch("文体馆内 · 北侧主席台与两排桌椅", "校友确认在室外大台阶一侧。2017 届正视照片，两级高度及桌椅数量推定", .0025)
    ob["方向"] = "北看台中央，面朝球场"
    ob["台面标高"] = [.505,1.015]


def gi_cross_door(hand):
    # A short bridge at the cross-aisle leaves the passage below open to the court.
    global T
    saved = T
    T = saved @ pose(0,.75,.34)
    x = hand*15.977
    box(x,5.955,2.388,3.074,4.79,.157,GI_STEP)
    box(x,2.949,2.388,3.074,1.228,.157,GI_STEP)
    gi_rail(x-1.466,x+1.466,2.391,2.545)
    for dx in (-1.466,1.466):
        for h in (.192,.431,.672,.938):
            rod((x+dx,2.391,2.545+h),(x+dx,3.584,2.545+h),.02,GI_AL,8)
        box(x+dx,2.41,-.34,.11,.139,2.733,GI_TRIM)
    # Split the front wall around a double door and a clerestory.
    for a,b,z,h in ((14.44,15.142,2.545,4.791),(16.815,17.514,2.545,4.791),
                    (15.142,16.815,4.807,.87),(15.142,16.815,6.974,.362)):
        box(hand*(a+b)/2,3.66,z,b-a,.145,h,GI_SOUND)
    for a in (15.166,16.791):
        box(hand*a,3.651,2.545,.049,.135,2.262,GI_WOOD)
    box(x,3.65,4.759,1.671,.138,.048,GI_WOOD)
    for k in (-1,1):
        u = x+k*.39
        box(u,3.693,2.55,.772,.046,2.201,GI_WOOD)
        box(x+.153*k,3.664,2.913,.132,.016,1.617,GI_GLASS)
        cyl(x+.079*k,3.607,3.445,.013,.255,GI_AL,8)
        for dz in (3.466,3.677):
            rod((x+.079*k,3.609,dz),(x+.079*k,3.675,dz),.009,GI_AL,7)
    box(x,3.673,5.677,1.674,.011,1.297,GI_GLASS)
    frame(x,3.653,5.677,1.674,1.297,.049,.09,GI_TRIM)
    box(x,3.65,5.677,.037,.067,1.297,GI_TRIM)
    # No side wall at the cross-aisle. Keep the gallery entrance open.
    for y,depth in ((4.112,.76),(6.94,2.84)):
        box(hand*14.526,y,2.545,.154,depth,4.791,GI_SOUND)
    box(hand*14.526,5.004,4.856,.154,1.024,2.48,GI_SOUND)
    box(x,5.955,7.336,3.072,4.79,.1,GI_CEIL)
    box(hand*17.462,5.955,2.545,.102,4.79,4.791,GI_SOUND)
    box(x,8.298,2.545,3.07,.104,4.791,GI_SOUND)
    T = saved


GI_BANKS = [(-14.44,-8.61,11),(-7.25,7.25,28),(8.61,14.44,11)]
for side in (-1,1):
    T = GI @ pose(0,29+side*9.98,GI_Z,pi if side<0 else 0)
    if side<0:
        gi_rostrum()
    for a,b,n in GI_BANKS:
        gi_rail(a+.074,b-.074,5.29,2.885)
        gi_rail(a+.074,b-.074,6.291,3.395)
        if side<0 and a<0<b:
            continue
        for j in range(n):
            x = a+(b-a)*(j+.5)/n
            box(x,-.043,.009,(b-a)/n-.004,.09,.493,GI_CLAD)
            if j%2==1:
                box(x,-.093,.123,.189,.012,.265,GI_DARK)
                for i in range(7):
                    box(x,-.102,.142+.035*i,.181,.011,.009,GI_TRIM)
        gi_rail(a+.074,b-.074,.045,.505)
    for row in range(12):
        v = .75*row+(1.016 if row>=7 else 0)
        z = .505+.34*row+(.51 if row>=7 else 0)
        for a,b,n in GI_BANKS:
            if side<0 and row<3 and a<0<b:
                continue
            box((a+b)/2,v+.375,0,b-a,.75,z,GI_STEP)
            box((a+b)/2,v+.022,z-.035,b-a,.047,.035,GI_TRIM)
        for hand in (-1,1):
            # Extra half-risers are kept on the flights. The transverse aisle is level.
            steps = 3 if row in (6,7) else 2
            for j in range(steps):
                carpet = side<0 and row<7
                h = z+(.17 if row==6 else 0)-.17*(steps-1-j)
                run = .75/steps
                box(hand*7.93,v+(j+.5)*run,0,1.36,run,h,GI_RUNNER if carpet else GI_STEP)
                box(hand*7.93,v+.019+j*run,h-.011,1.34,.04,.011,GI_RUNNER if carpet else GI_AL)
        if row==6:
            box(0,5.758,0,28.88,1.016,2.885,GI_STEP)
        if row==11:
            box(0,10.083,0,28.88,.134,z,GI_STEP)
    for hand in (-1,1):
        for j in range(3):
            box(hand*7.93,-.816+.325*j,0,1.36,.325,.111*(j+1),GI_RUNNER if side<0 else GI_STEP)
        for start, end in ((0,7),(7,12)):
            for j in range(start,end):
                v = .75*j+(1.016 if j>=7 else 0)
                z = .505+.34*j+(.51 if j>=7 else 0)
                cyl(hand*14.421,v+.23,z,.021,1.006,GI_AL,8)
                if j+1<end:
                    for h in (.351,.674,1.012):
                        rod((hand*14.421,v+.23,z+h),(hand*14.421,v+.98,z+h+.34),.019,GI_AL,8)
        gi_cross_door(hand)
    # End of the platform is at the backing wall. Wall battens match the pale panels in the gallery.
    for j in range(38):
        x = (j-18.5)*.94
        box(x,10.094,3.28 if side<0 and abs(x)>14.57 else 0,.938,.171,
            6.706 if side<0 and abs(x)>14.57 else 9.986,GI_SOUND)
        box(x-.468,9.996,4.164,.02,.026,5.822,GI_TRIM)
    survey_batch("文体馆内 · %s看台、横廊与阶梯"%("北" if side<0 else "南"), GI_REF, .0019)
    for row in range(12):
        v = .75*row+(1.016 if row>=7 else 0)
        for a,b,n in GI_BANKS:
            for j in range(n):
                finish = GI_TAN if gi_rnd.random()<.26 else GI_ORANGE
                if side<0 and row<3 and a<0<b:
                    continue
                gi_chair(a+(b-a)*(j+.5)/n, v+.443, .505+.34*row+(.51 if row>=7 else 0), finish)
    ob = survey_batch("文体馆内 · %s区橙色连排座椅"%("北" if side<0 else "南"), GI_REF)
    ob["下段排数"] = 7
    ob["上段排数"] = 5
    ob["中央下段排数"] = 4 if side<0 else 7
    ob["座区推定"] = "横廊下七排、上五排，北侧中央主席台后保留四排。按画面比例推定，不作实测容量"
    # Large charcoal air supply trunk with short concentric nozzles.
    box(0,9.526,8.45,32.1,.849,.951,GI_DARK)
    for j in range(20):
        x = (j-9.5)*1.459
        rod((x,9.23,8.849),(x,8.726,8.596),.337,GI_BLACK,24,.304)
        for y,r,h,mt in ((8.744,.31,.063,GI_WHITE),(8.682,.261,.024,GI_TRIM),
                         (8.661,.233,.031,GI_WHITE),(8.63,.177,.018,GI_TRIM),
                         (8.612,.151,.029,GI_WHITE),(8.583,.079,.012,GI_TRIM)):
            z = 8.596+(y-8.726)*.5
            rod((x,y,z),(x,y-h,z-h*.5),r,mt,24,r*.96)
    for j in range(8):
        x = (j-3.5)*3.964
        box(x,9.53,8.423,.063,.883,1.012,GI_TRIM)
        cyl(x,9.531,9.422,.019,.567,GI_TRIM,8)
    survey_batch("文体馆内 · %s侧风管及球形风口"%("北" if side<0 else "南"), GI_REF)

# Clear the two side passages. Staggered maple planks cover the central area only.
T = GI
for k in (-1,1):
    for side in (-1,1):
        box(side*16.149,29+k*15.111,GI_Z-.048,3.433,10.277,.048,GI_STEP)
    box(0,29+k*10.27,GI_Z-.046,28.862,.649,.046,GI_STEP)
    for j in range(22):
        y = 9.19+j*1.869
        box(k*17.786,y,GI_Z,.108,1.864,2.536,GI_CLAD)
        for gi_offset in (-.927,-.46,0,.46):
            box(k*17.728,y+gi_offset,GI_Z,.013,.006,2.535,GI_SEAM)
        box(k*17.706,y,GI_Z,.052,1.866,.111,GI_DARK)
        box(k*17.71,y,8.842,.087,1.869,.058,GI_TRIM)
    for j in range(3):
        y = 15.23+j*13.23
        box(k*17.566,y,GI_Z,.457,.575,10.061,GI_TRIM)
    for y in (18.83,38.64):
        T = GI @ pose(k*17.723,y,GI_Z-.504,-k*pi/2)
        gi_door(0,0,1.739)
    T = GI
# The 2018 job fair shows a wide LED display on the end glazing axis.
# Use a dark, unpowered matrix in the everyday scene. The case and the
# display modules have separate finishes; no event graphics or idle glow.
GI_LED = "文体馆内 · 熄屏LED模组"
GI_EDGE = "文体馆内 · 屏体黑铝边"
GI_BACK = "文体馆内 · 屏体后壳"
mat(GI_EDGE,"252a30",.32,.68)
mat(GI_BACK,"14171b",.51,.3)
p = mat(GI_LED,"0c1014",.56)
p.inputs["Specular IOR Level"].default_value = .16
uv = node('TexCoord',-1050,0)
cell = node('TexVoronoi',-820,0)
cell.inputs['Scale'].default_value = 165
cell.inputs['Randomness'].default_value = 0
cell.voronoi_dimensions = '2D'
link(uv.outputs['UV'],cell.inputs['Vector'])
bump(p,cell.outputs['Distance'],.00006,.11)
# Local -Y is the court. The narrow bottom lip stays just proud of the panel.
T = GI @ pose(17.20,29,12.42,-pi/2)
box(0,.02,-1.282,6.36,.17,2.564,GI_BACK)
for j in range(6):
    for i in range(15):
        u = (i-7)*.42
        z = (j-2.5)*.42
        box(u,-.08,z-.2091,.4182,.03,.4182,GI_LED)
for hand in (-1,1):
    box(3.167*hand,.002,-1.297,.032,.21,2.594,GI_EDGE)
    box(0,.002,1.26 if hand>0 else -1.297,6.31,.21,.037,GI_EDGE)
    # The rods meet the existing lintel. Two clamp plates tie each into the case.
    x=hand*2.397
    cyl(x,.047,1.295,.023,2.319,GI_TRIM,12)
    box(x,.065,3.57,.198,.199,.054,GI_TRIM)
    box(x,.415,3.616,.109,.841,.092,GI_TRIM)
    box(x,.046,1.289,.161,.153,.079,GI_EDGE)
    for h in (-.94,.94):
        box(x,.218,h-.041,.089,.239,.082,GI_EDGE)
    box(x,.324,-1.202,.072,.051,2.404,GI_TRIM)
for h in (-.712,.712):
    box(0,.159,h-.044,6.161,.105,.088,GI_EDGE)
    for x in (-2.83,-1.89,-.945,0,.945,1.89,2.83):
        box(x,.131,h-.099,.079,.067,.198,GI_EDGE)
for j in range(7):
    for x in (-2.78,-1.84,-.9,.9,1.84,2.78):
        box(x,.109,.256+.034*j,.48,.013,.013,GI_EDGE)
T = GI
ob = survey_batch("文体馆内 · 端墙木饰面、立柱和吊屏", GI_REF, .001)
ob["屏幕状态"] = "篮架后为室内 LED 屏，日常关屏。长宽按 2018 届供需洽谈会照片推定，模组分缝与支架为推定。"

# Portable stanchions, padded counterweights, transparent boards, regulation hoops and twine.
for side in (-1,1):
    T = GI @ pose(0,29,GI_Z,pi if side<0 else 0)
    box(15.939,0,.09,2.262,1.156,.477,GI_BLUE)
    box(16.247,0,.566,1.503,1.142,.426,GI_BLUE)
    for k in (-1,1):
        y = k*.432
        for u in (15.062,16.815):
            rod((u,y-.053,.114),(u,y+.053,.114),.108,GI_DARK,14)
        rod((15.12,y,.369),(14.379,y,3.318),.079,GI_TRIM,9)
        rod((16.553,y,.802),(14.517,y,2.901),.064,GI_AL,8)
        rod((14.321,y,3.296),(12.842,y,3.31),.061,GI_TRIM,8)
        rod((14.68,y,2.385),(12.839,y,3.47),.038,GI_TRIM,8)
        rod((13.584,y,3.324),(12.834,k*.82,3.871),.029,GI_TRIM,8)
    box(14.491,0,.011,.287,1.12,1.997,GI_BLUE)
    box(14.293,0,1.995,.592,1.117,.127,GI_BLUE)
    box(12.815,0,2.9,.023,1.8,1.05,GI_GLASS)
    for k in (-1,1):
        box(12.801,.886*k,2.879,.068,.041,1.09,GI_CHALK)
        box(12.781,.273*k,3.049,.019,.044,.467,GI_CHALK)
    for z in (2.898,3.927):
        box(12.802,0,z,.07,1.796,.036,GI_CHALK)
    for z in (3.05,3.475):
        box(12.783,0,z,.014,.595,.045,GI_CHALK)
    box(12.816,0,2.844,.116,1.855,.067,GI_BLUE)
    box(12.734,0,2.982,.186,.143,.068,GI_RED)
    def gi_loop(t,h=0):
        r = .226-.084*(1-(1-h)**3)
        return (12.425+r*cos(t),r*sin(t),3.042-h*.432)
    for j in range(48):
        rod(gi_loop(j*tau/48),gi_loop((j+1)*tau/48),.0095,GI_ORANGE,8)
    for j in range(12):
        for hand in (-1,1):
            for i in range(7):
                a = (j+hand*i*.5)*tau/12
                rod(gi_loop(a,i/7),gi_loop(a+hand*pi/12,(i+1)/7),.0028,GI_NET,5)
survey_batch("文体馆内 · 篮球架、玻璃板与编网", GI_REF, .0012)

# The shell follows the measured roof profile. The lower chords form a continuous diamond grid.
T = GI
def gi_wave(v):
    return 20.546-1.812*sin((v+1)*tau/60.8)+.37*cos((v-8)*tau/31.7)


for side in (-1,1):
    for j in range(11):
        y = 10.42+j*3.572
        box(side*17.764,y,16.146,.098,3.562,max(.1,gi_wave(y)-16.221),GI_PANEL)
for i in range(12):
    y = 8.47+i*3.4
    for j in range(10):
        x = (j-5)*3.56
        q = (x+1.78,y+1.7,gi_wave(y+1.7)-1.478)
        for xx in (x,x+3.56):
            for yy in (y,y+3.4):
                rod((xx,yy,gi_wave(yy)-.193),q,.041,GI_WALL,7)
        cyl(q[0],q[1],q[2]-.076,.114,.152,GI_TRIM,10)
        if j<9:
            rod(q,(q[0]+3.56,q[1],q[2]),.051,GI_WALL,8)
        if i<11:
            rod(q,(q[0],q[1]+3.4,gi_wave(q[1]+3.4)-1.478),.051,GI_WALL,8)
        u,v,h = q
        if 2<=i<=9 and 0<j<9:
            # Four mineral fibre squares sit in a fine suspended carrier.
            for dx in (-.478,.478):
                for dy in (-.478,.478):
                    box(u+dx,v+dy,h-.236,.942,.942,.041,GI_PANEL)
                    cyl(u+dx*1.68,v+dy*1.68,h-.2,.006,.912,GI_TRIM,5)
            if i in (3,8) and j in (2,5,7):
                box(u+.68,v-.68,h-1.191,.409,.393,.864,GI_BLACK)
                box(u+.68,v-.68,h-.373,.468,.427,.043,GI_TRIM)
                for dx in (-.18,.18):
                    cyl(u+.68+dx,v-.68,h-.34,.009,.644,GI_TRIM,6)
                for dz in (.15,.27,.39,.51,.63):
                    box(u+.68,v-.68+(1 if i==3 else -1)*.198,h-1.19+dz,.35,.012,.022,GI_DARK)
        if 1<=i<=10:
            cyl(u,v,h-.756,.012,.756,GI_TRIM,7)
            rod((u,v,h-1.093),(u,v,h-.71),.175,GI_TRIM,20,.076)
            cyl(u,v,h-1.104,.151,.017,GI_LENS,20)
            if i in (2,4,7,9) and j%2==0:
                gi_lamp(u,v,h-1.139,312,4.1)
    if i in (2,9):
        rod((-17.72,y,gi_wave(y)-1.571),(17.72,y,gi_wave(y)-1.571),.066,GI_TRIM,10)
for side in (-1,1):
    for y in (11.7,23.37,34.71,46.05):
        box(side*17.601,y,8.79,.402,.392,gi_wave(y)-8.85,GI_TRIM)
    for j in range(6):
        y = 14.6+j*5.58
        cyl(side*16.28,y,15.862,.022,gi_wave(y)-15.871,GI_TRIM,8)
for y in (8.917,48.775):
    box(0,y,16.196,35.7,.203,gi_wave(y)-16.035,GI_PANEL)
survey_batch("文体馆内 · 波形屋盖下弦、斜腹杆和高棚灯", GI_REF)
T = W

# Night photograph of the north elevation, and west forecourt in DJI_0375.
# Keep the existing four open steel baskets. Only their recessed lamp faces light up.
GI_GLOW = "文体馆 · 广场暖光灯芯"
GI_COOL = "文体馆 · 门厅冷白灯芯"
GI_BRUSH = "文体馆 · 夜照钛金正面"
GI_LETTERS = ["文体馆 · 立体字 "+c for c in "文体馆"]


def gi_night_surface(name, source, tone, strength):
    m = M[source].copy()
    m.name = name
    M[name] = m
    p = m.node_tree.nodes["Principled BSDF"]
    p.inputs["Emission Color"].default_value = rgb(tone)
    dr = p.inputs["Emission Strength"].driver_add("default_value").driver
    for old in list(dr.variables):
        dr.variables.remove(old)
    var = dr.variables.new()
    var.name = "h"
    var.targets[0].id = s.objects["HHUC · 环境控制"]
    var.targets[0].data_path = '["当地时间"]'
    dr.expression = f"{strength}*min(1,max(0,abs(h-12)-5))"
    return m


gi_night_surface(GI_GLOW,"校道 · 灯罩","ffbb7c",23)
gi_night_surface(GI_COOL,"校道 · 灯罩","ddffe9",9)
gi_night_surface(GI_BRUSH,"文体馆复核 · 弧面钛金","ffd38b",.59)
for label in GI_LETTERS:
    ob = s.objects[label]
    ob.data.materials.append(M[GI_BRUSH])
    for gi_face in ob.data.polygons:
        if gi_face.use_smooth:
            gi_face.material_index = len(ob.data.materials)-1
    ob["夜景"] = "按夜拍调亮曲面字，保留金属暗边及背面"


def gi_exterior(name, xf, xyz, watts, size, hue):
    survey_light(name,xf,xyz,0,watts,size,hue)
    GI_LAMPS.append(name)


T = GI
for i, (x,y) in enumerate(((-7.845,-21.717),(-7.845,-37.485),(7.845,-21.717),(7.845,-37.485))):
    for n in range(4):
        a = pi/4+n*pi/2
        u = x+.96*cos(a)
        v = y+.96*sin(a)
        box(u,v,7.531,.354,.293,.026,GI_DARK)
        box(u,v,7.494,.316,.257,.04,GI_GLOW)
        for dx in (-.143,.143):
            box(u+dx,v,7.504,.015,.258,.009,GI_TRIM)
    gi_exterior("文体馆广场 · 锥笼灯 %02d"%(i+1), GI, (x,y,7.448), 595,1.73,(1,.444,.207))
for j in range(16):
    x = (j-7.5)*1.234
    cyl(x,.41,13.05,.093,.03,GI_COOL,14)
for j in range(3):
    x = (j-1)*7.26
    for dx in (-.629,.629):
        box(x+dx,-8.22,14.94,.348,.148,.006,GI_GLOW)
survey_batch("文体馆 · 广场灯芯、门厅筒灯和金字投灯", "北面夜景及全景 56。两列各两盏，金字和门厅分别调色。功率推定",.001)
# At night the hall in the photograph is cooler than the plaza below.
for name in GI_LAMPS[:4]:
    light = s.objects[name].data
    light.color = (.71,1,.795)

# West curb: the 2023 aerial shows two pools of amber light in the trees.
# Preserve the open centre line and the staggered pavement hatches in panorama 93.
yc_west = W @ pose(95.85,-9.925)
T = yc_west
for j,y in enumerate((7.54,-13.26)):
    x = -28.93
    cyl(x,y,.079,.164,.093,GI_TRIM,16)
    cyl(x,y,.166,.112,.76,"若水路 · 蓝色灯杆",14)
    rod((x,y,.918),(x,y,4.67),.083,"校道 · 旧白漆",16,.052)
    last = (x,y,4.67)
    for i in range(1,11):
        a = 1.39*i/10
        q = (x-.938*(1-cos(a)),y,4.67+.938*sin(a))
        rod(last,q,.046,"校道 · 旧白漆",12)
        last=q
    rod(last,(x-1.419,y,5.696),.042,"校道 · 旧白漆",12)
    box(x-1.588,y,5.634,.746,.305,.116,"若水路 · 蓝色灯杆")
    box(x-1.614,y,5.618,.607,.26,.041,GI_GLOW)
    gi_exterior("英才西门 · 树间路灯 %02d"%(j+1), yc_west, (x-1.59,y,5.55),440,.96,(1,.643,.307))
survey_batch("英才西门 · 两端树间照明", "全景 93、DJI_0375 和校友确认。两处暖光在西门路缘，树冠遮挡，灯杆及间距推定",.002)
T = W
