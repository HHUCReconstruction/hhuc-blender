"""Weixue rear lane: gabled workshops, recessed colonnade and utility doors.

The roof runs use the surveyed aerial footprints. Bay counts, unseen backs,
downpipes and cable sag are estimates from the two opposing street views.
"""
SR_HOUSE = "为学楼南巷两向近照、P1032244、正射屋顶轮廓。门窗开间、屋后遮挡面和雨篷残段长度推定。"
SR_ROLL = "沿墙矮房 · 卷帘门"
SR_WHITE = "园林 · 西园小屋 · 灰白墙"
SR_RUST = "花廊 · 锈铁"
SR_TIN = "沿墙矮房 · 灰色压型板"
SR_TILE = "西园小屋 · 褐红瓦"
SR_WALK = "工训 · 旧混凝土"
SR_SILL = .182


def sr_gate(mid,w,kind):
    base = SR_SILL
    if kind=="roll":
        # Folded lips catch a thin highlight below each recessed joint.
        count = 33
        pitch = (2.92-base)/count
        box(mid,.142,base,w,.037,2.92-base,SR_IRON)
        for j in range(count):
            z = base+pitch*j
            section = [(.104,.002),(.078,.011),(.076,.023),(.089,pitch-.007),(.108,pitch)]
            points = [(x,y,z+h) for x in (mid-w/2,mid+w/2) for y,h in section]
            build(points,[(k,k+5,k+6,k+1) for k in range(4)],SR_ROLL)
        for side in (-1,1):
            x = mid+side*(w/2-.036)
            box(x,.087,base,.075,.135,2.74,SR_TIN)
            box(x,.016,base,.085,.012,2.74,SR_AL)
            for z in (.32,1.28,2.57):
                rod((x,.015,z),(x,.003,z),.01,SR_RUST,7)
        box(mid,.072,base,w,.088,.061,SR_TIN)
        box(mid,.016,base+.075,.153,.036,.038,SR_IRON)
        box(mid,.088,2.872,w,.114,.049,SR_TIN)
        return
    colour = "英才内装 · 科协铁门蓝漆" if kind=="blue" else "花圃 · 旧白漆"
    top = 2.43 if kind=="blue" else 2.55
    n = 1 if kind=="blue" else 2
    for j in range(n):
        width = w/n
        u = mid+(j-(n-1)/2)*width
        box(u,.119,base,width-.012,.066,top-base,colour)
        for sign in (-1,1):
            box(u+sign*(width/2-.025),.078,base,.042,.028,top-base,colour)
        for z in (base+.004,top-.062):
            box(u,.076,z,width,.029,.058,colour)
        for z in (.407,1.37,2.29):
            cyl(u+(-1 if j==0 else 1)*(width/2-.012),.048,z,.015,.108,SR_IRON,9)
        box(u,.08,base+.008,width-.078,.014,.084,SR_DAMP)
    box(mid,.153,base,w,.023,top-base,SR_IRON)
    latch = mid if n==2 else mid+w/2-.134
    box(latch,.047,1.174,.31,.03,.07,SR_IRON)
    box(latch,.017,1.115,.046,.038,.082,SR_RUST)
    cyl(latch,-.014,1.102,.02,.076,SR_INOX,9)
    for side in (-1,1):
        box(mid+side*(w/2-.023),.1,base,.054,.149,top-base,SR_TIN)
    if n==2:
        band(mid,.141,top,w,3.105-top,4,SR_RUST,"花廊 · 雾面玻璃",0,.068,.042)


def sr_bars(x,width):
    for j in range(12):
        u = x+(j-5.5)*(width-.064)/11
        rod((u,.023,1.034),(u,.023,2.626),.008,SR_IRON,6)
    for h in (1.114,1.789,2.559):
        box(x,.027,h,width,.022,.024,SR_TIN)


