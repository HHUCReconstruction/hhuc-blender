"""学海路。E17、23、24、01，以若水路两侧开口和北二门柱为控制点。
路宽、树距、研究生楼东西偏移为影像估计。坐标为校园局部米。
"""
from math import sin, cos, pi, hypot
from random import Random

component("survey_detail")

XH_LANE = "学海路 · 卓越楼至北二门水泥板路"
XH_TRIM = "学海路 · 侧石、井盖、减速带与灯杆"
XH_WASH = "学海路 · 行道树白灰与林缘落叶"
XH_DORM = "公寓区 · 楼间横道、草坪晾晒架、路沿和铺装"
XH_SEA = "海苑 · 石材台阶前场、折线嵌带与圆形树池"
XH_HALL = "研究生楼 · 分段塔身、退台、玻璃挑篷和屋顶阵列"
XH_OLD = "工训 · 保留北侧校道、南通道、边墙和路灯"
XH_NARROW = "乐水园 · 树荫红砖路及圆心拼花节点"
XH_BEDS = "水园 · 小径两侧麦冬和草尖"
XH_WEST = "水园 · 曲线步道 12"
XH_EAST = "海苑 · 滨水红砖道和花田外圈浅石路"
XH_POND = "水园 · 曲线步道 21"
XH_REAR = "厚德楼 · 两侧道路、园路斜线与花池"
XH_EDIT = (XH_REAR, XH_DORM, XH_SEA, XH_HALL, XH_OLD, XH_NARROW, XH_WEST, XH_EAST, XH_POND)
XH_TRACE = "全景 01、17、23、24、86、87、96，DJI_0056、P1046061、P1046209 和校友提供的两张林荫道路照片。"
XH_CONCRETE = "若水路 · 风化混凝土"
XH_EDGE = "校道 · 路缘石"
XH_SEAM = "若水路 · 嵌缝沥青"
XH_GRASS = "草地 | 冷季草"
# South service bend, Ruoshui opening, residence frontage, gate approach.
# Northwards y, west edge, east edge, finished road level.
XH_PROFILE = (
    (-11.8, 304.89, 308.52, .107), (-9.6, 303.62, 309.32, .135),
    (-7.975, 302.12, 309.24, .142), (-.565, 301.50, 308.56, .142),
    (12., 301.16, 308.16, .143), (43., 300.90, 307.90, .149),
    (54., 300.86, 307.86, .149), (67., 300.86, 307.86, .149),
    (74., 300.96, 307.96, .149), (95., 301.45, 308.45, .150),
    (112., 302.16, 309.16, .154), (125., 302.59, 309.59, .153),
    (148., 302.64, 309.64, .150), (178., 302.64, 309.64, .149),
    (193., 302.64, 309.35, .143), (212., 302.74, 309.51, .141),
    (220., 302.92, 309.66, .140), (230., 303.10, 309.69, .137),
    (233., 303.61, 310.01, .135), (236., 304.86, 310.98, .133),
    (238.341, 305.47, 311.31, .131),
)
# The openings in the kerb follow the actual lateral paths. The western
# courtyard gates sit on the cross streets, not on a through sidewalk.
XH_GAPS = {
    -1: [(-11.8,-7.9), (111.6,114.85), (122.18,124.78), (132.24,134.22),
         (147.00,151.93), (163.69,165.71), (181.12,186.04), (198.11,200.15), (211.3,238.35)],
    1: [(-8.04,-.51), (110.73,112.95), (151.34,153.65), (180.15,238.35)],
}


def xh_at(y):
    for a, b in zip(XH_PROFILE, XH_PROFILE[1:]):
        if y <= b[0]:
            t = max(0., (y-a[0])/(b[0]-a[0]))
            return tuple(u+t*(v-u) for u,v in zip(a[1:], b[1:]))
    return XH_PROFILE[-1][1:]


