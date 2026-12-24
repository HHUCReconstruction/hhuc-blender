"""Through-glazed reading floors. The outer bays are surveyed, room layouts inferred."""
import bmesh
from mathutils.bvhtree import BVHTree


def open_reading_windows():
    # These are separate mesh islands in the original facade. Preserve the
    # frame, sill, weathering UVs and slab edges instead of cutting a new grid.
    east = "东阅览室 · 三开间和退台"
    tower = "塔楼 · 两列高窗向采光顶"
    rear = "后翼 · 圆角窗侧阅览室"
    west = "五层阅览室 · 八开间逐层出挑"
    bays = {east:15, "东阅览室 · 北窗":15, tower:12, "塔楼 · 后院五列方窗":40,
            "塔楼 · 背部上层窗":3, rear:28, "后院 · 三列连续窗":21, west:0}
    # Lower-left corners of the three solid infill blocks sharing masonry
    # materials with real walls. The curved tower nose is kept intact.
    fillers = {tower:[(16.267,100.12)], rear:[(1.263,109.972),(1.018,110.11)]}
    for label,count in bays.items():
        obj = s.objects[label]
        mesh = obj.data
        xf = inv @ obj.matrix_world
        xfi = xf.inverted()
        bm = bmesh.new()
        bm.from_mesh(mesh)
        interior = bm.faces.layers.int.new("RevealInterior")
        remove = []
        boards = cores = narrowed = 0
        pending = set(bm.verts)
        while pending:
            stack = [pending.pop()]
            island = set(stack)
            while stack:
                v = stack.pop()
                for edge in v.link_edges:
                    other = edge.other_vert(v)
                    if other in pending:
                        island.add(other)
                        stack.append(other)
                        pending.remove(other)
            if len(island)!=8:
                continue
            material = mesh.materials[v.link_faces[0].material_index].name
            if material=="黑色密封胶":
                remove.extend(island)
                boards+=1
                continue
            points = [(v,xf @ v.co) for v in island]
            xyz = np.array([p for v,p in points])
            lo,hi = xyz.min(0),xyz.max(0)
            filler = any(np.max(np.abs(lo[:2]-corner))<.002 for corner in fillers.get(label,()))
            if material=="暗部" or (filler and hi[2]-lo[2]>20):
                remove.extend(island)
                cores+=1
            elif label in (east,west) and material=="馆 | 白色小面砖":
                # The previous massing extended the reveals through the whole
                # cantilever (up to 4.10 m). Keep the outward face fixed.
                inner = 110.009 if label==east else 89.423
                if abs(hi[1]-inner)<.002 and hi[1]-lo[1]>.5:
                    for face in {f for v in island for f in v.link_faces}:
                        if not all(abs((xf @ v.co).y-lo[1])<.002 for v in face.verts):
                            face[interior]=1
                    for v,p in points:
                        if abs(p.y-inner)<.002:
                            p.y=lo[1]+.363
                            v.co=xfi @ p
                    narrowed+=1
        assert boards==count and cores=={east:2,tower:2,rear:2}.get(label,0), (label,boards,cores)
        if label in (east,west):
            assert narrowed==4*(15 if label==east else 40),(label,narrowed)
        bmesh.ops.delete(bm,geom=remove,context="VERTS")
        if narrowed:
            # The photo shows painted internal returns, not exterior tile.
            mesh.materials.append(M[plaster])
            for face in bm.faces:
                if face[interior]:
                    face.material_index=len(mesh.materials)-1
        bm.faces.layers.int.remove(interior)
        bm.to_mesh(mesh)
        bm.free()
        for j,m in enumerate(mesh.materials):
            if m.name.startswith("阅览窗"):
                mesh.materials[j]=M["馆内 | 烟灰窗玻璃"]
        mesh.update()
        obj["可透视窗组"]=count or 40
    return sum(bays.values())


