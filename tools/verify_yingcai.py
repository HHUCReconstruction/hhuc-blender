"""Run with Blender -b build/HHUC.blend --python-exit-code 80 -P tools/verify_yingcai.py."""
from math import pi, atan2
import bpy
from mathutils import Matrix, Vector


def pose(x, y, angle=0):
    return Matrix.Translation((x,y,0)) @ Matrix.Rotation(angle,4,'Z')


def verify():
    scene = bpy.context.scene
    graph = bpy.context.evaluated_depsgraph_get()
    world = pose(0,13.78,-.123).inverted() @ pose(89.5,-71.3,atan2(.844,.536)) @ pose(-63,159,-pi/2)
    building = world @ pose(95.85,-9.925)
    door = building @ pose(-18.75,-1.72,-pi/2)
    tower = building @ pose(-6.291,5.872,-pi/2)

    def probe(frame, point, direction, length):
        p = frame @ Vector(point)
        d = (frame.to_3x3() @ Vector(direction)).normalized()
        ok, pos, _, idx, obj, _ = scene.ray_cast(graph,p,d,distance=length)
        if not ok:
            return None
        mesh = obj.evaluated_get(graph).data
        return obj.name, mesh.materials[mesh.polygons[idx].material_index].name, (frame.inverted() @ pos)

    for i in range(4):
        hit = probe(door,(2.94,-3.56+.356*i,1.0),(0,0,-1),1)
        assert hit and hit[0].startswith('英才西门 · 四级') and abs(hit[2].z-(.083+(i+1)*.11425))<.002,hit
    for x in (-4.45,4.45,.33):
        hit = probe(door,(x,-1,1.735),(0,1,0),2)
        assert hit and hit[1]=='英才 | 门厅净玻',hit
    # The two stand-alone A plates have been removed. At these points
    # visitors now see the glazing and stone, without a blank backplate.
    for x,z,material in ((1.21,2.016,'英才 | 门厅净玻'),(2.074,2.134,'英才 · 红石门套')):
        hit=probe(door,(x,-.36,z),(0,1,0),1.)
        assert hit and hit[1]==material,hit
    # Ray through the open leaf should run through the lobby to the east exit.
    hit = probe(door,(-.70,-1,1.87),(0,1,0),21)
    assert hit and hit[1]=='英才 | 门厅净玻' and hit[2].y>17,hit
    assert bpy.data.materials['英才 | 门厅净玻'].get('HHUC_window')=='clear'
    title = '河海大学机电工程学院'
    assert scene.objects['英才西门 · '+title]['题字']==title
    for sign in (-1,1):
        # Probe the void and the narrow sloping beam directly above it.
        assert probe(tower,(sign*6,11.25,28.1),(-sign,0,0),1.6) is None
        hit = probe(tower,(sign*6,11.25,29.56),(-sign,0,0),1.6)
        assert hit and hit[0].startswith('塔楼 · 方形主楼'),hit
    hit = probe(tower,(.04,11.9,26.77),(0,-1,0),2)
    assert hit and hit[1]=='英才 · 检修铁门' and hit[2].y<10.3,hit
    covers=scene.objects['英才西门 · 一圆两方铸铁检修盖']
    assert max((covers.matrix_world @ v.co).z for v in covers.data.vertices)<.088
    for x,y in ((39.82,31.81),(47.33,31.85)):
        hit=probe(building,(x,y,.39),(0,0,-1),.5)
        assert hit and hit[1]=='英才 · 旧花岗岩边石' and abs(hit[2].z-.183)<.002,hit
    for x,y in ((40.47,31.81),(46.6,31.85),(-29.74,-1.8)):
        hit=probe(building,(x,y,.39),(0,0,-1),.5)
        assert hit and hit[1]=='路面 | 沥青',hit
    tiles = scene.objects['英才西门 · 灰白格砖与错列红十字'].data
    red = sum(tiles.materials[p.material_index].name=='英才 · 赭红十字砖' for p in tiles.polygons)
    assert 550 < red < 1000,red
    # Seven paving wells. Two original duplicate actors now carry the
    # upper branches only. Each root has its own painted, seasonal mesh.
    row=[o for o in scene.objects if o.get('求是树位') in {'东%02d'%i for i in range(3,10)}]
    assert len(row)==9 and len({o.data for o in row})==9
    roots=[o for o in row if o['求是部位']!='上部枝组']
    assert sorted(o['求是树位'] for o in roots)==['东%02d'%i for i in range(3,10)]
    for ob in row:
        mesh=ob.data
        assert mesh.materials[1].get('rs_phenology')==ob['冠形']+'0'
        paint=mesh.materials.find('英才 · 树干石灰水')
        if ob in roots:
            assert paint>=0 and any(p.material_index==paint for p in mesh.polygons)
        else:
            assert paint==-1
    for title in ('回归本分','回归常识','回归梦想','回归初心'):
        assert scene.objects['英才大厅 · '+title]['题字']==title
    for label in ('金色地球仪','迎客松落地木屏'):
        mesh=scene.objects['英才大厅 · '+label].data
        art,=[m for m in mesh.materials if m.get('HHUC_lobby_art')]
        image,=[n.image for n in art.node_tree.nodes if n.type=='TEX_IMAGE']
        assert image.packed_file and image.size[0]>=1500 and mesh.uv_layers.active
    panel=scene.objects['英才大厅 · 机电学院双语展墙与三排蓝匾']
    assert panel['校徽']=='河海大学 · 官方轮廓'
    assert list(panel['展牌行列'])==[3,7]
    # Check the actual geometry in the doorway frame. Both vases must be
    # inside the hall on opposite sides of the clear opening.
    vases=scene.objects['英才大厅 · 西门两侧山水瓷瓶']
    vase_frame=door.inverted()@vases.matrix_world
    vertices=[vase_frame@v.co for v in vases.data.vertices]
    for side in (-1,1):
        pts=[p for p in vertices if side*p.x>0]
        assert pts and min(side*p.x for p in pts)>1.95
        assert 1.66<min(p.y for p in pts)<1.85
        assert abs(min(p.z for p in pts)-.544)<.002 and 2.08<max(p.z for p in pts)<2.17
        hit=probe(door,(side*2.256,3.1,1.20),(0,-1,0),1.28)
        assert hit and hit[0]==vases.name,hit
    print('VERIFIED lobby crest, three plaque rows and both west entrance vases.')
    screen=scene.objects['英才大厅 · 迎客松落地木屏']
    coords=[building.inverted()@screen.matrix_world@v.co for v in screen.data.vertices]
    assert abs(min(q.z for q in coords)-.544)<.001
    assert max(q.z for q in coords)<2.49
    # Take the pad centres from the bottom faces, then test the terrazzo
    # independently of the timber mesh. A loose screen in the aisle must fail.
    base=[p for p in screen.data.polygons if all(abs(coords[i].z-.544)<.001 for i in p.vertices)]
    assert len(base)==4
    floor=scene.objects['英才大厅 · 石柱拼花地坪与藻井灯格'].evaluated_get(graph)
    local=floor.matrix_world.inverted()@building
    for face in base:
        q=sum((coords[i] for i in face.vertices),Vector())/len(face.vertices)
        ok,point,_,_=floor.ray_cast(local@(q+Vector((0,0,.02))),Vector((0,0,-1)),distance=.03)
        assert ok and abs((local.inverted()@point).z-q.z)<.001,q
    back=max(q.x for q in coords)
    assert min(q.y for q in coords)>1.15 and max(q.y for q in coords)<3.85
    pane=probe(building,(-1.02,-.90,2.16),(1,0,0),.7)
    assert pane and pane[1]=='英才 | 门厅净玻',pane
    for y in (-.12,.56,1.32,2.528,3.71,4.12):
        face=probe(building,(-1.02,y,2.94),(1,0,0),.7)
        assert face and face[1]=='英才内装 · 暖白粉刷' and abs(face[2].x-pane[2].x)<.001,(face,pane)
    for y in (1.32,2.528,3.71):
        wall=probe(building,(back+.001,y,1.64),(1,0,0),.05)
        assert wall and abs(wall[2].x-pane[2].x)<.001 and .01<wall[2].x-back<.04,wall
        assert not probe(building,(-2.,y,2.67),(1,0,0),1.37)
    print('VERIFIED flush hall wall and courtyard glass, local x',round(pane[2].x,3))
    front=probe(building,(-3.,2.528,1.64),(1,0,0),3.1)
    assert front and front[1]=='英才内装 · 迎客松画芯',front
    print('VERIFIED four screen feet on terrazzo, west-facing art and wall gap mm',round((wall[2].x-back)*1000))
    assert scene.objects['绞刀座 · 研究中心原字金刻']['题字']=='疏浚技术教育部工程研究中心'
    inscription=scene.objects['心系河海 · 原石及阴刻金字']
    assert inscription.data.materials.find('题名石 · 刻槽贴金')>=0
    assert inscription['最大槽深/mm']>5 and inscription['外包尺寸 m'][1]>1.5
    mesh=inscription.data
    assert mesh.uv_layers.active.name=='Granite metres'
    gold=mesh.materials.find('题名石 · 刻槽贴金')
    assert sum(face.material_index==gold for face in mesh.polygons)==inscription['原笔描金面数']==82274
    crest=max(mesh.vertices,key=lambda pt:pt.co.z).co
    assert crest.x<-.24 and 1.70<crest.z<1.92,crest
    left,right=[max(v.co.z for v in mesh.vertices if v.co.x*side>.91) for side in (-1,1)]
    assert left-right>.10,(left,right)
    print('VERIFIED carved granite, metric UVs and original gilded faces',tuple(crest),left,right)

    shelter=scene.objects['连廊 · 蓝顶车棚与棚内电动车']
    xf=building.inverted()@shelter.matrix_world
    assert max((xf@v.co).y for v in shelter.data.vertices)<0
    for y in (-1.929,-6.48,-11.85,-16.92,-22.26,-27.42,-32.75,-36.88):
        hit=probe(building,(-1.41,y,5.44),(-1,0,0),.9)
        assert hit and hit[1]=='英才内装 · 科协铁门蓝漆',(y,hit)
    print('VERIFIED foyer art, column lettering, blue corridor doors, clear north approach and inscriptions')
    verify_passages(scene,building,graph)
    ctl=scene.objects['HHUC · 环境控制']
    hour=ctl['当地时间']
    lamp=bpy.data.materials['英才 · 门檐格栅灯'].node_tree.nodes['Principled BSDF']
    try:
        for h,expected in ((13.,0.),(21.,1.8)):
            ctl['当地时间']=h
            ctl.update_tag()
            bpy.context.view_layer.update()
            assert abs(lamp.inputs['Emission Strength'].default_value-expected)<.001
    finally:
        ctl['当地时间']=hour
        ctl.update_tag()
        bpy.context.view_layer.update()
    print('VERIFIED Yingcai: 4 risers, through lobby, plaque, glazing, open gables, access door, '
          'flush covers, curb arcs and', red, 'red pavers.')


