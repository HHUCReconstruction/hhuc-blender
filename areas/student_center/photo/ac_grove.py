"""Panoramas 31–32: a marked asphalt approach between two planted verges."""
import random
group("94 | 大学生活动中心 · 东门、蓝屋顶与舞台塔")
T = W
AC_LANE = "全景 31、32 和航拍。林荫路与正门对齐，路宽、灯石椅间距、树根位置为推定。"
ac_rng = random.Random(32048)
# Do not move a tree independently of its companion crown.
for ob in list(s.objects):
    if not ob.name.startswith(("图书馆树群 · ", "组团 · 灌木")):
        continue
    x, y, z = inv @ ob.matrix_world.translation
    if not (23.5 < x < 58.5 and 135.02 < y < 142.09):
        continue
    if ob.name.startswith("组团"):
        u, v = (26.5+(y-135.25)*1.29, 134.40) if y < 138 else (26.18+(y-140.9)*1.29, 142.76)
    elif abs(x-27.77) < .22:
        u, v = x+4.312, y-2.485
    elif abs(x-45.14) < .23:
        u, v = 44.708, 142.93
    elif abs(x-51.08) < .14 and y > 141:
        u, v = x+1.752, y+1.125
    elif abs(x-51.24) < .10 and y < 138:
        u, v = 50.927, 134.31
    elif abs(x-54.36) < .08:
        u, v = x+1.93, y+2.14
    elif abs(x-54.49) < .04:
        u, v = 56.26, 134.16
    else:
        continue
    ob.location += W.to_3x3() @ Vector((u-x, v-y, 0))
# The old continuous kerb cut across the access road.
survey_remove("活动中心 · 林荫路、门前网格线与长廊下的排水井", W,
              lambda m,x,y,z,w,d,h: abs(x-22.333)<.05 and d > 22 and w < .3)
for a, b in ((125.25,135.6), (141.62,148.434)):
    box(22.333, (a+b)/2, .084, .156, b-a, .124, curb)
box(41.3675, 138.61, -.018, 34.375, 6.02, .12, asph)
# Match both road levels at the two short transitions.
for x1, x2, z1, z2 in ((23.552,24.18,.104,.102), (58.555,58.784,.102,.063)):
    build([(x1,135.6,z1),(x2,135.6,z2),(x2,141.62,z2),(x1,141.62,z1)],[(0,1,2,3)],asph)
for k in (-1, 1):
    for i in range(36):
        box(22.853+i, 138.61+k*3.079, .069, .996, .148, .184, "英才 · 旧花岗岩边石")
    box(40.394, 138.61+k*2.795, .1026, 35.308, .088, .002, "校道 · 旧黄漆")
for i in range(6):
    a = 22.773+i*5.873
    for k in (-1, 1):
        line9((a,138.61+k*2.794),(a+5.873,138.61-k*2.794),.091,.1031+.0004*k,.002,"校道 · 旧黄漆")
for i, ch in enumerate("禁止停车"):
    xf = W @ pose(23.67+2.932*i,138.61,.1065,pi/2) @ Matrix.Rotation(-pi/2,4,"X")
    survey_caption(ch, xf, .482, .604, "校道 · 旧黄漆", .002)
# Shallow seated cast-iron cover, including annular bedding and recessed handles.
cyl(33.45, 138.18, .098, .369, .006, dark, 48)
cyl(33.45, 138.18, .104, .334, .002, "校道 · 铸铁", 48)
for r in (.303, .252, .11):
    ring9(33.45, 138.18, .106, r, .003, "英才 · 旧铸铁", 40)
for side_ac in (-1,1):
    box(33.45+side_ac*.202, 138.18, .106, .029, .079, .002, seal)
