"""Local axes are east and north. Elevations tie into the surveyed thresholds."""
component("geometry")
component("east_palette")
component("site_palette")
component("facade")
component("metric_image")
C = {c.name:c for c in bpy.data.collections}
M = {m.name:m for m in bpy.data.materials}
# Hall and service modules still request these two material keys. Resolve
# them to the redrawn signs without loading a second copy of either image.
M["实拍 · notice"] = M["展板印刷 · notice"]
M["实拍 · board"] = M["展板印刷 · board"]

DN_R = W @ pose(54.63,183.17)
DN_S = W @ pose(341.4,206.9)
DN_RZ = (.674,5.129)
DN_SZ = tuple(.596+4.381*i for i in range(3))
DN_DOOR = DN_R @ pose(-4.5,4.5,0,pi/4)
dn_changed, dn_lights = [], []
dn_glass = "门厅 · 无色夹胶"
dn_paint = "厚德实材 · 室内米白细涂料"
dn_grit = "食堂实材 · 灰底细粒水磨石"
dn_tile = "食堂实材 · 象牙米抛光砖"
dn_top = "食堂实材 · 奶油色耐火板"
dn_blue = "河苑 · 雾蓝连凳"
dn_gold = "河苑 · 蜜黄弯板"
dn_green = "海苑 · 绿色招牌"
dn_red = "河苑 · 莓红灯箱"
dn_strip = "食堂 · 瓷砖分缝"
dn_join = "食堂 · 灰色方钢"
dn_stair = "厚德实材 · 银灰水磨石"


def dn_batch(label,bevel=0,source="",floor_space=None):
    obj=flush(label,bevel)
    obj["影像依据"]=source or "按全景、实拍及外墙开间推算。非测绘尺寸。"
    if floor_space is not None:
        xf=floor_space.inverted()@Matrix.Translation(obj.location)
        mesh=obj.data
        uv=mesh.uv_layers.active.data
        for p9 in mesh.polygons:
            if abs(p9.normal.z)<.99:
                continue
            for li,vi in zip(p9.loop_indices,p9.vertices):
                v=xf@mesh.vertices[vi].co
                uv[li].uv=(v.x,v.y)
        mesh.update()
    dn_changed.append(obj.name)
    return obj


def dn_cut(label,base,remove,glazing=False):
    """Cut only whole primitives. Keep the original canopies, lettering, notices and kerbs."""
    ob=s.objects[label]
    mesh=ob.data
    assert mesh.users==1
    mm=base.inverted()@ob.matrix_world
    bm=bmesh.new()
    bm.from_mesh(mesh)
    discard=[]
    for start in bm.verts:
        if start.tag: continue
        stack=[start]
        part=[]
        while stack:
            v=stack.pop()
            if v.tag: continue
            v.tag=True
            part.append(v)
            stack.extend(e.other_vert(v) for e in v.link_edges if not e.other_vert(v).tag)
        if not start.link_faces: continue
        pts=np.array([mm@v.co for v in part])
        lo,hi=pts.min(0),pts.max(0)
        m9=mesh.materials[start.link_faces[0].material_index].name
        if remove(m9,*((hi+lo)/2),*(hi-lo)):
            discard.extend(part)
    if discard:
        bmesh.ops.delete(bm,geom=discard,context="VERTS")
        bm.to_mesh(mesh)
    bm.free()
    if glazing:
        for i,material in enumerate(mesh.materials):
            if material.name.startswith("外窗"):
                mesh.materials[i]=M[dn_glass]
    mesh.update()
    dn_changed.append(label)
    return ob


