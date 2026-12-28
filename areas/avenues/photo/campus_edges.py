"""Road joins visible in the April 2023 flights and at pedestrian height.

Coordinates in campus metres. Aerial crowns alone do not identify a path
centreline, a particular paving module or the exact position of a trunk.
"""
from math import cos, sin, pi, hypot
from random import Random

component("survey_detail")

EDGE_OLD = "工训 · 保留北侧校道、南通道、边墙和路灯"
EDGE_WALK = "外围人行道与校园路接头"
EDGE_FACE = "东附楼 · 北窗"
EDGE_KERB = "校道 · 路缘石"
EDGE_PAVING = "若水路 · 风化混凝土"
EDGE_JOINT = "若水路 · 嵌缝沥青"
EDGE_TILE = "人行道 | 灰色联锁砖"
EDGE_FLAG = "若水广场 · 旗台南口与工训门廊接坡"
EDGE_PITS = "若水广场 · 南北沿街树池与步道接头"
EDGE_WOODS = "卓越楼 · 停车场东口、林间小路及广场西阶接坡"
EDGE_WEST = "为学楼 · 西园横径与绿篱后座椅"
EDGE_DOOR = "工训西路尽端 · 疏浚工程中心卷帘门"
EDGE_GATE = "工场 · 南通道、两扇菱格铁门与门垛"
EDGE_YARD = "校道 · 广场南缘道路、为学楼东侧路口与西门铺地"
EDGE_LANE = "工训 · 西侧校道与南门交叉口"
EDGE_SHOP = "工场 · 北侧窄跨低拱屋盖、高侧窗、卷帘门及落水管"
EDGE_ROLL = "工训 · 若水路绿带后北向卷帘门"
EDGE_HEDGES = [f"下缘紫叶篱 {i} · {part}" for i in range(2) for part in ("冠形","修剪细梢")]
EDGE_HEDGES.append("下缘紫叶篱 · 零星抽梢和木质根茎")


def edge_place(ob, x, y, z, scale=1.):
    """Retain each original tree, including its source mesh and azimuth."""
    if isinstance(ob,str):
        ob = s.objects[ob]
    assert not ob.parent and ob.data.users > 3, ob.name
    pos = W.inverted() @ ob.matrix_world.translation
    ob.location += W.to_3x3() @ (Vector((x,y,z))-pos)
    ob.scale *= float(scale)


def edge_patch(a,b,c,d,material):
    build([a,b,c,d],[(0,1,2),(0,2,3)],material)


def edge_strip(a,b,half,m):
    x,y,z = a
    u,v,h = b
    length = hypot(u-x,v-y)
    dx,dy = (y-v)*half/length,(u-x)*half/length
    edge_patch((x-dx,y-dy,z),(u-dx,v-dy,h),(u+dx,v+dy,h),(x+dx,y+dy,z),m)


