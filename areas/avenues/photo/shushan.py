"""The east edge of the flag lawn, seen in both directions in panoramas 37 and 39.

Local campus metres. Use the surviving two bollards, road sign and camber as
datums. Widths, planter limits and individual tree positions are estimates.
"""
component("survey_detail")

from random import Random
from math import hypot, pi, cos, sin

SH_LANE = "书山路 · 旗台至宿舍南口混凝土路与低路缘"
SH_WALK = "乐水园 · 书山路两处收口与林间砖径"
SH_LIME = "书山路 · 两列树干刷白与园路灯"
SH_CORNER = "书山路 · 旗台岔口路缘、双挡车桩和监控横臂"
SH_PATH = "水园 · 曲线步道 12"
SH_EAST = "乐水园 · 树荫红砖路及圆心拼花节点"
SH_DORMS = "公寓区 · 楼间横道、草坪晾晒架、路沿和铺装"
SH_TUFTS = "水园 · 小径两侧麦冬和草尖"
SH_LAWN = "草坪 · 交替汀步 · 环园路"
SH_STUB = "外围人行道与校园路接头"
SH_TRACE = "全景 37、旗杆东边大路 39 正反向、梅花尽头有书山 00:08 至 00:39、DSC04942、航拍 DJI_0297。"
SH_RED = [(180.52,74.22),(182.67,74.24),(185.78,74.62),(189.32,76.09),
          (192.47,79.34),(195.51,84.57),(199.43,90.76),(205.73,95.11),(210.22,97.12),(212.83,99.59)]
# Turn south of the existing blue bollard lamp (210.49,100.83) at the medallion.
SH_NORTH = [(180.395,114.50),(181.45,114.34),(182.67,113.27),(186.9,109.22),(192.88,106.34),
            (199.1,103.65),(205.13,102.05),(210.06,99.81),(212.83,99.59)]
SH_SPUR = [(197.6,68.83),(197.83,70.36),(200.22,74.71),(204.5,79.5),(214.,83.39)]


def sh_edge(y):
    f = max(0,min(1,(y-94)/22.397))
    return 175.50-.61*f, 180.52-.135*f


def sh_grade(y):
    return .042+.070*max(0,min(1,(y-75)/41.397))


def sh_clip_old():
    # The old flag forecourt and the campus stub both ran down the same lane,
    # just 2 mm apart. Shorten their boxes at the flag paving, keeping the far ends.
    for label,stop in ((SH_LAWN,60.616),(SH_STUB,60.615)):
        ob = s.objects[label]
        xf = W.inverted() @ ob.matrix_world
        local = xf.inverted()
        seen = 0
        for v in ob.data.vertices:
            p = xf @ v.co
            if (abs(p.y-(93 if label==SH_LAWN else 114))<.002 and
                    175.38<p.x<181.02 and -.06<p.z<.04):
                p.y = stop
                seen += 1
            elif label==SH_STUB and abs(p.x-178)<.002 and 110.79<p.y<115.21:
                p.x = sh_edge(p.y)[0]-1.64
            else:
                continue
            v.co = local @ p
        assert seen==4,(label,seen)
        ob.data.update()

    # Remove the legacy dormitory diagonal which crossed the through lane
    # and duplicated the north branch. Keep the old subgrade under the raised eastern lawn.
    survey_remove(SH_DORMS,W,lambda mat,x,y,z,w,d,h:
                  mat=="广场砖2" and 174.8<x<198.5 and 101<y<119)
    survey_remove(SH_PATH,W,lambda mat,x,y,z,w,d,h:
                  x<211.74 and 72<y<119 and z<.20)
    # The eastern garden entrance starts at the break in the avenue kerb.
    # Discard whole bricks under the road, keeping the original module length.
    ob = survey_remove(SH_EAST,W,lambda mat,x,y,z,w,d,h:
                       195.5<x<200 and y<68.84 and h<.20)
    xf = W.inverted() @ ob.matrix_world
    local = xf.inverted()
    for v in ob.data.vertices:
        p = xf @ v.co
        if 195.5<p.x<202 and 68.4<p.y<74.1:
            mix = max(0.,min(1.,(p.y-70.10)/2.5))
            p.x += (.31-max(0.,p.y-68.8)*.29)*(1-mix)
            # Hold the bend until the last stone of the east kerb at y=71.71.
            ease = max(0.,1.-abs(p.y-71.76)/2.31)
            p.x -= .38*ease*ease*(3.-2.*ease)
            if p.y<69.12:
                p.y = max(69.49-(p.x-159)*.0165,p.y)
            v.co = local @ p
    ob.data.update()
    # Open the verge in line with the footpath. The sign and both steel
    # bollards are individual connected components of the surveyed corner.
    ob = s.objects[SH_CORNER]
    xf = W.inverted() @ ob.matrix_world
    local = xf.inverted()
    for v in ob.data.vertices:
        p = xf @ v.co
        if p.x>180.34 and p.y>73.39 and p.z<.158:
            p.y = 73.39+(p.y-73.39)*.041
            v.co = local @ p
    ob.data.update()