def dn_light(label,xf,x,y,z,day,night,w=3.55):
    name="食堂室内 · "+label
    data=bpy.data.lights.new(name,"AREA")
    data.shape="RECTANGLE"
    data.size=w
    data.size_y=w*.77
    data.color=(1,.968,.917)
    data.energy=day
    ob=bpy.data.objects.new(name,data)
    collection.objects.link(ob)
    ob.matrix_world=xf@pose(x,y,z)
    ob.visible_glossy=False
    dr=data.driver_add("energy").driver
    h=dr.variables.new()
    h.name="h"
    h.targets[0].id=s.objects["HHUC · 环境控制"]
    h.targets[0].data_path='["当地时间"]'
    dr.expression=f"{day}+({night-day})*min(1,max(0,abs(h-12)-5))"
    dn_lights.append(ob.name)


def dn_rect(x1,x2,y1,y2,z,h,material):
    assert x2>x1 and y2>y1 and h>0
    box((x1+x2)/2,(y1+y2)/2,z,x2-x1,y2-y1,h,material)


def dn_open(x,y,z,width,height,clear):
    """Glazed transom, two fixed sidelights and two leaves swung into the hall."""
    global T
    base=T
    a=(width-clear)/2
    for side in (-1,1):
        band(x+side*(width+clear)/4,y,z,a,2.36,2,steel,dn_glass,0,.077,.044)
        box(x+side*(width+clear)/4,y-.05,z+1.13,a,.011,.082,dn_green)
        T=base@pose(x+side*clear/2,y,z,-side*radians(84))
        u=-side*clear/4
        band(u,0,0,clear/2,2.34,1,steel,dn_glass,0,.067,.041)
        box(u,-.022,0,clear/2,.068,.115,steel)
        box(u,-.049,1.13,clear/2,.011,.075,dn_green)
        for t9 in (-1,1):
            cyl(u*1.68,.083*t9,.61,.017,.92,steel,12)
        for ht in (.7,1.44):
            rod((u*1.68,-.083,ht),(u*1.68,.083,ht),.014,steel)
        T=base
    band(x,y,z+2.36,width,height-2.36,4,steel,dn_glass,0,.086,.047)


def dn_guard(a,b):
    aa,bb=Vector(a),Vector(b)
    for h,r in ((.95,.025),(.11,.013)):
        v=Vector((0,0,h))
        rod(aa+v,bb+v,r,steel,10)
    for frac in np.linspace(0,1,ceil((bb-aa).length/.135)+1):
        foot9=aa.lerp(bb,frac)
        rod(foot9,foot9+Vector((0,0,.95)),.011,steel,7)


def dn_flights(xf,lo,hi,reverse=1,terminal=True):
    """Two runs, 14 rises each. Top and bottom landings are on the +Y side."""
    global T
    T=xf
    mid=(lo+hi)*.5
    rise=(hi-lo)/28
    dn_rect(-1.77,1.77,0,1.74,mid-.19,.19,dn_stair)
    for k in (0,1):
        x=reverse*(-.90 if not k else .90)
        for i in range(14):
            y=1.74+(.15+.30*(13-i if not k else i))
            top=lo+(i+1+14*k)*rise
            box(x,y,top-.19,1.73,.301,.19,dn_stair)
            box(x,y+(.125 if not k else -.125),top,1.712,.027,.0025,dark)
        h=lo if not k else mid
        start,end=(5.94,1.74) if not k else (1.74,5.94)
        for u in (x-.846,x+.846):
            dn_guard((u,start,h+rise),(u,end,h+14*rise))
        # Continuous raking soffit, with a thin stair nosing on each step.
        p=[(start,h-.12),(end,h+14*rise-.12),(end,h+14*rise-.26),(start,h-.26)]
        if k: p.reverse()
        build([(xx,yy,zz) for xx in (x-.864,x+.864) for yy,zz in p],
              [(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)],dn_paint)
    for u in (-1.758,1.758):
        dn_guard((u,.045,mid),(u,1.74,mid))
        dn_guard((u,.04,hi),(u,5.925,hi))
    dn_guard((-1.75,.04,hi),(1.75,.04,hi))
    if terminal:
        dn_guard((-1.75*reverse,5.94,hi),(0,5.94,hi))
