"""Ground-level corrections from the numbered campus and named interior panoramas.

Distances below are estimates in metres from repeated bays, known paving and door widths.
No panorama pixels are embedded in this scene.
"""
import math
from math import pi, cos, sin, sqrt, atan2
from random import Random

component("survey_detail")
PN_CHANGED = set()
PN_GRANITE = "园景实材 · 条石凿纹"
PN_LIGHT = "园景实材 · 浅色火烧板"
PN_IRON = "公寓 · 黑漆铁艺"
PN_INOX = "不锈钢 · 横向拉丝"
PN_DARK = "东区 · 灰黑铝板"
PN_SHADOW = "水园 · 风化石缝"
PN_TRIM = "工训 · 铝合金"
PN_GLASS = "为学 · 窗下磨砂玻璃"


def pn_attach(name, reference, *, ledger=None):
    """Append in object space so instancing, pivots and existing material overrides survive."""
    global T
    obj = s.objects[name]
    mesh = obj.data
    changes = PN_CHANGED if ledger is None else ledger
    assert mesh.users == 1 and verts and name not in changes, name
    xf = obj.matrix_world.inverted()
    bm = bmesh.new()
    bm.from_mesh(mesh)
    layer = bm.loops.layers.uv.active
    assert layer, name
    slots = {m.name: i for i, m in enumerate(mesh.materials)}
    for key in dict.fromkeys(ids):
        if key not in slots:
            slots[key] = len(mesh.materials)
            mesh.materials.append(bpy.data.materials[key])
    points = [bm.verts.new(xf @ Vector(p)) for p in verts]
    i = 0
    for indices, material in zip(faces, ids):
        face = bm.faces.new([points[j] for j in indices])
        face.material_index = slots[material]
        for loop in face.loops:
            loop[layer].uv = uvs[i]
            i += 1
    assert i == len(uvs)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj["全景复核" if ledger is None else "地面复核"] = reference
    obj["全景补面数" if ledger is None else "地面补面数"] = len(faces)
    changes.add(name)
    for buf in (verts, faces, ids, uvs):
        buf.clear()
    T = W


def pn_arbour():
    global T
    name = "乐水园 · 花架凿面条石、灯框和方亭木底"
    # The previous continuous jacket hid the coursing. Keep only the inner pier.
    survey_remove(name, W, lambda m,x,y,z,w,d,h: abs(h-2.575)<.002 and abs(z-1.4835)<.003)

    def centre(j):
        return Vector((222.43+j*3.136, 100.38+2.517*sin(j*.247), 0))

    rng = Random(1417)
    for j in range(12):
        a = centre(j)
        v = centre(min(j+1, 11))-centre(min(j, 10))
        base = W @ pose(a.x, a.y, 0, atan2(v.y, v.x))
        for side in (-1, 1):
            T = base @ pose(0, side*1.236)
            # Recessed bed joints, a dark damp foot, and split-face return blocks.
            box(0, 0, .208, .291, .291, 2.559, PN_SHADOW)
            box(0, 0, .216, .314, .314, .111, "园景实材 · 长廊勒脚")
            for n in range(16):
                z = .331 + n*.1525
                w = rng.uniform(.298, .307)
                matname = PN_LIGHT if rng.random() < .25 else PN_GRANITE
                if (n+j)%4:
                    box(0, 0, z, w, w, .147, matname)
                else:
                    split = rng.uniform(-.064, .061)
                    for lo, hi in ((-w/2, split-.0025), (split+.0025, w/2)):
                        box((lo+hi)/2, 0, z, hi-lo, w, .147, matname)
            box(0, 0, 2.768, .31, .31, .021, PN_GRANITE)
            if j < 11 and j not in (4, 9):
                T = base
                # Three bearing pads behind the front arris of each seated bay.
                for x in (.268, v.length/2, v.length-.268):
                    box(x, side*1.191, .218, .137, .331, .036, "园景实材 · 长廊勒脚")
                    box(x, side*1.191, .548, .125, .323, .022, PN_SHADOW)
    pn_attach(name, "乐水园 13—17。十二对柱按原花架轴线复核。条石层高、断面深浅和潮痕高度推定。")


