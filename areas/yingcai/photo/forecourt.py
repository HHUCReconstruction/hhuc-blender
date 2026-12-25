"""West forecourt, survey 93 and DJI_0375. Units are metres."""
def yingcai_forecourt():
    import random
    global T, collection
    saved = T, collection
    T = W @ pose(95.85, -9.925)
    collection = s.objects['校道 · 广场南缘道路、为学楼东侧路口与西门铺地'].users_collection[0]
    rnd = random.Random(930375)
    grout, red, curb, soil, cast, oxide, milk = (
        '英才 · 砖缝', '英才 · 赭红十字砖', '英才 · 旧花岗岩边石', '英才 · 树池覆土',
        '英才 · 旧铸铁', '英才 · 井盖筋', '英才 · 树干石灰水')
    white = ['英才 · 广场方砖'+str(i) for i in range(4)]
    for name,a,b in [
            (grout,'524e49','77716a'),(red,'834641','a4675d'),(curb,'8e8980','b2aca1'),
            (soil,'483f2e','72654c'),(milk,'b5b1a4','eceadb'),
            *zip(white,('d1c9bf','c5bdb4','c8c1b9','bbb6ae'),('e6dfd7','ded8ce','e4ddd3','d6d1c9'))]:
        grain(name,a,b,.79,18,.00084)
    for name,a,b in ((cast,'393835','59534b'),(oxide,'514c43','75685a')):
        grain(name,a,b,.69,19,.0008).inputs['Metallic'].default_value = .41
    # Preserve the four surveyed trunks. The missing three use the same local
    # species and a measured pitch between the last trees on either side.
    source = s.objects['英才楼 · 深绿树冠.012']
    assert (T.inverted() @ source.matrix_world.translation - Vector((-27.381,4.848,.046))).length < .02
    pits = [(-27.07,10.672),(-27.381,4.848),(-27.45,-.345),(-27.52,-5.538),
            (-27.59,-10.731),(-27.657,-15.923),(-27.135,-21.365)]
    for i,(x,y) in enumerate(pits[2:5]):
        tree = source.copy()
        tree.name = '英才西门 · 行道树 '+str(i+1)
        source.users_collection[0].objects.link(tree)
        tree.matrix_world = T @ pose(x,y,.046,(.91,2.77,5.11)[i]) @ Matrix.Diagonal(
            tuple(a*b for a,b in zip(source.scale,(.94,.94,(1.06,.97,1.01)[i])))+(1,))
        del tree['正射参考像素']
        tree['依据'] = '全景93路缘树列、DJI_0375，沿已知两端之间等距内插'
    # Paint the actual lower trunk faces. A vertical cylinder leaves a gap
    # on a leaning trunk. Share the split mesh only within this row.
    bpy.context.view_layer.update()
    painted = {}
    for ob in list(source.users_collection[0].objects):
        p = T.inverted() @ ob.matrix_world.translation
        if not any(abs(p.x-x)<.19 and abs(p.y-y)<.19 for x,y in pits):
            continue
        original = ob.data
        if original not in painted:
            mesh = original.copy()
            mesh.name = '英才西侧涂白 · '+original.name
            slot = next(k for k,m in enumerate(mesh.materials) if m and m.name.endswith('_trunk'))
            paint = len(mesh.materials)
            mesh.materials.append(M[milk])
            bm = bmesh.new()
            bm.from_mesh(mesh)
            low = [f for f in bm.faces if f.material_index==slot and min(v.co.z for v in f.verts)<.7]
            geom = low+list({e for f in low for e in f.edges})+list({v for f in low for v in f.verts})
            bmesh.ops.bisect_plane(bm,geom=geom,dist=.00001,plane_co=(0,0,.595),plane_no=(0,0,1))
            count = 0
            for f in bm.faces:
                if f.material_index==slot and f.calc_center_median().z < .595:
                    f.material_index = paint
                    count += 1
            assert count>10,original.name
            bm.to_mesh(mesh)
            bm.free()
            mesh.update()
            painted[original] = mesh
        ob.data = painted[original]
    # Keep the shrub mass at the north end of the walk, not on the tile path.
    for ob in list(source.users_collection[0].objects):
        if not ob.name.startswith(('英才 · 绿篱','英才 · shrub')):
            continue
        p = T.inverted() @ ob.matrix_world.translation
        if -28 < p.x < -24 and 5.7 < p.y < 9.1:
            ob.location += T.to_3x3() @ Vector((3.24,7.84,0))

    dx,dy = 10.79/72,35.51/237
    def xy(i,j):
        return -29.25+i*dx,-21.52+j*dy
    def top(x0,y0,x1,y1,z,m):
        build([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m)
    # Match the units to paving joints, including the two different inspection
    # hatches south of the line of sight and the round lid north of it.
    hatches = [(19,116,6,5),(23,121,6,5)]
    xc,yc = xy(12,159)
    for i in range(72):
        for j in range(237):
            x,y = xy(i,j)
            u,v = x+dx/2,y+dy/2
            if (x>-22.47 and -8.2<v<4.77) or any(abs(u-a)<.63 and abs(v-b)<.63 for a,b in pits):
                continue
            if any(a<=i<a+w and b<=j<b+h for a,b,w,h in hatches):
                continue
            if (u-xc)**2+(v-yc)**2 < .35**2:
                continue
            # Four red units around a pale centre. Alternate rows are offset.
            a,b = (i-3)%12, (j-1)%12
            flower = min(abs(a-6)+abs(b-6),min(a,12-a)+min(b,12-b))==1
            tone = red if flower else rnd.choices(white,(4,3,4,1))[0]
            top(x+.0038,y+.0038,x+dx-.0038,y+dy-.0038,.083,tone)
    tiles = flush('英才西门 · 灰白格砖与错列红十字')
    tiles['依据'] = '全景93正侧面及DJI_0375，铺砖节距约15厘米，保留浅色花心'
    # Continuous recessed joint bed. Pits have a soil surface and stone returns.
    box(-23.855,-3.765,.073,10.79,35.51,.006,grout)
    for i,(x,y) in enumerate(pits):
        box(x,y,.076,1.283,1.283,.068,soil)
        for sign in (-1,1):
            for side in range(2):
                u = sign*.68
                box(x+(u if side else 0), y+(0 if side else u), .079,
                    .113 if side else 1.474, 1.244 if side else .113, .138,curb)
    flush('英才西门 · 七处树池和嵌缝')

    for idx,(a,b,w,h) in enumerate(hatches):
        x,y = xy(a+w/2,b+h/2)
        ww,hh = w*dx,h*dy
        box(x,y,.072,ww,hh,.010,cast)
        box(x,y,.082,ww-.073,hh-.073,.0015,oxide if idx else cast)
        for sign in (-1,1):
            box(x+sign*(ww/2-.014),y,.082,.019,hh,.002,oxide)
            box(x,y+sign*(hh/2-.014),.082,ww-.052,.019,.002,oxide)
        for j in range(-6,7):
            for k in range(-5,6):
                u,v = x+.059*j,y+.056*k
                if k==0 and abs(j)<2:
                    continue
                rod((u-.014,v-.011,.083),(u+.014,v+.011,.083),.0026,oxide,5)
                rod((u+.014,v-.011,.083),(u-.014,v+.011,.083),.0026,oxide,5)
        for sign in (-1,1):
            box(x+sign*.226,y,.0835,.064,.019,.0009,seal)
    cyl(xc,yc,.076,.434,.008,cast,64)
    cyl(xc,yc,.084,.388,.0007,oxide,64)
    cyl(xc,yc,.0847,.369,.0005,cast,64)
    for r in (.082,.284,.34):
        p = [(xc+r*cos(t*tau/48),yc+r*sin(t*tau/48),.085) for t in range(49)]
        for a,b in zip(p,p[1:]):
            rod(a,b,.0023,oxide,5)
    for t in np.arange(0,tau,.0982):
        rod((xc+.114*cos(t),yc+.114*sin(t),.085),
            (xc+.258*cos(t+.067),yc+.258*sin(t+.067),.085),.0025,oxide,5)
    hatch = flush('英才西门 · 一圆两方铸铁检修盖')
    hatch['铺地标高'] = .083

    # The curb returns are tangent to both straight edges. No old kerb across
    # the junction and no overlapping asphalt strips on the turning arcs.
    collection = s.objects['广场北门 · 独立挑窗与凹入门洞'].users_collection[0]
    for sign,cx in ((1,38.91),(-1,48.16)):
        def arc_point(r,theta):
            return cx+sign*r*cos(theta),29.54+r*sin(theta)
        for k in range(14):
            a,b = k*pi/28, (k+1)*pi/28
            poly([arc_point(r,t) for r,t in ((2.316,a+.0009),(2.4835,a+.0009),
                  (2.4835,b-.0009),(2.316,b-.0009))],.074,.109,curb)
            x0,y0 = arc_point(2.4,a)
            x1,y1 = arc_point(2.4,b)
            edge = 41.31 if sign>0 else 45.72
            points = [(x0,y0,.081),(edge,y0,.081),(edge,y1,.081),(x1,y1,.081)]
            if k==0 and sign>0:
                points.pop(0)
            order = tuple(range(len(points)))
            build(points,[order if sign>0 else order[::-1]],'路面 | 沥青')
    flush('英才北门 · 车道喇叭口与双弧缘石')
    T,collection = saved


yingcai_forecourt()