def edge_lip(a,b,width=.118,rise=.075,m=EDGE_KERB):
    # Independent lengths, flush joints and a small exposed outside face.
    x,y,z = a
    u,v,h = b
    n = max(1,round(hypot(u-x,v-y)/.912))
    for j in range(n):
        p,q = (j+.002)/n,(j+.998)/n
        pts = [(x+(u-x)*t,y+(v-y)*t,z+(h-z)*t) for t in (p,q)]
        (x0,y0,z0),(x1,y1,z1) = pts
        f = width/(2*hypot(x1-x0,y1-y0))
        dx,dy = (y0-y1)*f,(x1-x0)*f
        ring = [(x0-dx,y0-dy,z0),(x1-dx,y1-dy,z1),
                (x1+dx,y1+dy,z1),(x0+dx,y0+dy,z0)]
        build([(a,b,c+dz) for dz in (-.14,rise) for a,b,c in ring],
              [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)


def edge_flag_approach():
    # E37 and E39 show a single entrance. The old curved asphalt ended in
    # the grass at y=37.8 and crossed the new paving twice at the other end.
    survey_remove(EDGE_OLD,W,lambda m,x,y,z,w,d,h:
                  (37.70<y<62 and 169<x<205 and m in ("石材 | 青灰","路面 | 沥青") and z<.14)
                  or (-18.18<y<-11 and x>303.65 and m=="石材 | 青灰" and z<.14))
    # Trim both hidden old paths at the edge of the engineering forecourt.
    survey_remove("草坪 · 交替汀步 · 环园路",W,
                  lambda m,x,y,z,w,d,h: abs(x-178.2)<.02 and abs(d-27.616)<.02)
    survey_remove(EDGE_WALK,W,lambda m,x,y,z,w,d,h: abs(x-178.2)<.02 and d>45)
    # Entrance cross section. Split at the last tree pit and carry the
    # crossfall to the measured joints at either side of the Ruoshui slab.
    def curb_y(x):
        return 56.51-(x-159)*.0165
    def fall(x):
        return .042+.107*max(0,min(1,(x-176.60)/4.4))
    rows = [(26.105,171.38,175.43,.0795,.108),(28.73,171.38,175.64,.087,.126),
            (33.07,171.64,175.64,.097,.126),(37.68,172.39,175.64,.108,.126),
            (42.49,173.18,175.64,.116,.126),(43.45,173.42,180.72,.115,.126),
            (47.67,174.63,180.72,.105,.125),(51.85,175.50,180.72,.071,.128),
            (55.33,175.50,180.72,.047,.141)]
    # The west walk alongside the porch already has seven stone wells.
    for i,((y,l,r,z,t),(v,u,w,p,q)) in enumerate(zip(rows,rows[1:])):
        edge_patch((l,y,z),(r,y,t),(w,v,q),(u,v,p),EDGE_PAVING)
        if i:
            edge_strip((l,y,z+.002),(r,y,t+.002),.005,EDGE_JOINT)
        if y>30:
            edge_lip((l-.05,y,z),(u-.05,v,p))
        if y>43:
            edge_lip((r+.053,y,t),(w+.053,v,q))
    build([(175.64,42.49,.126),(180.72,42.49,.126),(180.72,43.45,.126)],[(0,1,2)],EDGE_PAVING)
    last = [(175.50,.047),(176.6,.06681),(180.72,.141),(181.0,.144),(181.39,.149)]
    for (x,z),(u,h) in zip(last,last[1:]):
        edge_patch((x,55.33,z),(u,55.33,h),(u,curb_y(u),fall(u)),(x,curb_y(x),fall(x)),EDGE_PAVING)
    edge_patch((175.50,curb_y(175.50),.042),(176.60,curb_y(176.60),.042),
               (176.60,60.615,.042),(175.50,60.615,.045),EDGE_PAVING)
    edge_lip((175.45,55.33,.047),(175.45,60.6,.044))
    edge_lip((180.77,55.33,.142),(181.40,56.10,.149))
    # Replace the formerly exposed end of the grass strip with a soft edge.
    for y0,y1,x0,x1 in [(43.45,47.67,180.72,180.72),(47.67,51.85,180.72,180.72),
                        (51.85,55.33,180.72,180.72)]:
        edge_patch((x0,y0,.094),(183.5,y0,-.004),(183.5,y1,-.004),(x1,y1,.094),"草地 | 冷季草")
    edge_place("shrub_02.109",183.76,48.1,.03,.62)
    edge_place("绿篱 · 修剪灌木.425",169.33,32.55,-.01,.87)
    edge_place("绿篱 · 修剪灌木.413",169.79,33.76,-.01,.86)
    rng = Random(3759)
    inv = W.inverted()
    for ob in sorted(s.objects,key=lambda o:o.name):
        if not ob.name.startswith("shrub_02."):
            continue
        x,y,z = inv @ ob.matrix_world.translation
        if 171.1<x<182.5 and 41.99<y<55.42:
            edge_place(ob,rng.uniform(182.34,185.38),rng.uniform(44.62,51.8),.04,
                       min(.66,1.18/max(.2,ob.dimensions.z)))
    survey_batch(EDGE_FLAG,"全景 13、37、39，P1046030，2023-04-26《东门到国旗》。路口无横向石条，门廊侧保留树穴。边界宽度和坡度估算。",floor_space=W)


EDGE_PATHS = ("红砖园路 · 竹林与多处分岔","卵石园路 · 绕树环道","沿路红砖侧石")
EDGE_DORM_WALK = "公寓区 · 楼间横道、草坪晾晒架、路沿和铺装"


def edge_walk_joints():
    # All three finishes use the same cut. In particular the red edging
    # must die into the joint, not form a second kerb across an entrance.
    for label in (*EDGE_PATHS,EDGE_DORM_WALK):
        obj = s.objects[label]
        mesh = obj.data
        assert mesh.users==1
        xf = W.inverted() @ obj.matrix_world
        local = xf.inverted()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        bm.transform(xf)
        dorm = label==EDGE_DORM_WALK
        if dorm:
            # Only the short diagonal across the north walk. Do not cut
            # unrelated dorm paths, posts or kerbs in the same batch.
            def diagonal():
                return [f for f in bm.faces if mesh.materials[f.material_index].name=="广场砖2"
                        and 137<f.calc_center_median().x<170 and 107<f.calc_center_median().y<117]
            for y in (110.8,115.2):
                faces = diagonal()
                edges = {e for f in faces for e in f.edges}
                part = {v for e in edges for v in e.verts}
                bmesh.ops.bisect_plane(bm,geom=list(part)+list(edges)+faces,
                                       plane_co=(0,y,0),plane_no=(0,1,0),dist=.00003)
            # Bisect resets BMVert.tag. Re-select the clipped pieces by material.
            crossings = [f for f in diagonal() if 110.8001<f.calc_center_median().y<115.1999]
            assert crossings
            bmesh.ops.delete(bm,geom=crossings,context="FACES")
            for v in {v for f in diagonal() for v in f.verts}:
                v.co.z -= .052*max(0.,1.-min(abs(v.co.y-110.8),abs(v.co.y-115.2))/1.65)
        else:
            # Add a short landing on the garden side before lifting the
            # cut edge. A long triangle must not tilt an entire branch.
            for ax,value,sign in [(1,30.375,1),(1,110.8,-1),(0,79.15,1)]:
                normal = Vector((0,0,0))
                normal[ax] = sign
                for dist in (0.,1.95):
                    bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),
                                           plane_co=normal*(value*sign+dist),plane_no=normal,
                                           dist=.00003,clear_inner=dist==0.)
            for v in bm.verts:
                x,y,z = v.co
                gap,h = min((y-30.375,.110),(110.8-y,.030),(x-79.15,.030))
                v.co.z += (h-z)*max(0.,min(1.,1.-gap/1.95))
            bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
            bm.normal_update()
            # Solidify down into the bed, including reversed pebble faces.
            for face in bm.faces:
                if face.normal.z<0:
                    face.normal_flip()
        bm.transform(local)
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()