def verify_passages(scene,building,graph):
    floors=(.54,4.34,7.98,11.62,15.26,18.90)
    checked=0
    # Object ray casts reuse each evaluated mesh's acceleration structure.
    local=building.inverted()
    candidates=[]
    for ob in scene.objects:
        if ob.type!='MESH' or ob.hide_render or not ob.data.polygons:
            continue
        view=ob.evaluated_get(graph)
        xf=local @ view.matrix_world
        bounds=list(zip(*(xf @ Vector(corner) for corner in view.bound_box)))
        lo,hi=[tuple(fn(axis) for axis in bounds) for fn in (min,max)]
        if hi[0]<-20 or lo[0]>75 or hi[1]<-43 or lo[1]>21.4 or hi[2]<.1 or lo[2]>22:
            continue
        candidates.append((lo,hi,view,xf,xf.inverted_safe()))

    def probe(p,d,length):
        p=Vector(p)
        q=p+Vector(d).normalized()*length
        xmin,ymin,zmin=(min(a,b)-.001 for a,b in zip(p,q))
        xmax,ymax,zmax=(max(a,b)+.001 for a,b in zip(p,q))
        closest=None
        for lo,hi,ob,xf,inv in candidates:
            if (hi[0]<xmin or lo[0]>xmax or hi[1]<ymin or lo[1]>ymax or
                    hi[2]<zmin or lo[2]>zmax):
                continue
            start=inv @ p
            toward=inv @ q-start
            ok,point,_,idx=ob.ray_cast(start,toward.normalized(),distance=toward.length,depsgraph=graph)
            if ok:
                pos=xf @ point
                if (pos-p).length<=length+.00001:
                    length=(pos-p).length
                    closest=(ob.name,idx,pos)
        return closest

    def walk(x,y,z,allow=.012):
        nonlocal checked
        down=probe((x,y,z+.36),(0,0,-1),.52)
        assert down and abs(down[2].z-z)<allow,('floor',x,y,z,down)
        up=probe((x,y,z+.04),(0,0,1),1.98)
        assert not up,('headroom',x,y,z,up)
        checked+=1

    def clear(a,b):
        d=Vector(b)-Vector(a)
        hit=probe(a,d,d.length)
        assert not hit,('route',a,b,hit)

    for i,z in enumerate(floors):
        start=4.45 if i>1 else .45
        for y in (7.15,7.755,8.36):
            for dz in (.22,1.53,1.96):
                clear((start,y,z+dz),(73.75,y,z+dz))
            for n in range(76):
                walk(start+n*(73.75-start)/75,y,z)
    # West stair. Test each flight at three widths and each return from both
    # directions. The upper and lower treads line up along X, not Y.
    for f,t in zip(floors,floors[1:]):
        rise=(t-f)/22
        mid=(f+t)/2
        for offset in (-.37,0,.37):
            for j in range(10):
                walk(6.85+(j+.5)*.293,1.238+offset,f+(j+1)*rise)
                walk(9.78-(j+.5)*.293,3.042+offset,mid+(j+1)*rise)
            for y in (1.238,2.14,3.042):
                walk(10.55+offset,y,mid)
            walk(6.51,1.238+offset,f)
            walk(6.51,3.042+offset,t)
            for dz in (.25,1.72,1.97):
                clear((10.55+offset,1.238,mid+dz),(10.55+offset,3.042,mid+dz))
    for z in floors:
        for delta in (-.38,0,.38):
            for dz in (.24,1.52,2.01):
                clear((6.12+delta,1.238,z+dz),(6.12+delta,5.08,z+dz))
                clear((6.12,5.08+delta,z+dz),(10.82,5.08+delta,z+dz))
                clear((7.61+delta,5.08,z+dz),(7.61+delta,7.76,z+dz))
            for j in range(12):
                walk(6.12+delta,1.238+j*.35,z)
                walk(7.61+delta,5.08+j*.245,z)
        # A real glass pane towards the court, not an opaque infill or a room.
        glazing=[]
        for n in range(10):
            hit=probe((4.68+.18*n,.86,z+1.42),(0,-1,0),1.25)
            if hit:
                ob=scene.objects[hit[0]].evaluated_get(graph)
                mat=ob.data.materials[ob.data.polygons[hit[1]].material_index]
                if mat.get('HHUC_window'):
                    glazing.append(hit[0])
        assert glazing,('south window',z)
    # West stair exit faces a closed lift. Go left for the association,
    # right for the half-open blue door, then through the timber door.
    gate=-2.60
    for dx in (-.25,0,.25):
        for dz in (.23,1.52,2.01):
            clear((7.61+dx,5.12,4.34+dz),(7.61+dx,9.94,4.34+dz))
            clear((gate+dx,4.03,4.34+dz),(gate+dx,10.48,4.34+dz))
            clear((10.87+dx,7.755,4.34+dz),(10.87+dx,11.96,4.34+dz))
        for u,end in ((7.61,9.94),(gate,10.48),(10.87,11.96)):
            for j in range(22):
                walk(u+dx,7.755+j*(end-7.755)/21,4.34)
    def material_at(p,d,length,expected):
        hit=probe(p,d,length)
        assert hit,(p,expected)
        ob=scene.objects[hit[0]].evaluated_get(graph)
        slot=ob.data.polygons[hit[1]].material_index
        assert ob.data.materials[slot].name==expected,(p,hit,ob.data.materials[slot].name)
        return hit[2]
    # Check actual mesh extents against the return and jamb. A fixed-size
    # title previously filled the bay after the conference room was moved.
    hall=scene.objects['英才科协 · 学术交流中心、等候椅与两侧木门']
    slot=hall.data.materials.find('英才内装 · 学术交流中心深蓝烤漆')
    assert slot>=0
    red,green,blue,_=hall.data.materials[slot].diffuse_color
    assert red<green and green*5<blue<.32,(red,green,blue)
    xf=local @ hall.matrix_world
    points=[xf @ hall.data.vertices[i].co for i in
            {v for face in hall.data.polygons if face.material_index==slot for v in face.vertices}]
    left=probe((-6.20,11.539,6.12),(-1,0,0),.55)[2].x
    right=probe((-3.24,11.85,6.12),(-1,0,0),.36)[2].x-.076
    for upper in (False,True):
        row=[v for v in points if (v.z>4.34+1.99)==upper]
        x0,x1=min(v.x for v in row),max(v.x for v in row)
        z0,z1=min(v.z for v in row),max(v.z for v in row)
        assert abs((x0-left)-(right-x1))<.015,(left,x0,x1,right)
        assert min(x0-left,right-x1)>.47
        assert abs((x1-x0)/(z1-z0)-(1.392/.171 if upper else 2.985/.459))<.012
        if not upper:
            assert .64<(x1-x0)/(right-left)<.69
            print('VERIFIED foyer lettering: clear wall, title, side margins (m)',
                  [round(v,3) for v in (right-left,x1-x0,x0-left,right-x1)])
    lift=material_at((7.79,9.75,5.65),(0,1,0),.65,'英才内装 · 电梯细拉丝')
    assert abs(lift.y-10.2875)<.002,lift
    material_at((10.234,8.57,5.41),(0,1,0),.57,'英才内装 · EC蓝漆')
    material_at((10.862,11.03,5.44),(1,0,0),.56,'英才内装 · EC深色木门')
    ec_door=scene.objects['英才电梯厅 · EC蓝门、门禁与内木门']
    paper=ec_door.data.materials.find('英才内装 · EC门贴手书福字')
    assert paper>=0 and ec_door.data.materials.find('英才内装 · 福字墨色')<0
    tex,=[n for n in ec_door.data.materials[paper].node_tree.nodes if n.type=='TEX_IMAGE']
    assert tex.image.packed_file and tex.image.size[0]==tex.image.size[1]>=1024
    # Both leaves use the same upright square, cut diagonally with no rotated type.
    uv_layer=ec_door.data.uv_layers.active.data
    sheets=[face for face in ec_door.data.polygons if face.material_index==paper]
    assert len(sheets)==2*24*24
    for face in sheets:
        a,b,c=[uv_layer[i].uv.copy() for i in list(face.loop_indices)[:3]]
        assert (b-a).cross(c-a)>0
    # The real red paper bridges both raised arches, including their shoulders.
    from mathutils.bvhtree import BVHTree
    blue=ec_door.data.materials.find('英才内装 · EC蓝漆')
    assert blue>=0
    coords=[v.co.copy() for v in ec_door.data.vertices]
    def surface(slot):
        return BVHTree.FromPolygons(coords,[p.vertices[:] for p in ec_door.data.polygons
                                            if p.material_index==slot])
    assert not surface(paper).overlap(surface(blue)), 'EC paper intersects the pressed panel'
    print('VERIFIED two EC paper prints, upright UVs, packed brush lettering and arch clearance')
    assert scene.objects['英才电梯厅 · EC蓝门、门禁与内木门']['门牌']=='A217-2'
    # Stand in the plaza, facing 215. The ESTA spiral must be on the
    # same west plane as the blue door. The nut is on the south wall.
    spiral=material_at((-5.71,6.724,5.552),(-1,0,0),.59,'英才内装 · ESTA 蓝色烤漆')
    upright=material_at((-4.426,3.41,5.576),(0,-1,0),.8,'英才内装 · 机电深蓝烤漆')
    cobalt=material_at((-4.547,3.41,5.57),(0,-1,0),.8,'英才内装 · 机电钴蓝烤漆')
    bore=material_at((-4.518,3.41,5.50),(0,-1,0),.8,'英才内装 · 暖白粉刷')
    assert -6.126<spiral.x<-6.116 and upright.x>-5.5
    assert .009<upright.y-bore.y<.019 and cobalt.y>upright.y
    leaf=material_at((-5.67,3.38,5.73),(-1,0,0),.94,'英才内装 · EC蓝漆')
    assert abs(leaf.x-spiral.x)<.18 and leaf.y<spiral.y
    # The white pier runs up to the soffit. Only the plate and the
    # skirting should stand proud of its face. Check the bay from both
    # directions and sample the empty wall before the inscription.
    west=(-1,0,0)
    for z in (4.57,5.86,7.31):
        front=material_at((-5.46,4.83,z),west,.62,'英才内装 · 暖白粉刷')
        assert abs(front.x+5.875)<.002,front
    side=material_at((-5.98,5.57,5.53),(0,-1,0),.55,'英才内装 · 暖白粉刷')
    assert abs(side.y-5.16)<.002,side
    plate=material_at((-5.46,4.71,6.774),west,.58,'英才内装 · 铭牌银底')
    assert abs(plate.x-front.x-.024)<.002,plate
    foot=material_at((-5.46,4.83,4.41),west,.58,'英才内装 · 灰水泥踢脚')
    assert abs(foot.x-front.x-.016)<.002,foot
    corner=material_at((-5.98,8.58,5.53),(0,1,0),.55,'英才内装 · 暖白粉刷')
    assert abs(corner.y-8.94)<.002,corner
    for yy in (5.185,5.48,5.8,8.30,8.62,8.90):
        for z in (5.53,5.92,6.46):
            wall=material_at((-5.46,yy,z),west,.81,'英才内装 · 暖白粉刷')
            assert abs(wall.x+6.14)<.002,wall
    for yy in (3.88,4.07,4.26):
        for z in (4.58,5.34,6.31):
            clear((-4.39,yy,z),(-7.12,yy,z))
    print('VERIFIED 215 pier, STC plate, clear wall, ESTA and south return.')
    # Project the actual wall reliefs onto the wall axis. The institutional
    # header is asymmetric about its internal typesetting origin.
    sign=scene.objects['英才电梯厅 · 二层电梯、蓝字墙与东向过道']
    sign_xf=local @ sign.matrix_world
    rows=[[],[],[]]
    for ink in ('英才内装 · 导视蓝','英才内装 · ESTA 蓝色烤漆'):
        slot=sign.data.materials.find(ink)
        assert slot>=0
        indices={i for face in sign.data.polygons if face.material_index==slot
                 for i in face.vertices}
        for i in indices:
            xx,yy,zz=sign_xf @ sign.data.vertices[i].co
            if -6.14<xx<-6.1 and side.y<yy<corner.y and 5.36<zz<6.72:
                rows[2 if 'ESTA' in ink else (0 if zz>6.23 else 1)].append(yy)
    centers=[]
    for row,width in zip(rows,(1.8725,2.385,.697)):
        lo,hi=min(row),max(row)
        assert abs(hi-lo-width)<.005,(lo,hi,width)
        centers.append((lo+hi)/2)
    assert max(centers)-min(centers)<.003,centers
    # Centre against the two physical wall returns, not just the other rows.
    center=(side.y+corner.y)/2
    margins=min(rows[1])-side.y,corner.y-max(rows[1])
    assert all(abs(c-center)<.003 for c in centers),(center,centers)
    assert abs(margins[0]-margins[1])<.005 and min(margins)>.69,margins
    print('VERIFIED ESTA wall width, centre, margins (m):',
          [round(v,4) for v in (corner.y-side.y,center,*margins)])
    print('VERIFIED ESTA sign axis (m):', [round(c,4) for c in centers])
    # Face out through A217-1. The full opening sees the plaza beyond
    # the lift return. At the centre the first wall is the south sign bay.
    for dx in (-.46,0,.46):
        for height in (.12,.94,1.56,2.02):
            clear((gate+dx,9.95,4.34+height),(gate+dx,3.93,4.34+height))
        for j in range(25):
            walk(gate+dx,4.05+j*.215,4.34)
    for dx in (-.73,.73):
        material_at((gate+dx,8.50,5.89),(0,1,0),.61,'英才内装 · 科协铁门蓝漆')
    pt=material_at((.16,8.25,5.88),(0,1,0),.92,'英才内装 · 暖白粉刷')
    assert abs(pt.y-8.94)<.002,pt
    print('VERIFIED A217-1 opens onto plaza, not lift return; clear to south sign wall.')
    # 2F only: walk a complete lap, including both sides of every turn.
    # Check along the travel axis at ankle, waist, eye and head heights.
    # Vertical probes alone would miss thin walls, glass and closed doors.
    start_count=checked
    for delta in (-.46,0,.46):
        xw,xe=-1.297+delta,47.475-delta
        yn,ys=7.755-delta,-39.705+delta
        loop=((xw,yn),(xw,ys),(xe,ys),(xe,yn),(xw,yn))
        for (x0,y0),(x1,y1) in zip(loop,loop[1:]):
            for height in (.08,.24,.98,1.58,2.05):
                clear((x0,y0,4.34+height),(x1,y1,4.34+height))
            steps=int((abs(x1-x0)+abs(y1-y0))/.22)+1
            for i in range(steps+1):
                walk(x0+(x1-x0)*i/steps,y0+(y1-y0)*i/steps,4.34)
    for z in (4.62,5.88,6.35):
        for x in (.12,1.77,3.811):
            pt=material_at((x,7.06,z),(0,-1,0),.67,'英才内装 · 暖白粉刷')
            assert abs(pt.y-6.57)<.002,pt
        for y in (.73,3.224,4.505,6.24):
            pt=material_at((-1.24,y,z),(1,0,0),1.11,'英才内装 · 暖白粉刷')
            assert abs(pt.x+.349)<.002,pt
    # On the gallery side of the L the wall and plinth must each present
    # one uninterrupted face across the former end-cap overlap.
    for z in (4.412,5.88):
        hits=[probe((-1.24,y,z),(1,0,0),1.11) for y in (5.8,6.39,6.43,6.52,6.56)]
        assert all(hits) and len({(h[0],h[1]) for h in hits})==1,hits
    for y in (-32.91,-4.15):
        clear((44.15,y,2.19),(50.22,y,2.19))
    print('VERIFIED courtyard circuit: full lap, solid L return, two open underpasses,',
          checked-start_count,'floor and headroom probes.')
    # Follow each open leaf, including the turn past the waiting chairs.
    paths=(((1.377,7.755),(-4.39,7.755),(-4.39,4.07),(-7.12,4.07),(-7.12,4.15),(-15.64,4.15)),
           ((-1.33,7.755),(-1.33,3.73),(-1.33,-3.41),(-1.33,-9.81)),
           ((gate,10.15),(-7.92,10.15),(-7.92,19.76)),
           ((-7.92,14.404),(-16.38,14.404)),
           ((gate,10.22),(-2.68,10.22),(-2.68,13.17),(-3.97,13.17)),
           ((10.87,11.38),(10.87,12.55),(6.24,12.55),(6.24,20.04),
            (-3.94,20.04),(-3.94,19.37)),
           ((3.10,20.04),(3.10,18.89),(2.85,18.47),(2.85,17.15)))
    # Follow the actual cabinet fronts and each opening. The roomier section
    # of the aisle must now pass two lines of probes 1.10 m apart.
    for offset in (-.25,0,.25):
        for dz in (.24,.72,1.35,1.94):
            clear((10.87,12.55+offset,4.34+dz),(6.24,12.55+offset,4.34+dz))
            clear((6.24+offset,12.55,4.34+dz),(6.24+offset,20.04,4.34+dz))
            clear((6.24,20.04+offset,4.34+dz),(-3.95,20.04+offset,4.34+dz))
            clear((3.1+offset,19.76,4.34+dz),(3.1+offset,18.91,4.34+dz))
    for x in (5.82,6.92):
        for z in (4.48,5.03,5.57,6.32):
            clear((x,12.33,z),(x,19.79,z))
    for x in (-.44,1.14,3.55,8.394,9.791):
        hit=probe((x,20.42,5.96),(0,1,0),1.2)
        assert hit and hit[0]=='西入口 · 北立面',hit
        ob=scene.objects[hit[0]].evaluated_get(graph)
        assert ob.data.materials[ob.data.polygons[hit[1]].material_index].get('HHUC_window')=='clear',hit
    # The reclaimed strip is real floor. The west glass stays 18.721 m from
    # the model's local origin, with no leftover solid belt across the seats.
    for y in (10.5,13.63,16.23,18.54,19.62):
        walk(-17.31,y,4.34)
        clear((-17.27,y,5.79),(-16.29,y,5.79))
    for y in (10.45,12.2,15.6):
        h=probe((-17.56,y,5.96),(-1,0,0),1.36)
        assert h and abs(h[2].x+18.721)<.01,h
    # Three joined two-place bays across each face. Two back-to-back
    # islands plus one single-sided window run. Test the actual surfaces.
    seats=0
    for row,(y,sides) in enumerate(((14.08,2),(17.07,2),(20.328,1)),1):
        ob=scene.objects[f'英才EC · 第{row}排工位、隔板和方凳']
        assert (ob['大格数'],ob['使用面数'],ob['座位数'])==(3,sides,6*sides)
        assert abs(ob['整排长度米']-5.40)<.001
        seats+=ob['座位数']
        for face in range(sides):
            v=y+(.31 if face else -.31)
            for j in range(3):
                for dx in (-.87,-.45,.45,.87):
                    x=7.155+(j+.5)*1.8+dx
                    pt=material_at((x,v,5.24),(0,0,-1),.28,'英才内装 · EC灰白台面')
                    assert abs(pt.z-5.088)<.004,pt
                for dx in (-.45,.45):
                    hit=probe((7.155+(j+.5)*1.8+dx,y+(.77 if face else -.77),4.91),(0,0,-1),.245)
                    assert hit and hit[0]==ob.name,('missing seat',row,j,face,dx,hit)
    assert seats==30
    for path in paths:
        for (x1,y1),(x2,y2) in zip(path,path[1:]):
            for dz in (.28,1.01,1.71,1.97):
                clear((x1,y1,4.34+dz),(x2,y2,4.34+dz))
            for n in range(15):
                walk(x1+(x2-x1)*n/14,y1+(y2-y1)*n/14,4.34)
    # Check both sides of the corridor window, then sweep the old opening.
    for z in (5.48,5.83,6.36):
        for y,dy in ((18.91,1),(19.89,-1)):
            q=material_at((4.305,y,z),(0,dy,0),.58,'英才 | 门厅净玻')
            assert abs(q.y-19.41)<.003,q
        for y in (17.91,18.43,18.95,19.21):
            q=material_at((5.76,y,z),(-1,0,0),.65,'英才内装 · 暖白粉刷')
            assert abs(q.x-5.2)<.002,q
    for x in (7.36,10.73,12.28):
        material_at((x,20.42,5.96),(0,1,0),.47,'英才内装 · 暖白粉刷')
    for y in (14.62,17.59,19.34):
        w1=material_at((8.95,y,6.84),(-1,0,0),4.1,'英才内装 · 暖白粉刷')
        w2=material_at((8.95,y,6.84),(1,0,0),3.8,'英才内装 · 暖白粉刷')
        assert abs(w2.x-w1.x-7.5025)<.005,(w1,w2)
    # Start below the projecting sill; also check the clearance above the desk.
    table='英才内装 · 咖啡屋清漆浅木桌面'
    legs='英才内装 · 咖啡屋黑漆桌腿'
    for x in (3.663,4.275,4.887):
        for y in (19.0,19.296):
            top=material_at((x,y,5.186),(0,0,-1),.16,table)
            assert abs(top.z-5.102)<.002,top
            clear((x,y,5.107),(x,y,5.201))
    for sign in (-1,1):
        x=4.275+sign*.575
        for y in (18.9365,19.2575):
            material_at((x,y-.071,4.75),(0,1,0),.12,legs)
        start=4.275+sign*.70
        edge=material_at((start,19.10,5.088),(-sign,0,0),.15,table)
        sill=probe((start,19.29,5.223),(-sign,0,0),.15)
        assert sill and '咖啡屋外廊' in sill[0],sill
        assert .010<sign*(sill[2].x-edge.x)<.020,(edge,sill)
    clear((4.965,18.92,5.41),(4.965,18.92,4.45))
    for x in (2.83,3.10,3.37):
        clear((x,19.76,5.01),(x,18.806,5.01))
    lounge=scene.objects['英才科协 · 咖啡屋创梦墙、弧背沙发、吧台与灯管']
    # A clear route past the table alone cannot catch a woven chair back
    # clipping the shelf. Test both complete meshes in the same frame.
    from mathutils.bvhtree import BVHTree
    def furniture_tree(ob):
        vertices=[ob.matrix_world @ v.co for v in ob.data.vertices]
        return BVHTree.FromPolygons(vertices,[tuple(p.vertices) for p in ob.data.polygons])
    cane=scene.objects['英才科协 · 咖啡屋四把藤椅、矮圆藤桌与黄桌']
    local_cane=local @ cane.matrix_world
    slots={cane.data.materials.find(m) for m in (table,legs)}
    assert -1 not in slots
    # The front edge and both legs must clear the backs of the woven chairs.
    coords=[(local_cane @ v.co).y for v in cane.data.vertices]
    parts=[[],[]]
    for face in cane.data.polygons:
        parts[int(face.material_index in slots)].extend(coords[i] for i in face.vertices)
    assert min(parts[1])-max(parts[0])>.06
    print('VERIFIED 1.26 m varnished top, black legs, sill offsets and chair clearance',round(min(parts[1])-max(parts[0]),3))
    overlaps=furniture_tree(cane).overlap(furniture_tree(lounge))
    assert not overlaps,('coffee furniture intersection',len(overlaps),overlaps[:4])
    decals=[m for m in lounge.data.materials if m.get('HHUC_wall_transfer')]
    assert {m['HHUC_wall_transfer'] for m in decals}=={'yingcai-dream.png','yingcai-tree.png'}
    assert not any('校园影像' in m.name for m in lounge.data.materials)
    for m in decals:
        tex,=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE']
        assert tex.image.packed_file and tex.image.channels==4 and tex.outputs['Alpha'].is_linked
    print('VERIFIED coffee room: entrance-wall table, clear entry, two packed RGBA transfers, empty frames.')
    for u in (-.489,.489):
        for v in (-.489,.489):
            hit=probe((3.98+u,18.045+v,5.18),(0,0,-1),.55)
            assert hit and '四把藤椅' in hit[0] and abs(hit[2].z-4.77)<.04,hit
    # At head height the conference room is a rectangle, with no narrow return.
    for y in (12.83,14.26,15.83,17.27,18.95):
        a0=probe((-3.969,y,6.66),(-1,0,0),3.1)
        b0=probe((-3.969,y,6.66),(1,0,0),3.1)
        assert a0 and b0 and abs(a0[2].x+6.518)<.008 and abs(b0[2].x+1.42)<.008,(a0,b0)
    for y in (15.24,16.34,17.88):
        left,right=probe((.27,y,6.951),(-1,0,0),1.85),probe((.27,y,6.951),(1,0,0),1.85)
        left2,right2=probe((3.51,y,6.951),(-1,0,0),1.85),probe((3.51,y,6.951),(1,0,0),1.85)
        assert left and right and left2 and right2
        assert abs(right[2].x-left[2].x-3.10)<.005,(left,right)
        assert abs((right[2].x-left[2].x)-(right2[2].x-left2[2].x))<.01,(left,right,left2,right2)
    assert scene.objects['英才西梯 · 2F 平台与北门']['门牌']=='A217-1'
    assert scene.objects['英才EC · 第1排工位、隔板和方凳']['座位数']==12
    print('VERIFIED: straight conference room, equal side rooms, two signed labs and coffee furniture.')
    studio=scene.objects['英才科协 · 科技攀登计划工作室与证书墙']
    other=scene.objects['英才科协 · 215大创基地与蓝色工位']
    assert studio['桌牌牌头']=='信息学部物联网工程学院学生科协'
    assert studio['工位排数']==4 and abs(studio['单回宽度米']-2.16)<.001
    assert studio['部门排布'].split('；')==[
        '第一排左 总务部 / 创新实践部','第一排右 电子技术部 / 竞赛服务部',
        '第二排左 宣传部 / 软件技术部','第二排右 主席团（整回）',
        '第三排 无部门牌','第四排 无部门牌']
    paper='英才内装 · 科协星空部门桌牌'
    slot=studio.data.materials.find(paper)
    assert slot>=0 and other.data.materials.find(paper)<0
    tex,=[n for n in studio.data.materials[slot].node_tree.nodes if n.type=='TEX_IMAGE']
    assert tex.image.packed_file and tuple(tex.image.size)==(2048,2048)
    # Each shared ring carries a card at its near end and another by the
    # aisle opening. Only the first two pairs carry signs, including one presidium card.
    matrix=local @ studio.matrix_world
    mesh=studio.data
    found=set()
    for face in mesh.polygons:
        if face.material_index!=slot:
            continue
        uvs=[mesh.uv_layers.active.data[k].uv for k in face.loop_indices]
        row=int((1-sum(uv.y for uv in uvs)/4)*4)
        side=int(sum(uv.x for uv in uvs)/2)
        assert uvs[1].x>uvs[0].x and uvs[2].y>uvs[1].y
        x,y,z=matrix @ face.center
        rear=-10.45-2.25*(row//2)
        sx=rear+(2.16 if row%2==0 else .31)
        sy=14.918+(2*side-1)*(1.401 if row%2==0 else 1.041)
        assert abs(x-sx)<.015 and abs(y-sy)<.015,(row,side,x,y,sx,sy)
        assert 5.78<z<5.81 and (row,side) not in found
        found.add((row,side))
    assert found=={(i//2,i%2) for i in range(7)},found
    for finish in ('深绿防静电台垫','显微镜象牙白烤漆','焊台黑砂漆','烙铁硅胶线','镀铬立柱与焊锡'):
        name='英才内装 · '+finish
        assert mesh.materials.find(name)>=0 and other.data.materials.find(name)<0
    for u in (.511,1.631,2.75):
        material_at((-7.015,19.713-u,5.32),(0,0,-1),.21,'英才内装 · 焊台黑砂漆')
    material_at((-7.332,18.61,5.26),(0,0,-1),.18,'英才内装 · 深绿防静电台垫')
    print('VERIFIED seven department cards, three solder stations and equipment confined to the studio')
    # The two rooms have different widths, worktops and signs.
    for y,span,room in ((4.68,3.125,'215大创基地与蓝色工位'),
                        (14.918,4.404,'科技攀登计划工作室与证书墙')):
        obj=scene.objects['英才科协 · '+room]
        assert obj['工位组数']==8
        for sign in (-1,1):
            lane=y+sign*.563
            for delta in (-.268,0,.268):
                for h in (.22,.72,1.05,1.92):
                    clear((-6.96 if y<9 else -7.92,lane+delta,4.34+h),(-15.69,lane+delta,4.34+h))
            for i in range(4):
                rear=-8.802-2.375*i if y<9 else -10.45-2.25*i
                depth=2.12 if y<9 else 2.16
                xc=rear+depth*.5
                yc=y+sign*(1.041+span*.5)
                clear((xc,lane,5.278),(xc,yc,5.278))
                for u in (rear+.329,rear+depth-.329):
                    hit=material_at((u,yc+.051,5.37),(0,0,-1),.491,'英才内装 · EC灰白台面')
                    assert abs(hit.z-5.089)<.003,hit
                for u,dx in ((rear+.39,-1),(rear+depth-.39,1)):
                    material_at((u,yc+.158,5.43),(dx,0,0),.46,'英才内装 · 科协钴蓝布屏')
                walk(xc,lane,4.34)
                if y>9:
                    # Each ring has its own aisle opening and a clear path between the stools.
                    for delta in (-.28,0,.28):
                        for h in (.2,.73,1.12,1.87):
                            clear((xc+delta,lane,4.34+h),(xc+delta,yc,4.34+h))
                        walk(xc+delta,yc,4.34)
                    for h in (.2,.73,1.12):
                        clear((xc-.29,yc,4.34+h),(xc+.29,yc,4.34+h))
                    for dx in (-.81,.81):
                        # Probe the return itself, clear of the AC at the window end.
                        material_at((xc+dx,y+sign*.86,5.37),(0,sign,0),.22,'英才内装 · 科协钴蓝布屏')
                        for offset in (1.32,1.041+span-.31):
                            material_at((xc+dx,y+sign*offset,5.24),(0,0,-1),.25,'英才内装 · EC灰白台面')
    for y in (4.68,14.918):
        for u in ((-8.93,-13.68) if y<9 else (-10.495,-14.995)):
            material_at((u+.51,y,5.93),(-1,0,0),.48,'英才内装 · 暖白粉刷')
    # Look through the open half of the studio door at the first blue partition.
    material_at((-6.17,10.155,5.441),(-1,0,0),2.20,'英才内装 · 科协钴蓝布屏')
    print('VERIFIED: eight open studio rings, seven cards in the first two rows, eight unchanged 215 bays, four clear aisle lanes.')
    for x in (-11.10,-8.51,-7.91):
        clear((x,16.25,6.52),(x,20.41,6.52))
    special=[o for o in scene.objects if o.name.startswith(('英才科协 · ','英才EC · ','英才电梯厅 · '))]
    assert len(special)==14,len(special)
    assert not any('校园影像' in m.name for ob in special for m in ob.data.materials)
    for ob in special:
        if '西翼转角楼板' in ob.name:
            continue  # also restores the existing ground-floor infill
        height=[(local @ ob.matrix_world @ Vector(v)).z for v in ob.bound_box]
        assert min(height)>4.32 and max(height)<7.99,(ob.name,min(height),max(height))
    assert scene.objects['英才科协 · 215大创基地与蓝色工位']['门牌']=='215'
    assert scene.objects['英才科协 · 215大创基地与蓝色工位']['侧牌']=='大学生创新实践3室'
    assert scene.objects['英才电梯厅 · EC蓝门、门禁与内木门']['侧牌']=='大学生创新实践2室'
    assert scene.objects['英才西梯 · 2F 平台与北门']['侧牌']=='大学生创新实践1室、学生科学技术协会'
    for k in (1,3,4,5,6):
        mats=scene.objects[f'英才西梯 · {k}F 平台与北门'].data.materials
        assert all(m.name!='英才内装 · 藏青铁门' for m in mats)
    for name in ('英才楼 · tree_small树冠.005','英才楼 · 复冠.004','英才 · 雪松'):
        ob=scene.objects[name]
        mat=local @ ob.matrix_world
        assert min((mat @ v.co).y for v in ob.data.vertices)>21.35,name
    print('VERIFIED Yingcai 2F only: A217-2, 215, association, meeting, cafe, north windows.')
    for x,side,y in ((48.595,1,9.02),):
        for f,t in zip(floors,floors[1:]):
            rise=(t-f)/22
            mid=(f+t)/2
            # There is no handrail against either outer stair wall.
            for sign in (-1,1):
                for frac in (.1,.35,.58,.89):
                    y0=9.02+2.93*frac
                    top=(f+rise+10*rise*frac if sign>0 else mid+rise+10*rise*(1-frac))
                    clear((x+1.56*sign,y0,top+.38),(x+1.56*sign,y0,top+1.13))
                    clear((x+1.811*sign,y0,top+.38),(x+1.811*sign,y0,top+1.13))
            for offset in (-.37,0,.37):
                for j in range(10):
                    walk(x+.966+offset,y+side*(j+.5)*.293,f+(j+1)*rise)
                    walk(x-.966+offset,y+side*(9.5-j)*.293,mid+(j+1)*rise)
                for xx in (-.92,0,.92):
                    walk(x+xx,y+side*(3.88+offset),mid)
                walk(x+.966+offset,y-side*.26,f)
                walk(x-.966+offset,y-side*.26,t)
            # No tiled cheeks or shelf on the room side of the opening.
            # Compare the actual surface with the curved plaster wall.
            for dx in (-.610,-.561,.561,.610):
                for dz in (1.018,1.78,2.75,3.051):
                    pt=material_at((x+dx,15.35,mid+dz),(0,1,0),.88,'英才内装 · 北梯粉刷')
                    assert abs((pt.y-14.13)**2+dx*dx-1.879**2)<.008,pt
            for dz in (1.011,3.045):
                pt=material_at((x,15.45,mid+dz),(0,1,0),.72,'英才内装 · 北梯粉刷')
                assert abs(pt.y-16.009)<.003,pt
            material_at((x+.24,15.45,mid+2.76),(0,1,0),.79,'英才 | 门厅净玻')
            material_at((x+.012,14.635,mid+2.42),(0,0,1),1.34,'英才内装 · 北梯乳白圆灯')
            for dz in (.45,1.72):
                clear((x-.923,y+side*3.88,mid+dz),(x+.923,y+side*3.88,mid+dz))
    print('VERIFIED five recessed north windows with continuous curved plaster.')
    for delta in (-.31,0,.31):
        for z in (.79,1.89,2.39):
            clear((-19.22,-1.05+delta,z),(-3.65,-1.05+delta,z))
            clear((-3.65+delta,-1.05,z),(-3.65+delta,7.755,z))
            clear((-3.65,7.755+delta,z),(12,7.755+delta,z))
            clear((42.775+delta,16.16,z),(42.775+delta,7.755,z))
            clear((-3.65,-2.759+delta,z),(1.96,-2.759+delta,z))
        for i in range(20):
            walk(-3.65+delta,-1.05+i*.46,.54)
            walk(-3.65+i*.24,7.755+delta,.54)
            walk(42.775+delta,7.755+i*.405,.54,.022)
    lamps=[o for o in scene.objects if o.name.startswith('英才室内 · ') and o.type=='LIGHT']
    assert len(lamps)==87,len(lamps)
    # Rectangles crossing a downstand or the 215 wall produce false light strips.
    plaza,=[o for o in lamps if '蓝字墙前' in o.name]
    x,y,z=local @ plaza.matrix_world.translation
    assert abs(x+2.98)<.01 and abs(y-6.08)<.01 and 7.60<z<7.67
    assert plaza.data.size<=1.15 and plaza.data.size_y<=.27
    lab,=[o for o in lamps if '大创基地入口' in o.name]
    assert (local @ lab.matrix_world.translation).x+lab.data.size/2 < -6.4
    assert all(o.data.animation_data and o.data.energy>0 for o in lamps)
    cedars=[o for o in scene.objects if o.name.startswith(('英才 · 雪松','英才北门 · 雪松'))]
    assert len(cedars)==15 and len({o.data for o in cedars})==1
    assert cedars[0].data.name.startswith('英才北翼 · 针叶树冠')
    print('VERIFIED Yingcai: six galleries, two staircases, 20 flights, three entries,',
          checked,'floor and headroom probes,',len(lamps),'light groups.')


verify()