def pn_reader(x, y):
    box(x, y, .073, .154, .792, .987, PN_INOX)
    box(x, y, 1.06, .168, .811, .044, PN_DARK)
    for side in (-1, 1):
        q = y+.399*side
        box(x, q, .128, .129, .014, .807, PN_DARK)
        box(x, q, .955, .117, .024, .092, "校门 · 蓝漆")
        box(x, q+.014*side, 1.009, .06, .005, .008, PN_GLASS)
        for dz in (.209, .247, .285):
            box(x, q+.01*side, dz, .085, .009, .008, PN_INOX)
    box(x, y, .066, .195, .843, .05, PN_DARK)


def pn_access():
    global T
    T = W @ pose(114.94, 178.33, 0, pi)
    for side in (-1,1):
        x = 2.406*side
        box(x,0,.05,.566,.587,2.866,"公寓 · 管理室")
        box(x,0,.059,.59,.61,.422,"公寓 · 勒脚")
        box(x,0,2.897,.617,.639,.105,"公寓 · 灰白水刷石")
        rod((x,-.17,2.535),(x,-.54,3.723),.019,PN_INOX,9)
        # Short return panels stop at the existing end walls.
        for z in (.48,.687,1.741,1.947):
            box(side*3.326,0,z,1.319,.058,.041,PN_IRON)
        box(side*3.326,0,.066,1.318,.24,.413,"公寓 · 勒脚")
        for j in range(8):
            u = side*(2.788+j*.158)
            box(u,0,.466,.024,.028,1.543,PN_IRON)
            rod((u,0,1.997),(u,0,2.116),.057,PN_IRON,4,.002)
        for z in (.216,.401,1.845,2.047):
            box(side*2.069,1.021,z,.065,2.094,.05,PN_IRON)
        for j in range(15):
            box(side*2.069,.063+.139*j,.22,.038,.025,1.903,PN_IRON)
        for z in (.358,1.76):
            cyl(side*2.094,.004,z,.048,.149,PN_IRON,10)
            box(side*2.104,0,z+.04,.108,.086,.069,PN_IRON)
        box(side*2.407,-.307,2.24,.521,.029,.34,PN_INOX)
    for i in range(4):
        pn_reader((i-1.5)*.936,1.214)
    # Folded awning at the attended end. Leave the centre of both streets free.
    box(-3.364,.887,2.394,1.403,2.35,.088,"宿舍门房 · 浅蓝彩钢")
    for i in range(10):
        box(-3.98+i*.137,.887,2.481,.029,2.35,.022,PN_TRIM)
    for q in (.16,1.79):
        rod((-2.705,q,2.375),(-3.907,q,1.914),.023,PN_INOX,8)
    pn_attach("二号管理站 · 门卫、铁门与廊下", "63、64。西支路原北口保留。补三号楼北侧门柱、扇门、四座读卡机和挑棚，遮挡段的门线与设备间距推定。")

    T = W @ pose(182.07,181.07)
    box(0,0,.058,1.354,1.426,.111,"公寓 · 勒脚")
    box(0,0,.169,1.292,1.363,.842,PN_INOX)
    for sign in (-1,1):
        box(.636*sign,0,1.01,.016,1.316,1.088,"外窗4")
        box(0,.662*sign,1.01,1.256,.014,1.088,"外窗4")
        for end in (-1,1):
            box(sign*.636,end*.659,1.008,.062,.062,1.125,PN_INOX)
        box(sign*.64,0,1.01,.04,.038,1.102,PN_INOX)
        box(0,sign*.666,1.01,.04,.038,1.102,PN_INOX)
        box(.643*sign,0,.99,.06,1.416,.036,PN_INOX)
    box(0,0,2.094,1.368,1.428,.225,PN_INOX)
    box(0,0,2.317,1.505,1.539,.069,PN_DARK)
    cyl(.33,.272,2.38,.093,.121,"校门 · 红色警示",12)
    T = W @ pose(182.18,177.954)
    box(0,0,.035,1.516,3.948,.248,"公寓 · 勒脚")
    box(0,0,.283,1.42,3.803,1.84,"馆内 | 浅绿门")
    box(0,0,2.122,1.531,3.93,.091,"厚德 · 银白金属")
    for i in range(4):
        cy = (i-1.5)*.933
        box(-.717,cy,.364,.018,.913,1.662,"馆内 | 浅绿门")
        box(-.739,cy+.326,1.003,.033,.027,.159,PN_DARK)
        for j in range(7):
            box(-.729,cy,1.677+.033*j,.015,.627,.015,PN_SHADOW)
    pn_attach("公寓北院 · 十、十一、十四、十五号楼院界", "65。西侧门旁金属值班亭和浅绿箱柜。体量和离路距离根据门柱与路缘估算。")