def furnish_reading_floors():
    group("204 | 图书馆 · 西阅览楼与东刊阅室")
    seed = random.Random(1124)
    original = s.objects["阅览 · 吸顶格栅灯组"]
    fan_mat = "馆内 | 搪瓷白"
    edge = "馆内 | 深踢脚"
    cloth = "馆内 | 布帘"
    counter = dict(tables=0,shelves=0,lights=0)

    # The old shell carried three outdoor units inside its third floor.
    # The pre-move dusk view shows them on the exposed setback at 11.02 m.
    equipment=s.objects["架空检修管、天沟与屋面栏杆"]
    xf=inv @ equipment.matrix_world
    dz=xf.inverted().to_3x3() @ Vector((0,0,11.095-9.286))
    shifted=0
    for v in equipment.data.vertices:
        x,y,z=xf @ v.co
        if 24.4<x<36.28 and 108.19<y<108.64 and 9.27<z<10:
            v.co+=dz
            shifted+=1
    assert shifted==120,shifted
    equipment.data.update()
    equipment["退台外机"]=3

    def repeat(key,x,y,z,angle=0):
        source=s.objects[key]
        ob=source.copy()
        ob.name="窗内 · "+key
        collection.objects.link(ob)
        ob.matrix_world=W @ pose(x,y,z,angle)

    def desk(x,y,z):
        repeat("阅览 · 六席长桌",x,y,z)
        counter["tables"]+=1
        for j in range(3):
            for sign in (-1,1):
                repeat("阅览 · 木椅",x+.74*(j-1)+seed.uniform(-.03,.03),
                       y+sign*seed.uniform(.75,.89),z,(pi if sign<0 else 0)+seed.uniform(-.09,.09))
        for j in range(seed.randrange(4)):
            box(x+.49,y-.19,z+.763+j*.032,.206,.27,.032,f"馆内 | 装帧 {seed.randrange(12):02}")
            box(x+.493,y-.19,z+.767+j*.032,.205,.271,.024,"馆内 | 书页")
        if seed.random()<.48:
            cyl(x-.28,y+.19,z+.763,.038,.218,"馆内 | 钢架灰",14)

    def rack(x,y,z,angle=0):
        repeat("阅览 · 三跨双面书架 "+str(seed.randrange(4)+1),x,y,z,angle)
        counter["shelves"]+=1

    def light_row(x,y,ceiling,power,span):
        # Clone the original reading circuit, including its daylight driver.
        # Unlit floors have physical fixtures but no glowing tubes.
        if power:
            ob=original.copy()
            ob.data=original.data.copy()
            ob.name="窗内 · 格栅灯组"
            original.users_collection[0].objects.link(ob)
            ob.location=W @ Vector((x,y,ceiling-.145))
            ob.data.size=span
            ob.data.size_y=3.46
            ob.data.color=(1,.905,.72)
            driver=ob.data.animation_data.drivers[0].driver
            driver.expression=str(power)+"*"+driver.expression.split("*",1)[1]
            counter["lights"]+=1
        for dx in (-span*.26,span*.26):
            box(x+dx,y,ceiling-.066,.19,2.72,.065,stainless)
            for offset in (-.048,.048):
                rod((x+dx+offset,y-1.32,ceiling-.082),(x+dx+offset,y+1.32,ceiling-.082),
                    .017,"馆内 | 阅览灯管" if power else fan_mat,10)
            for j in range(15):
                box(x+dx,y-1.30+j*.1857,ceiling-.101,.192,.012,.046,fan_mat)
        ceiling_fan(x,y,ceiling,seed.random()*tau)

    def drape(x,y,z,top,width):
        # Partly gathered side drops leave the middle panes clear.
        box(x,y,top-.075,width+.07,.035,.048,stainless)
        points,faces0=[],[]
        for j in range(37):
            u=j/36
            for k in range(4):
                t=k/3
                points.append((x+width*(u-.5)*(1+.08*t),y+(.033+.014*t)*sin(u*12*pi+.24*t),
                               top-.067-t*(top-z-.28)))
                n=len(points)-1
                if j and k:
                    faces0.append((n-5,n-1,n,n-4))
        build(points,faces0,cloth)
        build(points,[f[::-1] for f in faces0],cloth)

    def storey(x0,x1,y0,y1,z,top):
        block(x0,x1,y0,y1,z-.164,z,floor)
        block(x0,x1,y0,y1,top,top+.046,plaster)

    def post(x,y,z,top):
        box(x,y,z,.31,.31,top-z,plaster)
        box(x,y,z,.322,.322,.125,edge)
        box(x,y-.159,z+1.38,.25,.008,.187,fan_mat)
        for h in (1.38,1.536):
            box(x,y-.164,z+h,.25,.004,.029,"馆内 | 提示蓝")
        for k in range(4):
            box(x,y-.164,z+1.426+.026*k,.176+.011*(k%3),.003,.004,edge)

    # Return the outer edge of the west slabs to the stepped facade. The
    # original tables and shelves stay in their measured building space.
    pitch=(22.618+20.486)/8
    for level,z in enumerate(west_floors[:-1]):
        top=west_floors[level+1]-.22
        for j in range(8):
            x=-20.486+j*pitch
            projection=(level+1)*.283+(.831 if j>=4+level else 0)-(.384 if j==0 else 0)
            front=88.413-(1.561 if level==4 else projection)
            storey(max(-17.87,x),min(21.85,x+pitch),front+.27,89.36,z,top)
            if j and level<4:
                prev=88.413-(level+1)*.283-(.831 if j-1>=4+level else 0)+(.384 if j==1 else 0)
                if abs(prev-front)>.01:
                    block(x-.07,x+.07,min(prev,front)+.27,max(prev,front)+.36,z,top,plaster)
            if j in (1,4,6):
                drape(x+.85,front+.47,z,top,.39+.18*((j+level)%3))
        # The deep outer edge used to mask the missing end returns.
        block(-17.92,-17.72,86.88,89.38,z,top,plaster)
        flush(f"西翼 · {level+1}F 窗台内侧和遮光帘")

    # North setback. The loggia takes the north-west corner of the floor.
    east_levels=(.711,3.665,7.18,11.02,14.49,18.08)
    for i,z in enumerate(east_levels[:-1]):
        top=east_levels[i+1]-.225
        front=106.23 if i<3 else 109.31
        storey(23.96,42.39,front,114.28,z,top)
        storey(28.13,42.39,114.28,116.38,z,top)
        if i<3:
            block(23.06,23.98,106.21,109.04,z-.15,top+.05,plaster)
        if i==3:
            for x in (24.906,26.077,35.81):
                for dx in (-.295,.295):
                    box(x+dx,108.428,11.02,.088,.39,.075,"馆内 | 钢架灰")
        for j,x in enumerate((26.68,33.21,39.56)):
            tx=x-.49 if j==2 else x
            assert tx+1.97+1.145<42.374
            desk(tx-.63,front+1.66,z)
            if j:
                desk(tx+1.97,front+1.66,z)
            if i<3:
                rack(x-.71,112.03,z,pi/2)
                rack(x+1.17,112.03,z,pi/2)
            elif j:
                rack(x+.37,115.52,z)
            else:
                rack(x,113.73,z)
            if j<2:
                post(29.79+j*6.759,front+3.19,z,top)
            if j!=1 or i%2:
                drape(x-2.06,front+.18,z,top,.42+.24*((j+i)%3))
            light_row(x,front+2.23,top,(122+17*((j+2*i)%3)) if i in (2,3) else 0,5.67)
            if i<3:
                light_row(x,112.16,top,85 if i==2 else 0,4.91)
        flush(f"退台阅览室 · {i+1}F 楼板、窗帘、吊扇与格栅灯")

    # The tower and the seven-storey wing join at the upper court. The
    # three upper tower rows remain dark in both pre-move night photos.
    for i in range(8):
        z=.711 if i==0 else i*28.53/8+.026
        top=(i+1)*28.53/8-.192
        storey(16.48,22.38,100.16,111.95 if i==7 else 110.49,z,top)
        if i<2:
            block(22.24,22.43,100.16,110.49,z-.15,top+.05,plaster)
        if i<7:
            block(16.5,22.34,110.34,110.48,z-.16,top+.04,plaster)
            box(20.63,110.32,z,1.06,.069,2.17,"馆内 | 浅绿门")
            box(20.28,110.271,z+.962,.21,.04,.027,stainless)
        for j,y in enumerate((102.59,107.45)):
            desk(20.40,y,z)
            rack(17.56,y+.29,z,pi/2)
            light_row(19.74,y,top,(93 if j else 110) if i in (2,3,4) else 0,4.39)
        flush(f"塔楼 · {i+1}F 窗后楼板、灯盘和阅览区")

    for i in range(7):
        z=.711 if i==0 else i*24.97/7+.02
        top=(i+1)*24.97/7-.196
        storey(1.29,21.81,110.44,117.24,z,top)
        for j,x in enumerate((3.63,8.51,13.41,18.82)):
            rack(x,112.01,z)
            desk(x,115.11,z)
            if j<3:
                post(x+2.37,113.23,z,top)
            light_row(x,114.09,top,96 if (i==5 and j<3) else 0,4.39)
        flush(f"后翼 · {i+1}F 书库、阅览桌和顶棚")
    return counter