def sh_street():
    global T
    T = W
    concrete = "若水路 · 风化混凝土"
    curb = "校道 · 路缘石"
    moss = "若水广场 · 夏草"
    seam = "若水路 · 嵌缝沥青"

    def surface(a,b,c,d,material):
        build([a,b,c,d],[(0,1,2),(0,2,3)],material)

    # The sloping east-west road already ends at x=176.6. The narrow
    # unpaved strip is between that edge and the flag's original pavers.
    def north(x):
        return 69.49-(x-159)*.0165

    def sill(x):
        return .042+.107*max(0,min(1,(x-176.6)/4.4))

    surface((175.50,60.615,.045),(176.6,60.615,.042),
            (176.6,north(176.6),.042),(175.50,north(175.50),.042),concrete)
    # Boundary of the rounded corner, with no square patch of grass or
    # projecting asphalt where the paths meet.
    arc = [(181.82+1.30*cos(pi+j*pi/18),70.44+1.30*sin(pi+j*pi/18)) for j in range(10)]
    def join(x,y):
        return (x,y,.042+(sill(x)-.042)*max(0,min(1,(70.44-y)/1.30)))

    # Match every break in the crossfall of Ruoshui Road, including the
    # short arc in front of the litter bin. All triangles face upwards.
    rim = [(175.50,70.44),(176.60,70.44),*arc,(181.91,69.14)]
    for (x,y),(u,v) in zip(rim,rim[1:]):
        surface((x,north(x),sill(x)),(u,north(u),sill(u)),join(u,v),join(x,y),concrete)

    split = [70.44,73.45,74.99,78.46,83.04,87.41,91.67,94.,98.54,103.04,107.48,110.8,113.80,115.20,116.397]
    for i,(a,b) in enumerate(zip(split,split[1:])):
        l,r = sh_edge(a)
        u,v = sh_edge(b)
        za,zb = sh_grade(a),sh_grade(b)
        surface((l,a,za),(r,a,za),(v,b,zb),(u,b,zb),concrete)
        if i and i not in (1,2,3,11,12,13):
            surface((l,a-.005,za+.002),(r,a-.005,za+.002),
                    (r,a+.005,za+.002),(l,a+.005,za+.002),seam)
        # Turf shoulders slope away into the original grade. Keep the old
        # paved west connection and both garden entrances unobstructed.
        for sign,x,y in [(-1,l,u),(1,r,v)]:
            if (sign==1 and (a<74.99 or 113.8<=a<115.2)) or (sign==-1 and 110.8<=a<115.20):
                continue
            count = max(1,round((b-a)/.86))
            for j in range(count):
                low,high = (b-a)*j/count+.0016,(b-a)*(j+1)/count-.0016
                p,q = x+(y-x)*low/(b-a),x+(y-x)*high/(b-a)
                poly([(p,a+low),(q,a+high),(q+sign*.118,a+high),(p+sign*.118,a+low)],
                     -.018,.103+sh_grade(a+(low+high)/2),curb)
            # The east bank follows the footpath towards the trees. The
            # west side falls away towards the flag lawn.
            width = 1.17 if sign<0 else 2.22
            pp=[(x+sign*.08,a,za+.061),(y+sign*.08,b,zb+.061),
                (y+sign*width,b,-.004),(x+sign*width,a,-.004)]
            if sign>0:
                pp.reverse()
            surface(*pp,moss)
    # Let the existing west crosswalk rise from its original paving to the lane.
    a,b = 110.8,115.20
    x,y = sh_edge(a)[0],sh_edge(b)[0]
    surface((x-1.64,a,.030),(x,a,sh_grade(a)),(y,b,sh_grade(b)),(y-1.64,b,.030),concrete)
    # The flag lawn has a slight raised edge, also visible in the reverse view.
    for j in range(6):
        box(175.44,65.43+(j+.5)*.835,-.03,.119,.831,.151,curb)
    surface((174.64,65.43,-.003),(175.41,65.43,.106),(175.41,70.44,.106),
            (174.64,70.44,-.003),moss)
    # Blend the old sign island back into the lawn instead of leaving a
    # vertical edge on the garden side or a dark gap behind the sign.
    surface((184.39,71.91,.119),(185.74,71.92,.174),
            (185.74,73.67,-.005),(184.39,73.46,.119),"草地 | 冷季草")
    surface((180.63,73.44,.119),(184.41,73.44,.119),
            (184.41,73.66,.018),(180.63,73.54,.015),"草地 | 冷季草")
    surface((181.94,71.97,.175),(185.75,71.90,.175),
            (185.75,72.44,.02),(181.94,72.51,.117),"草地 | 冷季草")
    survey_batch(SH_LANE,SH_TRACE+"双桩两侧为连续水泥路和窄侧石。纵坡、分缝及北段宽度按既有路面衔接。",.0007,floor_space=W)


