"""北门两翼。东侧成组的浅凸窗与机架，西侧长窗、退台和屋面梁格。"""
import random
component("survey_detail")
NG_SOURCE = "北门门内外全景 02、04，DJI_0437、0808、0288，旧址探访北门步行镜头"
NG_EAST = "至正楼 · 北门东侧主楼与门厅"
NG_WEST = "北门西侧 · 屋面格架与长条窗"
NG_SHOPS = "北门 · 两侧临街店铺、侧窗和花台"
NG_GATE = "北门内侧 · 门房、空调机架和拱洞饰边"
NG_EAST_KEY = "北门东侧 · 四列机架与门厅"
NG_EDITS = (NG_EAST_KEY, NG_WEST, NG_SHOPS, NG_GATE)
NG_E_NAME, NG_W_NAME = "至善楼", "至正楼"
NG_IVORY = "北门双楼 · 米白薄批面"
NG_SILVER = "北门双楼 · 浅银灰干挂板"
NG_SHADOW = "北门双楼 · 耐候嵌缝"
NG_TRIM = "北门双楼 · 铝合金本色"
NG_GREY = "北门双楼 · 浅灰勒脚"
NG_TOP = "公寓 · 旧防水"
NG_SEAL = "黑色密封胶"
NG_BASE = "台阶 | 火烧花岗岩"
NG_DARK = "东区 · 灰黑铝板"
NG_GLASS = "英才 | 门厅净玻"
NG_CAP = "西门 · 银灰铝塑板"
NG_GRILLE = "公寓 · 黑漆铁艺"
NG_E0, NG_E1 = 67.984, 110.554
NG_W0, NG_W1 = 15.079, 51.251
ng_rng = random.Random(80437)
for key, a, b, rough, metal0, f, scale in (
    (NG_IVORY, "c6c3b9", "e4e1d8", .73, 0, .67, .00054),
    (NG_SILVER, "b7b7b1", "d9d8d0", .48, .11, .83, .00018),
    (NG_SHADOW, "716f69", "9a9893", .81, 0, 3, .00015),
    (NG_TRIM, "bfc2c2", "e0e0dd", .35, .53, 4, .00007),
    (NG_GREY, "908e88", "b7b4af", .7, 0, 1.4, .0006),
):
    bs = grain(key, a, b, rough, f, scale)
    bs.inputs["Metallic"].default_value = metal0


def ng_window(x, z, w, h, n=3, top=0, guard=False, recessed=.113):
    """The reveal is in the masonry. The sash sits behind the outer surface."""
    d = recessed
    box(x, .426, z, w+.009, .031, h, "窗内 · 窗间背板")
    glass = "窗玻璃 | " + str(ng_rng.randrange(8))
    if ng_rng.random() < .47:
        cloth = ng_rng.choice(("窗内 · 浅灰帘", "窗内 · 米色布帘", "窗内 · 青灰布帘"))
        a = ng_rng.uniform(.16, .48)
        k = ng_rng.choice((-1, 1))
        box(x+k*w*(1-a)/2, .319, z+.015, w*a, .036, h-.032, cloth)
    box(x, d+.027, z+.018, w-.032, .012, h-.038, glass)
    frame(x, d, z, w, h, .052, .079, NG_TRIM)
    for j in range(1, n):
        box(x+w*(j/n-.5), d-.008, z+.049, .039, .066, h-.093, NG_TRIM)
    if top:
        box(x, d-.011, z+h-top, w-.082, .077, .053, NG_TRIM)
    box(x, .069, z-.047, w+.113, .214, .048, NG_TRIM)
    if guard:
        for i in range(int(w/.139)):
            cyl(x-w/2+.093+i*.139, -.051, z, .009, h, steel, 7)
        for a in (.068, .53, .936):
            box(x, -.057, z+h*a, w+.069, .022, .023, steel)


def ng_course(a, b, z, h, holes, mt, joint=False):
    left = a
    for x, w, sill, height, n, transom, grille in sorted(holes):
        lo, hi = x-w/2, x+w/2
        assert lo >= left-.001 and hi <= b+.001 and sill+height <= h+.001, (a, b, x, left)
        if lo > left+.001:
            box((left+lo)/2, .179, z, lo-left, .358, h, mt)
        box(x, .179, z, w, .358, sill, mt)
        box(x, .179, z+sill+height, w, .358, h-sill-height, mt)
        ng_window(x, z+sill, w, height, n, transom, grille)
        left = hi
    if left < b-.001:
        box((left+b)/2, .179, z, b-left, .358, h, mt)
    if joint:
        box((a+b)/2, -.003, z+.139, b-a-.01, .01, .015, NG_SHADOW)
        box((a+b)/2, -.003, z+h-.217, b-a-.01, .01, .012, NG_SHADOW)