def edge_south_walk():
    # In panorama 13 the light paving is above the asphalt. The original
    # rectangular slab extended under both the drive and the building.
    survey_remove(EDGE_WALK,W,lambda m,x,y,z,w,d,h: abs(y-27.5)<.01 and w>100)
    front,back = 26.757,30.375
    cx,cy = 169.407,28.73
    r = cy-front
    # 2023-04-24 英才楼, 36.3 s: the west end turns north at Weixue.
    # The former asphalt block ran through the verge and into the building.
    yard = s.objects[EDGE_YARD]
    xf = W.inverted() @ yard.matrix_world
    local = xf.inverted()
    moved = 0
    for v in yard.data.vertices:
        p = xf@v.co
        if abs(p.x-55.82)<.002 and 21.99<p.y<26.76:
            p.x = 61.58
            v.co = local@p
            moved += 1
    assert moved==4
    yard.data.update()
    edge_patch((61.58,front,.076),(66.60,front,.076),(66.57,28.76,.044),(61.67,28.76,.044),"路面 | 沥青")
    # Match the 15 cm square units and occasional red cross visible in
    # panorama 94. The darker bed occupies only the recessed grout lines.
    start = 68.57
    bed = "英才 · 砖缝"
    def level(y):
        if y<=cy:
            return .163-.012*(y-front-.122)/(cy-front-.122)
        return .151-.041*(y-cy)/(back-cy)
    edge_lip((start,front+.061,.166),(cx,front+.061,.166),.122,0.)
    edge_patch((start,front-.157,.077),(cx,front-.157,.077),(cx,front,.079),(start,front,.079),EDGE_KERB)
    for y,v in [(front+.122,cy),(cy,back)]:
        edge_patch((start,y,level(y)-.005),(cx,y,level(y)-.005),
                   (cx,v,level(v)-.005),(start,v,level(v)-.005),bed)
    edge_patch((71.04,back,.110),(cx,back,.110),(cx,back,-.02),(71.04,back,-.02),EDGE_KERB)
    def paving(x0,x1,y0,y1,height):
        rng = Random(9423)
        n,m = round((x1-x0)/.15),round((y1-y0)/.15)
        dx,dy = (x1-x0)/n,(y1-y0)/m
        for j in range(m):
            y,v = y0+j*dy+.003,y0+(j+1)*dy-.003
            z,h = height(y),height(v)
            for i in range(n):
                x,u = x0+i*dx+.003,x0+(i+1)*dx-.003
                cross = 1<j<m-2 and abs((i+2)%12-6)+abs((j-5)%12-6)==1
                mat = "英才 · 赭红十字砖" if cross else "英才 · 广场方砖"+str(rng.randrange(4))
                build([(x,y,z),(u,y,z),(u,v,h),(x,v,h)],[(0,1,2,3)],mat)
    paving(start,cx,front+.122,back,level)
    # West radius, the level at the two tangent points and the return
    # to the pre-existing northbound walk are shared by both surfaces.
    west = 66.57
    wy = front+2.
    def west_arc(i,inset):
        a = pi*i/24
        return start-(2.-inset)*cos(a),wy-(2.-inset)*sin(a),.166
    for j in range(12):
        a,b = west_arc(j,0.),west_arc(j+1,0.)
        u,v = west_arc(j,.122),west_arc(j+1,.122)
        edge_patch(a,b,v,u,EDGE_KERB)
        edge_patch((*a[:2],-.01),(*b[:2],-.01),b,a,EDGE_KERB)
        build([(start,wy,level(wy)),u,v],[(0,1,2)],EDGE_TILE)
        build([(west,front,.076),(*b[:2],.044+.032*(j+1)/12),(*a[:2],.044+.032*j/12)],
              [(0,1,2)],"路面 | 沥青")
    # Match the lane level at the foot of the kerb and lower the far end
    # of the pedestrian return to meet the existing walkway.
    def turn(y):
        return .163-.142*max(0.,(y-37.98)/(41.3-37.98))
    edge_patch((west+.122,wy,.163),(start,wy,level(wy)),(start,back,.110),(west+.122,back,.110),EDGE_TILE)
    for a,b in ((wy,37.98),(37.98,41.3)):
        edge_lip((west+.061,a,turn(a)+.003),(west+.061,b,turn(b)+.003),.122,0.)
    for a,b in ((back,37.98),(37.98,41.3)):
        z = .110 if a==back else turn(a)
        h = turn(b)
        edge_patch((west+.122,a,z-.005),(71.04,a,z-.005),(71.04,b,h-.005),(west+.122,b,h-.005),bed)
        edge_patch((71.04,a,-.02),(71.04,b,-.02),(71.04,b,h),(71.04,a,z),EDGE_KERB)
        paving(west+.122,71.04,a,b,lambda y:z+(h-z)*(y-a)/(b-a))
    # Radius shares the tangent and final level of the existing flag-side
    # concrete approach. The paving fans into a lowered flush crossing.
    def arc(i,width=0.):
        a = i*pi/24
        return (cx+(r-width)*sin(a),cy-(r-width)*cos(a),.166-.079*(1-cos(a))**2)
    centre = (cx,cy,.151)
    corner = (171.38,front,.08136)
    for j in range(12):
        a,b = arc(j),arc(j+1)
        u,v = arc(j,.122),arc(j+1,.122)
        edge_patch(a,b,v,u,EDGE_KERB)
        edge_patch((*a[:2],-.01),(*b[:2],-.01),b,a,EDGE_KERB)
        build([centre,u,v],[(0,1,2)],EDGE_TILE)
        build([corner,(*b[:2],.076+.011*((j+1)/12)**2),(*a[:2],.076+.011*(j/12)**2)],
              [(0,1,2)],"路面 | 沥青")
    x = 171.38+.26*(back-cy)/4.34
    t = .087+.010*(back-cy)/4.34
    edge_patch(centre,arc(12,.122),(x-.122,back,t),(cx,back,.110),EDGE_TILE)
    edge_patch(arc(12,.122),arc(12),(x,back,t),(x-.122,back,t),EDGE_KERB)
    edge_patch((cx,back,.110),(x,back,t),(x,back,-.02),(cx,back,-.02),EDGE_KERB)