def xh_clear():
    # E01 looks down the open lane between the end walls. Preserve all
    # fifteen bays, the stepped wing, both entrances and the roof as one unit.
    ob = s.objects[XH_HALL]
    ob.location += W.to_3x3() @ Vector((-5.21, 0, 0))
    ob["学海路配准西移米"] = 5.21
    ob["配准依据"] = "E01、86、87。东墙与海苑之间原仅约 2.6 米，按门内车道和楼间距推定西移。"
    survey_remove(XH_DORM, W, lambda m,x,y,z,w,d,h:
                  (m=="路面 | 沥青" and abs(x-304.297)<.01 and d>95) or
                  (m=="石材 | 青灰" and 301.7<x<307 and w<.16 and d>20) or
                  (m=="广场砖2" and x>298 and 108<y<123) or
                  (abs(x-304.306)<.1 and w<.8 and 130<y<216))
    # The original canteen forecourt filled the entire road with a single
    # long rectangular pad and a second set of bars through the pavement.
    survey_remove(XH_SEA, W, lambda m,x,y,z,w,d,h:
                  (abs(x-305.875)<.01 and d>85) or
                  (abs(x-303.81)<.03 and 182<y<212 and w<1.4))
    survey_remove(XH_REAR,W,lambda m,x,y,z,w,d,h:
                  (m=="铺地 | 刷面" and abs(w-108.7)<.02 and abs(y+4.27)<.02) or
                  (m=="标线" and -8<y<0 and h<.02))
    survey_remove(XH_OLD, W, lambda m,x,y,z,w,d,h:
                  -11.80<y<16 and x>304.3 and m in ("铺地 | 刷面","石材 | 青灰"))
    survey_remove(XH_NARROW,W,lambda m,x,y,z,w,d,h: 301.8<x<308 and 63<y<123)
    # Keep the three small red-brick approaches, removing only their tails.
    for name,hand in ((XH_WEST,-1),(XH_EAST,1),(XH_POND,1)):
        def intrudes(m,x,y,z,w,d,h):
            if not (298<x<314 and 100<y<160):
                return False
            edge = xh_at(y)[int(hand>0)]
            return (x-edge)*hand < -.14
        ob = survey_remove(name,W,intrudes)
        xf = W.inverted() @ ob.matrix_world
        local = xf.inverted()
        # Bisect the terminal bricks on the same line as the stone edge.
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        y0 = 152.56 if name==XH_POND else 112.46
        edge = xh_at(y0)[int(hand>0)]
        slope = xh_at(y0+1)[int(hand>0)]-edge
        subset = [v for v in bm.verts if abs((xf@v.co).y-y0)<3.9 and abs((xf@v.co).x-edge)<3.9]
        es = {e for v in subset for e in v.link_edges}
        fs = {f for v in subset for f in v.link_faces}
        bmesh.ops.bisect_plane(bm,geom=subset+list(es)+list(fs),dist=.00002,
            plane_co=local@Vector((edge,y0,0)),
            plane_no=xf.to_3x3().transposed()@Vector((hand,-hand*slope,0)),clear_inner=True)
        for v in bm.verts:
            p = xf @ v.co
            if abs(p.y-y0)<3.9 and abs(p.x-edge)<1.:
                xx = xh_at(p.y)[int(hand>0)]
                t = max(0.,min(1.,(p.x-xx)*hand/.53))
                p.x = xx+hand*max(0.,(p.x-xx)*hand)
                p.z -= (1-t)*.009
                v.co = local@p
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
    patch = s.objects[XH_BEDS]
    mat = W.inverted() @ patch.matrix_world
    local = mat.inverted()
    rng = Random(2417)
    for v in patch.data.vertices:
        x,y,z = mat @ v.co
        if not (299.5<x<311.2 and 64<y<181):
            continue
        l,r,h = xh_at(y)
        if not l-.4<x<r+.4:
            continue
        sign = -1 if x < (l+r)/2 else 1
        if y<72:
            y = 72+rng.random()*5
        for a,b in XH_GAPS[sign]:
            if a-.42<y<b+.42:
                y = a-rng.uniform(.49,1.2)
        edge = xh_at(y)[int(sign>0)]
        v.co = local @ Vector((edge+sign*rng.uniform(.33,1.03),y,h+rng.uniform(-.034,.008)))
    patch.data.update()