def ng_conditioner(x, y, z, width=.814):
    box(x, y, z, width, .337, .587, "旧空调外壳")
    a = x-width*.111
    rod((a,y-.179,z+.293), (a,y-.166,z+.293), .241, slate, 24)
    rod((a,y-.191,z+.293), (a,y-.181,z+.293), .064, NG_TRIM, 12)
    for j in range(10):
        v = (j-4.5)*.046
        box(a, y-.191, z+.298+v, 2*sqrt(.243**2-v*v), .016, .013, NG_TRIM)
    box(x+.303, y-.172, z+.054, .013, .008, .485, NG_GREY)
    box(x+.31, y-.178, z+.419, .105, .009, .044, NG_CAP)
    for k in (-1, 1):
        box(x+.309*k, y+.058, z-.044, .043, .511, .049, NG_DARK)
    rod((x+.413, y+.053, z+.109), (x+.493, y+.367, z-.051), .021, NG_GREY)


def ng_pair(x, z, guarded=True):
    box(x, -.457, z, 2.029, .929, .122, NG_GREY)
    for k in (-1, 1):
        ng_conditioner(x+.451*k, -.43, z+.17)
    if guarded:
        for h in (.193, .751):
            box(x, -.893, z+h, 2.002, .043, .039, NG_GRILLE)
            for k in (-1, 1):
                box(x+k*.981, -.456, z+h, .038, .896, .039, NG_GRILLE)
        for j in range(14):
            box(x+(j-6.5)*.151, -.887, z+.121, .018, .028, .643, NG_GRILLE)
        for k in (-1, 1):
            for j in range(5):
                box(x+k*.981, -.124-j*.154, z+.118, .021, .022, .64, NG_GRILLE)


def ng_roof(a, b, y0, y1, z):
    w, d = b-a, y1-y0
    x, y = (a+b)/2, (y0+y1)/2
    box(x, y, z-.208, w, d, .223, NG_TOP)
    for k in (-1, 1):
        box(x, y+k*(d-.173)/2, z, w, .173, .384, NG_IVORY)
        box(x, y+k*(d-.173)/2, z+.384, w+.108, .283, .066, NG_GREY)
        box(x+k*(w-.16)/2, y, z, .159, d-.332, .381, NG_IVORY)
        box(x+k*(w-.16)/2, y, z+.383, .268, d-.46, .066, NG_GREY)
    for j in range(1, int(d/.952)):
        box(x, y0+j*.952, z+.014, w-.411, .033, .009, NG_SHADOW)


def ng_pipe(x, top):
    cyl(x, -.101, .159, .053, top-.195, NG_TRIM, 12)
    for i in range(1, int(top/2.15)):
        cyl(x, -.101, i*2.15, .069, .067, NG_GREY, 12)
        box(x, -.049, i*2.15, .072, .127, .048, steel)


def ng_urn(x, y, z):
    for a, b, r, t in ((0,.076,.255,.257),(.076,.253,.163,.116),(.252,.465,.159,.436),
                       (.465,.517,.436,.442),(.517,.556,.452,.461)):
        rod((x,y,z+a), (x,y,z+b), r, "英才内装 · 大厅雅白石", 28, t)
    cyl(x, y, z+.551, .386, .012, soil)
    for j in range(17):
        a, h = j*2.4, ng_rng.uniform(.107,.231)
        p = (x+.187*cos(a),y+.187*sin(a),z+.557)
        q = (x+.348*cos(a),y+.348*sin(a),z+.557+h)
        rod(p,q,.043,"馆外 | 盆栽叶"+str(j%4),5,.003)


