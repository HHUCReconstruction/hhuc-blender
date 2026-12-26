"""Houde west annexe. The four event views from M112 supersede the blue-seat reference.
Coordinates run from the glazed entrance at -x to the screen at +x, looking left towards +y.
"""
hd_panelling="英才内装 · 胡桃木"
hd_desktop="馆内 | 蜂蜜色木皮"
hd_cover="厚德内装 · 印花椅套"
hd_chair="厚德内装 · 灰褐软垫"
hd_drape="厚德内装 · 褶帘"
hd_cover_edge="厚德内装 · 枣红滚绳"
mat(hd_cover,"ede9e5",.86)
mat(hd_chair,"78625b",.817)
mat(hd_drape,"89603c",.83)
mat(hd_cover_edge,"87393a",.71)


def hd_auditorium_floor(level):
    global T
    z=HD_FLOORS[level]
    top=z+3.596
    T=HD_OVAL
    # Match the tile course to the aisle in the rotated building, not the campus grid.
    poly([hd_oval(j,-.012) for j in range(60)],z-.014,.014,hd_tile)
    box(5.197,0,z+.0005,1.048,1.257,.003,"门厅 · 门毡")
    # Rear vestibule. An inner window beside the two doors is visible from the stage.
    for sign in (-1,1):
        line9((-9.07,4.10*sign),hd_oval(22*sign,-.33),.148,z,3.625,hd_panelling)
    for lo,hi in ((-4.12,-3.72),(-2.34,-2.15),(-.12,.022),(2.406,4.12)):
        box(-9.07,(lo+hi)*.5,z,.18,hi-lo,3.63,hd_panelling)
    for lo,hi in ((-3.72,-2.34),(.022,2.406)):
        mid=(lo+hi)/2
        box(-9.07,mid,z+2.394,.181,hi-lo,1.236,hd_panelling)
        box(-9.07,mid,z+2.298,.24,hi-lo+.081,.096,hd_paint)
        for y in (lo,hi):box(-9.07,y,z,.25,.082,2.347,hd_paint)
        for y in (lo+.075,hi-.075):
            box(-8.526,y,z+.012,1.027 if lo>0 else .624,.049,2.279,hd_wood)
            cyl(-8.112 if lo>0 else -8.31,y+(.049 if y<mid else -.049),z+.831,.013,.341,steel,10)
        box(-8.975,mid,z+2.513,.015,.338,.127,"门厅 · 蓝条")
        box(-8.965,mid,z+2.559,.006,.205,.027,hd_tube)
    for bottom,h in ((0,.913),(2.701,.93)):
        box(-9.07,-1.135,z+bottom,.18,2.037,h,hd_paint)
    for y in (-2.154,-1.475,-.795,-.116):
        box(-9.07,y,z+.91,.095,.043,1.79,dark)
    for h in (.91,2.676):
        box(-9.07,-1.134,z+h,.115,2.088,.052,dark)
    T=HD_OVAL@pose(-9.07,-1.135,z,pi/2)
    plane(0,0,.939,2.036,1.752,hd_clear)
    T=HD_OVAL
    hd_lamp(f"椭圆门廊 {level+1}",-10.482,1.514,(4.292 if not level else 8.698)-.214,1.684,1.106,37,64)
    for dx in (-10.39,-9.758):
        cyl(dx,1.52,(4.32 if not level else 8.657)-.012,.093,.014,hd_tube,14)


for hd_level in range(2):
    hd_auditorium_floor(hd_level)
hd_rear=hd_batch("厚德 · 椭圆厅双入口、连廊与抛光地砖","内窗与侧门按舞台回拍。连廊入口保留通道，门洞具体位置推定。",.0015)
hd_rear_xf=HD_OVAL.inverted()@hd_rear.matrix_world
for hd_face in hd_rear.data.polygons:
    if hd_face.normal.z>.99 and hd_face.area>100:
        for li,vi in zip(hd_face.loop_indices,hd_face.vertices):
            p9=hd_rear_xf@hd_rear.data.vertices[vi].co
            hd_rear.data.uv_layers.active.data[li].uv=(p9.x,p9.y)