def pn_hall():
    global T
    # A lining from the multipurpose room protruded 15.5 mm through the lobby plaster.
    name = "文体馆一楼多功能厅 · 地面旋纹、吸声墙、格栅与双门"
    T = W @ pose(-183.05, 9.8, 0, pi) @ pose(9.14, 16.39, .504)
    foam = "多功能厅 · 暖砂吸声面"
    survey_remove(name, T, lambda m,x,y,z,w,d,h: m == foam and
                  ((abs(x+5.847)<.002 and abs(y+8.174)<.002) or (w>16 and abs(y+8.108)<.002)))
    box(0, -8.089, 2.396, 16.46, .258, 2.141, foam)
    box(-5.847, -8.149, 0, 4.875, .137, 2.402, foam)
    pn_attach(name, "体育馆一楼大厅、体育馆一楼大厅向左。吸声内衬收在帆船后墙内，避开两张挂画。")


def pn_haiyuan():
    global T
    name = "海苑 · 塔楼、陶板格栅、开孔立面与屋面机组"
    T = W @ pose(341.4, 206.9)
    tile = "海苑 · 米白面砖"
    # The window-depth pass already split the front into a ground-to-fourth-floor
    # panel and a perforated upper facade. Cut the panel only, keeping all returns.
    obj = s.objects[name]
    xf = T.inverted() @ obj.matrix_world
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    cut = []
    for f in bm.faces:
        if obj.data.materials[f.material_index].name != tile:
            continue
        co = [xf @ v.co for v in f.verts]
        if (all(abs(p.y-5.91)<.002 for p in co) and min(p.x for p in co)<-30.94 and
                max(p.x for p in co)>30.09 and min(p.z for p in co)<.08):
            cut.append(f)
    assert len(cut) == 1
    top = max((xf @ v.co).z for v in cut[0].verts)
    assert 14 < top < 14.2
    bmesh.ops.delete(bm, geom=cut, context="FACES")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    base = 9.358
    wall = "厚德实材 · 室内米白细涂料"
    trim = "文体馆内 · 深栗色窄门套"
    panel = "食堂实材 · 象牙米抛光砖"
    wood = "海苑 · 栗色木作"
    rug = "文体馆内 · 台阶红毯"

    def block(a, b, c, e, low, high, material):
        box((a+b)*.5, (c+e)*.5, low, b-a, e-c, high-low, material)

    # Retain the outside shell and the other storeys. Leave a throat on the west landing.
    for a,b,z,h in ((-30.95,30.1,.072,base-.025),(-30.95,30.1,base+3.23,top),
                    (-30.95,-22,base-.025,base+3.23),(-19.7,30.1,base-.025,base+3.23)):
        build([(a,5.91,z),(b,5.91,z),(b,5.91,h),(a,5.91,h)],[(0,1,2,3)],tile)
    block(-1.08,-1,8.9,17.97,base,base+3.23,wall)
    block(-22,-21.98,5.911,17.92,base,base+3.23,wall)
    block(-22,-1,17.92,18.07,base,base+3.23,wall)
    block(-19.7,-19.62,5.911,8.98,base,base+3.23,wall)
    T = T @ pose(0,0,base)
    block(-22,-1,5.91,17.92,-.025,0,panel)
    block(-22,-1,5.91,17.92,2.907,3.23,wall)
    block(-22,-19.7,5.91,6.103,2.404,2.91,wall)
    block(-21.977,-21.932,5.91,11.19,0,2.91,wall)
    block(-21.932,-1,8.91,11.19,2.818,2.907,wall)
    for c,e in ((8.911,9.152),(10.948,11.187)):
        block(-21.93,-1,c,e,2.69,2.82,wall)
        block(-21.93,-1,c+.016,e-.016,2.684,2.7,PN_TRIM)
    block(-21.45,-20.15,5.922,9.36,0,.006,rug)
    block(-21.45,-1.14,9.36,10.7,0,.006,rug)
    for y in (9.358,10.702):
        box(-11.295,y,.001,20.31,.009,.005,trim)

    def dado(a,b,y,facing):
        block(a,b,y-.06,y+.06,0,2.817,wall)
        box((a+b)/2,y+.069*facing,0,b-a,.023,.123,trim)
        box((a+b)/2,y+.068*facing,.124,b-a,.018,1.018,panel)
        for j in range(1,round((b-a)/.246)):
            box(a+.246*j,y+.079*facing,.125,.003,.004,1.014,"食堂 · 瓷砖分缝")
        box((a+b)/2,y+.073*facing,1.14,b-a,.03,.021,panel)

    dado(-19.7,-1,8.97,1)
    end = -21.978
    for j,x in enumerate((-19.03,-14.53,-10.03,-5.53)):
        dado(end,x-.615,11.13,-1)
        end = x+.615
        box(x,11.13,2.245,1.23,.12,.591,wall)
        for side in (-1,1):
            box(x+side*.592,11.123,0,.061,.181,2.253,trim)
            box(x+side*.63,11.049,0,.052,.035,2.286,wood)
        box(x,11.119,2.207,1.213,.187,.056,trim)
        box(x,11.046,2.25,1.316,.038,.054,wood)
        box(x,11.124,.01,1.115,.042,2.197,wood)
        box(x+.431,11.094,.934,.056,.033,.207,PN_INOX)
        rod((x+.429,11.074,1.046),(x+.429,11.015,1.046),.018,PN_INOX,10)
        rod((x+.429,11.015,1.046),(x+.31,11.015,1.046),.014,PN_INOX,10)
        block(x-2.20,x-2.08,11.19,17.92,0,2.91,wall)
    dado(end,-1,11.13,-1)
    for j in range(10):
        x = -20.87+j*2.075
        cyl(x,10.05,2.79,.105,.031,PN_TRIM,20)
        cyl(x,10.05,2.785,.082,.012,"文体馆 · 门厅冷白灯芯",20)
        if j%3 == 1:
            box(x+.526,10.05,2.801,.356,.351,.02,PN_TRIM)
            for n in range(9):
                box(x+.526,9.919+n*.033,2.795,.287,.018,.01,PN_DARK)
    pn_attach(name, "海苑食堂三楼 3。红毯、排门、瓷板墙裙、吊顶和筒灯据全景。按西梯平台接入，廊长和门数均推定。")

    T = W @ pose(341.4,206.9,base)
    for i in range(7):
        x = (i-3)*4.976
        for u in (-.86,.86):
            box(x+u,2.314,.001,.695,.112,.003,"校门 · 红色警示")
    pn_attach("海苑 · 3楼抛光砖、嵌机和柱缝", "海苑三楼 2。档口前短红地贴，字样不清，按档口节距定位。")