def xh_quad(points,material):
    a,b,c,d = points
    if (b[0]-a[0])*(c[1]-a[1]) < (b[1]-a[1])*(c[0]-a[0]):
        points = points[::-1]
    build(points,[(0,1,2),(0,2,3)],material)


def xh_strip(a,b,wide,mat):
    dx,dy = b[0]-a[0],b[1]-a[1]
    f = wide/(2*hypot(dx,dy))
    v = (-dy*f,dx*f,0.)
    def offset(p,t):
        return tuple(q+t*w for q,w in zip(p,v))
    xh_quad([offset(a,-1),offset(b,-1),offset(b,1),offset(a,1)],mat)


def xh_corner(sign,end,radius,stop):
    # Fit the four returns to the skew of the existing 12.98 m cross street.
    # The road, verge and arc share every station at their joint.
    l,r,h = xh_at(67 if end>0 else 54)
    edge = r if sign>0 else l
    def cut(x):
        return 63.-.0165*(x-159)+end*6.49
    cy = 70.35 if end>0 else 51.0
    def toe(x):
        return (x,cut(x),.149)
    xh_quad([toe((l+r)/2),toe(edge),(edge,cy,h),((l+r)/2,cy,h)],XH_CONCRETE)
    ring = []
    for j in range(17):
        a = j*pi/32
        x = edge+sign*radius*(1-cos(a))
        y = cut(x)+end*radius*(1-sin(a))
        ring.append((x,y))
    for (x,y),(u,v) in zip(ring,ring[1:]):
        p,q = toe(x),toe(u)
        if abs(v-q[1])<1e-6:
            verts0 = [p,q,(x,y,h)]
            build(verts0,[(0,1,2) if sign*end>0 else (0,2,1)],XH_CONCRETE)
        else:
            xh_quad([p,q,(u,v,h),(x,y,h)],XH_CONCRETE)
        xh_quad([(x,y,.213),(u,v,.213),(u,cy,.213),(x,cy,.213)],XH_GRASS)
        dx,dy = u-x,v-y
        length = hypot(dx,dy)
        ox,oy = dy*.064/length,-dx*.064/length
        poly([(x-ox,y-oy),(u-ox,v-oy),(u+ox,v+oy),(x+ox,y+oy)],.108,.122,XH_EDGE)
    ya = ring[0][1]
    box(edge+sign*.066,(ya+cy)/2,.032,.132,abs(cy-ya),.199,XH_EDGE)
    u = ring[-1][0]
    xh_quad([(u,cut(u),.213),(stop,cut(stop),.177),(stop,cy,.177),(u,cy,.213)],XH_GRASS)

    poly([(u,cut(u)),(stop,cut(stop)),(stop,cut(stop)+end*.124),(u,cut(u)+end*.124)],.075,.152,XH_EDGE)


