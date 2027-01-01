"""Ground survey around the two gardens, roadside planting and the courts.

Coordinates in this file are estimates in campus metres. The path edges and
heights are sampled from the assembled model, never from a photo backdrop.
"""
import numpy as np
from mathutils.bvhtree import BVHTree

PG_CHANGED = set()
PG_TURF = {"草地 | 冷季草","醉花樱 · 草地微地形","若水广场 · 夏草","西园 · 草皮与树荫",
           "溪岸 · 修剪草坪","校道 · 林下腐殖土","花廊 · 草缝"}
PG_REGIONS = ("活动中心 · 林荫路沥青","西园","乐水园","天井","水园","卵石","园路","路网","林带","广场","海苑","河苑",
              "台阶","院界","校道","场地","铺地","公寓区","红砖","路面","停车","汀步","入口",
              "若水","学海路","校门","宿舍","花架","围墙","校界","树池","沿街","草坪","草地",
              "附楼","南沿","文体馆南","花廊","实训场","工场","屋面","花池","路沿","内院")
PG_WOOD = "蔷薇 · 老枝"
PG_LEAF = ("蔷薇 · 阴叶","蔷薇 · 中叶","蔷薇 · 向阳叶")
PG_STEEL = "不锈钢 · 横向拉丝"
PG_CHARCOAL = "校道 · 铸铁"
PG_LIME = "水池边 · 树干刷白"
PG_RNG = Random(427413)
PG_STATS = {}


def pg_ground_index():
    """One BVH of low, upward-facing triangles for reproducible local planting."""
    inv = W.inverted()
    vertices, triangles, slots, mats = [], [], [], []
    for ob in s.objects:
        if ob.type != 'MESH' or ob.data.users != 1:
            continue
        mesh = ob.data
        labels = [slot.name for slot in ob.material_slots]
        if not (PG_TURF.intersection(labels) or any(k in ob.name for k in PG_REGIONS)):
            continue
        tf = inv @ ob.matrix_world
        if not mesh.polygons or min((tf @ Vector(c)).z for c in ob.bound_box) > 1.25:
            continue
        coords = np.empty(3*len(mesh.vertices),'f')
        mesh.vertices.foreach_get("co",coords)
        coords = coords.reshape(-1,3) @ np.array(tf.to_3x3(),'f').T + np.array(tf.translation,'f')
        faces0 = mesh.loop_triangles
        idx = np.empty(3*len(faces0),'i')
        face_mat = np.empty(len(faces0),'i')
        faces0.foreach_get("vertices",idx)
        faces0.foreach_get("material_index",face_mat)
        idx = idx.reshape(-1,3)
        pp = coords[idx]
        mask = ((pp[:,:,2].max(1)<1.25) & (pp[:,:,2].min(1)>-.72)
                & (np.cross(pp[:,1]-pp[:,0],pp[:,2]-pp[:,0])[:,2]>.002))
        if mask.any():
            keep, codes = np.unique(idx[mask].ravel(),return_inverse=True)
            triangles.extend((codes.reshape(-1,3)+len(vertices)).tolist())
            vertices.extend(coords[keep].tolist())
            slots.extend((face_mat[mask]+len(mats)).tolist())
            mats.extend(labels)
    tree = BVHTree.FromPolygons(vertices,triangles,all_triangles=True)
    def hit(x,y):
        p,_,i,_ = tree.ray_cast((x,y,1.28),(0,0,-1),2)
        if p is None:
            return (-3.,'')
        return (p.z,mats[slots[i]])
    return hit


def pg_batch(host,ref):
    global T
    assert verts, ref
    s.objects[host]["现场明细"] = str(PG_STATS)
    print("GROUND",host,len(faces),PG_STATS,flush=True)
    pn_attach(host,ref,ledger=PG_CHANGED)
    PG_STATS.clear()
    T = W


def pg_count(name):
    PG_STATS[name] = PG_STATS.get(name,0)+1


def pg_leaf(base,axis,w,lift,material):
    # A folded blade with a cambered midrib, using the botanical material UVs.
    side = Vector((-axis.y,axis.x,0)).normalized()*w
    mid = base+axis*.49+Vector((0,0,lift))
    q = mid+Vector((0,0,.34*w))
    p = [base,mid-side,q,mid+side,base+axis]
    coord = ((.5,0),(0,.47),(.5,.47),(1,.47),(.5,1))
    n = len(verts)
    verts.extend(tuple(W @ v) for v in p)
    for f in ((0,1,2),(0,2,3),(1,4,2),(2,4,3)):
        faces.append(tuple(n+i for i in f))
        ids.append(material)
        uvs.extend(coord[i] for i in f)