def edge_whitewash(ob,idx):
    # Copy only the bark below the paint line. Shared source trees and all
    # non-street instances retain the original trunk material.
    xf = W.inverted() @ ob.matrix_world
    normals = xf.to_3x3().inverted().transposed()
    top = 1.29+.061*sin(idx*2.31)
    for face in ob.data.polygons:
        if "trunk" not in ob.data.materials[face.material_index].name:
            continue
        src = [xf@ob.data.vertices[i].co for i in face.vertices]
        if min(p.z for p in src)>top:
            continue
        # Follow the bark normals even when the trunk leans off its pivot.
        for p,i in zip(src,face.vertices):
            p += (normals@ob.data.vertices[i].normal).normalized()*.004
        pts = []
        for a,b in zip(src,src[1:]+src[:1]):
            if a.z<top:
                pts.append(a)
            if (a.z<top)!=(b.z<top):
                pts.append(a.lerp(b,(top-a.z)/(b.z-a.z)))
        if len(pts)>=3:
            build(pts,[tuple(range(len(pts)))],"水池边 · 树干刷白")


def edge_tree_well(x,y,z,rng):
    # E13 and the south walkway looking past the square. Keep the
    # original mature tree and set low individual stones around its root.
    stone = "英才 · 砖缝" if y<40 else EDGE_KERB
    box(x,y,z-.067,1.295,1.295,.067,"校道 · 林下腐殖土")
    for sign in (-1,1):
        for j in (-1,0,1):
            box(x+sign*.688,y+j*.486,z-.041,.093,.482,.112,stone)
            box(x+j*.426,y+sign*.688,z-.041,.422,.093,.112,stone)
    for i in range(109 if y<40 else 62):
        a = i*2.399
        radius = .31+rng.random()*.272
        u,v = x+radius*cos(a),y+radius*sin(a)
        for _ in range(9):
            t = rng.uniform(0,2*pi)
            f = rng.uniform(.045,.125)
            h = rng.uniform(.155,.249) if y<40 else rng.uniform(.059,.137)
            pts = []
            for k in (0,.42,.76,1.):
                w = .008*(1-k**3)+.0003
                for side in (-1,1):
                    pts.append((u+cos(t)*f*k*k+sin(t)*w*side,v+sin(t)*f*k*k-cos(t)*w*side,
                                z-.003+h*k*(1.74-k)))
            build(pts,[(0,1,3,2),(2,3,5,4),(4,5,7,6)],"校道 · 麦冬 %d"%rng.randrange(3))


def edge_west_trees(rng):
    # Pano 81/94 and the view down from the Yingcai tower. The trees
    # in the bend are set in paving. Shrubs grow behind the walking line.
    for name,x,y,z in [("英才楼 · tree_small树冠.022",74.13,27.86,.171),
                       ("tree_small_02.134",67.72,29.31,.167),
                       ("树冠 146 · 东侧校道",67.73,36.31,.171)]:
        edge_place(name,x,y,z-.055)
        edge_tree_well(x,y,z,rng)
    for name,x,y in [("jacaranda_tree.072",81.84,38.81),("jacaranda_tree.073",85.27,39.64),
                     ("jacaranda_tree.074",87.83,36.75),("tree_small_02.178",80.96,34.22),
                     ("tree_small_02.179",71.87,40.46)]:
        edge_place(name,x,y,-.105)
    for i,n in enumerate((307,315,322,325,327,354,355,356,312,361,313,365,374,340,346,351)):
        ob = s.objects["绿篱 · 修剪灌木.%03d"%n]
        edge_place(ob,71.94+.088*sin(i*1.84),31.32+.686*i,-.026,
                   min(.63,1.44/max(ob.dimensions.x,ob.dimensions.y)))
    # Do not leave the scan's flat soil disk on top of the lawn. Preserve
    # the measured plan position and crown scale of each north-wing cedar.
    for ob in s.objects:
        if ob.name.startswith(("英才 · 雪松","英才北门 · 雪松")):
            x,y,z = W.inverted() @ ob.matrix_world.translation
            edge_place(ob,x,y,.044-.0125*ob.dimensions.z)
    bpy.context.view_layer.update()
    for i,name in enumerate(("英才楼 · tree_small树冠.022","tree_small_02.134","树冠 146 · 东侧校道")):
        edge_whitewash(s.objects[name],i)