def xh_road():
    rng = Random(170123)
    # No sidewalk. Grade the ground down from the back of the narrow kerbs.
    for sg,end,rad,stop in [(-1,1,2.68,297.32),(1,1,2.10,310.15),
                            (-1,-1,2.81,297.83),(1,-1,1.50,309.45)]:
        xh_corner(sg,end,rad,stop)
    for low,high in [(-11.8,51.),(70.35,238.341)]:
        breaks = {low,high}
        breaks.update(y for y,*_ in XH_PROFILE if low<y<high)
        breaks.update(y for gaps in XH_GAPS.values() for pair in gaps for y in pair if low<y<high)
        joints = []
        t = low+3.23
        while t<high-.55:
            joints.append(t)
            breaks.add(t)
            t += rng.uniform(4.52,5.14)
        cuts = sorted(breaks)
        for a,b in zip(cuts,cuts[1:]):
            l,r,h = xh_at(a)
            u,v,k = xh_at(b)
            xh_quad([(l,a,h),(r,a,h),(v,b,k),(u,b,k)],XH_CONCRETE)
            xh_strip(((l+r)/2,a,h+.0018),((u+v)/2,b,k+.0018),.016,XH_SEAM)
            if a in joints:
                xh_strip((l,a,h+.0012),(r,a,h+.0012),rng.uniform(.006,.011),XH_SEAM)
            for sign,x,y in [(-1,l,u),(1,r,v)]:
                mid = (a+b)*.5
                if any(p<mid<q for p,q in XH_GAPS[sign]):
                    continue
                # Taper the grass into the existing terrain. The residence
                # wall immediately to the west limits the width of this strip.
                w = 1.22 if sign<0 and 125<mid<211 else 1.71
                ground = .074 if mid>115 else (.092 if mid>67 else -.022)
                xh_quad([(x+sign*.115,a,h+.061),(y+sign*.115,b,k+.061),
                         (y+sign*w,b,ground),(x+sign*w,a,ground)],XH_GRASS)
        # Stone joints independent of the slab layout, with real openings
        # for the side gates, canteen entrance and garden paths.
        for sign in (-1,1):
            intervals = [low]+[y for pair in XH_GAPS[sign] for y in pair if low<y<high]+[high]
            for a,b in zip(intervals,intervals[1:]):
                if any(p<(a+b)/2<q for p,q in XH_GAPS[sign]):
                    continue
                n = max(1,round((b-a)/.91))
                for j in range(n):
                    p,q = a+(b-a)*j/n+.002, a+(b-a)*(j+1)/n-.002
                    xx,yy = [xh_at(t)[int(sign>0)] for t in (p,q)]
                    poly([(xx,p),(yy,q),(yy+sign*.13,q),(xx+sign*.13,p)],
                         -.049,xh_at((p+q)/2)[2]+.135,XH_EDGE)
    # Blend the three western dorm accesses into the carriageway. All
    # lateral road surfaces are cut off at its edge.
    for a,b,tail,z,mat in [
        (122.216,124.738,301.52,.109,"广场 · 烧面石"),
        (147.101,151.831,301.50,.109,"路面 | 沥青"),
        (181.216,185.946,301.50,.109,"路面 | 沥青"),
        (132.285,134.175,301.76,.108,"广场 · 烧面石"),
        (163.755,165.645,301.91,.108,"广场 · 烧面石"),
        (198.185,200.075,302.09,.108,"广场 · 烧面石")]:
        l,_,za = xh_at(a)
        u,_,zb = xh_at(b)
        xh_quad([(tail,a,z+.001),(l,a,za),(u,b,zb),(tail,b,z+.001)],mat)
    # Extend the road across the previous gap in the turf.
    # Meet the actual rear lane opposite the forecourt of Zhuoyue.
    xh_quad([(xh_at(-7.975)[1],-7.975,.142),(316.25,-7.975,.062),
             (316.25,-.565,.062),(xh_at(-.565)[1],-.565,.142)],XH_CONCRETE)
    for y in [-7.975,-.565]:
        a = xh_at(y)[1]
        for i in range(7):
            x = a+(316.25-a)*(i+.5)/7
            box(x,y+(.074 if y> -3 else -.074),-.019,(316.25-a)/7-.005,.145,
                .24-.080*(i+.5)/7,XH_EDGE)
    # P1046209: yellow hatching faces the Zhuoyue steps. Leave the square
    # forecourt pavers outside the road and both end streets unobstructed.
    xh_quad([(316.25,-7.975,.062),(424.95,-7.975,.062),
             (424.95,-.565,.062),(316.25,-.565,.062)],XH_CONCRETE)
    xh_strip((316.25,-4.27,.0638),(424.95,-4.27,.0638),.014,XH_SEAM)
    for x in np.arange(316.25,424.,4.84):
        xh_strip((x,-7.975,.0633),(x,-.565,.0633),.009,XH_SEAM)
    yellow = "校道 · 旧黄漆"
    for y in (-7.45,-1.09):
        xh_strip((351.34,y,.065),(410.80,y,.065),.091,yellow)
    for k in range(10):
        a,b = 351.34+5.946*k,351.34+5.946*(k+1)
        xh_strip((a,-7.45,.0645),(b,-1.09,.0645),.074,yellow)
        xh_strip((a,-1.09,.0655),(b,-7.45,.0655),.074,yellow)
    for y,intervals in [(-.565,[(316.25,322.45),(328.10,377.86),(382.08,417.57)]),
                        (-7.975,[(316.25,344.53),(351.03,358.36),(403.62,411.05)])]:
        for a,b in intervals:
            n = round((b-a)/.93)
            for i in range(n):
                box(a+(i+.5)*(b-a)/n,y+(.067 if y>-3 else -.067),
                    -.055,(b-a)/n-.004,.134,.201,XH_EDGE)
    # The building corner opens into planted ground in E01. Turn the low
    # kerb into the gate approach and keep the original cycle shelter clear.
    for sign,ys in [(1,[229.1,230,233,236,238.341]),(-1,[230.,233,236,237.03])]:
        for a,b in zip(ys,ys[1:]):
            i = int(sign>0)
            x,y = xh_at(a)[i],xh_at(b)[i]
            poly([(x,a),(y,b),(y+sign*.125,b),(x+sign*.125,a)],.063,.138,XH_EDGE)
            width = 1.72 if sign>0 else .72
            xh_quad([(x+sign*.112,a,.184),(y+sign*.112,b,.184),
                     (y+sign*width,b,.124),(x+sign*width,a,.124)],XH_GRASS)
    # Follow the original stone grid into Haiyuan. The ground here is a
    # plaza in E08 and E11. North of it the two building walls bound the lane.
    for sign,limits in [(1,[(180.15,309.71,.10),(193,309.71,.10),(212,309.80,.10),
                           (220,309.88,.10),(230,310.44,.10),(233,312.39,.092),
                           (236,312.39,.092),(238.341,312.21,.13)]),
                         (-1,[(211.30,302.25,.108),(220,302.25,.111),
                              (230,302.25,.098),(233,302.25,.098),(236,302.25,.098),
                              (238.341,302.25,.129)])]:
        for (a,x,h),(b,y,k) in zip(limits,limits[1:]):
            u,v = [xh_at(t)[int(sign>0)] for t in (a,b)]
            xh_quad([(u,a,xh_at(a)[2]),(v,b,xh_at(b)[2]),(y,b,k),(x,a,h)],XH_CONCRETE)
    ob = survey_batch(XH_LANE,XH_TRACE+"直通若水路两侧。林荫段净宽约七米，海苑、研究生楼前顺接北二门，宽度由全景推定。",floor_space=W)
    ob["路幅控制点"] = [t for a in XH_PROFILE for t in a]