def hd_curtain(x,y,z,span,sign):
    # Dense twin folds on a straight track in front of the existing curtain wall.
    pts=[]; strips=[]
    for j in range(49):
        u=j/48
        for h in (0.,.21,.785,1.):
            su=sin(12*pi*u+.22*h)
            pts.append((x+span*(u-.5)*(.94+.06*(1-h)),y+sign*(.058*su+.014*sin(24*pi*u)+.017*h*h),
                        z+.052+3.089*h+.009*su*(1-h)))
        if j:
            for k in range(3):
                a=4*j+k
                loop=(a-4,a,a+1,a-3)
                strips.append(loop if sign>0 else loop[::-1])
    build(pts,strips,hd_drape)


def hd_auditorium_windows(z):
    # The continuous outer glass is in hd_oval. Leave glazing open at eye level.
    for sign in (-1,1):
        for j in range(7,23):
            p,q=hd_oval(j*sign,-.147),hd_oval((j+1)*sign,-.147)
            line9(p,q,.087,z,.064,dark)
            line9(p,q,.074,z+2.275,.063,dark)
            line9(p,q,.227,z+3.135,.441,hd_paint)
            x,y=p
            box(x,y,z,.052,.083,3.21,dark)
        for x in (-6.76,-2.589,2.589,6.76):
            y=sign*(8.136*sqrt(1-((abs(x)+.52)/12.37)**2)-.947)
            box(x,y+sign*.35,z,1.019,.812,3.594,hd_panelling)
            for k in range(13):
                box(x+(k-6)*.079,y-sign*.061,z,.074,.014,3.544,hd_panelling)
            box(x,y-sign*.086,z+1.004,.151,.046,1.684,dark)
            box(x,y-sign*.116,z+1.034,.078,.022,1.624,hd_tube)
        for a,b in ((-6.235,-3.114),(-2.064,2.064),(3.114,6.235)):
            y=sign*(8.136*sqrt(1-(max(abs(a),abs(b))/12.37)**2)-.77)
            box((a+b)/2,y,z+3.096,b-a,.264,.439,hd_paint)
            for edge in (a+.314,b-.314):hd_curtain(edge,y,z,.675,sign)
            for x in (a,b):
                yy=sign*(8.136*sqrt(1-(x/12.37)**2)-.12)
                line9((x,y),(x,yy),.045,z,3.211,hd_panelling)