def ng_entry(x, west):
    # Three risers by the west door. Four and a broad landing opposite.
    w, steps, length = (4.462,3,1.152) if west else (6.606,4,1.457)
    z = .106+steps*.145
    y = -length-steps*.336
    for i in range(steps):
        box(x, y+.168+i*.336, .092, w, .344, .014+.145*(i+1), NG_BASE)
        box(x, y+.038+i*.336, .105+.145*(i+1), w-.018, .023, .002, NG_GREY)
    box(x, (-length+.08)/2, .079, w, length+.08, z-.079, NG_BASE)
    width = 2.854 if west else 3.135
    rim = "大厅 · 黑金花" if west else "英才内装 · 大厅雅白石"
    for k in (-1,1):
        box(x+k*(width+.221)/2, .082, z, .221, .339, 2.552, rim)
        ng_urn(x+k*(w/2-.53), -.697, z)
    box(x, .082, z+2.406, width, .339, .146, rim)
    for i in range(4):
        u = x+(i-1.5)*width/4
        box(u, .107, z+.012, width/4-.009, .019, 2.388, NG_GLASS)
        box(u, .092, z+1.052, width/4-.009, .006, .092, blue)
        for p in (z+.034, z+2.321):
            box(u, .098, p, .181, .048, .065, steel)
        v = u+(.5*width/4-.097)*(1 if i%2==0 else -1)
        cyl(v, .008, z+.654, .016, .884, steel, 12)
        for h in (.692, 1.488):
            rod((v,.009,z+h), (v,.127,z+h), .013, steel)
    frame(x, .086, z+2.554, width+.422, .609, .07, .161, rim)
    box(x, .121, z+2.552, width+.297, .59*.033, .59, NG_GLASS)
    box(x, 1.702, .056, w, 3.524, z-.056, "内厅 | 磨光花岗岩")
    box(x, 3.386, z, w, .114, 3.289, "窗内 · 灰白粉刷")
    for k in (-1,1):
        box(x+k*w/2, 1.811, z, .117, 3.264, 3.266, NG_IVORY)
        box(x+k*.473, 3.302, z, .938, .098, 2.25, "窗内 · 木饰面")
    box(x, 1.66, z+3.156, w, 3.511, .117, "窗内 · 顶棚")
    box(x, 1.719, z+3.129, 1.148, .619, .041, "门厅 · 天花")
    box(x+width/2+.439, -.012, z+1.61, .349, .028, .196, blue)
    depth = 1.698 if west else 2.291
    span = 5.857 if west else 7.208
    roof0 = 3.861 if west else 4.017
    box(x, -depth*.5, roof0, span, depth+.149, .407, NG_DARK)
    n = 9 if west else 11
    for j in range(n):
        box(x+span*((j+.5)/n-.5), -depth-.083, roof0-.009, span/n-.01, .029, .434, NG_CAP)
    for i in range(3):
        box(x+(i-1)*span*.281, -.933, roof0-.019, .28, .279, .027, "为学正门 · 檐底筒灯")
    if west:
        for j, ch in enumerate(NG_W_NAME):
            cx = x+(j-1)*1.13
            survey_caption(ch, T @ pose(cx,-depth-.009,roof0+1.058), .823, .926, blue, .068)
            for a in (-1,1):
                box(cx+.301*a, -depth+.048, roof0+.419, .024, .041, .998, NG_DARK)
                rod((cx+.301*a,-depth+.05,roof0+1.373), (cx+.301*a,-.294,roof0+.426), .016, NG_DARK, 8)

group("127 | 北门 · 至正楼与临街楼群")
T = W
# The concrete core stops behind the reveals. Leave the south entrance bays open.
box(89.27, 238.665, .03, 41.569, 10.944, 22.156, NG_IVORY)
box(93.129, 231.832, .035, 33.848, 3.657, 22.078, NG_IVORY)
box(72.583, 231.826, 3.833, 8.638, 3.621, 18.46, NG_IVORY)
T = W @ pose(0, 229.291)
ng_course(75.358, 78.087, .039, 4.598, [(76.61,1.834,.923,2.428,3,.653,True)], NG_IVORY)
# Open the entry back to the floor of the lobby. Rebuild this bay on its own.
def ng_door_wall(a, b, cx, w, top, west):
    for start, end in ((a, cx-w/2), (cx+w/2, b)):
        if end > start:
            box((start+end)/2, .181, .051, end-start, .362, top-.051, NG_IVORY)
            box((start+end)/2, -.008, .059, end-start, .019, 1.105, NG_GREY)
    box(cx, .181, 3.712 if west else 3.842, w, .362, top-(3.712 if west else 3.842), NG_IVORY)