def pg_plant(x,y,r,h,red=False):
    z,m = pg_hit(x,y)
    if m not in PG_TURF or not -.065<z<.39:
        return False
    for i in range(10):
        a = i*pi/5
        ht,mt = pg_hit(x+1.19*r*cos(a),y+1.19*r*sin(a))
        if mt not in PG_TURF or abs(ht-z)>.18:
            return False
    if any((x-u)**2+(y-v)**2 < (.68*(r+t))**2 for u,v,t in pg_roots):
        return False
    pg_roots.append((x,y,r))
    pg_count('red shrubs' if red else 'shrubs')
    rand = PG_RNG.uniform
    base = Vector((x,y,z-.034))
    phase = rand(0,2*pi)
    for k in range(7):
        phi = k*2.39996+phase
        radius = r*(.08 if k==0 else rand(.46,.78))
        end = base+Vector((radius*cos(phi),radius*sin(phi),h*(1 if not k else rand(.63,.96))))
        top = base.lerp(end,.88)
        rod(base,top,.013 if h>.56 else .008,PG_WOOD,5,.0027)
        # Deep shaded leaves inside each spray, then lighter new shoots.
        for j in range(17):
            t = j*2.4+rand(-.25,.25)
            p = base.lerp(end,rand(.24,.54) if j<4 else rand(.59,1))
            ln = r*rand(.19,.43)
            axis = Vector((ln*cos(t),ln*sin(t),rand(-.025,.11)))
            mat = PG_LEAF[0 if j<6 else PG_RNG.choice((0,1,1,1,2))]
            if red and j>11:
                mat = "西园 · 红叶石楠 "+str(PG_RNG.randrange(4))
            pg_leaf(p,axis,ln*rand(.19,.35),.016,mat)
    return True


def pg_litter(x,y,density,span,grass=True):
    rand = PG_RNG.uniform
    for j in range(density):
        a = rand(0,2*pi)
        r = span*math.sqrt(PG_RNG.random())
        u,v = x+cos(a)*r,y+sin(a)*r
        z,m = pg_hit(u,v)
        if not -.06<z<.36 or (m not in PG_TURF and not any(t in m for t in
            ('联锁砖','嵌卵石','深色卵石','烧结砖','天井花砖','路面 | 沥青','红灰双砖','风化混凝土','花岗岩路','洗砂'))):
            continue
        phi=rand(0,2*pi)
        if grass and m in PG_TURF and j%3==0:
            pg_count('sedge')
            for k in range(7):
                t = phi+2.4*k
                ln = rand(.054,.148)
                pg_leaf(Vector((u,v,z-.011)),Vector((ln*cos(t),ln*sin(t),rand(.046,.166))),
                        rand(.005,.013),rand(.034,.086),"若水夏草 · 草叶 %02d"%PG_RNG.randrange(8))
        else:
            ln = rand(.049,.133)
            du,dv = cos(phi)*ln,sin(phi)*ln
            zz,mt = pg_hit(u+du,v+dv)
            if abs(zz-z)>.014 or m!=mt:
                continue
            width,camber = ln*rand(.21,.38),rand(.002,.011)
            shade = "校道 · 散落叶 "+str(PG_RNG.randrange(5))
            # Keep the grey lane's junction with the Weixue cross path swept.
            if -71<u<-65 and 18.75<v<21.46:
                continue
            pg_count('fallen leaves')
            pg_leaf(Vector((u,v,z+.003)),Vector((du,dv,zz-z+.001)),width,camber,shade)


def pg_strip(a,b,h=.72,r=.47,prob=.92,red=False):
    """One irregular, interrupted strip, with small tufts at its foot."""
    rand = PG_RNG.uniform
    n = max(1,round(math.dist(a,b)/(1.45*r)))
    for j in range(n+1):
        t = j/n
        x = a[0]+t*(b[0]-a[0])+rand(-.1,.1)
        y = a[1]+t*(b[1]-a[1])+rand(-.1,.1)
        if j%2==0:
            pg_litter(x,y,14,1.04)
        if PG_RNG.random()<prob:
            pg_plant(x,y,r*rand(.83,1.1),h*rand(.76,1.18),red)


def pg_margin(x0,y0,x1,y1,pave,prob,h):
    # Find the verge from the actual walking surface. Keep both sides of
    # each fork permeable and never plant on the stone or in the water.
    rand = PG_RNG.uniform
    for i in range(round((x1-x0)*(y1-y0)*.9)):
        x,y=rand(x0,x1),rand(y0,y1)
        z,m=pg_hit(x,y)
        if m not in PG_TURF:
            continue
        near=False
        for j in range(8):
            t = j*pi/4
            _,mat=pg_hit(x+1.53*cos(t),y+1.53*sin(t))
            if any(k in mat for k in pave):
                near=True
                break
        if near:
            if i%3==0:
                pg_litter(x,y,9,1.16)
            if PG_RNG.random() < prob:
                pg_plant(x,y,rand(.355,.555),h*rand(.63,1.24))