def hd_stage_and_lights(level,room):
    global T
    T=HD_OVAL@pose(0,0,4.02*level)
    z=HD_FLOORS[0]
    # Short, stepped platform and two different lecterns, with the right-hand door.
    poly([(6.06,-4.459),(9.62,-3.691),(9.62,3.691),(6.06,4.459)],z,.299,hd_paint)
    poly([(6.036,-4.47),(9.635,-3.702),(9.635,3.702),(6.036,4.47)],z+.299,.034,hd_birch)
    box(5.889,0,z,.303,1.76,.152,hd_birch)
    box(9.466,0,z,.18,7.625,3.683,hd_paint)
    for sign in (-1,1):
        box(9.338,sign*3.071,z+.333,.101,1.897,3.197,hd_panelling)
        for j in range(33):
            box(9.271,sign*3.07,z+.373+j*.095,.04,1.88,.087,"窗内 · 木饰面")
        box(9.147,sign*4.059,z,.416,.48,3.627,hd_paint)
        line9((9.161,4.126*sign),(7.262,5.437*sign),.16,z,3.559,hd_panelling)
        if sign==1:
            line9((7.262,5.437),(6.635,6.22),.167,z,3.559,hd_panelling)
        else:
            for x in (5.935,7.345):box(x,-5.523,z,.102,.224,2.476,hd_paint)
            box(6.64,-5.523,z+2.42,1.521,.221,1.138,hd_paint)
            for x in (6.313,6.967):
                box(x,-5.54,z,.638,.066,2.411,"窗内 · 灰白粉刷")
                box(x,-5.5,z+1.19,.08,.02,.622,hd_glass)
        box(5.267,4.945*sign,z+2.623,.453,.691,.467,seal)
        for y in (4.706,5.184):
            rod((5.27,sign*y,z+3.065),(5.27,sign*y,z+3.567),.015,dark,8)
    box(9.197,0,z+.952,.103,4.164,2.379,seal)
    box(9.137,0,z+1.003,.019,4.059,2.283,"白漆")
    box(9.099,0,z+3.331,.123,4.321,.086,alu)
    box(6.732,2.905,z+.333,.541,.803,1.044,hd_panelling)
    box(6.72,2.905,z+1.375,.652,.903,.053,hd_desktop)
    box(6.851,.594,z+.333,.666,1.802,.829,hd_panelling)
    box(6.83,.594,z+1.162,.738,1.92,.049,hd_desktop)
    box(6.921,.632,z+1.214,.048,.621,.359,seal)
    # Transverse ceiling rafts with dark reveals, recessed spots and air grilles.
    poly([hd_oval(j,-.032) for j in range(60)],z+3.566,.081,slate)
    for j in range(13):
        x=-8.307+1.431*j
        half=8.136*sqrt(1-((abs(x)+.683)/12.37)**2)-.238
        box(x,0,z+3.448,1.306,2*half,.121,hd_ceiling)
        for y in (-5.67,-3.46,-1.202,1.202,3.46,5.67):
            if abs(y)>half-.12:continue
            box(x-.137,y,z+3.436,.177,.177,.012,metal)
            cyl(x-.137,y,z+3.429,.062,.008,hd_tube,16)
        for y in (-2.436,2.436):
            box(x+.691,y,z+3.504,.083,1.193,.043,dark)
            for k in range(12):
                box(x+.691,y+(k-5.5)*.093,z+3.49,.085,.014,.018,alu)
    for j,x in enumerate((-6.4,-2.28,2.03,6.423)):
        for k in (-1,1):
            hd_lamp(f"{room}灯格 {j+1}-{k}",x,k*2.154,3.973,3.31,2.31,50 if j<3 else 77,76 if j<3 else 108,(.946,.966,1))
    hd_lamp(f"{room}台口 1",8.512,0,4.014,1.16,4.48,60,99)
    hd_auditorium_windows(z)
    hd_batch(f"厚德 · {room}木饰面、窗帘、舞台与条形吊顶",
             "一楼据四张活动实拍，两层同布局。外侧为分段落地玻璃，舞台后保留实体背板。",.0018)


