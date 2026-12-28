"""West Garden south lawn, rose walk and the fenced basin.

DJI_0155, low passes along the flowering hedge, orthophoto and the four
ground views. Basin depth, planting densities and exact widths are inferred.
"""
from math import cos, sin, pi, tau, sqrt

SR_WIRE = "泳池 · 墨绿包塑铁丝"
SR_POST = "操场 · 围网绿漆"
SR_PLASTER = "园景实材 · 花圃雨淋旧白灰"
SR_DAMP = "园林 · 花廊 · 湿墙脚"
SR_BARK = "滨水 · 纵裂老树皮"
SR_LEAVES = ("蔷薇 · 阴叶","蔷薇 · 中叶","蔷薇 · 向阳叶")
SR_SOURCE = "西园南缘，DJI_0155、柏的花廊低空镜头、花廊视频与为学楼南巷实拍。栽植密度、池深、围网尺寸推定。"


def sr_diamond(a, b, bottom, height):
    # Clip both wire families to the four rails. All spans are open.
    start = Vector((*a, bottom))
    span = Vector((*b, bottom)) - start
    width = span.length
    tangent = span.normalized()
    up = Vector((0,0,1))
    n = round(width/2.85)
    for j in range(n):
        p = start + span*(j/n)
        rod(p-up*.19, p+up*(height+.052), .038, SR_POST, 12)
        rod(p+up*height, p+up*(height+.049), .044, SR_POST, 12)
    for h in (0, height):
        rod(start+up*h, start+span+up*h, .026, SR_POST, 9)
    for sign in (-1,1):
        for k in np.arange(-height, width, .107):
            left, right = max(0,k), min(width,k+height)
            if right-left < .006:
                continue
            def point(x):
                z = x-k if sign==1 else height-x+k
                return start+tangent*x+up*z
            rod(point(left),point(right),.00225,SR_WIRE,4)


def sr_tuft(x,y,z,height,rng):
    origin = Vector((x,y,z-.012))
    material = "若水夏草 · 草叶 %02d" % rng.randrange(8)
    for j in range(7):
        a = j*2.4+rng.uniform(-.6,.6)
        h = height*rng.uniform(.55,1.18)
        side = Vector((-sin(a),cos(a),0))*min(.010,.038*h)
        axis = Vector((cos(a),sin(a),0))
        base = origin+axis*.013
        mid = base+axis*.18*h+Vector((0,0,.69*h))
        tip = base+axis*rng.uniform(.34,.97)*h+Vector((0,0,h*rng.uniform(.51,1.04)))
        garden_patch([base-side,base+side,mid+side*.76,mid-side*.76,tip],
                     [(0,1,2,3),(3,2,4)],[(0,0),(1,0),(1,.56),(0,.56),(.5,1)],material)


def sr_scrub(x,y,z,h,rng):
    p = Vector((x,y,z))
    drift = Vector((rng.uniform(-.28,.28),rng.uniform(-.25,.25),1))
    for i in range(7):
        q = p+drift*(h/7)+Vector((rng.uniform(-.042,.042),rng.uniform(-.042,.042),0))
        rod(p,q,.009-.0008*i,"蔷薇 · 新梢",5,.008-.0008*i)
        for j in range(4):
            a = 2.4*j+i
            reach = rng.uniform(.1,.27)*(1-.05*i)
            leaf = Vector((cos(a),sin(a),rng.uniform(-.74,.65)))*reach
            garden_leaf(p.lerp(q,j/4),leaf,reach*rng.uniform(.14,.42),rng.choice(SR_LEAVES),.31)
        p = q