def xh_details():
    rubber = "工训 · 炭黑橡胶"
    yellow = "校道 · 旧黄漆"
    iron = "校道 · 铸铁"
    # E24 looks down both arms. E23 shows the second strip at the rear junction.
    for y in (48.11, 72.62, 3.96):
        l,r,z = xh_at(y)
        n = round((r-l-.47)/.254)
        pitch = (r-l-.47)/n
        for j in range(n):
            x = l+.235+(j+.5)*pitch
            m = rubber if j%2==0 else yellow
            for a,b,h,k in [(-.166,-.084,.004,.038),(-.084,0,.038,.047),
                             (0,.084,.047,.038),(.084,.166,.038,.004)]:
                xa,xb = x-pitch/2+.0015,x+pitch/2-.0015
                xh_quad([(xa,y+a,z+h),(xb,y+a,z+h),(xb,y+b,z+k),(xa,y+b,z+k)],m)
            for a in (-.077,.077):
                cyl(x,y+a,z+.039,.012,.003,iron,8)
    for y,off in [(14.3,-.95),(125.7,.10),(151.51,.08),(185.54,-.81),(215.37,-.37),(230.23,.21),(237.20,-.69)]:
        l,r,z = xh_at(y)
        x = (l+r)/2+off
        cyl(x,y,z+.002,.347,.003,iron,40)
        cyl(x,y,z+.005,.326,.002,XH_SEAM,40)
        cyl(x,y,z+.007,.31,.0015,iron,40)
        for j in range(-6,7):
            span = (.292**2-(j*.041)**2)**.5
            box(x,y+.041*j,z+.0085,span*2,.009,.0016,XH_SEAM)
    # Paint and joints are thin surface marks. E01 shows a crossed yellow box
    # just inside the gate, with the two existing diagonal lines at the leaves.
    for a,b in [(228.40,233.0),(233.0,236.),(236.,238.341)]:
        for hand in (-1,1):
            u,v = [xh_at(y)[int(hand>0)]-.21*hand for y in (a,b)]
            xh_strip((u,a,xh_at(a)[2]+.0035),(v,b,xh_at(b)[2]+.0035),.074,yellow)
    for y in (231.15,236.81):
        l,r,h = xh_at(y)
        xh_strip((l+.21,y,h+.0035),(r-.21,y,h+.0035),.077,yellow)
    for i in (1,2):
        xh_strip((xh_at(231.15)[i-1]+(.21 if i==1 else -.21),231.15,.140),
                 (xh_at(236.81)[2-i]+(.21 if i==2 else -.21),236.81,.136),.070,yellow)
    # The blue-grey posts, tapered shades and the small gullies are outside
    # the travel strip or flush. Their spacing follows the tree rhythm.
    for sign,y in [(1,8.23),(1,33.37),(-1,81.22),(1,98.61),(1,124.27),(1,155.67)]:
        l,r,h = xh_at(y)
        x = (r if sign>0 else l)+sign*.67
        pole = "若水路 · 蓝色灯杆"
        cyl(x,y,h-.09,.126,.258,pole,16)
        rod((x,y,h+.16),(x,y,h+3.09),.066,pole,16,.043)
        cyl(x,y,h+3.032,.093,.107,iron)
        rod((x,y,h+3.138),(x,y,h+3.465),.104,"灯罩",16,.328)
        cyl(x,y,h+3.466,.351,.043,iron)
        rod((x,y,h+3.503),(x,y,h+3.627),.353,pole,24,.044)
    for y in (11.33,43.44,92.14,135.88,174.29):
        x,_,h = xh_at(y)
        box(x+.234,y,h+.001,.389,.620,.003,XH_SEAM)
        for i in range(14):
            box(x+.234,y-.282+i*.0434,h+.004,.368,.017,.002,iron)
    # E17 and the reverse street photograph: a white outreach pole and
    # dome in the eastern tree line, with a low metal service cabinet.
    white = "校道路名 · 横臂白漆"
    steel = "校道路名 · 细磨不锈钢"
    for x,y,z,dx,dy in [(xh_at(130.83)[1]+.85,130.83,.135,-1,0),
                         (353.12,-.081,.061,0,-1)]:
        cyl(x,y,z-.09,.13,.232,white,16)
        rod((x,y,z+.13),(x,y,z+4.17),.073,white,16,.046)
        rod((x,y,z+3.77),(x+dx,y+dy,z+3.77),.034,white,12)
        rod((x,y,z+3.26),(x+.55*dx,y+.55*dy,z+3.77),.019,white)
        cyl(x+dx,y+dy,z+3.56,.057,.209,white)
        rod((x+dx,y+dy,z+3.44),(x+dx,y+dy,z+3.57),.121,white,16,.073)
        cyl(x+dx,y+dy,z+3.389,.106,.052,iron)
        rod((x+dx,y+dy,z+3.33),(x+dx,y+dy,z+3.389),.044,iron,16,.106)
    x,y = xh_at(130.83)[1]+.93,131.35
    box(x,y,.097,.424,.53,.834,steel)
    box(x,y,.931,.463,.566,.036,steel)
    box(x-.214,y,.175,.014,.456,.705,steel)
    box(x-.228,y-.177,.519,.022,.019,.084,iron)
    survey_batch(XH_TRIM,XH_TRACE+"黄黑减速带、侧灯、排水篦和北端黄线。数量、间距与井位推定。")