def pn_west():
    global T
    # Looking out from the gate. Keep the walk through the open leaf clear.
    T = W @ pose(-235.236,65.21,0,-pi/2)
    white = "校道 · 旧白漆"
    red = "校门 · 红色警示"
    for x, y, length in ((-3.46,3.46,4.36), (4.97,3.54,3.72)):
        for end in (-1,1):
            v = y+end*(length/2-.037)
            box(x,v,.065,.524,.126,.088,PN_DARK)
            box(x,v,.14,.072,.072,.718,white)
            box(x,v,.853,.091,.091,.021,white)
            box(x,v,.678,.078,.078,.062,"防撞条 | 蓝")
        for z in (.231,.731):
            box(x,y,z,.054,length,.055,white)
        n = round(length/.153)
        for i in range(1,n):
            box(x,y-length/2+i*length/n,.282,.02,.022,.454,white)
    for j in (-1,1):
        x = -1.839+j*.554
        cyl(x,3.477,.072,.164,.074,PN_DARK,20)
        cyl(x,3.477,.145,.071,.788,red,20)
        for n in range(3):
            cyl(x,3.477,.537+n*.132,.074,.056,white,20)
    pn_attach("西门 · 圆岗亭、拦车杆和黄黑防停车架", "1 号全景。门内两段低隔栏、橙红反光短柱，活动隔栏端点按岗亭估算。")

    T = W @ pose(-213.12,18.46)
    cyl(0,0,.044,.314,.121,"看台 · 深灰旧水泥",24)
    cyl(0,0,.154,.107,.462,red,20)
    for z,r,h in ((.15,.171,.065),(.369,.128,.035),(.596,.142,.059),(.653,.111,.048),(.701,.075,.041)):
        cyl(0,0,z,r,h,red,24)
    for i in range(8):
        cyl(.14*cos(i*pi/4),.14*sin(i*pi/4),.207,.013,.024,PN_INOX,6)
    for sign in (-1,1):
        rod((0,0,.489),(0,sign*.175,.489),.069,red,16)
        rod((0,sign*.175,.489),(0,sign*.216,.489),.081,PN_INOX,12)
        rod((0,sign*.216,.489),(0,sign*.234,.489),.041,red,6)
    pn_attach("文体馆 · 附属用房、广场嵌带、旗杆与校道","12、13。文体馆西侧路口绿地的红色地上栓，距路沿位置估算。")