def hd_seat(x,y,z,fabric):
    for j in range(14):
        a=-1+2*j/14
        b=-1+2*(j+1)/14
        def side(v,high,front):
            return (x-.207-.091*high+.044*v*v+.075*front,y+v*(.236-.011*high),
                    z+.432+high*(.598-.012*v**2-.045*v**8))
        for f,m in [(0,hd_shell),(1,fabric)]:
            pts=[side(a,0,f),side(b,0,f),side(b,1,f),side(a,1,f)]
            build(pts,[(0,1,2,3) if f else (3,2,1,0)],m)
        build([side(a,1,0),side(a,1,1),side(b,1,1),side(b,1,0)],[(0,1,2,3)],fabric)
    for v in [-1,1]:
        build([side(v,0,0),side(v,1,0),side(v,1,1),side(v,0,1)],[(0,1,2,3)],fabric)
    # Soft slipcover follows the curved top. Map the printed side once per seat.
    def cloth(u,t,f):
        a,b,c=side(u,.636+.364*t,f)
        return (a+(1 if f else -1)*(.009+.0032*cos(4.6*pi*u)*(1-t))+.003*t,
                b+.004*u,c+.006+.004*cos(3*pi*u)*(1-t)+.003*sin(y*38))
    for j in range(14):
        a,b=j/7-1,(j+1)/7-1
        for f in (0,1):
            for t0,t1 in ((0,.48),(.48,1)):
                pts=[cloth(a,t0,f),cloth(b,t0,f),cloth(b,t1,f),cloth(a,t1,f)]
                uv=[(.5+u*.475,.25+.47*t if f else .018+.154*t)
                    for u,t in ((a,t0),(b,t0),(b,t1),(a,t1))]
                loop=(0,1,2,3) if f else (3,2,1,0)
                build(pts,[loop],hd_cover,[uv[i] for i in loop])
        build([cloth(a,1,0),cloth(a,1,1),cloth(b,1,1),cloth(b,1,0)],[(0,1,2,3)],hd_cover,
              [(.09+.8*(a+1)/2,.81),(.09+.8*(a+1)/2,.984),(.09+.8*(b+1)/2,.984),(.09+.8*(b+1)/2,.81)])
        rod(cloth(a,.989,0),cloth(b,.989,0),.0027,hd_cover_edge,5)
    for u in (-1,1):
        build([cloth(u,0,0),cloth(u,1,0),cloth(u,1,1),cloth(u,0,1)],[(0,1,2,3) if u==1 else (3,2,1,0)],hd_cover,
              [(.01,.1),(.01,.9),(.085,.9),(.085,.1)])
        rod(cloth(u,.02,0),cloth(u,.992,0),.003,hd_cover_edge,6)

    # Upholstered lip wraps down to the dark under-seat pan.
    rings=[]
    for w,l,h in [(.213,.209,.375),(.226,.226,.396),(.228,.227,.438),(.214,.213,.466),(.173,.171,.477)]:
        ring=[]
        for j in range(20):
            a=tau*j/20
            ring.append((x+.028+l*copysign(abs(cos(a))**.39,cos(a)),
                         y+w*copysign(abs(sin(a))**.39,sin(a)),z+h))
        rings.append(ring)
    for low,high in zip(rings,rings[1:]):
        for j in range(20):
            build([low[j-1],low[j],high[j],high[j-1]],[(0,1,2,3)],fabric)
    build(rings[-1],[tuple(range(20))],fabric)
    box(x+.021,y,z+.334,.434,.424,.055,hd_shell)
    box(x-.034,y,z,.235,.271,.035,dark)
    box(x-.049,y,z+.034,.095,.099,.312,dark)
    for v in [-1,1]:
        box(x-.067,y+v*.244,z+.316,.135,.042,.306,hd_shell)
        box(x-.013,y+v*.244,z+.607,.402,.048,.048,hd_wood)


def hd_auditorium_seating(level,room):
    global T
    T=HD_OVAL@pose(0,0,HD_FLOORS[level])
    count=0
    for j in range(12):
        x=-6.613+j*.986
        total=6 if j in (0,1,11) else 7
        width=.562*total+.056
        for hand in (-1,1):
            for k in range(total):
                hd_seat(x,hand*(.938+.562*k),0,hd_chair)
                count+=1
            # Two uninterrupted rows of writing surfaces and a 1.26 m centre aisle.
            u=hand*(.629+width/2)
            front=j==11
            depth=.533 if front else .344
            cx=x+(.59 if front else .442)
            box(cx,u,.735,depth,width,.036,hd_desktop)
            box(cx+depth*.5-.013,u,.08 if front else .316,.034,width,.655 if front else .417,hd_panelling)
            for sign in (-1,1):
                box(cx,u+sign*(width/2-.015),0,depth-.014,.03,.74,hd_panelling)
            for k in range(1,total):
                y=hand*(.657+.562*k)
                box(cx+.054,y,.012,.128,.038,.715,dark)
            if front:
                box(cx+.193,u,.004,.087,width,.084,hd_paint)
                box(cx+.273,u,.194,.024,.381,.131,dark)
            else:
                box(cx-.026,u,.55,.251,width-.028,.017,hd_desktop)
    seats=hd_batch(f"厚德 · {room}白椅套、翻座与连排书桌","棕木书桌中央断开，白色椅套印官方校名与校徽，排数和座位数为估计。")
    seats["估排座数"]=count


for hd_level,hd_room in enumerate(("M112","二层报告厅")):
    hd_stage_and_lights(hd_level,hd_room)
    hd_auditorium_seating(hd_level,hd_room)
T=HD