def sr_pool():
    global T
    yard = "南沿矮房 · 三进小院、沿墙雨棚和铁皮披檐"
    survey_remove(yard,W,lambda m,x,y,z,w,d,h: -86.6<x<-67.6 and -65.5<y<-53.7)
    SR_EDITS.add(yard)
    def verge(bm,face,plate,trim):
        trim(SR_CEMENT,lambda a,b,c,d,z: [(a,b,c,d)] if abs(a+87.65)<.002 else [])
        plate(-87.65,-67.979,-54.387,-51.256,.064,SR_TURF)
        face([(-87.65,-51.256,.064),(-67.979,-51.256,.064),
              (-67.979,-51.056,.072),(-87.65,-51.056,.072)],SR_TURF)
    net_edit(NET_SOUTH,verge)
    SR_EDITS.add(NET_SOUTH)
    T = W
    a,b,c,d = -82.238,-69.756,-62.89,-56.873
    x,y = (a+b)/2,(c+d)/2
    box(x,y,-.15,b-a+.6,d-c+.6,.209,SR_SOIL)
    box(x,y,.059,b-a,d-c,.099,"镜水 · 树荫与微波")
    for sign in (-1,1):
        py = y+sign*((d-c)/2+.10)
        px = x+sign*((b-a)/2+.10)
        for z,w,h,m in ((-.12,.2,.442,SR_DAMP),(.322,.244,.057,"园景实材 · 背水灰麻")):
            box(x,py,z,b-a+2*w,w,h,m)
            box(px,y,z,w,d-c,h,m)
    corners = [(-82.81,-63.57),(-69.19,-63.57),(-69.19,-54.28),(-82.81,-54.28)]
    for p,q in zip(corners,corners[1:]+corners[:1]):
        sr_diamond(p,q,.152,2.54)
    for x0,x1,y0,y1 in [(-87.65,-67.979,-56.87,-54.387),(-87.65,a,-65.93,-56.87),
                        (b,-67.979,-65.93,-56.87),(a,b,-65.93,c)]:
        box((x0+x1)/2,(y0+y1)/2,-.137,x1-x0,y1-y0,.204,SR_SOIL)
    for px in (-71.25,-71.53):
        points = [(px,-55.6,.041),(px,-55.6,.841)]
        for t in np.linspace(0,pi/2,8)[1:]:
            points.append((px,-55.76+.16*cos(t),.841+.16*sin(t)))
        points += [(px,-57.18,1.001),(px,-57.26,.94),(px,-57.26,.55)]
        for p,q in zip(points,points[1:]):
            rod(p,q,.038,SR_AL,12)
        cyl(px,-55.6,.63,.055,.063,SR_INOX,12)
    # Low white garden railing in front of the taller wire enclosure.
    for k in range(13):
        box(-83.34+1.21*k,-51.98,.027,.058,.057,.62,SR_TRIM)
    for z in (.164,.547):
        box(-76.08,-51.98,z,14.55,.04,.038,SR_TRIM)
    for px in np.arange(-83.26,-68.84,.15125):
        box(px,-51.98,.172,.022,.022,.386,SR_TRIM)
    T = W@pose(-85.14,-55.35,0,pi)
    box(0,3.31,-.082,3.84,6.23,2.66,SR_PLASTER)
    sr_bay(-1.92,1.92,.035,2.58,2.18,1.11,2.12,SR_PLASTER,"花廊 · 雾面玻璃",4,.29)
    box(0,3.21,2.571,4.06,6.82,.142,SR_CEMENT)
    box(0,3.21,2.712,4.07,6.83,.044,"公寓 · 旧防水")
    T = W
    rng = Random(15522)
    for _ in range(620):
        px,py = rng.uniform(-85.9,-68.38), rng.uniform(-54.6,-51.42)
        h = .46+.31*cos(px*1.66)+.098*sin(6*py)
        sr_tuft(px,py,.062,max(.135,h*rng.uniform(.43,1.67)),rng)
        if rng.random()<.42:
            sr_scrub(px,py,.053,rng.uniform(.47,1.63)*(.84+.28*cos(px*1.37)),rng)
    for px in (-81.4,-79.66,-74.3,-73.9,-69.7):
        for j in range(4):
            sr_scrub(px+.124*j,-54.12,.038,rng.uniform(1.32,2.42),rng)
    for _ in range(660):
        px = rng.uniform(-86.81,-68.16)
        py = rng.uniform(-51.84,-51.082)
        if abs(px+86.401)>.48 and abs(px+72.485)>.48:
            sr_tuft(px,py,.066,rng.uniform(.048,.21),rng)
    sr_finish("南沿矮房 · 深绿顶院落","为学楼南 · 围网水池、弯管与杂草",SR_SOURCE)