def pg_courts():
    global T
    # P056. A pair of low, uneven stone seats in the leaf litter, off the path.
    for x,y,r,h in ((37.38,-32.8,.185,.389),(38.83,-33.48,.164,.36)):
        z,m=pg_hit(x,y)
        if m in PG_TURF:
            rnd=PG_RNG.uniform
            pts=[]
            profile=[(rnd(.85,1.12),i*.7854+rnd(-.09,.09)) for i in range(8)]
            for a,b in ((-.028,1.08),(.23,.92),(h-.017,1),(h,.93)):
                pts.extend((x+r*b*size*cos(t),y+r*b*size*sin(t),z+a) for size,t in profile)
            quad=[(j*8+i,j*8+(i+1)%8,j*8+(i+1)%8+8,j*8+i+8) for j in range(3) for i in range(8)]
            build(pts,quad+[tuple(range(24,32))],"西园 · 砂面石凳")
            pg_count('stone seats')
    for _ in range(27):
        pg_litter(PG_RNG.uniform(31,45),PG_RNG.uniform(-39,-27),31,2.52)
    # P070, 073, 078, 079. East pergola and fork. Keep the centre paved.
    for x,y in ((30.9,-2.1),(35.9,-3.1),(31.9,-5.28),(35.4,-.28)):
        pg_litter(x,y,68,2.16)
    pg_margin(24,-12,47,11,('天井花砖',),.38,.705)
    pg_margin(26,-38,45,-24,('深色卵石',),.21,.68)
    pg_margin(-19,-8,-6,10,('嵌卵石','拼花卵石'),.33,.6)
    pg_strip((-17,6.4),(-12,6.4),.62,.36,1,True)
    pg_strip((-18,-5.2),(-18,3),.54,.44,.9,True)
    pg_batch("东天井 · 彩色六角水泥砖","为学楼东院与南院 56、70、73、74、78、79。坐石间距及花篱长度推定。")

    # P152–156. Round the ends with clipped planting inside the existing kerb.
    for a,b,h in (((104.2,-21.57),(116.8,-21.57),.82),((103.78,-21),(103.78,-16),.68),
                  ((116.59,-26.23),(116.59,-36.9),.73),((104.2,-26.2),(108.96,-26.2),.68),
                  ((121.30,-21.67),(124.07,-21.67),.79),((121.3,-28.2),(121.3,-36.9),.76),
                  ((98.47,-37),(98.47,-23.3),.63),((106,-41.8),(128,-41.8),.58),
                  ((123,17.8),(132.7,17.8),.74),((145.7,17.8),(153.2,17.8),.71)):
        pg_strip(a,b,h,.419)
    pg_margin(104,-37,116,-25,('天井花砖',),.52,.61)
    for i in range(27):
        pg_litter(PG_RNG.uniform(100,123),PG_RNG.uniform(-37,-16),24,1.17)
    # Narrow service lane along the south wall, leaving the tarmac unobstructed.
    pg_strip((85.7,-69.21),(127.5,-69.21),1.11,.54,.94)
    pg_strip((82.8,-63.77),(120.5,-63.77),.94,.45,.86)
    pg_batch("天井 · 十字步道、弯曲碎石路与草坪围边","英才楼北侧与南巷、天井 28、37、152—156。沿现有路缘补低篱。")