def sr_awning(x,w,missing=False):
    span = 1.14
    for u in [x-w/2+.055,x+w/2-.055]:
        for a,b in [((u,0,3.46),(u,-span,3.206)),((u,0,2.805),(u,-span,3.206)),
                    ((u,0,3.448),(u,0,2.796))]:
            rod(a,b,.022,SR_TIN,5)
        for z in (2.79,3.401):
            box(u,-.018,z,.109,.035,.112,SR_RUST)
    for y in (-span,-.54):
        box(x,y,3.42+y*.223,w,.036,.041,SR_TIN)
    if missing:
        return
    n = round(w/.086)
    for j in range(2*n):
        a,b = x-w/2+.5*j*w/n,x-w/2+.5*(j+1)*w/n
        h,k = 3.49+.025*(j%2),3.49+.025*((j+1)%2)
        build([(a,-1.24,h-.277),(b,-1.24,k-.277),(b,.017,k),(a,.017,h)],
              [(0,1,2,3),(3,2,1,0)],"花廊 · 波纹棚")
    box(x,-1.237,3.171,w,.024,.059,SR_TIN)


def sr_roof(width,depth,h,red):
    global T
    base = T
    rise = .476 if red else .296
    angle = atan2(rise,depth/2)
    length = hypot(depth/2,rise)
    tile = SR_TILE if red else SR_TIN
    for sign in (-1,1):
        x = width*sign/2
        tri = [(x,0,h-.044),(x,depth/2,h+rise),(x,depth,h-.044)]
        build(tri,[(0,1,2) if sign<0 else (2,1,0)],SR_PLASTER)
        T = base @ pose(0,depth/2,h+rise) @ Matrix.Rotation(-angle*sign,4,"X")
        box(0,sign*(length+.24)/2,-.092,width+.041,length+.24,.092,tile)
        n = round(width/(.174 if red else .24))
        for j in range(n):
            u = width*((j+.5)/n-.5)
            rod((u,0,0),(u,sign*(length+.24),0),.035 if red else .016,tile,7)
        for j in range(1,round(length/.32)+1):
            box(0,sign*.32*j,-.003,width+.023,.028,.014,tile)
        box(0,sign*(length+.235),-.109,width+.045,.058,.127,tile)
        T = base
    rod((-width/2,depth/2,h+rise+.025),(width/2,depth/2,h+rise+.025),.076,tile,10)


def sr_cable(a,b,z,sag,y):
    for i in range(16):
        def point(k):
            t = k/16
            return (a+(b-a)*t,y,z-4*sag*t*(1-t))
        rod(point(i),point(i+1),.009,SR_IRON,5)