ng_door_wall(NG_E0, 75.358, 71.822, 3.548, 4.637, False)
ng_entry(71.822, False)
for i in range(6):
    ng_course(NG_E0, 78.087, 4.637+i*2.955, 2.955,
              [(x,1.92,.555,1.371,3,0,False) for x in (69.765,73.061,76.356)], NG_IVORY, True)
    if i in (0, 1, 3, 5):
        ng_conditioner(73.911, -.271, 4.81+i*2.955)
ng_pipe(68.199,22.303)
# Four contiguous, shallow projections over the two lower storeys. Each
# central condenser shelf belongs to the windows immediately left and right.
for j in range(4):
    cx = 81.664+j*7.154
    for i in range(7):
        raised = i >= 2
        front = 228.598 if raised else 229.291
        T = W @ pose(0, front)
        z = 4.637+(i-1)*2.955 if i else .039
        h = 2.955 if i else 4.598
        sill, wh = (.619,1.414) if i else (.963,2.482)
        ng_course(cx-3.577, cx+3.577, z, h,
                  [(cx+k*1.776,2.256,sill,wh,3,.638 if not i else 0,not i) for k in (-1,1)],
                  NG_SILVER if raised else NG_IVORY, True)
        if raised:
            for k in (-1, 1):
                box(cx+k*3.503, .513, z, .147, 1.021, h, NG_IVORY)
                box(cx+k*3.496, -.048, z, .156, .112, h, NG_IVORY)
            if i==2:
                box(cx,.427,z-.137,7.154,1.049,.163,NG_GREY)
        if i:
            ng_pair(cx, z+.216)
    ng_pipe(cx+3.312,22.28)
T = W @ pose(0, 229.291)
for i in range(7):
    ng_course(106.703, NG_E1, .038+i*3.19, 3.19, [(108.827,1.578,1.01,1.178,2,0,False)], NG_IVORY, True)
for k, x in ((-1,NG_E0),(1,NG_E1)):
    T = W @ pose(x,236.987,0,k*pi/2)
    for j in range(7):
        ng_course(-7.696,7.696,.038+3.19*j,3.19,
                  [(a,1.251,.95,1.41,2,0,False) for a in (-2.65,2.65)] if k>0 else [], NG_IVORY, True)
T = W
ng_roof(NG_E0,NG_E1,228.543,244.698,22.309)
box(90.1, 238.948, 22.331, 29.164, 10.944, .644, NG_TOP)
ng_roof(75.51,104.687,233.463,244.42,22.975)
for x in (76.086,84.552,91.878,100.178):
    for y in (234.692,240.7):
        cyl(x, y, 22.975, .078, .372, NG_TRIM, 10)
        cyl(x, y, 23.329, .116, .073, NG_TRIM, 10)
box(107.621,237.901,22.314,2.498,3.548,2.041,NG_IVORY)
ng_roof(106.372,108.87,236.127,239.675,24.355)
rod((69.53,233.288,22.838),(106.161,233.288,22.838),.067,NG_TRIM)
for i in range(10):
    box(70.67+3.802*i,233.288,22.337,.182,.389,.467,NG_GREY)
east_obj = survey_batch(NG_EAST, NG_SOURCE, .003, True, W)
east_obj.name = east_obj.data.name = NG_EAST_KEY
east_obj["建筑"] = NG_E_NAME
east_obj["楼名依据"] = "西侧入口蓝字可读，东侧名称按两楼相对位置推定。原资料索引的东西标记有出入。"
east_obj["说明"] = "东翼 · 四列双机架。中间立面自三层挑出。门头以全景 02 为准。"

# Lower west wing. The entrance is in a short two-storey return by the arch.
T = W
box(33.16,241.199,.04,35.198,9.496,15.866,NG_IVORY)
T = W @ pose(0,235.962)
for j in range(10):
    x = 16.811+j*3.326
    for i in range(5):
        z = .051 if not i else 4.417+(i-1)*2.91
        if i<2 and j>=8:
            continue
        ng_course(x-1.663, x+1.663, z, 2.91 if i else 4.366,
                  [(x,2.807,.876 if i else .899,1.309 if i else 2.117,4,.527 if not i else 0,not i)],
                  NG_IVORY, True)
        if i and (i+j)%4!=0:
            ng_conditioner(x+(.521 if j%2 else -.655), -.253, z+.159)
    if j in (1,5,7):
        ng_pipe(x+1.565,15.854)
for i in range(3):
    ng_course(48.408,NG_W1,7.327+i*2.91,2.91,[(49.814,1.324,.832,1.412,2,0,False)],NG_SILVER,True)