def xh_trees():
    # E17/E23: trunks beside, not inside, the low stone edging. Redistribute
    # the overlapping crowns from the former path into the two existing rows.
    inv = W.inverted()
    rng = Random(172304)
    rows = []
    def place(name,x,y,z,scale=1.):
        ob = s.objects[name]
        xf = inv @ ob.matrix_world
        assert ob.parent is None
        ob.location += W.to_3x3() @ (Vector((x,y,z))-xf.translation)
        ob.scale *= float(scale)
    def avenue(name,side,y):
        l,r,z = xh_at(y)
        tight = side<0 and 125<y<211
        dx = rng.uniform(.51,.59) if tight else rng.uniform(.79,1.11)
        x = (l if side<0 else r)+side*dx
        ob = s.objects[name]
        h = ob.dimensions.z
        # Leave enough canopy to overlap, with a clear trunk and lower fork.
        place(name,x,y,z-.081,min(1.08,rng.uniform(10.95,13.41)/max(.1,h)))
        rows.append((name,x,y))
    for side,values in [
        (-1,[("东区 · 乔木.039",48.55),("工训 · 林带树冠.151",42.52),
             ("工训 · 林带树冠.149",36.12),("工训 · 林带树冠.148",29.44),
             ("工训 · 林带树冠.145",22.93),("工训 · 林带树冠.144",16.34),
             ("工训 · 林带树冠.134",9.72),("工训 · 林带树冠.135",3.44),
             ("工训 · 林带树冠.150",-3.12)]),
        (1,[("东区 · 乔木.%03d"%n,y) for n,y in
            [(35,49.34),(66,42.62),(55,36.54),(68,30.26),(69,23.52),(70,17.05),
             (71,10.68),(59,4.02),(62,-9.42)]]),
        (-1,[("东区 · 乔木.180",73.74),("宿舍 · 乔木.302",79.83),
             ("水园 · 乔木.119",85.68),("林带 · 补冠.430",91.58),
             ("宿舍 · 乔木.363",97.46),("水园 · 乔木.117",103.73),
             ("宿舍 · 乔木.347",109.49),("宿舍 · 乔木.236",116.88)]),
        (1,[("东区 · 乔木.179",73.06),("宿舍 · 乔木.481",78.79),
            ("林带 · 补冠.431",84.21),("水园 · 乔木.130",90.62),
            ("林带 · 补冠.429",96.31),("宿舍 · 乔木.450",101.64),
            ("宿舍 · 乔木.246",107.42),("宿舍 · 乔木.247",115.01)])]:
        for name,y in values:
            avenue(name,side,y)
    for side,first,stations in [
        (-1,237,[120.24,129.11,136.83,143.56,156.51,161.02,169.72,176.61,190.02]),
        (1,248,[121.68,127.32,133.55,139.06,145.25,149.66,158.95,165.08,171.43])]:
        for j,y in enumerate(stations):
            avenue("宿舍 · 乔木.%03d"%(first+j),side,y)
    avenue("北区 · 行道树.059",1,177.28)
    # Keep established trees in the margins and the north gate tree well.
    for name,x,y,z in [
        ("林带 · 补冠.426",314.11,102.74,.062),("林带 · 补冠.427",316.63,97.17,.063),
        ("林带 · 补冠.428",314.22,116.28,.062),("宿舍 · 乔木.289",296.67,102.52,.066),
        ("宿舍 · 乔木.418",315.09,78.32,.053),("宿舍 · 乔木.356",296.18,115.78,.04),
        ("宿舍 · 乔木.346",315.06,87.82,.053),("宿舍 · 乔木.441",296.10,96.23,.062),
        ("宿舍 · 乔木.139",301.85,187.27,.032),("东区 · 乔木.060",319.98,1.16,-.048),
        ("北区 · 行道树.086",304.603,237.585,.104),
        ("东区 · 乔木.037",294.02,48.33,-.032),("东区 · 乔木.067",320.49,35.46,-.035),
        ("东区 · 乔木.072",317.84,6.06,-.034),("东区 · 乔木.073",320.12,-18.25,-.035),
        ("工训 · 场边疏枝树.007",300.51,-12.81,.021)]:
        place(name,x,y,z)
    for ob in sorted(s.objects,key=lambda o:o.name):
        if not ob.name.startswith("组团 · 灌木."):
            continue
        xf = inv @ ob.matrix_world
        x,y,z = xf.translation
        if not (298.3<x<311.16 and 71<y<195):
            continue
        l,r,h = xh_at(y)
        sign = 1 if x>(l+r)/2 else -1
        if sign<0 and y>125:
            # Keep the narrow strip by the dorm fence clear of shrubs.
            sign = 1
            y = rng.uniform(119,177)
        for a,b in XH_GAPS[sign]:
            if a-1.4<y<b+1.4:
                y = a-rng.uniform(1.52,2.75)
        edge = xh_at(y)[int(sign>0)]
        base = min((xf@Vector(q)).z for q in ob.bound_box)
        scale = min(.82,rng.uniform(.54,.89)/max(.2,ob.dimensions.z))
        place(ob.name,edge+sign*rng.uniform(2.13,3.16),y,(z-base)*scale+.035,scale)
    bpy.context.view_layer.update()
    return rows