def pn_service():
    global T
    # The east gable faces the road. Keep the openings on the north frontage as built.
    T = W @ pose(56.014,-56.758,0,pi/2)
    for side in (-1,1):
        x = side*1.593
        box(x,-.062,.128,2.738,.06,2.907,"底环 · 蓝灰旧漆")
        for h in (.15,1.774,2.978):
            box(x,-.111,h,2.744,.056,.06,PN_TRIM)
        for u in (x-1.345,x,x+1.345):
            box(u,-.106,.179,.041,.06,2.808,PN_TRIM)
        for v in (-.68,.68):
            box(x+v,-.105,.438,1.025,.022,.867,PN_DARK)
            for i in range(16):
                box(x+v,-.125,.444+i*.053,1.018,.044,.032,"底环 · 蓝灰旧漆")
        box(x,-.099,3.233,.266,.179,.124,PN_TRIM)
        box(x,-.193,3.243,.209,.02,.079,PN_GLASS)
    box(0,-.89,.018,7.342,1.739,.113,"沿墙场地 · 旧混凝土")
    for side in (-1,1):
        for j in range(3):
            u = side*3.284
            v = -.476-j*.527
            cyl(u,v,.131,.098,.046,PN_DARK,12)
            cyl(u,v,.173,.039,.711,"校门 · 红色警示",14)
            for z in (.385,.568,.746):
                cyl(u,v,z,.041,.076,"校道 · 旧白漆",14)
            cyl(u,v,.88,.045,.026,PN_INOX,12)
    pn_attach("南沿矮房 · 东院北跨", "44、100。巷口矮房蓝灰检修门、下段百叶和两排短桩。根据为学楼东南角、道路和楼间隙推定山墙位置。")

    T = W @ pose(1.859,-54.153,0,pi)
    shell = "旧空调外壳"
    for x in (-.45,.45):
        for u in (-.301,.301):
            box(x+u,-.28,.183,.043,.053,.174,PN_TRIM)
            box(x+u,-.269,.326,.044,.39,.038,PN_TRIM)
        box(x,-.276,.362,.835,.32,.532,shell)
        rod((x-.092,-.435,.623),(x-.092,-.454,.623),.212,PN_DARK,24)
        for i in range(-7,8):
            a = i*.026
            h = sqrt(.212**2-a*a)
            rod((x-.092+a,-.458,.623-h),(x-.092+a,-.458,.623+h),.005,shell,5)
            rod((x-.092-h,-.46,.623+a),(x-.092+h,-.46,.623+a),.004,shell,5)
        box(x+.299,-.44,.471,.184,.022,.333,shell)
        box(x+.284,-.455,.73,.136,.012,.036,"防撞条 | 蓝")
        rod((x+.391,-.208,.487),(x+.414,-.002,.761),.018,PN_TRIM,8)
    pn_attach("南沿矮房 · 东段灰顶","62-全景图。巷内低墙窗下并列两台室外机，位置按窗扇和门宽推定。")