for z in (3.735,7.254,16.043):
    box(33.197,-.136,z,36.181,.349,.109,NG_GREY)
T = W @ pose(0,232.236)
ng_door_wall(42.019,48.676,45.933,3.279,4.445,True)
ng_course(48.676,51.251,.038,4.407,[(49.939,1.814,1.026,1.96,3,.526,False)],NG_SILVER)
ng_course(42.019,51.251,4.445,2.883,[(43.284,1.789,.511,1.372,3,0,False),
          (45.863,2.107,.511,1.372,3,0,False),(49.13,2.448,.511,1.372,3,0,False)],NG_IVORY,True)
ng_entry(45.933, True)
# The oblique walk frames show the window directly beside the entrance.
# Remove only the separate glass booth in front of it, leaving the arch intact.
survey_remove(NG_GATE, W, lambda m,x,y,z,w,d,h: 49.41<x<52.84 and 228.1<y<232.017 and z<3.34)
box(43.839, -.041, 1.518, .438, .039, 1.422, "英才内装 · 大厅黄铜")
box(50.885, -.027, 3.068, .179, .054, .188, NG_TRIM)
rod((50.885,-.044,3.156), (50.331,-.947,3.156), .028, NG_TRIM)
box(50.331,-.947,3.146,.093,.108,.179,NG_GREY)
box(50.331,-.958,3.321,.182,.416,.138,NG_TRIM)
box(50.331,-.97,3.458,.202,.502,.033,NG_IVORY)
rod((50.331,-1.181,3.389), (50.331,-1.151,3.389), .051, NG_SEAL, 16)
# Paved lane runs along the back of the dining hall up to the stair landing.
box(34.194, -.096, -.042, 36.514, 7.985, .139, "路面 | 沥青")
for x in (20.11,26.355,32.6,38.845):
    for k in (-1,1):
        box(x+k*1.312, .791, .097, .069, 4.733, .003, "校道 · 旧白漆")
    box(x, -1.574, .097, 2.684, .067, .003, "校道 · 旧白漆")
for x in (42.179,51.132):
    box(x,2.138,.037,.263,4.035,7.291,NG_IVORY)
box(46.627,2.306,7.054,9.236,4.213,.298,NG_TOP)
for j in range(2):
    box(46.619,-.056,7.351+j*.32,9.176,.142,.141,NG_IVORY)
for i in range(8):
    box(42.168+i*1.267,-.025,7.351,.105,.143,.446,NG_IVORY)
for k, x in ((-1,NG_W0),(1,NG_W1)):
    T = W @ pose(x,241.219,0,k*pi/2)
    for i in range(5):
        ng_course(-5.257,5.257,.039+3.201*i,3.201,
                  [(v,1.19,1.083,1.416,2,0,False) for v in (-2.95,.052,3.124)] if k<0 else [], NG_IVORY, True)
T = W
ng_roof(NG_W0,NG_W1,235.947,246.481,16.057)
# The aerial shows seven open bays with concrete bearers and one central rail.
for i in range(8):
    x = 26.718+2.857*i
    for y in (236.256,241.302,246.183):
        box(x,y,16.073,.227,.229,1.786,NG_IVORY)
    box(x,241.234,17.697,.227,10.168,.294,NG_GREY)
for y in (236.256,241.302,246.183):
    box(36.712,y,17.664,20.224,.213,.269,NG_GREY)
box(20.858,241.224,16.063,11.551,10.487,1.49,NG_IVORY)
ng_roof(15.082,26.634,235.98,246.468,17.553)
west_obj = survey_batch(NG_WEST, NG_SOURCE, .003, True, W)
west_obj["建筑"] = NG_W_NAME
west_obj["屋顶净格数"] = 7
west_obj["入口依据"] = "探访镜头 72 到 127 帧，门内全景 02 和倾斜摄影 0808"

