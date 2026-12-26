"""Stepped lecture room. Photo furniture and equipment, estimated floor and row count."""
group("243 | 厚德楼 · 长窗阶梯教室")
def hd_lecture_room(video):
    global T
    kind = "白板" if video else "投影"
    # Both rear windows align with the south ribbon. Mirror one room to
    # match the screen-side view and the door on the left in the 2022 tour.
    T = HD @ pose(15.42 if video else -60.90,21.40,0,0 if video else pi)
    T = T @ Matrix.Diagonal((1,-.861 if video else .861,1,1))
    z=HD_FLOORS[1]
    xmin,xmax=-38.14,-22.764
    box(xmin,5.372,z,.158,11.714,3.791,hd_paint)
    if video:
        # A second leaf is visible beside the window in the reverse photo.
        # The short landing to the stair lobby behind it is inferred.
        saved=T
        T=saved@pose(xmax,0,0,pi/2)
        hd_wall(-.485,11.229,0,z,3.791,[(.8-.58/.861,.8+.58/.861,.819,2.53)],hd_paint,.158)
        T=saved@pose(xmax,.8,0,-pi/2)@Matrix.Diagonal((1/.861,1,1,1))
        hd_class_door(0,0,z+.819,.035)
        box(0,.682,z,1.54,1.367,.819,hd_tile)
        for j in range(5):
            box(0,1.508+j*.285,z,1.54,.285,(5-j)*.1365,hd_tile)
        T=saved
    else:
        box(xmax,5.372,z,.158,11.714,3.791,hd_paint)
    windows=[(a,a+2.43,2.687,.556) for a in [-35.84,-32.66,-29.48,-26.30]]
    hd_wall(xmin,xmax,11.283,z,3.784,[(-37.835,-36.215,0,2.605)]+windows,hd_paint,.159)
    hd_pair_door(-37.025,11.283,z,opened=not video,into=-1)
    for a,b,lo,h in windows:
        hd_window(a,b,11.283,z+lo,h,4,"海苑 · 掩映玻璃",0,jade)
    # Skirting terminates at the jambs. It must never cross the doorway.
    hd_span(xmin+.079,xmax-.079,-.37,z,.04,.091,coal)
    for a,b in [(xmin+.079,-37.835),(-36.215,xmax-.079)]:
        hd_span(a,b,11.177,z,.032,.091,coal)
    box(-37.025,11.283,z+.0008,1.619,.165,.003,coal)
    for x in [-38.012,-22.89]:
        if x>-23 and video:continue
        box(x,5.422,z,.065,11.44,.092,coal)
    for i in range(3):
        x=-35.83+i*.093
        box(x,11.192,z+1.218,.088,.025,.088,hd_cream)
        for side in (-1,1):
            box(x+.016*side,11.177,z+1.236,.029,.008,.051,hd_enamel)
    if not video:
        # Limit the notice to the two lines legible in the photo.
        saved=T
        x=-35.742
        box(x,11.20,z+1.465,.336,.008,.103,hd_cream)
        ink="刀齿 · 朱红漆"
        hd_caption("禁止吸烟",saved@pose(x+.049,11.193,z+1.536),.214,.035,ink)
        hd_caption("NO SMOKING",saved@pose(x+.049,11.193,z+1.492),.206,.022,seal)
        T=saved
        for j in range(28):
            def rim(i):
                return (x-.112+.04*cos(tau*i/28),11.193,z+1.517+.04*sin(tau*i/28))
            rod(rim(j),rim(j+1),.0028,ink,5)
        rod((x-.142,11.193,z+1.51),(x-.084,11.193,z+1.51),.0045,seal,7)
        rod((x-.14,11.189,z+1.545),(x-.084,11.189,z+1.489),.0037,ink,6)

    # Repeated runs at both sides and a wider central bank. Separate blade legs,
    # shelf, fold-up seats, backrests and anchors. The two aisles remain clear.
    banks=[(.475,2.54),(3.43,7.50),(8.39,10.456)]
    for row in range(10):
        base=z+row*.091
        front=-35.448+row*1.097
        if row:
            box(front+.373,5.382,z,1.097,11.574,base-z,hd_tile)
            box(front-.171,5.382,base-.094,.03,11.574,.096,"门厅 · 浅带")
            for lo,hi in [(2.56,3.41),(7.52,8.37),(-.32,.451),(10.472,11.16)]:
                box(front-.136,(lo+hi)/2,base+.001,.035,hi-lo,.0025,alu)
        for a,b in banks:
            y=(a+b)/2
            count=6 if b-a>3 else 3
            w=(b-a)/count
            for i in range(0,count,2):
                span=min(2,count-i)*w
                dy=a+i*w+span*.5
                box(front,dy,base+.742,.407,span-.003,.033,hd_birch)
                box(front-.194,dy,base+.619,.031,span-.004,.133,hd_birch)
                box(front+.008,dy,base+.551,.365,span-.006,.029,hd_birch)
                box(front+.177,dy,base+.77,.021,span-.008,.009,"为学 · 榉木压边")
                box(front+.687,dy,base+.553,.034,span-.006,.232,hd_birch)
            for i in range(count+1):
                yy=a+i*w
                if i%2==0 or i==count:
                    box(front,yy,base+.011,.366,.057,.023,dark)
                    box(front+.024,yy,base+.032,.068,.041,.704,dark)
                    box(front+.566,yy,base+.011,.356,.047,.024,dark)
                    box(front+.647,yy,base+.029,.044,.038,.702,dark)
                    for off in [-.147,.147]:
                        cyl(front+off,yy,base+.032,.011,.008,steel,7)
                if i==count:continue
                sy=yy+w/2
                box(front+.608,sy,base+.34,.071,w-.079,.056,dark)
                box(front+.487,sy,base+.416,.316,w-.033,.043,hd_birch)
                rod((front+.637,sy-.18,base+.39),(front+.637,sy+.18,base+.39),.025,dark,8)
    box(-24.117,5.37,z,2.477,11.605,.819,hd_tile)
    hd_batch("厚德 · "+kind+"阶梯教室三块座区和抽屉长桌","实拍可见三块座区、双过道、连排木桌、书槽和黑钢脚。十排及每排席位为估计。",.006)

    # Side curtains are folded vertically. Their bottom hems follow the stepped floor.
    for j,x in enumerate([-37.81,-35.94,-33.14,-30.42,-27.71,-25.07,-23.33]):
        if video and j==1:x=-35.86
        width=([.48,3.19,.685,.83,.535,.75,.489] if video else [.49,.618,.713,.86,.527,.766,.54])[j]
        low=z+max(0,min(9,round((x+35.448)/1.097)))*.091+.035
        def pleat(i,t):
            r=i/32
            u=x+width*(r-.5)*(1+.16*t)
            v=-.288+.089*cos(r*tau*5+.13*t)+.018*sin(r*tau*9)
            return (u,v,low+(z+3.384-low)*t+.017*cos(5*r*tau)*(1-t))
        for i in range(32):
            build([pleat(i,0),pleat(i,1),pleat(i+1,1),pleat(i+1,0)],[(0,1,2,3)],"窗内 · 米色布帘")
    for dx in [-37.81,-34.81,-31.81,-28.81,-25.81,-23.11]:
        box(dx,-.623,z+1.242,.041,.079,2.397,jade)
    for j in range(17):
        u=-37.82+j*.9
        if j%2==0:
            box(u,-.644,z+1.361,.029,.054,.942,jade)
        if j>=7:
            cyl(u,-.112,z+.717,.016,1.395,steel,9)
    for h in [1.351,1.526,1.713,1.912,2.105]:
        rod((-31.51,-.112,z+h),(-22.972,-.112,z+h),.012 if h<2.10 else .028,steel)
    # Screen, projector, two ceiling cassettes and the 600 mm T-bar system.
    saved=T
    # Work in true metres for the desk, tiling and sliding panels.
    front=saved@pose(-38.061,-.375,z)@Matrix.Diagonal((1,1/.861,1,1))
    T=front
    width=11.58*.861
    hd_platform(width)
    hd_class_devices(width,False)
    T=front@pose(0,0,.235)@Matrix.Diagonal((1,1,.93,1))
    hd_lift_board(width,mirrored=video)
    if not video:
        # The pull-down screen masks only the left sliding pair. The right
        # pair remains usable during projection, as in the May 2023 photo.
        T=front
        y=width*.5-1.281
        box(.174,y,1.339,.019,2.52,1.943,seal)
        box(.185,y,1.37,.007,2.456,1.882,"白漆")
        box(.171,y,3.271,.098,2.622,.083,hd_cream)
        rod((.181,y-1.287,1.334),(.181,y+1.287,1.334),.018,hd_cream,10)
    T=saved
    for x,y in [(-33.823,2.42),(-33.823,8.37),(-26.626,5.315)]:
        box(x,y,z+3.506,1.029,1.023,.018,"门厅 · 浅带")
        box(x,y,z+3.49,.626,.615,.017,hd_legs)
        for side9 in [-1,1]:
            box(x+.409*side9,y,z+3.488,.069,.817,.019,dark)
            box(x,y+.41*side9,z+3.488,.72,.064,.019,dark)
        for k in range(21):
            box(x-.275+.0275*k,y,z+3.482,.011,.569,.009,alu)
    box(-30.441,5.386,z+3.518,15.3,11.576,.059,"窗内 · 顶棚")
    for i in range(26):box(-37.991+i*.6,5.39,z+3.513,.008,11.48,.006,hd_panel)
    for j in range(20):box(-30.428,-.38+j*.6,z+3.513,15.294,.008,.006,hd_panel)
    for i in [2,6,10,14,18,22]:
        x=-37.691+i*.6
        for j in [1,5,9,13,17]:
            y=-.08+j*.6
            if i==6 and j in (5,13) or i==18 and j==9:continue
            box(x,y,z+3.511,.591,.59,.016,hd_legs)
            box(x,y,z+3.505,.544,.544,.007,hd_tube)
            for k in range(7):
                box(x-.268+k*.0893,y,z+3.493,.009,.536,.013,alu)
            for k in range(4):
                box(x,y-.268+k*.1786,z+3.493,.536,.012,.013,alu)
    for j,x in enumerate([-35.8,-30.94,-26.04]):
        for k,y in enumerate([2.37,8.116]):
            hd_lamp(f"{kind}阶梯教室灯盘 {j}-{k}",x,y,z+3.37,3.74,2.27,29,71,(.887,.941,1))
    cyl(-33.08,5.48,z+3.151,.042,.384,dark,14)
    box(-33.08,5.48,z+3.08,.408,.522,.143,"白漆")
    rod((-33.272,5.317,z+3.156),(-33.34,5.317,z+3.156),.059,seal,16)
    for i in range(10):box(-33.288,5.46+.021*i,z+3.117,.014,.011,.072,dark)
    for y in [-.006]:
        box(-34.49,y,z+2.526,.229,.191,.394,seal)
        cyl(-34.49,y,z+2.917,.017,.606,steel)
    hd_batch("厚德 · "+kind+"阶梯教室格栅灯盘、讲台与窗帘","窗边照片对应横向护栏、帘褶、黑吊箱、投影机、方形灯栅及嵌入式空调。",.002)


hd_lecture_room(False)
hd_lecture_room(True)
T=HD