def pg_park():
    # Western grey pavers are continuous from the pond to the south lane.
    for x,y0,y1 in ((-71.83,-39,13),(-71.83,27,47),(-66.45,-37,-22),(-66.37,-12,13)):
        pg_strip((x,y0),(x,y1),.84,.55,.83)
    for i in range(85):
        pg_litter(PG_RNG.choice((-70.55,-67.65)),PG_RNG.uniform(-44,48),18,.97)
    pg_margin(-127,23,-95,44,('风化石缝','桥柱青麻'),.39,.66)
    pg_strip((-131.4,51.4),(-113.3,51.4),.84,.54,.85)
    for x,y in ((-122,57.25),(-107,57.24),(-140,69),(-150,15),(-163,12),(-167,13),(-213,-15)):
        pg_litter(x,y,42,2.74)
    pg_batch("路网 · 西侧灰砖路","西园池北、灰砖路 7、19、54、55、68。两侧留出支路和接坡。")

    # P091, 092, 094–098 and 101. The central island stays clear of the bridge.
    for a,b,h in (((233,115.19),(237,111),.97),((242,112.32),(253,106),1.08),
                  ((207,86.62),(210,90),.98),((217.62,74.7),(217.62,81),1.16),
                  ((222,80.52),(238,78.56),.67),((240.6,74.25),(247.8,74.25),.76),
                  ((272,100.35),(285.1,104.2),1.08),((287.8,99.3),(290.97,94.46),1.25),
                  ((273,83.5),(281.4,83),.72),((290.29,73.9),(290.58,80.59),.91)):
        pg_strip(a,b,h,.544)
    for bounds in ((198,78,217,101),(213,68,244,82),(256,71,293,85),
                   (264,96,294,107),(230,108,250,119)):
        pg_margin(*bounds,('烧结砖','河卵石'),.42,.97)
    # P094. Two tilted pale stone tablets, blank where inscriptions are illegible.
    def tablets():
        global T
        for x,y in ((267.36,101.64),(270.51,101.78),(265.36,102.75)):
            z,mat=pg_hit(x,y)
            if mat not in PG_TURF or any(pg_hit(x+i,y+j)[1] not in PG_TURF
                                         for i in (-.86,.86) for j in (-.49,.49)):
                continue
            for sign in (-1,1):
                T=W @ pose(x+.373*sign,y,z,-.083*sign)
                box(0,0,-.045,.552,.295,.138,PN_GRANITE)
                T=T @ pose(0,-.144,.076) @ Matrix.Rotation(-.49,4,'X')
                box(0,0,0,.711,.083,.48,PN_LIGHT)
            T=W
            # The two slabs sit against a low back of foliage, with a
            # clear sightline to the bare faces. Leave the rest of the
            # campus random sequence unchanged.
            state=PG_RNG.getstate()
            for ox,oy,r,h in ((-.98,.41,.407,.77),(-.41,.73,.46,1.026),(.2,.83,.431,.89),
                              (.86,.64,.49,.97),(1.22,-.05,.39,.67),(-1.11,-.26,.323,.55)):
                pg_plant(x+ox,y+oy,r,h)
            PG_RNG.setstate(state)
            pg_count('tablets')
            return
    tablets()
    pg_batch("乐水园 · 树荫红砖路及圆心拼花节点","乐水园多个全景。双斜牌按路岔推定，不补刻字。")

    # P143–151. Leave the large central grass and the axial flag path open.
    for bounds in ((91,64,110,82),(91,82,111,97),(115,78,141,97),(105,98,129,107)):
        pg_margin(*bounds,('红灰双砖','立嵌深色河卵石'),.41,.69)
    for a,b in (((91.2,88.3),(97,92)),((119.2,89.2),(120.7,98.5)),
                ((134.8,83.42),(141,88.42)),((109,104),(115,104))):
        pg_strip(a,b,.62,.4,.96)
    pg_batch("卵石园路 · 绕树环道","若水广场分岔、平石凳外缘与竹林，按卵石和红砖面限定种植边界。")

    for i in range(106):
        phi = math.tau*i/106
        pg_litter(269+15*cos(phi),20+10*sin(phi),17,2.25)
    pg_strip((291,2.7),(291,21),.52,.42,.51)
    pg_margin(253,8,287,34,('红砖 0',),.12,.39)
    pg_batch("醉花樱 · 草坪和林缘地面","醉花樱 41、158、159。保留花期，把枯叶限制在林下。")


def pg_avenues():
    for x,y0,y1 in ((173.13,125,145.2),(181.95,131,144.8),(181.88,159,179.4),
                    (234.51,160,181.67),(242.5,162,181.36),(233.88,189,206.1)):
        pg_strip((x,y0),(x,y1),.55,.422,.95)
    for a,b in (((183.2,211.99),(206.3,211.99)),((177.3,220.2),(198,220.2)),
                ((285.3,212.06),(299.4,212.06)),((20,144.4),(53,144.4))):
        pg_strip(a,b,.51,.42,.92)
    pg_batch("公寓区 · 楼间横道、草坪晾晒架、路沿和铺装","公寓围栏外侧 31、32、33、123。横路与出入口保留净空。")
    for a,b in (((219.2,67.6),(245,67.62)),((266.9,54.9),(290.7,54.86)),
                ((299.4,82.8),(299.42,102.24)),((299.48,130.7),(299.42,155.13)),
                ((310,142.8),(310,155.47)),((372,48.5),(378.86,48.47)),
                ((389,48.5),(397,48.5)),((344.2,-68.27),(369.8,-68.27)),
                ((388,-68.31),(406.24,-68.31)),((402.1,1.57),(409,1.57))):
        pg_strip(a,b,.71,.481,.65)
    for x,y in ((303,6),(305,0),(307,142),(305,161),(299,129),(414,-2.4)):
        pg_litter(x,y,85,3.56)
    pg_batch("学海路 · 卓越楼至北二门水泥板路","若水路 39、40，学海路 41、46 与厚德楼、卓越楼两侧。")