def check_view_into_rooms():
    # Check only permanent construction. A movable chair or a curtain may
    # be seen behind the window. The first solid must not be a black panel.
    tests=[("东阅览室 · 三开间和退台",(33.54,105.26,9.12),(0,1,0)),
           ("东阅览室 · 三开间和退台",(33.54,108.35,12.84),(0,1,0)),
           ("塔楼 · 两列高窗向采光顶",(23.88,102.77,9.14),(-1,0,0)),
           ("塔楼 · 后院五列方窗",(14.98,103.54,16.20),(1,0,0)),
           ("后翼 · 圆角窗侧阅览室",(9.01,118.97,12.65),(0,-1,0)),
           ("东阅览室 · 北窗",(35.94,118.16,9.17),(0,-1,0)),
           ("后院 · 三列连续窗",(3.95,108.86,9.15),(0,1,0)),
           ("五层阅览室 · 八开间逐层出挑",(3.29,86.56,9.04),(0,1,0))]
    for label,origin,direction in tests:
        obj=s.objects[label]
        xf=inv @ obj.matrix_world
        points=[xf @ v.co for v in obj.data.vertices]
        glass,opaque=[],[]
        for face in obj.data.polygons:
            name=obj.data.materials[face.material_index].name
            (glass if name=="馆内 | 烟灰窗玻璃" else opaque).append(tuple(face.vertices))
        for faces0,d,expected in [(glass,1.7,True),(opaque,3.2,False)]:
            tree=BVHTree.FromPolygons(points,faces0)
            hit=tree.ray_cast(Vector(origin),Vector(direction),d)[0]
            assert (hit is not None)==expected,(label,origin,hit)
    return len(tests)


T=W
window_report=dict(opened=open_reading_windows())
window_report.update(furnish_reading_floors())
bpy.context.view_layer.update()
window_report["tested"]=check_view_into_rooms()
print("LIBRARY WINDOWS",window_report,flush=True)