def pn_bin():
    global T
    name = "醉花樱 · 050 和 063 树牌、双口分类箱"
    T = W @ pose(254.934,32.876,.085,-.721)
    survey_remove(name,T,lambda m,x,y,z,w,d,h: abs(x)<.51 and abs(y)<.24 and z>.86 and h<.08)
    # Two circular apertures cut right through the folded lid, with a dark recessed liner.
    for u in (-.247,.247):
        for i in range(32):
            pts = []
            for j in (i,i+1):
                a = pi/4+j*pi/16
                c,d = cos(a),sin(a)
                span = .2415/max(abs(c),abs(d))
                pts.extend([(u+c*r,d*r,z) for r,z in ((.071,.898),(.071,.927),
                            (span,.927),(span,.896))])
            build(pts,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],"醉花樱 · 仿铜铸铁")
        box(u,0,.674,.412,.38,.019,PN_DARK)
        for y in (-.188,.188):
            box(u,y,.698,.383,.012,.044,PN_DARK)
    pn_attach(name,"醉花樱 4。将分类箱顶面两块黑色圆片改成带回折边的真实投孔。")


def pn_verge():
    global T
    # Cohorts of stems with a shaded centre and folded outer leaves.
    rng = Random(70814)
    rand = rng.uniform
    T = W

    def shrub(x,y,h,r,z):
        for n in range(8):
            phi = 2.4*n
            stem = Vector((x+.073*cos(phi), y+.073*sin(phi), z-.052))
            top = Vector((x+.59*r*cos(phi), y+.59*r*sin(phi), z+h*rand(.68,.97)))
            rod(stem,top,.017,"蔷薇 · 老枝",5,.003)
            for j in range(12):
                a = phi+j*2.399
                p = stem.lerp(top,rand(.29,1.03))
                u = Vector((cos(a),sin(a),rand(-.22,.83)))*r*rand(.18,.45)
                tip = p+u
                matname = rng.choice(("蔷薇 · 阴叶","蔷薇 · 中叶","蔷薇 · 阴叶","蔷薇 · 向阳叶"))
                ortho = Vector((-u.y,u.x,0))*.315
                q = p.lerp(tip,.51)+Vector((0,0,.026))
                build([p,q-ortho,tip,q+ortho,q+Vector((0,0,.018))],
                      [(0,1,4),(1,2,4),(2,3,4),(3,0,4)],matname)
        # Small, separate crowns preserve glimpses through the planting.
        for j in range(4):
            a = j*2.4
            c = Vector((x+.38*r*cos(a),y+.38*r*sin(a),z+h*(.66 if j==3 else .5)))
            p = []
            for lat in (-1.31,-.6,.1,.8,1.43):
                for j in range(9):
                    t = j*2*pi/9
                    v = rand(.83,1.17)*r*.489*cos(lat)
                    p.append(c+Vector((v*cos(t),v*sin(t),.321*h*sin(lat))))
            fs = [(i*9+j,i*9+(j+1)%9,(i+1)*9+(j+1)%9,(i+1)*9+j)
                  for i in range(4) for j in range(9)]
            fs.extend([tuple(reversed(range(9))),tuple(range(36,45))])
            build(p,fs,"修剪叶丛 · "+str(rng.choice((0,1,2))))

    for j in range(46):
        if j in (8,9,15,16,17,18,36,37,38,39):
            continue
        t = (j+.33)/4.21
        x = 222.43+t*3.136
        y = 100.38+2.517*sin(t*.247)
        shrub(x,y+rand(2.21,2.69),rand(.82,1.79),rand(.68,.94),.078)
    # Keep sight lines across the openings and the branch paths.
    for a,b,c,e in ((212.2,87.9,212.5,96.1),(219.7,80.63,230,81.02),
                    (233.4,76.98,250.7,76.46),(223.94,85.5,231.96,89.37),
                    (268.91,102.17,277.8,103.8),(289.02,78.3,290.37,86.45)):
        n = round(math.hypot(c-a,e-b)/1.07)
        for j in range(n):
            x = a+(c-a)*j/n+rand(-.21,.21)
            y = b+(e-b)*j/n+rand(-.21,.21)
            # Check against the real brick network and water, not a rectangular exclusion.
            if any(pn_over(x+.91*cos(t*pi/4),y+.91*sin(t*pi/4),label)
                   for t in range(8) for label in ("乐水园 · 树荫红砖路及圆心拼花节点",
                                                   "乐水园 · 东西相连的池塘")):
                continue
            shrub(x,y,rand(.63,1.31),rand(.56,.84),.054)
    pn_attach("乐水园 · 花架南侧红花灌丛","乐水园 1、3—7、10—17、20—24。沿廊北面和园路增补常绿灌木，避让池面和支路。树种、密度推定。")
    # At the pebble walk, retain low foliage above the edging and a clear sitting side.
    for x,y in ((106.45,90),(108.64,90.37),(103.74,82.65),(104.35,82.35),
                (96.43,80.03),(98.78,53.44),(97.86,53.86),(96.73,54.04),
                (121.11,82.3),(122.07,82.14),(123.13,81.62),(124.2,81.79),
                (126.32,81.93),(127.27,82.12)):
        if all(not pn_over(x+.66*cos(t*pi/4),y+.66*sin(t*pi/4),label)
               for t in range(8) for label in ("卵石园路 · 绕树环道","红砖园路 · 竹林与多处分岔")):
            shrub(x,y,rand(.65,1.12),rand(.5,.68),.012)
    pn_attach("林下休憩 · 弧脚水磨石长凳","若水广场 3、4、8、10—13。保留弧脚和无靠背长凳，补路边与分岔处的灌丛。")


def pn_over(x,y,label):
    ob = s.objects[label]
    xf = ob.matrix_world.inverted() @ W
    return ob.ray_cast(xf @ Vector((x,y,.8)),xf.to_3x3() @ Vector((0,0,-1)),distance=.917)[0]


pn_arbour()
pn_access()
pn_hall()
pn_haiyuan()
pn_west()
pn_service()
pn_bin()
pn_verge()