def pg_bump(x,y,count):
    # The modules sit on the road and follow its grade. Leave a drainage slot.
    for j in range(count):
        v=y+(j-(count-1)/2)*.329
        z,mat=pg_hit(x,v)
        if not ('沥青' in mat or '风化混凝土' in mat or '校道 · 旧黄漆' in mat) or not .04<z<.155:
            continue
        pg_count("hump modules")
        profile=((- .181,0),(-.129,.021),(-.06,.034),(.06,.034),(.129,.021),(.181,0))
        pts=[(x+t,v+a,z+h-.001) for a in (-.163,.163) for t,h in profile]
        build(pts,[(i,i+1,i+7,i+6) for i in range(5)]+[tuple(reversed(range(6))),tuple(range(6,12))],
              '校道 · 旧黄漆' if j%2 else PG_CHARCOAL)
        for dy in (-.102,.102):
            cyl(x,v+dy,z+.032,.016,.003,"镀锌扁钢",8)


def pg_panel(x,y,z,w,heading):
    global T
    T=W @ pose(x,y,z,heading)
    edge="公寓 · 银灰铝框"
    for t in (-1,1):
        xp=t*(w/2-.2)
        box(xp,0,-.057,.098,.098,2.43,edge)
        box(xp,0,-.034,.236,.236,.122,PN_GRANITE)
        box(xp,0,.078,.19,.193,.017,PG_STEEL)
    box(0,0,.758,w,.092,1.365,edge)
    for j in range(4):
        box((j-1.5)*w/4,-.052,.789,w/4-.048,.016,1.295,
            ("卓越实材 · 展板底蓝","公寓 · 搪瓷蓝","卓越实材 · 湖绿背板","公寓 · 搪瓷蓝")[j])
        for t in range(3):
            box((j-1.5)*w/4+(t-1)*w*.069,-.062,1.133,w*.054,.004,.577,PN_LIGHT)
    for y1,z1 in ((-.4,2.28),(.4,2.28)):
        box(0,y1,z1,w+.42,.036,.075,edge)
        rod((-w*.5-.21,0,2.407),(w*.5+.21,0,2.407),.03,edge)
    for t in (-1,1):
        T=W @ pose(x,y,z,heading) @ pose(0,t*.2,2.356) @ Matrix.Rotation(-t*.268,4,"X")
        box(0,0,0,w+.409,.423,.031,"花廊 · 雾面玻璃")
    T=W
    pg_count('covered boards')


def pg_crack(x,y,heading,length):
    # Inset mastic, with short changes of direction, sampled independently
    # on the panels on either side of an expansion joint.
    rand=PG_RNG.uniform
    for j in range(round(length/.184)):
        t=heading+rand(-.47,.47)
        dx,dy=.184*cos(t),.184*sin(t)
        z,m=pg_hit(x,y)
        zz,n=pg_hit(x+dx,y+dy)
        if m==n and ('混凝土' in m or '旧场地' in m or '沥青' in m) and abs(z-zz)<.012:
            w=rand(.021,.048)
            vec=Vector((-dy,dx,0))*w
            p=Vector((x,y,z+.002))
            b=Vector((x+dx,y+dy,zz+.002))
            build([p-vec,b-vec,b+vec,p+vec],[(0,1,2,3)],"若水路 · 嵌缝沥青")
            pg_count('sealed cracks')
        x+=dx
        y+=dy