survey_batch("活动中心 · 林荫路沥青、黄网格与嵌平检修井", AC_LANE)
for k, stations in ((-1, (24.1,34.68,43.34,52.13)), (1, (26.66,38.43,48.17,54.63))):
    for x in stations:
        T = W @ pose(x, 138.61+k*3.56, 0, pi if k < 0 else 0)
        box(0, 0, .458, 1.796, .419, .071, "西园 · 砂面石凳")
        for a in (-.622, .622):
            box(a, .015, .087, .089, .274, .376, curb)
            rod((a,.164,.303),(a,.248,.876),.027,slate,10)
            rod((a,.193,.53),(a,-.158,.441),.018,slate,8)
        T = T @ pose(0,.216,.658) @ Matrix.Rotation(-.117,4,"X")
        box(0, 0, 0, 1.796, .063, .302, "西园 · 砂面石凳")
        for a in (-.622, .622):
            rod((a,-.042,.152),(a,.047,.152),.014,steel,8)
    for x in ((28.78, 41.92, 54.81) if k < 0 else (24.57,36.71,50.25)):
        T = W @ pose(x, 138.61+k*3.84, 0, pi if k < 0 else 0)
        cyl(0, 0, .091, .104, .181, slate)
        cyl(0, 0, .255, .056, 3.77, slate, 12)
        rod((0,0,3.939),(0,-.413,4.349),.05,slate,10)
        box(0,-.624,4.303,.28,.667,.111,slate)
        box(0,-.632,4.282,.244,.601,.024,"馆外 | 路灯灯罩")
        survey_light("礼堂林荫路 · 步道灯", T, (0,-.62,4.264), 0, 37, .56, (1,.814,.59))
T = W
survey_batch("活动中心 · 双侧石椅、斜臂路灯和金属支座", AC_LANE, .006)
# The fan palms are confined to the raised northern verge. No extra avenue row.
ac_state = random.getstate()
random.seed(1032)
R, choice = random.uniform, random.choice
component("palm")
palm_origin = W
for x, y, h, size in ((27.87,144.2,3.41,.84), (33.49,144.13,4.16,.96), (35.26,145.38,3.11,.69),
                      (39.79,144.51,3.92,.91), (46.98,144.86,3.08,.78)):
    palm(x,y,h,size)
random.setstate(ac_state)
T = W
for k in (-1,1):
    for i in range(390 if k == 1 else 154):
        x = ac_rng.uniform(22.92,56.76)
        ac_offset = ac_rng.uniform(3.28,5.43)
        if ac_offset < 4.02 and any(abs(x-u) < 1 for u in ((26.66,38.43,48.17,54.63) if k == 1 else (24.1,34.68,43.34,52.13))):
            continue
        y = 138.61+k*ac_offset
        for j in range(17):
            a = j*2.397+ac_rng.random()*.38
            r = ac_rng.uniform(.094,.269)
            z = ac_rng.uniform(.139,.333)
            leaf = "林下麦冬"+str(ac_rng.randrange(7))
            pts = []
            for t in (0, .33, .67, 1):
                rad = .014 + r*t**1.49
                for tt in (-1, 1):
                    b = tt*.013*(1-.94*t**3)
                    pts.append((x+rad*cos(a)+b*sin(a),y+rad*sin(a)-b*cos(a),.083+z*sin(2.34*t)))
            build(pts,[(0,1,3,2),(2,3,5,4),(4,5,7,6)],leaf)
for j in range(256):
    x = ac_rng.uniform(22.93,57.8)
    y = 138.61+ac_rng.choice((-1,1))*(2.964-1.09*ac_rng.random()**4)
    a = ac_rng.random()*tau
    r = ac_rng.uniform(.023,.075)
    build([(x+r*cos(a+t),y+r*sin(a+t),.106+(.012 if t==0 else 0))
           for t in (0,1.08,2.98,4.92)],[(0,1,2,3)],"校道 · 散落叶 "+str(j%5))
survey_batch("活动中心 · 北侧棕榈林下麦冬及路边落叶", AC_LANE)