def edge_square_walks():
    rng = Random(1326)
    edge_walk_joints()
    edge_south_walk()
    # The individual green wells by Weixue already exist in verge.py.
    # Do not put a second frame there or around trees in open grass (E39).
    for idx in range(23,33):
        name = "英才楼 · tree_small树冠.%03d"%idx
        x = 80.64+9.41*(idx-23)
        if idx==24:x = 87.91
        if idx==27:x = 115.02
        if idx==32:x = 165.86
        edge_place(name,x,27.86,.126)
        edge_tree_well(x,27.86,.171,rng)
    bpy.context.view_layer.update()
    for idx in range(23,33):
        edge_whitewash(s.objects["英才楼 · tree_small树冠.%03d"%idx],idx)
    edge_west_trees(rng)
    for name,x,y in [("tree_small_02.117",169.36,32.86),("tree_small_02.118",160.43,33.13),
                     ("jacaranda_tree.060",146.83,34.68)]:
        edge_place(name,x,y,.014)
    for idx,x,y in [(348,70.42,107.50),(375,72.03,107.91)]:
        edge_place("绿篱 · 修剪灌木.%03d"%idx,x,y,-.016,.83)
    edge_place("jacaranda_tree.034",139.03,106.36,-.041)
    edge_place("jacaranda_tree.051",145.19,105.12,-.043)
    edge_place("宿舍 · 乔木.093",118.65,118.16,.08)
    # The end of the crosswalk was embedded in the dorm lawn. Terminate at
    # the foot of the short north-south access road and keep the red paths.
    for n in range(103,118):
        name = "宿舍 · 乔木.%03d"%n
        x,y,z = W.inverted() @ s.objects[name].matrix_world.translation
        x = {103:75.08,104:82.66,110:121.05,111:125.08}.get(n,x)
        edge_place(name,x,114.30,.078)
        edge_tree_well(x,114.30,.038,rng)
    for i,x,y in [(316,155.0,108.26),(366,135.5,105.54),(382,152.9,105.79),
                  (451,139.47,107.55),(456,145.08,107.11)]:
        edge_place("宿舍 · 乔木.%03d"%i,x,y,.04)
    for y0,y1,x0,x1,z0,z1 in [(115.195,118.61,112.964,116.92,.031,.112),
                                (111.2,114.7,68.84,72.86,.084,.031)]:
        if x0>100:
            edge_patch((x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1),EDGE_PAVING)
        else:
            edge_patch((x0,y0,z0),(x1,y0,z1),(x1,y1,z1),(x0,y1,z0),EDGE_PAVING)
    survey_batch(EDGE_PITS,"全景 13 和 2023 年航拍。南侧浅灰步道高于沥青，低矮深色树池，树干下部刷白。坡度、路缘高度及北侧遮挡处的树池按同类路段估算。",floor_space=W)

def edge_woodland():
    # The course ends flush with the north-south drive. Do not continue the
    # vehicle route across the lawn or into Zhuoyue's raised flower bed.
    rng = Random(42623)
    inv = W.inverted()
    left,right = 305.10,310.45
    def level(y):
        if y>-15.88:
            return .107+.006*(-y-11.8)/4.08
        return .113+.040*min(1.,(-y-15.88)/15.872)
    def road(y):
        k = min(1.,max(0.,(y+18.56)/6.76))
        return left-.21*k,right-1.93*k
    stations = [-68.65,-63.28,-58.16,-52.81,-47.53,-42.26,-37.04,-34.67,-32.61,-31.752,
                -29.42,-24.10,-18.56,-15.88,-11.80]
    # Gently fan the last section towards the existing southern end.
    for i,(a,b) in enumerate(zip(stations,stations[1:])):
        l,r = road(a)
        u,v = road(b)
        h,t = level(a),level(b)
        edge_patch((l,a,h),(r,a,h),(v,b,t),(u,b,t),EDGE_PAVING)
        if i and a not in (-31.752,-15.88):
            edge_strip((l,a,h+.002),(r,a,h+.002),.005,EDGE_JOINT)
        if -31.752<=a<-18.56:
            edge_lip((l-.055,a,h),(u-.055,b,t),rise=.06)
        if a!=-34.67:
            edge_lip((r+.051,a,h),(v+.051,b,t),rise=.064)
        # Allow the grass to meet the back of the curb at grade.
        if a!=-34.67:
            edge_patch((r+.10,a,h+.013),(r+1.24,a,-.026),(v+1.24,b,-.026),
                       (v+.10,b,t+.013),"草地 | 冷季草")
    # Flush west turn onto the original service lane, beyond the old radius.
    edge_patch((303.4,-18.56,.118),(left,-18.56,level(-18.56)),(304.89,-11.80,.107),
               (303.62,-14.2,.111),EDGE_PAVING)
    edge_lip((left,-68.697,.153),(right,-68.697,.153))
    # The path crosses the tree belt and the existing west drive separately.
    # Keep the 3.2 m clear strip at the north end of the planter as the landing.
    path = [(310.45,-33.64,.153),(315.3,-32.11,.122),(321.7,-28.15,.103),
            (326.2,-25.7,.096),(330.6,-22.28,.085),(336.54,-17.15,.081),
            (340.78,-14.49,.068),(344.55,-13.13,.041)]
    def centre(x):
        return float(np.interp(x,*zip(*[(a,b) for a,b,_ in path])))
    for row in (path,[(350.899,-13.13,.041),(354.81,-13.02,.054),(357.9,-12.93,.076)]):
        for (x,y,z),(u,v,h) in zip(row,row[1:]):
            segments = max(1,round((u-x)/.565))
            def point(t,dy):
                return (x+t*(u-x),y+t*(v-y)+dy,z+t*(h-z))
            for j in range(segments):
                p,q = j/segments,(j+1)/segments
                edge_patch(point(p,-.826),point(q,-.826),point(q,.826),point(p,.826),EDGE_TILE)
            for side in (-1,1):
                edge_lip(point(0,side*.865),point(1,side*.865),.087,.008)
    # The opposite edge of the landing ends at the original three side steps.
    # Trees at the old fence line formerly came in near coincident pairs.
    # Use the second trunks for the canopy visible behind the first row.
    places = [(313.01,-65.52),(321.3,-62.9),(312.67,-60.47),(328.56,-58.71),
              (313.14,-55.41),(334.1,-53.12),(312.75,-50.47),(322.74,-50.82),
              (312.22,-45.58),(330.29,-45.19),(313.06,-40.12),(324.18,-41.41),
              (313.12,-37.22),(334.94,-34.0),(327.09,-32.08),(336.15,-26.08),
              (313.06,-26.48),(327.85,-18.23)]
    for i,(x,y) in enumerate(places,154):
        edge_place("工训 · 林带树冠.%03d"%i,x,y,-.023)
    for n,x,y in [(285,331.3,-12.4),(286,325.6,-11.8),(289,334.94,-10.46),
                  (290,329.4,-28.86),(292,337.52,-40.94),(293,323.21,-35.09),
                  (295,333.35,-29.19),(298,334.43,-47.75),(301,336.62,-58.24)]:
        edge_place("林带 · 补冠.%03d"%n,x,y,-.028)
    for n,x,y in [(74,313.68,-17.81),(75,318.1,-22.19),(76,317.23,-35.81),(77,318.68,-42.88)]:
        edge_place("东区 · 乔木.%03d"%n,x,y,-.021)
    edge_place("工训 · 场边疏枝树.002",299.74,-28.32,-.021)
    # The signed south entrance has no tree in the middle of the opening.
    for ob in sorted(s.objects,key=lambda o:o.name):
        if not ob.name.startswith("组团 · 灌木."):
            continue
        xf = inv @ ob.matrix_world
        x,y,z = xf.translation
        if not (302.9<x<345.2 and -69.4<y<-11.62 and (x<313 or abs(y-centre(x))<3.1)):
            continue
        x,y = rng.uniform(312.3,342.2),rng.uniform(-65.4,-16.1)
        if abs(y-centre(x))<3.28:
            y = centre(x)-rng.uniform(3.34,6.02)
        low = min((xf @ Vector(p)).z for p in ob.bound_box)
        scale = min(.82,rng.uniform(.51,1.12)/max(.3,ob.dimensions.z))
        edge_place(ob,x,y,(z-low)*scale-.045,scale)
    obj = survey_batch(EDGE_WOODS,"校友停车场照片及穿林路标注、全景 25，2023-04-26《厚德》《卓越楼》和 DJI_0116。林下折点、树位及西阶落点推定。",floor_space=W)
    obj["林间路中心线"] = [list(p) for p in path]