def sh_curve(points):
    """Resample the measured bends by arc length, one interval per brick."""
    a = np.asarray(points,dtype=float)
    control = np.vstack((2*a[0]-a[1],a,2*a[-1]-a[-2]))
    t = np.arange(32)[:,None]/32
    samples = []
    for i in range(len(a)-1):
        p,q,r,u = control[i:i+4]
        samples.append(q+.5*((r-p)*t+(2*p-5*q+4*r-u)*t*t+(3*q-p-3*r+u)*t**3))
    path = np.vstack([*samples,a[-1]])
    length = np.r_[0.,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    d = np.linspace(0,length[-1]-1.56,round((length[-1]-1.56)/.228)+1)
    line = np.array([np.interp(d,length,axis) for axis in path.T]).T
    tangent = np.gradient(line,axis=0)
    normal = np.stack((-tangent[:,1],tangent[:,0]),axis=1)
    normal /= np.linalg.norm(normal,axis=1)[:,None]
    normal[0] = (0.,1.)
    return line,normal,d


def sh_paths(curves):
    global T
    T = W
    rng = Random(3974)
    bricks = ["园景实材 · 乐水园烧结砖 "+str(i) for i in (1,1,2,2,2,3)]
    joint = "醉花樱 · 灰缝"
    edge = "水园 · 斧凿灰麻"
    turf = "若水广场 · 夏草"
    for k,(line,n,d) in enumerate(curves):
        b = (.69,.63)[k]
        z0 = sh_grade(line[0,1])
        z = z0+(.162-z0)*np.minimum(d/3.9,1)
        # The eastern lawn is 116 mm above datum. The 82 mm dormitory
        # underlay is buried here and must not pull the visible walk down.
        def pt(i,off,dz=0.):
            x,y = line[i]+n[i]*off
            if i==0:
                x = sh_edge(y)[1]-.006
            return float(x),float(y),z[i]+dz

        def paint(i,j,w,h,material,t0=0.,t1=1.,dz=0.):
            def mix(t,l):
                return tuple(a+(c-a)*t for a,c in zip(pt(i,l,dz),pt(j,l,dz)))
            build([mix(t0,w),mix(t1,w),mix(t1,h),mix(t0,h)],[(0,1,2,3)],material)

        rows = round(2*b/.113)
        for i in range(len(d)-1):
            j = i+1
            paint(i,j,-b-.066,b+.066,joint,dz=-.006)
            for sign in (-1,1):
                off = sign*(b+.066)
                a,c = pt(i,off,-.006),pt(j,off,-.006)
                side = [a,(*a[:2],-.025),(*c[:2],-.025),c]
                build(side,[(3,2,1,0) if sign>0 else (0,1,2,3)],edge)
                lo,hi = sorted([sign*(b+.002),off])
                paint(i,j,lo,hi,edge,.008,.992,.002)
                # Let the ground meet the outside of the paving, including
                # the first few bricks at the foot of the sign.
                span = .76*min(1.,d[i]/1.2,(d[-1]-d[i])/.85)
                if span>.015:
                    u,v = pt(i,off+span*sign),pt(j,off+span*sign)
                    bank = [a,c,(*v[:2],-.012),(*u[:2],-.012)]
                    build(bank,[(0,1,2,3) if sign>0 else (3,2,1,0)],turf)
            for row in range(rows):
                lo = -b+row*(2*b/rows)+.0023
                hi = lo+2*b/rows-.0046
                if not row%2:
                    paint(i,j,lo,hi,rng.choice(bricks),.010,.990)
                else:
                    if i==0:
                        paint(i,j,lo,hi,rng.choice(bricks),.010,.490)
                    if j<len(d)-1:
                        # Follow the bend even where a joint spans two courses.
                        m = rng.choice(bricks)
                        paint(i,j,lo,hi,m,.510,1.)
                        paint(j,j+1,lo,hi,m,0.,.490)
                    else:
                        paint(i,j,lo,hi,rng.choice(bricks),.510,.990)
    # A small threshold ties the existing eastern entry into the road's grade.
    poly([(196.79,68.85),(198.68,68.818),(198.68,69.18),(196.79,69.18)],
         -.025,.175,joint)
    ob = survey_batch(SH_WALK,SH_TRACE+"过路牌入园，北支连宿舍。林下被遮挡的弯道按两端走向和既有拼花节点拟合。",floor_space=W)
    for k,(line,n,d) in enumerate(curves):
        ob["路径"+str(k)] = line.ravel().tolist()


def sh_nearest(p,lines):
    dist = np.sum((lines-p)**2,axis=1)
    ix = int(np.argmin(dist))
    return float(dist[ix]**.5),lines[ix]


def sh_groundcover(curves):
    # Reuse the original grass instances. Only the two superseded walks and
    # the old tail projecting into the avenue are re-edged.
    ob = s.objects[SH_TUFTS]
    xf = W.inverted() @ ob.matrix_world
    local = xf.inverted()
    rng = Random(8903)
    for v in ob.data.vertices:
        x,y,z = xf @ v.co
        if 195<x<200 and 63<y<69.3:
            x = rng.choice([195.7,199.64])+rng.uniform(-.4,.4)
            v.co = local @ Vector((x,rng.uniform(69.42,71.15),.156))
        elif 175<x<211.4 and 71.98<y<118:
            distances = [sh_nearest((x,y),a)[0] for a,n,d in curves]
            k = int(np.argmin(distances))
            if distances[k]>5.5 or (x>196 and y<84):
                continue
            line,n,d = curves[k]
            i = int(np.argmin(np.sum((line-(x,y))**2,axis=1)))
            i = max(i,rng.randint(7,23))
            i = min(i,len(line)-6)
            side = 1 if np.dot(n[i],np.array([x,y])-line[i])>0 else -1
            off = rng.uniform(.84,1.17)
            xx,yy = line[i]+n[i]*side*off
            zz = sh_grade(line[0,1])+(.162-sh_grade(line[0,1]))*min(1.,d[i]/3.9)
            v.co = local @ Vector((xx,yy,max(-.012,zz*(1-(off-.70)/.72)-.039)))
    ob.data.update()


def sh_trees(curves):
    """The winter panoramas show open lawn between the parallel rows.
    Retain the linked trees, thinning the oversized understorey to low groups.
    """
    # The earlier sign pass has already moved plants out of the junction.
    # Read their new world transforms before computing a second displacement.
    bpy.context.view_layer.update()
    inv = W.inverted()
    rng = Random(37039)
    lines = np.vstack([a for a,n,d in curves]+[np.asarray(SH_SPUR)])
    rows = []
    # First white trunk beyond the sign, then the two rows towards the dorms.
    for side,indices,stations in [
        (1,[282,472,307,427,396,311,357,349],[76.56,81.62,86.85,92.06,97.62,102.57,107.31,111.33]),
        (-1,[415,334,367,359,375,342,433],[81.13,86.91,92.41,97.68,102.90,108.05,116.57]),
    ]:
        for j,y in zip(indices,stations):
            edge = sh_edge(y)[int(side>0)]
            x = edge+side*rng.uniform(1.15,1.52)
            rows.append(("宿舍 · 乔木.%03d"%j,x,y))
    placed = set()
    def move(ob,x,y,z,scale=1.):
        assert ob.parent is None
        q = inv @ ob.matrix_world
        ob.location += W.to_3x3() @ (Vector((x,y,z))-q.translation)
        ob.scale *= float(scale)
        placed.add(ob.name)

    def height(ob):
        xf = inv @ ob.matrix_world
        zs = [(xf @ Vector(p)).z for p in ob.bound_box]
        return max(zs)-min(zs)

    for name,x,y in rows:
        ob = s.objects[name]
        ground = max(0.,(sh_grade(y)+.061)*(1-(x-sh_edge(y)[1])/2.22)) if x>178 else 0.
        if y>116:
            ground = .06
        move(ob,x,y,ground-.017,min(1.,rng.uniform(8.8,10.9)/height(ob)))

    # Trunks from the duplicate line used to run directly through the pavement.
    # Keep their crowns in the adjoining orchard or the western planted margin.
    orchard = {
        "宿舍 · 乔木.462": (187.36,101.21), "宿舍 · 乔木.281": (192.52,112.71),
        "宿舍 · 乔木.190": (172.02,116.68), "宿舍 · 乔木.397": (165.12,108.14),
        "宿舍 · 乔木.464": (170.44,88.37), "宿舍 · 乔木.297": (167.27,84.62),
        "宿舍 · 乔木.421": (167.73,97.35), "宿舍 · 乔木.452": (171.61,98.28),
        "宿舍 · 乔木.394": (172.08,102.15), "jacaranda_tree.041": (189.7,98.42),
        "jacaranda_tree.082": (192.22,99.97), "jacaranda_tree.061": (185.69,95.5),
        "tree_small_02.033": (184.99,91.76), "tree_small_02.092": (186.2,105.8),
        "tree_small_02.123": (191.28,110.58), "tree_small_02.168": (187.07,72.81),
        "tree_small_02.169": (190.41,73.59), "tree_small_02.170": (185.03,78.13),
        "tree_small_02.171": (185.51,83.57), "宿舍 · 乔木.473": (188.00,79.62),
        "宿舍 · 乔木.399": (189.65,82.73), "tree_small_02.109": (191.23,83.57),
        "tree_small_02.032": (193.95,76.86), "tree_small_02.110": (196.8,80.25),
        "tree_small_02.031": (191.86,74.45), "jacaranda_tree.098": (189.14,81.31), "jacaranda_tree.099": (202.37,84.41),
    }
    for name,(x,y) in orchard.items():
        ob = s.objects[name]
        target = rng.uniform(4.5,6.2) if x>182 else rng.uniform(7.9,9.3)
        move(ob,x,y,.035 if x>196 else -.026,min(1.,target/height(ob)))

    # Low branches and hedges are kept back on both sides of the walk.
    # The brush behind the bollards is grouped away from the open strip.
    shrubs = ("shrub_02.","绿篱 · 修剪灌木.","组团 · 灌木.")
    trees = ("宿舍 · 乔木.","tree_small_02.","jacaranda_tree.","水园 · 乔木.")
    herbs = ("草甸 · 修剪草.","grass_medium_02.","边缘草带.")
    for ob in sorted(s.objects,key=lambda a:a.name):
        if ob.name in placed or not ob.name.startswith(shrubs+trees+herbs):
            continue
        xf = inv @ ob.matrix_world
        x,y,z = xf.translation
        if not (171<x<213 and 71.95<y<118):
            continue
        h = height(ob)
        dist,near = sh_nearest((x,y),lines)
        if ob.name.startswith(trees):
            if dist<2.05:
                direction = (np.array((x,y))-near)/max(.001,dist)
                u,v = near+direction*2.44
                move(ob,u,v,min(.055,z-.04),min(1.,rng.uniform(5.5,7.4)/h))
            elif 183<x<199 and y<97:
                move(ob,x,y,-.025,min(1.,rng.uniform(4.3,7.1)/h))
            continue
        if ob.name.startswith(herbs):
            if dist<.96 or (174.95<x<180.65 and y<116):
                u,v = near+(np.array((x,y))-near)*1.21/max(dist,.001)
                move(ob,max(182.43,u),v,-.008,.87)
            continue
        if x<174 and not 110<y<116:
            continue
        if x>191.5 and dist>2.38:
            continue
        scale = min(1.,rng.uniform(.38,.83)/max(h,.15))
        if x<186.5:
            # Discontinuous beds set back from the grass, not a hedge on the kerb.
            g = rng.choice([(187.8,78.6),(190.1,84.4),(188.9,90.5),
                            (185.5,93.3),(193.3,94.7),(187.4,100.9),(193.2,101.7)])
            x = g[0]+rng.uniform(-2.31,2.31)
            y = g[1]+rng.uniform(-1.48,1.48)
        for j in range(4):
            dist,near = sh_nearest((x,y),lines)
            if dist>=2.12:
                break
            x,y = near+(np.array((x,y))-near)*rng.uniform(2.14,2.69)/max(.001,dist)
        base = min((xf @ Vector(v)).z for v in ob.bound_box)
        move(ob,x,y,(z-base)*scale-.067+(.059 if x>196 else 0.),scale)
    bpy.context.view_layer.update()
    return rows


def sh_whitewash(rows):
    global T
    T = W
    paint = "水池边 · 树干刷白"
    for name,x,y in rows:
        ob = s.objects[name]
        mesh = ob.data
        xf = W.inverted() @ ob.matrix_world
        limit = 1.12+max(0.,xf.translation.z)
        # Clip the bark faces at the white paint line. Offset outwards along
        # the actual mesh normals so they follow lean, roots and buttresses.
        normal = xf.to_3x3().inverted().transposed()
        points = {}
        for v in mesh.vertices:
            p = xf @ v.co
            if p.z<limit+1.7 and hypot(p.x-x,p.y-y)<1.3:
                points[v.index] = p+(normal @ v.normal).normalized()*.004
        for face in mesh.polygons:
            if any(i not in points for i in face.vertices):
                continue
            pts = [points[i] for i in face.vertices]
            if min(p.z for p in pts)>=limit or max(p.z for p in pts)<0:
                continue
            line = []
            for a,b in zip(pts,pts[1:]+pts[:1]):
                if a.z<limit:
                    line.append(a)
                if (a.z<limit)!=(b.z<limit):
                    line.append(a.lerp(b,(limit-a.z)/(b.z-a.z)))
            if len(line)>=3:
                build(line,[tuple(range(len(line)))],paint)
    # The grey garden light in the walking footage is on the south side
    # when looking back at the flag. Its setback and height are approximate.
    steel = "校道路名 · 细磨不锈钢"
    x,y = 187.87,73.45
    cyl(x,y,-.045,.126,.139,steel)
    cyl(x,y,.075,.058,2.15,steel,16)
    cyl(x,y,2.217,.139,.052,steel)
    cyl(x,y,2.259,.111,.195,"灯罩",16)
    cyl(x,y,2.450,.156,.051,steel)
    ob = survey_batch(SH_LIME,SH_TRACE+"树干随原树皮形状刷白。树距、园灯尺寸和落点推定。")
    ob["沿路树列"] = [n for n,x,y in rows]


def sh_lawn_uv():
    # Match the 144 m nutrient/traffic map and the 1.5 m blade texture on
    # the original lawn. Raw world metres would repeat this map every metre.
    for name in (SH_WALK,SH_LANE):
        ob = s.objects[name]
        mesh = ob.data
        uv = mesh.uv_layers.active.data
        xf = P.inverted() @ Matrix.Translation(ob.location)
        slot = mesh.materials.find("若水广场 · 夏草")
        for face in mesh.polygons:
            if face.material_index!=slot:
                continue
            for li,vi in zip(face.loop_indices,face.vertices):
                p = xf @ mesh.vertices[vi].co
                uv[li].uv = ((p.x+72)/144,(p.y+53)/144)
        mesh.update()


def shushan_connection():
    global T,collection
    prev = T,globals().get("collection")
    assert not verts
    group("199 | 书山路 · 旗台与乐水园")
    sh_clip_old()
    sh_street()
    curves = [sh_curve(points) for points in (SH_RED,SH_NORTH)]
    sh_paths(curves)
    sh_lawn_uv()
    sh_groundcover(curves)
    sh_whitewash(sh_trees(curves))
    T,collection = prev


shushan_connection()