# North elevations start above the shop fascia, independent of the floors
# facing the campus. The two flanks of the gate have different setbacks.
for east, a, b, v in ((True,NG_E0,NG_E1,244.683),(False,NG_W0,NG_W1,246.476)):
    T = W @ pose(a+b,v,0,pi)
    if east:
        # Seen from the street, the small paired bays are to the right.
        for j in range(6):
            z = 4.707+j*2.934
            ng_course(b-7.427,b,z,2.934,[(b-1.824,1.441,.915,1.036,2,0,False),
                      (b-5.471,1.441,.915,1.036,2,0,False)], NG_SILVER, True)
            for i in range(10):
                x = a+(i+.5)*(b-a-7.427)/10
                half = (b-a-7.427)/20
                ng_course(x-half,x+half,z,2.934,
                          [(x,2.221 if j==5 else 1.929,.66,1.716 if j==5 else 1.364,3,0,False)],
                          NG_IVORY,True)
                if j==5:
                    box(x-half,-.243,z,.334,.508,2.931,NG_IVORY)
                if j in (1,2,3,4) and i in (1,3,5,7,9):
                    ng_pair(x-half,z+.176)
        box((a+b-7.427)/2,-.32,19.271,b-a-7.427,.717,.222,NG_GREY)
        box((a+b)/2,-.186,4.58,b-a,.458,.133,NG_GREY)
        ng_pipe(b-7.474,22.18)
    else:
        for j in range(4):
            z = 4.661+j*2.85
            ng_course(a,a+3.692,z,2.85,[(a+1.811,1.317,.689,1.511,2,0,False)],NG_SILVER,True)
            for i in range(9):
                w = (b-a-3.692)/9
                x = a+3.692+w*(i+.5)
                ng_course(x-w/2,x+w/2,z,2.85,[(x,2.79,.814,1.319,4,0,False)],NG_SILVER,True)
                if j and (i+j)%4:
                    ng_conditioner(x+.674,-.274,z+.138)
                if j>0:
                    box(x,-.173,z-.07,w,.432,.105,NG_GREY)
        ng_pipe(a+3.614,16.004)
    n = 12 if east else 10
    for i in range(n):
        width = (b-a)/n
        x = a+width*(i+.5)
        box(x,.123,.05,width,.284,.337,NG_GREY)
        box(x,.143,3.137,width,.344,1.548,NG_IVORY)
        box(x,.307,.371,width,.086,2.773,"窗内 · 窗间背板")
        ng_window(x,.393,width-.276,2.737,4,.633,False,.147)
        for k in (-1,1):
            box(x+k*(width-.139)*.5,.012,.064,.139,.542,3.176,NG_SILVER)
        box(x,-.23,3.152,width,.742,.114,NG_GREY)
        box(x,-.225,4.594,width,.642,.108,NG_GREY)
    box((a+b)/2,-.065,.033,b-a,.56,.103,NG_BASE)
    for x in (a+.13,b-.158):
        ng_pipe(x,15.917 if not east else 22.25)
    if not east:
        box(a+1.851,.015,.053,3.698,.573,4.72,NG_SILVER)
# Keep the original three documented sign panels and their UV orientation.
T = W @ pose(59.749,243.65,0,pi)
for x,y,z,w,h,mt in ((-12.617,-1.797,3.315,7.928,1.316,"adN"),
                     (-21.054,-1.797,3.306,8.859,1.333,"westN"),
                     (21.833,-3.56,3.287,10.63,1.372,"redN")):
    box(x,y+.057,z-.033,w+.064,.111,h+.066,NG_DARK)
    build([(x-w/2,y-.008,z),(x+w/2,y-.008,z),(x+w/2,y-.008,z+h),(x-w/2,y-.008,z+h)],
          [(0,1,2,3)], "校门 · "+mt, [(0,0),(1,0),(1,1),(0,1)])
    for j in range(5):
        box(x+(j-2)*w*.206,y+.464,z+.65,.063,.84,.095,NG_DARK)
for k in (-1,1):
    box(k*8.46,-2.411,.096,3.63,1.366,.457,"北门 · 深灰磨光板")
    box(k*8.46,-2.412,.549,3.72,1.471,.104,"石材 | 浅灰")
survey_batch(NG_SHOPS,NG_SOURCE,.003,True,W)
# Earlier landscaping ran straight across the four entrance steps.
for ob in s.objects:
    if not ob.name.startswith(("广场 · 修剪球木.", "广场 · 球冠.", "组团 · 灌木.")):
        continue
    x, y, z = (W.inverted() @ ob.matrix_world).translation
    if 69.43 < x < 77.37 and 225.98 < y < 227.21:
        dest = min((70.15,73.44,76.72),key=lambda v:abs(x-v))
        dx, dy = {70.15:(-2.882,.009),73.44:(3.712,.207),76.72:(1.852,.328)}[dest]
        ob.location += W.to_3x3() @ Vector((dx,dy,0))
T = W