def edge_weixue():
    # E27 has the same gray brick path on both sides of the crossing.
    # Continue the existing western footpath into the original curved walk.
    rng = Random(109)
    inv = W.inverted()
    for ob in sorted(s.objects,key=lambda o:o.name):
        if not ob.name.startswith(("为学 · shrub.","为学 · 绿篱 ·","树冠 039","复冠 · 西北草地边.016")):
            continue
        x,y,z = inv @ ob.matrix_world.translation
        if -68<x<-58.6 and 17.59<y<25.37:
            if ob.name.startswith(("树冠","复冠")):
                edge_place(ob,x+1.6,y+3.2,z)
            else:
                edge_place(ob,rng.uniform(-66.1,-62.8),rng.uniform(25.45,28.48),z,.86)
        elif -41.4<x<-32 and 22<y<27.9:
            edge_place(ob,rng.uniform(-52.6,-32.95),rng.uniform(18.9,21.1),z,.88)
    # Give the front hedge a shallow crescent while keeping the fork between
    # the two animals. Carry the twig and woody layers with the leaf shell.
    for name in EDGE_HEDGES:
        ob = s.objects[name]
        mat = inv @ ob.matrix_world
        delta = mat.to_3x3().inverted() @ Vector((0,1,0))
        for v in ob.data.vertices:
            p = mat @ v.co
            a,b = (-58.33,-48.34) if p.x<-47.86 else (-47.38,-33.93)
            k = max(0.,min(1.,(p.x-a)/(b-a)))
            v.co += delta*(3.52*k*(1-k)-.36)
        ob.data.update()
    points = [(-70.36,20.04,.156),(-69.29,20.04,.14),(-67.56,20.04,.091),
              (-65.42,20.50,.079),(-63.28,21.44,.077),(-61.18,22.76,.074),
              (-59.16,23.96,.072),(-57.87,24.74,.068),(-56.98,25.01,.062)]
    for (x,y,z),(u,v,h) in zip(points,points[1:]):
        edge_patch((x,y-.727,z),(u,v-.727,h),(u,v+.727,h),(x,y+.727,z),EDGE_TILE)
        for sign in (-1,1):
            edge_lip((x,y+.782*sign,z),(u,v+.782*sign,h),.115,.008,"石材 | 浅灰")
    # A second bench looks across the lower branches. The one at the east
    # end and the original pair of uplights are already present.
    x,y = -56.72,26.28
    stone = "东区 · 芝麻灰踏步"
    for sg in (-1,1):
        box(x+sg*.691,y,.024,.112,.447,.417,stone)
        box(x+sg*.691,y-.176,.364,.097,.10,.505,stone)
    box(x,y,.421,1.92,.475,.079,stone)
    for z in (.584,.743):
        box(x,y-.203,z,1.92,.073,.127,stone)
    survey_batch(EDGE_WEST,"2023-04-26 DJI_0109 00:03、DJI_0108、全景 27 和 80。西园灰砖接入既有林缘步道，坐凳位置、树篱弧度按画面估计。",.002)