def pg_details():
    global T
    pg_services()
    # P011. The cool green lattice is on the road side of the tree line.
    # The hollow cells have real reveals and a continuous soil bed below.
    rand=Random(11023)
    pitch=.234
    x0,y0=-224.236,-29.32
    cols,rows=20,144
    cx,cy=x0+cols*pitch/2,y0+rows*pitch/2
    box(cx,cy,-.079,cols*pitch,rows*pitch,.113,"校道 · 林下腐殖土")
    for edge in (-1,1):
        box(cx,cy+edge*(rows*pitch/2+.041),-.062,cols*pitch+.108,.082,.122,PN_GRANITE)
    box(x0-.05,cy,-.047,.1,rows*pitch,.112,PN_GRANITE)
    box(-219.532,cy,-.027,.054,rows*pitch,.074,PN_GRANITE)
    for j in range(rows):
        for i in range(cols):
            x,y=x0+(i+.5)*pitch,y0+(j+.5)*pitch
            top=.052+rand.uniform(-.002,.002)
            mat="后勤院 · 磨损黄漆" if j%12==0 else (
                "西园 · 浅青绿石" if rand.random()>.23 else "西园 · 树池绿石")
            a=pitch/2-.0007
            cell=[(x+u,y+v,top) for u,v in ((-a,-a),(a,-a),(a,a),(-a,a))]
            for h,r in ((top,.089),(.031,.084)):
                cell.extend((x+u,y+v,h) for u,v in ((0,-r),(r,0),(0,r),(-r,0)))
            build(cell,[(k+b,(k+1)%4+b,(k+1)%4+b+4,k+b+4)
                        for b in (0,4) for k in range(4)],mat)
    pg_count("lattice apron")
    pg_batch("南区 · 后巷、小路、屋后围墙和分段压顶","文体馆西侧树列和车道之间的浅青镂空砖。间距与铺设长度推定。")

    # P006: narrow longitudinal asphalt patch at the junction, not a raised kerb.
    for i in range(14):
        y=72.34-i*.426
        xl=-139.87+PG_RNG.uniform(-.038,.038)
        xr=-139.34+PG_RNG.uniform(-.038,.038)
        pts=[]
        for x0,y0 in ((xl,y-.427),(xr,y-.427),(xr,y),(xl,y)):
            z,m=pg_hit(x0,y0)
            if '沥青' in m:
                pts.append((x0,y0,z+.002))
        if len(pts)==4:
            build(pts,[(0,1,2,3)],"广场西路 · 补面沥青")
    pg_bump(49.06,138.62,17)
    pg_bump(181.59,215.295,15)
    pg_batch("活动中心 · 林荫路沥青、黄网格与嵌平检修井","06、22、32。接缝和分段减速带按路面标高铺设。")

    # P034: the board faces the paved forecourt. No arbitrary advertising copy.
    pg_panel(315.48,178.53,pg_hit(315.48,178.53)[0],5.78,pi)
    pg_bump(309.55,183.616,16)
    pg_strip((310.39,177.6),(318.12,177.6),.66,.421,.81)
    pg_batch("海苑 · 石材台阶前场、折线嵌带与圆形树池","海苑西全景。带顶公告栏和前场减速带按弧面入口与树池推定。")

    # P044: light sheet roof, square steel posts, low braces and short steel bollard.
    for i in range(5):
        x=401.6+i*2.67
        for u in (.99,4.72):
            base=pg_hit(x,u)[0]
            box(x,u,base-.047,.107,.107,2.48+(u-.99)*.105-base,"镀锌扁钢")
            box(x,u,base-.057,.272,.272,.172,PN_GRANITE)
            rod((x,u,1.93),(x,u+(.55 if u<2 else -.55),2.48 if u<2 else 2.757),.032,PG_STEEL,8)
        rod((x,.59,2.39),(x,5.08,2.86),.057,"工训 · 铝合金")
    for i in range(9):
        v=.565+i*.568
        box(406.94,v,2.44+.104*(v-.565),11.14,.047,.049,"镀锌扁钢")
    T=W @ pose(406.94,.546,2.483) @ Matrix.Rotation(.104,4,"X")
    for i in range(39):
        box((i-19)*.286,2.31,0,.285,4.62,.024,"花廊 · 波纹棚")
        box((i-19)*.286-.139,2.31,.024,.015,4.62,.022,"花廊 · 铝型材")
    T=W
    for x,y in ((412.92,.456),(401.04,.46)):
        base=pg_hit(x,y)[0]
        cyl(x,y,base-.044,.087,.844,PG_STEEL,18)
        for z0 in (0,.712,.794):
            cyl(x,y,base+z0,.102,.024,PG_STEEL,20)
        cyl(x,y,base+.819,.087,.032,"公寓 · 搪瓷蓝",18)
    pg_batch("卓越楼 · 停车场东口、林间小路及广场西阶接坡","44。按停车边界推定棚长和跨数，柱脚置于车行面以外。")

    for a in ((211,61,.87,4.3),(230,60.1,2.415,2.74),(268.6,62,1.4,3.81),
              (276.2,60,1.971,4.113),(304.55,1,1.18,5.48),(307,109,2.1,2.36),
              (368,60.1,.03,3.74),(371.23,60.1,1.548,2.73),(381.5,61.4,2.42,2.36)):
        pg_crack(*a)
    for i in range(58):
        x0=PG_RNG.uniform(201,389)
        pg_litter(x0,PG_RNG.choice((56,65.98)),25,1.44)
    pg_batch("两条校道 · 路面与缩缝","若水路与学海路 39—41、45、46。按接缝方向局部补修，裂纹为估计。")

    # Worn alternating curve in the training yard. Do not guess exam numerals.
    for j in range(34):
        t=-2.14+j*.04
        x,y=237.8+13.12*cos(t),-37.35+13.12*sin(t)
        z,m=pg_hit(x,y)
        if "旧场地" in m:
            T=W @ pose(x,y,z+.001,t)
            box(0,0,0,.112,.513,.0018,"工训 · 旧黄漆" if j%4<2 else PG_CHARCOAL)
            pg_count('training paint')
    T=W
    for i in range(8):
        pg_crack(220+PG_RNG.random()*20,-51+PG_RNG.random()*7,PG_RNG.random()*pi,3.22)
    pg_batch("实训场 · 现浇板缝、补缝、雨篦和车位标线","38。弯线按地面近景估计，未补考试编号。")

    # P012. The original lower treads sit under the raised landing.
    x=-150.18-.16-18.5*(69.56-.32)/22
    T=W @ pose(x,-52.34,0,pi)
    for j in range(4):
        h=.091+.111*(4-j)
        depth=.898+.312*j
        box(0,-depth/2,.084,2.274,depth,h-.084,"沿墙场地 · 旧混凝土")
        box(0,-depth+.016,h-.019,2.282,.05,.018,"台阶 | 火烧花岗岩")
        for r in range(2):
            box(0,-depth+.047+r*.018,h,.0+2.142,.009,.0018,"步廊 | 修补水泥")
    for sign in (-1,1):
        xx=sign*1.166
        box(xx,-.444,.08,.095,.888,.53,"沿墙场地 · 旧混凝土")
        pts=[(xx+v,b,c) for v in (-.047,.047) for b,c in
            ((-1.851,.077),(-.887,.077),(-.887,.61),(-1.851,.19))]
        build(pts,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],
              "沿墙场地 · 旧混凝土")
    # White coated double leaves. Retain the upper glazing and the
    # existing jamb recessed in the tiled reveal.
    for side in (-1,1):
        cx=side*.454
        box(cx,.081,.54,.897,.042,.986,"花圃 · 旧白漆")
        box(cx,.081,2.388,.897,.042,.362,"花圃 · 旧白漆")
        for edge in (-1,1):
            box(cx+edge*.407,.081,1.523,.081,.042,.865,"花圃 · 旧白漆")
        box(cx,.056,1.492,.884,.016,.034,"公寓 · 银灰铝框")
        box(side*.126,.047,1.198,.049,.024,.199,PG_STEEL)
        rod((side*.126,.043,1.316),(side*.126,-.017,1.316),.017,PG_STEEL,10)
        rod((side*.126,-.017,1.316),(side*.248,-.017,1.316),.015,PG_STEEL,10)
    cyl(0,-.615,2.861,.104,.034,"公寓 · 银灰铝框",18)
    T=W
    pg_batch("文体馆南 · 三层灰墙、横向白线、回翼和门斗","12。抬高门前平台，补踏步、斜挡边、防滑槽和檐下筒灯。")

    # Three green badminton courts visible across the 360. Preserve the
    # underlying timber and basketball paint as separate geometry.
    for i in (-1,0,1):
        T=W @ pose(-183.05+i*9.24,-19.2,6.348)
        box(0,0,.0019,7.49,15.54,.0034,"为学 · 外廊绿色防滑层")
        for v in (-1,1):
            for x in (2.59,3.05):
                box(x*v,0,.00538,.039,13.438,.0008,"球场 · 白色划线")
            for y in (1.98,5.94,6.7):
                box(0,v*y,.00541,6.06,.039,.0008,"球场 · 白色划线")
            box(0,v*4.34,.0054,.04,4.68,.0008,"球场 · 白色划线")
            box(3.17*v,-.12,.0054,.256,.53,.109,"深灰包边")
            cyl(3.17*v,0,.113,.029,1.445,"工训 · 旧黄漆")
        for j in range(155):
            x=-3.17+j*6.34/154
            sag=.028*(1-(x/3.17)**2)
            rod((x,0,.79-sag),(x,0,1.557-sag),.0027,"深灰包边",4)
        for j in range(18):
            z=.79+j*.044
            for k in range(8):
                a,b=-1+k*.25,-.75+k*.25
                rod((a*3.17,0,z-.028*(1-a*a)),(b*3.17,0,z-.028*(1-b*b)),
                    .011 if j==17 else .0027,"白漆" if j==17 else "深灰包边",5)
        pg_count('badminton courts')
    T=W
    pg_batch("文体馆内 · 错缝枫木运动地板","文体馆内全景。横向并排三片绿色地胶、单双打线和球网，原木地板保留。")