def sr_shop(tag,a,b,south,north,h,kinds,roof,porch=0,join=False):
    global T
    label = "南沿矮房 · "+tag
    width = b-a
    depth = north-south
    T = W@pose((a+b)/2,north,0,pi)
    outer = T
    count = len(kinds)
    bay = width/count
    wall = SR_PLASTER if roof=="red" else SR_WHITE
    box(0,depth-.103,-.094,width,.206,h+.094,wall)
    box(0,depth/2,.021,width,depth,.151,SR_WALK)
    box(0,depth/2,h-.185,width,depth,.129,SR_DAMP)
    for sign in (-1,1):
        box((width/2-.099)*sign,(depth+porch)/2,-.085,.198,depth-porch,h+.085,wall)
    if roof=="flat":
        box(0,depth/2,h-.162,width+.07,depth+.16,.188,SR_CEMENT)
        box(0,depth/2,h+.025,width,depth,.02,"公寓 · 旧防水")
        box(0,0,h-.63,width,.22,.81,SR_PLASTER)
        box(0,0,h+.17,width+.07,.291,.051,SR_DAMP)
        for side in (-1,1):
            box(side*(width/2-.078),depth/2,h,.156,depth,.178,SR_PLASTER)
    else:
        sr_roof(width,depth,h,roof=="red")
    # Lintel and square posts flush with the front, windows well behind.
    if porch:
        box(0,porch/2,3.24,width,porch+.17,.176,SR_WHITE)
        for j in range(count+1):
            x = (j-count/2)*(width-.263)/count
            box(x,.063,.146,.26,.256,3.15,SR_WHITE)
            box(x,.063,.135,.27,.266,.37,SR_DAMP)
            box(x,-.079,3.08,.156,.05,.071,SR_TIN)
            for dx in (-.044,.044):
                rod((x+dx,-.094,3.114),(x+dx,-.173,3.114),.024,SR_TRIM,9)
            if j<count:
                for k in range(2):
                    sr_cable(x,x+(width-.263)/count,3.117,.14+.037*sin(j*6.3+2*k),-.13-k*.029)
    T = outer@pose(0,porch,0)
    for j,kind in enumerate(kinds):
        x = (j-(count-1)/2)*bay
        l,r = x-bay/2,x+bay/2
        if kind=="window":
            w = min(1.49,bay-.58)
            sr_bay(l,r,-.071,h,w,1.035,2.61,wall,"花廊 · 雾面玻璃",3,.745)
            sr_bars(x,w)
            box(x,-.004,.069,bay,.019,.291,SR_DAMP)
        else:
            w = {"blue":1.043,"pair":1.763,"roll":bay-.674}[kind]
            top = {"blue":2.43,"pair":3.105,"roll":2.92}[kind]
            sr_panel(l,x-w/2,-.081,h,wall)
            sr_panel(x+w/2,r,-.081,h,wall)
            sr_panel(x-w/2,x+w/2,top,h,wall)
            sr_gate(x,w,kind)
            for side in (-1,1):
                box(x+side*(w+bay)/4,-.008,.069,(bay-w)/2,.019,.214,SR_DAMP)
        if not porch and kind!="window":
            sr_awning(x,bay-.098,kind=="pair" and j%3==1)
    for x in (-width/2+.309,width/2-.309):
        sr_pipe(x,3.249 if porch else h-.093,-.082)
    if porch:
        x = -.5*width+.682
        box(x,-.133,1.03,.37,.217,.613,SR_TIN)
        box(x,-.251,1.047,.324,.029,.569,"花圃 · 旧白漆")
        box(x+.096,-.271,1.28,.02,.025,.092,SR_IRON)
        for j in (-1,1):
            cyl(x+j*.096,-.12,.179,.014,.865,SR_TIN,7)
    T = outer
    # The apron abuts the facade and drains into the lane, with local ramps.
    reach = -51.04-north
    box(0,(porch-reach)/2,.041,width,porch+reach,.139,SR_WALK)
    rng = Random(round(width*100))
    for j in range(count):
        x = bay*(j-(count-1)/2)
        box(x,-reach+.036,.073,bay-.006,.084,.111,SR_CEMENT)
        box(x-bay/2+.01,-reach*.5,.176,.011,reach,.006,SR_DAMP)
        if kinds[j]=="roll":
            w = bay*.43
            pts = [(x-w,-reach-.324,.078),(x+w,-reach-.324,.078),
                   (x+w,-reach+.009,.185),(x-w,-reach+.009,.185)]
            build(pts,[(0,1,2,3)],SR_WALK)
        else:
            for i in range(rng.randint(3,10)):
                u = x+rng.uniform(-bay*.47,bay*.47)
                sr_tuft(u,-reach-.036,.074,rng.uniform(.061,.21),rng)
        for i in range(10):
            u = x+rng.uniform(-bay*.43,bay*.43)
            v = rng.uniform(-reach+.11,porch-.11)
            garden_leaf((u,v,.183),(rng.uniform(-.096,.095),.042,.004),.019,
                        "西园 · 枯叶 "+str(rng.randrange(5)),.058)
    if not join:
        sr_finish(label,label,SR_HOUSE,.0017)


sr_shop("蓝棚东侧小房",-55.48,-49.766,-62.326,-52.317,3.421,("pair","window"),"flat")
sr_shop("西段浅灰平顶",-36.572,-27.316,-60.395,-52.073,3.899,
        ("window","blue","window","blue"),"flat",1.324,True)
sr_shop("西段浅灰平顶",-27.308,-18.248,-60.395,-52.073,3.899,
        ("pair","pair","window"),"flat")
sr_shop("中段红色坡顶",-18.185,-3.535,-60.788,-52.287,3.871,
        ("roll","roll","roll","roll"),"red")
sr_shop("东段灰顶",-3.429,10.676,-60.534,-54.153,3.652,
        ("window","pair","window","pair"),"grey")
sr_shop("东头转角",11.41,16.942,-60.282,-53.355,3.745,("pair","window"),"red")