def edge_shutter():
    # In E13 the door remains visible BEYOND the west columns. Its two lines
    # can also be seen from the flag in E37/P1046030. On this plan the axis
    # meets the second bay of the low annex, not the workshops to the east.
    inv = W.inverted()
    cx,fy = 175.952,-50.345
    wall = "英才 | 冷白竖条面砖 · V6"
    def old_window(m,x,y,z,w,d,h):
        return ((abs(x-cx)<1.913 and -52.40<y<-50.20 and z<3.62 and w<4.36)
                or (abs(x-171.78)<.01 and w>20 and z<1.06))
    survey_remove(EDGE_FACE,W,old_window)
    # Replace just the lost portion of the continuous low sill; side returns,
    # the other four windows and the continuous lintel remain unchanged.
    for a,b in ((161.35,cx-1.866),(cx+1.866,182.21)):
        box((a+b)/2,-50.518,.0,b-a,.345,1.052,wall)
    silver = "厚德 · 银白金属"
    dark = "工训 · 槽缝"
    box(cx,fy-.126,.076,3.74,.082,3.429,dark)
    for j in range(39):
        z = .124+j*.0852
        # Shallow rolled joint, recessed by a few millimetres. The printed
        # face remains on the ribs and the side runners cover the cut ends.
        box(cx,fy-.064,z,3.646,.052,.083,silver)
        box(cx,fy-.038,z+.001,3.646,.006,.006,"英才 | 铝合金窗框")
    for sign in (-1,1):
        box(cx+sign*1.827,fy-.018,.085,.093,.139,3.379,"英才 | 铝合金窗框")
        box(cx+sign*1.781,fy-.018,.093,.016,.073,3.32,dark)
    box(cx,fy+.019,3.399,3.83,.224,.168,silver)
    box(cx,fy+.011,.085,3.607,.060,.055,dark)
    box(cx,fy+.198,.055,3.78,.556,.044,"工训 · 旧混凝土")
    for line,w,z in [("教 育 部",1.36,2.422),("疏浚工程中心",2.64,1.926)]:
        survey_caption(line,W@pose(cx,fy-.031,z,pi),w,.316,"蓝色烤漆楼名",.004)
    # Keep the legible face and the apron free of trees. Move paired foliage
    # with the trunk. The roadway is continuous to the sill, without a step.
    for n in ("英才楼 · 深绿树冠.025","英才楼 · 复冠.022",
              "英才楼 · 深绿树冠.027","英才楼 · 复冠.024"):
        x,y,z = inv @ s.objects[n].matrix_world.translation
        edge_place(n,x+3.56,y,z)
    edge_place("工训 · 侧门阔叶树.002",180.09,-18.57,.127)
    ob = survey_batch(EDGE_DOOR,"P1046030 的两行蓝字、全景 13 柱廊向南和 37 旗杆路口。沿路尽头北向开间为视线推定。")
    ob["可辨字样"] = "教育部 / 疏浚工程中心"


def edge_service_lane():
    """E13 looks south along a continuous blacktop past the workshop entrance."""
    asphalt = "路面 | 沥青"
    west, east, grade = 171.38, 175.641, .079
    head, foot, stop = -7.745, -15.12, 181.646
    # The side gate is 52 mm higher than the road at its hinges.
    survey_remove(EDGE_GATE,W,lambda m,x,y,z,w,d,h:
                  m==asphalt and abs(x-177.9785)<.01 and abs(y+11.3775)<.01)
    def adjust(label,edit):
        ob = s.objects[label]
        xf = W.inverted() @ ob.matrix_world
        local = xf.inverted()
        count = 0
        for v in ob.data.vertices:
            p = xf @ v.co
            if edit(p):
                v.co = local @ p
                count += 1
        assert count,label
        ob.data.update()
    def gate(p):
        if abs(p.x-176.21)<.002 and min(abs(p.y+16.492),abs(p.y+7.425))<.002:
            p.x = stop
            return True
    adjust(EDGE_GATE,gate)

    # End the original north road at the pavement return. The two west
    # aprons finish at its edge, with no narrow bands running across it.
    def yards(p):
        if abs(p.y+52.215)<.002 and min(abs(p.x-west),abs(p.x-176.04))<.002:
            p.y = head
            if p.x>175:
                p.x = east
            return True
        if abs(p.x-176.04)<.002 and abs(p.y-26.175)<.002:
            p.x = east
            return True
        if abs(p.x-175.49)<.002 and min(abs(p.y+15.909),abs(p.y+11.613))<.002:
            p.x = west
            p.z -= .003
            return True
        if min(abs(p.x-171.76),abs(p.x-164.64))<.002 and min(abs(p.y+52.795),abs(p.y+11.685))<.002:
            if p.y>-12:
                p.y = -15.909
            if p.x>170:
                p.x = west
                p.z -= .006
            return True
    adjust(EDGE_YARD,yards)

    def level(x):
        return grade+(.131-grade)*max(0.,min(1.,(x-east)/(stop-east)))

    # The two grates and the leaves must sit on the new surface too.
    def grate(p):
        if abs(p.x-175.225)<.29 and abs(p.y+13.31)<.27 and p.z<.18:
            p.z -= .061
            return True
    adjust("工训 · 场边树床、门前雨水篦与井盖",grate)
    adjust("工训门外 · 树干石灰涂层与嵌平井盖",grate)
    def leaves(p):
        if 171.3<p.x<181.45 and -15.55<p.y<-7.76 and .145<p.z<.149:
            p.z += level(p.x)-.145
            if p.y<foot+.04:
                p.y += .49
            return True
    adjust("工训 · 校道边树池、缘石及秋叶",leaves)

    # The main drive stays level from the porch to the loading area. Only
    # the side road rises, using its entire length from the gutter to the gate.
    stations = [(head,east,grade),(-11.613,east,grade),(foot,east,grade),
                (-15.909,east,grade),(-21.,176.04,grade),(-40.46,176.04,grade),
                (-49.869,177.842,.099),(-50.345,177.842,.099)]
    for (y,x,z),(v,u,h) in zip(stations,stations[1:]):
        def section(row):
            a,b,c = row
            return [(west,a,grade),(174.062,a,c),(b,a,c)]
        a,b = section((y,x,z)),section((v,u,h))
        for i in range(1 if v<-50 else 2):
            edge_patch(b[i],b[i+1],a[i+1],a[i],asphalt)
        if y<=foot:
            edge_lip((x+.054,y,z),(u+.054,v,h),.108,.058)
    edge_patch((east,foot,grade),(stop,foot,.131),(stop,head,.131),(east,head,grade),asphalt)
    edge_lip((east+.06,foot-.055,grade),(stop,foot-.055,.131),.11,.061)
    # A shallow stone edge along the planted west side curves back into
    # the side path, instead of leaving a raised square turf corner.
    edge_lip((west-.053,12.60,grade),(west-.053,-10.76,grade),.106,.066)
    arc = [(west-.853+.853*cos(t),-10.76-.853*sin(t),grade)
           for t in np.linspace(0,pi/2,10)]
    for p,q in zip(arc,arc[1:]):
        build([p,q,(west,-11.613,grade)],[(0,1,2)],asphalt)
        edge_lip(p,q,.106,.066)
    edge_lip((west-.853,-11.56,grade),(170.2,-11.56,grade),.106,.066)

    # Five existing trunks stand in the paved strip in front of the east annex.
    for x,y in [(165.13,-26.605),(169.39,-24.775),(169.72,-33.975),
                (170.39,-40.595),(169.025,-45.639)]:
        box(x,y,.076,1.18,1.18,.012,"校道 · 林下腐殖土")
        for side in (-1,1):
            box(x+.626*side,y,.051,.076,1.33,.069,EDGE_KERB)
            box(x,y+.626*side,.051,1.18,.076,.069,EDGE_KERB)
    survey_batch(EDGE_LANE,"全景 13 南望、P1046030。直行沥青连续，侧门内高差在整个支路上消化。门前坡度、树池及转角半径推定。",floor_space=W)