def pg_services():
    global T
    # P062, north service elevation. The drain falls between the barred
    # kitchen window and the door, on the photographer's left of the door.
    T=W @ pose(22.38,222.77,0,pi)
    # Low blue-grey render under the service windows. Leave the opening
    # and the existing downpipe clear.
    for lo,hi in ((-11.21,-.499),(.499,4.32)):
        box((lo+hi)/2,-.012,.063,hi-lo,.032,1.313,"河苑 · 青灰墙裙")
        box((lo+hi)/2,-.028,1.374,hi-lo,.019,.025,"河苑 · 灰色立柱")
    for x in (-.455,.455):
        box(x,-.093,.14,.066,.074,2.638,"文体馆内 · 深栗色窄门套")
    box(0,-.091,.12,.879,.051,2.603,"看台 · 暗红压顶")
    for h in (.22,1.11,2.54):
        box(0,-.123,h,.893,.024,.084,"文体馆内 · 栗色木门")
    for u in (-.338,.338):
        box(u,-.131,.174,.067,.018,2.516,"文体馆内 · 栗色木门")
    box(.325,-.174,1.18,.055,.067,.169,PG_STEEL)
    for j in range(3):
        box(0,-.154-j*.292,.067,1.494,.323,.053-j*.011,"沿墙场地 · 旧混凝土")
    rod((-3.73,-.108,.21),(-3.73,-.108,4.982),.061,"花圃 · 旧白漆",12)
    rod((-3.73,-.108,.21),(-3.73,-.237,.134),.06,"花圃 · 旧白漆",12)
    for j in range(13):
        box(-3.849+.02*j,-.218,.09,.01,.247,.012,PG_CHARCOAL)
    for j in range(28):
        x=-9.342+j*.161
        box(x,-.035,1.499,.018,.029,1.974,PG_STEEL)
    for z in (1.53,2.887,3.433):
        box(-7.166,-.039,z,4.445,.044,.034,PG_STEEL)
    for j in range(9):
        box(-2.367+j*.125,-.493,.08,.114,.668,.409,"花廊 · 锈铁")
    for z in (.184,.451):
        box(-1.868,-.844,z,1.191,.041,.051,"文体馆内 · 栗色木门")
    box(-1.868,-.495,.497,1.129,.631,.009,"校道 · 林下腐殖土")
    T=W
    pg_batch("河苑 · 入口道路、公告栏、落叶与单车","河苑北侧 62，补服务门、窗栏、雨落管和花箱。窗下细部按开间定位。")

    # The panorama shows the lockers on either side of the screen. Remove
    # only the old east bank (32 carcasses, labels and label slots). The
    # gallery doorway runs from y=32.18 to 34.51 and must stay clear.
    survey_remove("商院北门 · 玻璃入口、棋盘地面、灯盘和梯段", W,
                  lambda m,x,y,z,w,d,h: -15.82<x<-15.35 and 35.58<y<38.82
                  and .68<z<2.31 and max(w,d,h)<.46
                  and m in ("暖灰石檐","亮白钢","为学 | 青灰踢脚"))
    T=W @ pose(-15.182,37.058,.613,-pi/2)
    box(0,-.039,1.033,2.772,.078,1.61,"文体馆内 · 屏体黑铝边")
    box(0,-.081,1.063,2.714,.009,1.55,"校史馆 | 深蓝底漆")
    for side in (-1,1):
        cx=side*1.976
        box(cx,-.221,0,.963,.442,1.794,"为学 · 灰色粉末喷涂桌架")
        for row in range(4):
            for col in range(3):
                u,v=cx+.317*(col-1),.066+.428*row
                box(u,-.454,v,.309,.025,.416,"公寓 · 银灰铝框")
                box(u,-.473,v+.206,.132,.016,.117,"校道 · 旧白漆")
                box(u,-.484,v+.244,.072,.009,.026,"深灰包边")
                box(u+.105,-.482,v+.128,.038,.029,.054,PG_STEEL)
                for j in range(3):
                    box(u,-.469,v+.039+.018*j,.142,.007,.006,"深灰包边")
    T=W
    pg_batch("商院北门 · 玻璃入口、棋盘地面、灯盘和梯段","商学院大厅。补大屏与两侧三列四层钢柜，屏幕内容不复刻。")

    # P127 and P133. Keep actual menu strips and add the metal returns,
    # cashier screens and the widely spaced floor position markers.
    for i in range(2):
        z=.596+4.381*i
        T=W @ pose(341.4,206.9,z)
        for j in range(-3,4):
            x=j*4.976
            box(x,3.332,2.469,4.677,.25,.043,PG_STEEL)
            box(x,3.184,2.477,4.672,.052,.061,"公寓 · 银灰铝框")
            for side in (-1,1):
                xp=x+side*1.166
                box(xp,2.54,.0006,.69,.143,.002,"看台 · 暗红压顶" if i else "公寓 · 搪瓷蓝")
                for a in (-.26,.26):
                    box(xp+a,2.535,.0027,.057,.081,.0008,"校道 · 旧白漆")
                box(xp,3.307,1.854,.511,.072,.314,"深灰包边")
                box(xp,3.267,1.871,.47,.011,.278,"校史馆 | 深蓝底漆")
                rod((xp,3.33,2.141),(xp,3.33,2.478),.021,PG_STEEL)
        T=W
        pg_batch("海苑 · "+str(i+1)+"楼抛光砖、嵌机和柱缝","海苑窗口上下沿、排队标贴和收款屏，保留原有档口招牌。")

def pg_review():
    global T, pg_hit, pg_roots
    T = W
    pg_hit = pg_ground_index()
    pg_roots = []
    pg_courts()
    pg_park()
    pg_avenues()
    print("PLANTING",len(pg_roots),flush=True)
    pg_details()
    pg_hit = None
    T = W


pg_review()