def sr_pine(x,y,z,rng):
    wood = "园景实材 · 褐木清漆"
    for j in (-1,1):
        box(x+.28*j,y,z-.045,.098,.81,.129,wood)
        for i in range(3):
            box(x,y+j*.337,z+.07+.119*i,.897,.044,.115,wood)
            box(x+.423*j,y,z+.07+.119*i,.045,.626,.115,wood)
        for k in (-1,1):
            box(x+.326*k,y+.371*j,z+.05,.068,.043,.405,wood)
            for dz in (.127,.366):
                rod((x+.326*k,y+.391*j,z+dz),(x+.326*k,y+.4*j,z+dz),.011,SR_IRON,7)
        box(x,y+.347*j,z+.423,.964,.093,.042,wood)
    box(x,y,z+.062,.816,.639,.325,SR_SOIL)
    trunk = [Vector((x+u,y+v,z+h)) for u,v,h in
             ((0,0,.33),(.055,-.018,.55),(-.072,.038,.69),(-.01,.095,.92),(.129,0,1.19),(.084,0,1.41))]
    for i,(p,q) in enumerate(zip(trunk,trunk[1:])):
        rod(p,q,.067-.009*i,SR_BARK,11,.058-.009*i)
    for i in range(11):
        a = 2.4*i
        p = trunk[1+i//3]
        end = Vector((x+(.52-.041*i)*cos(a),y+(.48-.036*i)*sin(a),z+.681+.072*i))
        elbow = p.lerp(end,.68)-Vector((0,0,.071))
        rod(p,elbow,.021,SR_BARK,8,.014)
        rod(elbow,end,.014,SR_BARK,7,.009)
        for j in range(21):
            a = j*2.4
            offset = Vector((cos(a),sin(a),0))*sqrt(j/21)*.258
            tip = end+offset+Vector((0,0,.16-.006*j+rng.uniform(-.023,.023)))
            rod(end,tip,.0048,SR_BARK,5,.002)
            for k in range(16):
                angle = a+2.4*k
                base = tip-Vector((0,0,k*.006))
                axis = Vector((cos(angle),sin(angle),rng.uniform(.49,1.7)))*rng.uniform(.046,.095)
                side = Vector((-sin(angle),cos(angle),0))*.011
                garden_patch([base,base+axis*.47-side,base+axis,base+axis*.47+side],
                             [(0,1,2),(0,2,3)],[(.5,0),(0,.45),(.5,1),(1,.45)],
                             rng.choice(SR_LEAVES[:2] if k>5 else SR_LEAVES))


def sr_lawn():
    global T
    old = "南花廊 · 草缝方板、石凳和巷口"
    survey_remove(old,W,lambda m,x,y,z,w,d,h: -47.1<y<-46 and
                  min(abs(x+123.8),abs(x+116.56))<.49 and z<.44)
    SR_EDITS.add(old)
    T = W
    rng = Random(427155)
    r = rng.uniform
    # The oval apron and the branch at the end of the brick walk are cut
    # out of the lawn. Keep the bank low where the old path descends.
    def edge(x):
        outer = max(0,1-((x+87.85)/5.98)**2)
        return (-47.956 if x<=-98.368 else -48.2455)+2.86*outer**1.38

    def lane_z(x):
        return .072+.026*min(1,max(0,(-97.04-x)/1.328))

    def ground(x,y):
        t = min(1,max(0,(y-edge(x))/3.03))
        h = .192+.02*sin(x*.69+y*.15)+.019*cos(y*1.45+x*.46)+.009*sin(2.5*x+y)
        h += .13*max(0,1-((x+98)/10)**2-((y+40)/5)**2)
        mix = min(1,max(0,(abs(x+106.62)-.82)/1.31))
        h = .125+(h-.125)*mix
        ht = lane_z(x)-.008+t*(h-lane_z(x)+.008)
        ht = max(ht, min(.129, .063+(y-edge(x))*.10))
        # Fade below the original bank under the canopies.
        fade = min(1,max(0,(y+40.6+.48*sin(x*.8))/2.4,(-124-x)/2,(x+73.6)/1.89))
        return ht-(ht+.048)*fade

    xs = sorted(set([round(v,4) for v in np.arange(-126.,-71.72,.236) if abs(v+98.368)>.05]
                    +[-98.368,-98.367,-93.83,-81.87,-107.49,-105.93,-71.72]))
    for x,u in zip(xs,xs[1:]):
        if -93.83<=x and u<=-81.87:
            pts = [(x,-48.2455,.072),(u,-48.2455,.072),(u,edge(u),.072),(x,edge(x),.072)]
            if x==-93.83:
                pts.pop()
            elif u==-81.87:
                pts.pop(2)
            build(pts,[tuple(range(len(pts)))],"若水路 · 风化混凝土")
        if x>=-107.49 and u<=-105.93:
            continue
        def strip(px):
            return [(px,y,ground(px,y)) for y in np.linspace(edge(px),-37.59,41)]
        p,q = strip(x),strip(u)
        for i in range(40):
            build([p[i],q[i],q[i+1],p[i+1]],[(0,1,2),(2,3,0)],SR_TURF)
        if x>-123.5 and u<-72.8 and u-x>.01:
            y,v = edge(x),edge(u)
            a,b = lane_z(x)+.008,lane_z(u)+.008
            build([(x,y,a),(u,v,b),(u,v+.115,b),(x,y+.115,a),
                   (x,y,a-.053),(u,v,b-.053),(u,v+.115,b-.053),(x,y+.115,a-.053)],
                  [(0,1,2,3),(4,5,1,0),(7,3,2,6)],SR_KERB)
    # Narrow stone return to the other path, with a 56 mm rise over 3 m.
    def path_z(y):
        return .098+.056*(y+47.956)/3.049
    for j in range(14):
        y = -47.956+3.049*j/14
        v = -47.956+3.049*(j+1)/14
        for l,b,m in ((-107.49,-107.345,"园景实材 · 桥柱青麻"),(-107.345,-106.09,"园景实材 · 园路水洗石"),
                      (-106.09,-105.93,"园景实材 · 桥柱青麻")):
            build([(l,y,path_z(y)),(b,y,path_z(y)),(b,v,path_z(v)),(l,v,path_z(v))],[(0,1,2,3)],m)
    for x in (-107.49,-105.93):
        for y,v in [(-47.956,-44.91),(-44.91,-37.59)]:
            build([(x,y,.009),(x,v,.009),(x,v,min(.154,path_z(v))),(x,y,min(.154,path_z(y)))],
                  [(0,1,2,3) if x>-106 else (3,2,1,0)],SR_KERB)
    # Unequal blade lengths in verge clumps. The centre stays mown.
    for _ in range(890):
        x = r(-123.8,-73.78)
        y = edge(x)+r(.2,6.54)
        h = (.061+.062*(1+sin(.94*x+y*.84)))*(.45 if y<-44.3 else 1)
        for j in range(rng.randint(2,6)):
            px,py = x+r(-.23,.23),y+r(-.22,.22)
            if abs(px+106.6)<1.06 or py<edge(px)+.14 or py>-40.75:
                continue
            sr_tuft(px,py,ground(px,py),h*r(.69,1.24),rng)
    for _ in range(448):
        x = r(-122,-74)
        y = edge(x)+r(.21,6.6)
        if abs(x+106.61)<1 or y>-40.78 or (x>-99 and r(0,1)>.19):
            continue
        a = r(0,tau)
        garden_leaf((x,y,ground(x,y)+.008),(cos(a)*.086,sin(a)*.086,.001),r(.014,.03),
                    "西园 · 枯叶 "+str(rng.randrange(5)),.062)
    for x,y in [(-117.45,-45.73),(-110.24,-45.85)]:
        sr_pine(x,y,ground(x,y),rng)
    # Flush joints and drain covers in the old concrete lane.
    for x in (-102.66,-86.63,-75.23):
        h = lane_z(x)
        cyl(x,-49.51,h-.022,.303,.025,"基座 · 铁锈盖板",40)
        cyl(x,-49.51,h+.003,.262,.002,SR_IRON,40)
        for j in range(-5,6):
            box(x,-49.51+j*.041,h+.005,2*sqrt(.24**2-(j*.041)**2),.014,.002,"基座 · 铁锈盖板")
    for x in np.arange(-128.,-72.,4.17):
        y = -47.956 if x<-98.368 else -48.2455
        box(x,y-1.22,lane_z(x)-.008,.008,2.44,.01,SR_DAMP)
    # Long woody runs on the road face; hanging racemes grow out of the
    # existing frame and stay out of both the service and flagstone walks.
    for a,b in [(-139.2,-130.26),(-129.29,-109.51),(-108.93,-99.16),(-97.49,-94.66)]:
        for x in np.arange(a+.29,b,.56):
            p = Vector((x,-51.862,2.098))
            for j in range(rng.randint(3,8)):
                q = p+Vector((r(-.133,.149),r(.034,.119),r(-.11,.12) if j<2 else r(-.174,-.062)))
                rod(p,q,.008-j*.0007,"蔷薇 · 老枝",6,.007-j*.0007)
                garden_spray(q,(r(-.7,.7),.54,r(-.52,.55)),r(.12,.246),rng,
                             ("蔷薇 · 乳白","蔷薇 · 初粉","蔷薇 · 复粉"),j>=2 and rng.random()<.38)
                p = q
    # Short grass and litter catch on the wall side of the concrete.
    for _ in range(1100):
        px = r(-39.1,8.6)
        py = r(-48.15,-47.37 if px < -10.38 else -46.68)
        if min(abs(px+7.99),abs(px+3.82),abs(px-4.09)) < .28:
            continue
        sr_tuft(px,py,.028,r(.055,.231)*(.94+.33*cos(px*1.71)),rng)
    for _ in range(530):
        px = r(-38.2,10.3)
        py = rng.choice((-48.29,-50.98))+r(-.51,.49)*rng.random()
        if -51.012<py< -48.27:
            a = r(0,tau)
            garden_leaf((px,py,.08),(.096*cos(a),.096*sin(a),.004),r(.013,.032),
                        "西园 · 枯叶 "+str(rng.randrange(5)),.08)
    ob = sr_finish("南花廊 · 草地木箱盆景","西园 · 花廊垂藤、弧形铺地与木箱松",SR_SOURCE)
    turf = ob.data.materials.find(SR_TURF)
    for f in ob.data.polygons:
        if f.material_index==turf:
            f.use_smooth = True
    for label,x,y,z,scale in [
        ("为学 · jacaranda.019",-109.99,-34.04,.021,.78),
        ("为学 · jacaranda.017",-103.92,-33.79,.021,.8),
        ("树冠 135 · 南沿线",-7.99,-47.34,.011,.92),
        ("树冠 136 · 南沿线",-3.82,-47.29,.01,.93),
        ("为学 · jacaranda.067",-112.18,-36.46,.045,.83),
        ("为学 · jacaranda.016",-100.1,-36.81,.048,.85),
        ("为学 · tree_small.058",-109.05,-37.64,.06,.8),
        ("为学 · tree_small.060",-80.35,-44.21,.104,.32),
        ("为学 · tree_small.224",-120.46,-39.05,.064,.81),
        ("为学 · tree_small.225",-114.26,-40.14,.091,.64),
        ("树冠 041 · 西北草地边",-72.04,25.4,.066,1),
        ("树冠 059 · 西侧灰砖道",-65.98,-5.6,.018,1),
        ("树冠 057 · 西侧灰砖道",-71.7,1.4,.049,1),
        ("为学 · shrub.225",-65.15,28.14,.012,.69),
        ("为学 · shrub.241",-64.76,17.48,.013,.65),
        ("为学 · shrub.242",-65.11,15.81,.014,.65),
        ("为学 · shrub.234",-65.23,16.45,.013,.72),
    ]:
        sr_move(label,x,y,z,scale)


sr_pool()
sr_lawn()

def sr_garden_finishes():
    bpy.context.view_layer.update()
    # One continuous 144 m colour field. The grass shader derives its
    # independent 1.5 m blade pattern by magnifying these same UVs 96x.
    lawn = "西园 · 花廊垂藤、弧形铺地与木箱松"
    bank = "西园 · 池岸与林下连坡"
    underlay = "水园 · 林地草坡与花田地表"
    path = "西园 · 南坡岔路与草坪弯道"
    # The diagonal branch reaches the long walk at an angle. Straighten
    # its very last course to the west kerb and let it fall with the bank.
    walkway = s.objects[path]
    xf = W.inverted() @ walkway.matrix_world
    back = xf.inverted()
    for vert in walkway.data.vertices:
        v = xf @ vert.co
        if v.x <= -73.41 or not -38 < v.y < -33.1:
            continue
        t = min(1.,max(0.,(v.x+73.41)/3.4))
        station = (v.x+70.01)*.863-(v.y+36.63)*.505
        v.x += (-70.58+station*.863-v.x)*t**3
        if station > -.04:
            v.x = -70.58+station*.863
        end = min(1.,max(0.,(v.x+71.81)/1.23))
        v.z -= .082*end
        vert.co = back @ v
    walkway.data.update()
    SR_EDITS.add(path)

    for label in (bank,underlay,SR_LANE,NET_SOUTH,SR_ROAD,lawn):
        obj = s.objects[label]
        mesh = obj.data
        assert mesh.users == 1
        mat = W.inverted() @ obj.matrix_world
        def slot(name):
            pos = mesh.materials.find(name)
            if pos == -1:
                pos = len(mesh.materials)
                mesh.materials.append(M[name])
            return pos
        uv = mesh.uv_layers.active.data
        if label==bank:
            assert mesh.materials[0].name=="西园 · 草皮与树荫"
            mesh.materials[0] = M[SR_TURF]
        covered = 0
        for face in mesh.polygons:
            material = mesh.materials[face.material_index].name
            if material == SR_TURF:
                pass
            elif material in ("醉花樱 · 草地微地形","草地 | 冷季草"):
                x,y,z = mat @ face.center
                if not ((label==SR_LANE and -115<x<10 and -56<y<-40 and z>-.04) or
                        (label==underlay and -145<x<-70 and -47<y<57) or
                        (label==SR_ROAD and -33<x<-10 and 181<y<185)):
                    continue
                face.material_index = slot(SR_TURF)
            elif material in ("若水路 · 风化混凝土",SR_CEMENT) and label in (lawn,SR_LANE,NET_SOUTH):
                x,y,z = mat @ face.center
                if -136<x<28 and -51<y<-44 and z>.041:
                    face.material_index = slot("工训 · 旧混凝土")
                continue
            else:
                continue
            for li,vi in zip(face.loop_indices,face.vertices):
                p = mat @ mesh.vertices[vi].co
                uv[li].uv = ((p.x+144)/144,(p.y+64)/144)
            covered += 1
        assert covered,label
        mesh.update()
        SR_EDITS.add(label)


sr_garden_finishes()