def edge_ruoshui_shutter():
    """The unlettered door behind the trees in P1804530–P1804540."""
    cx,fy = (190.08+231.29)/2,41.78
    opening = 2.84
    skirt = "工训 · 青灰墙裙"
    metal = "工训 · 铝合金"
    shadow = "工训 · 槽缝"
    # Include the inset window and its artificial interior, up to 1.205 m
    # behind the facade. Retain the high window and both adjacent piers.
    def opening_parts(m,x,y,z,w,d,h):
        return (abs(x-cx)<2.32 and fy-1.23<y<fy+.32 and .8<z<4.03 and w<4.50
                or m==skirt and abs(x-cx)<.01 and abs(y-fy-.033)<.005 and w>41 and z<1.)
    survey_remove(EDGE_SHOP,W,opening_parts)
    for a,b in ((190.08,cx-opening/2),(cx+opening/2,231.29)):
        box((a+b)/2,fy+.033,.078,b-a,.104,1.004,skirt)

    # Rolled aluminium with rounded overlapping lips, compressed side guides,
    # and the narrow striped bottom rail seen through the undergrowth.
    z0,pitch,count = .238,.086,37
    top = z0+pitch*count
    # Close the two reveals and the head of the wider former window.
    for side in (-1,1):
        box(cx+side*(3.796+opening)/4,fy-.083,1.141,
            (3.796-opening)/2,.166,3.765-1.141,"工训 · 象牙抹灰")
    box(cx,fy-.083,top,opening,.166,3.765-top,"工训 · 象牙抹灰")
    box(cx,fy+.008,.125,opening+.018,.021,top-.108,shadow)
    profile = [(0,.027),(.009,.039),(.021,.042),(.064,.033),(.078,.026),(.086,.022)]
    for i in range(count):
        pts = [(cx+offset,fy+rel,z0+i*pitch+z) for z,rel in profile
               for offset in (-opening/2,opening/2)]
        build(pts,[(j,j+2,j+3,j+1) for j in range(0,len(pts)-2,2)],metal)
    for side in (-1,1):
        x = cx+side*opening/2
        box(x,fy+.044,.119,.076,.103,top-.095,skirt)
        box(x-side*.037,fy+.048,.119,.012,.048,top-.1,shadow)
    box(cx,fy+.061,top-.012,opening+.16,.162,.143,skirt)
    box(cx,fy+.043,.119,opening,.073,.119,"工训 · 炭黑橡胶")
    for x in np.arange(cx-opening/2+.049,cx+opening/2-.125,.134):
        build([(x,fy+.081,.141),(x+.046,fy+.081,.220),
               (x+.111,fy+.081,.220),(x+.065,fy+.081,.141)],[(0,1,2,3)],"工训 · 旧黄漆")
    ob = survey_batch(EDGE_ROLL,"2023-03-13 若水路移动延时 P1804530、4534、4536、4540。北工场朝若水路，穿过连续绿带可见浅色帘片和底部黄黑斜纹。中间开间和宽高按视角推定。")
    ob["卷帘中心"] = (cx,fy)


def survey_campus_edges():
    global T,collection
    prior = T,globals().get("collection")
    assert not verts
    T = W
    group("200 | 若水广场 · 校道与沿街树池")
    edge_flag_approach()
    edge_square_walks()
    edge_shutter()
    edge_service_lane()
    edge_ruoshui_shutter()
    group("201 | 卓越楼 · 学海路南端与穿林小径")
    edge_woodland()
    group("202 | 为学楼 · 西园横径")
    edge_weixue()
    T,collection = prior
    bpy.context.view_layer.update()


survey_campus_edges()