def xh_bark(rows):
    # Cache only the lower bark faces shared by instances. Cut the paint
    # on the original mesh, including the flares at the root collars.
    cache = {}
    rng = Random(10917)
    inv = W.inverted()
    for name,x,y in rows:
        o = s.objects[name]
        m = o.data
        xf = inv @ o.matrix_world
        if m.name not in cache:
            xyz = np.empty(len(m.vertices)*3,'f')
            m.vertices.foreach_get('co',xyz)
            xyz = xyz.reshape(-1,3)
            low = xyz[:,2].min()+np.ptp(xyz[:,2])*.27
            keep = set(np.flatnonzero(xyz[:,2]<low))
            cache[m.name] = [tuple(f.vertices) for f in m.polygons if f.vertices[0] in keep]
        limit = rng.uniform(1.01,1.19)
        normal = xf.to_3x3().inverted().transposed()
        points = {}
        for f in cache[m.name]:
            for i in f:
                if i not in points:
                    v = m.vertices[i]
                    points[i] = xf @ v.co + (normal@v.normal).normalized()*.004
            pts = [points[i] for i in f]
            if min(q.z for q in pts)>limit or max(q.z for q in pts)<.04:
                continue
            if any(hypot(q.x-x,q.y-y)>1.31 for q in pts):
                continue
            p = []
            for a,b in zip(pts,pts[1:]+pts[:1]):
                if a.z<limit:
                    p.append(a)
                if (a.z<limit)!=(b.z<limit):
                    p.append(a.lerp(b,(limit-a.z)/(b.z-a.z)))
            if len(p)>=3:
                build(p,[tuple(range(len(p)))],"水池边 · 树干刷白")
    for j in range(1580):
        y = rng.choice([rng.uniform(1.,50.),rng.uniform(71.,179.)])
        l,r,z = xh_at(y)
        x = rng.uniform(l+.1,r-.1) if j%5==0 else rng.choice((l+.073,r-.073))+rng.choice((-1,1))*rng.random()**3*.64
        if not l+.025<x<r-.025:
            continue
        a = rng.random()*2*pi
        u,v = rng.uniform(.025,.064),rng.uniform(.009,.029)
        def pt(i,k,h):
            return (x+i*u*cos(a)-k*v*sin(a),y+i*u*sin(a)+k*v*cos(a),z+h)
        build([pt(-1,0,.004),pt(0,-1,.003),pt(1,0,.006),pt(0,1,.003),pt(0,0,.011)],
              [(0,1,4),(1,2,4),(2,3,4),(3,0,4)],"校道 · 散落叶 %d"%rng.randrange(5))
    ob = survey_batch(XH_WASH,XH_TRACE+"保留原有树木，沿低侧石调整树列。刷白高度和零星落叶按日常场景估计。")
    ob["行道树"] = [n for n,x,y in rows]


def xh_survey():
    global T, collection
    old = T,globals().get("collection")
    assert not verts
    group("199 | 学海路 · 北二门至卓越楼")
    T = W
    xh_clear()
    xh_road()
    xh_details()
    xh_bark(xh_trees())
    T,collection = old


xh_survey()
