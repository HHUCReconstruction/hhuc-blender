"""Zhuoyue survey coordinates. +x west, +y south, metres from the north glass line."""
from pathlib import Path
component("geometry")
component("east_palette")
component("facade")
component("metric_image")
C = {c.name: c for c in bpy.data.collections}
M = {m.name: m for m in bpy.data.materials}
ZY = W @ pose(381., -40.5, 0, pi)
T = ZY
ZY_FLOORS = [.582, 4.455] + [8.312+3.688*i for i in range(9)]
ZY_ROOF = 42.743
# The glass roof spans the gap between two service heads in DJI_0131 and 0374.
# The inside edge is slightly smaller. These are photo estimates, not survey data.
ZX, ZD, ZY0 = 5.12, 2.19, 10.56
ZN, ZS = ZY0-ZD, ZY0+ZD
zy_changed, zy_lamps = [], []
zy_sand = "卓越 · 米黄面砖"
zy_ash = "卓越实材 · 雾银烤漆"
zy_floor = "卓越实材 · 暖灰水磨石"
zy_chip = "卓越实材 · 浅灰石粒地坪"
zy_paint = "厚德实材 · 室内米白细涂料"
zy_wall = "厚德实材 · 暖白细孔石灰岩"
zy_tile = "厚德实材 · 浅米抛光地砖"
zy_roof = "厚德实材 · 炭褐卷材屋面"
zy_wood = "英才内装 · EC深色木门"
zy_steel = "拉丝不锈钢"
zy_glass = "门厅 · 无色夹胶"
zy_black = "卓越实材 · 墨黑石带"
zy_cap = "卓越实材 · 白色压顶"
zy_led = "为学 · 乳白荧光灯管"
zy_green = "卓越实材 · 湖绿背板"
zy_cobalt = "卓越实材 · 湖蓝细纹软包"
zy_open = "馆内 | 蓝灰夹胶采光玻璃"
zy_ceiling = "门厅 · 天花"


def zy_batch(name, bevel=0., note=""):
    obj=flush("卓越 · "+name, bevel)
    obj["卓越核对"]=note or "卓越楼全景及室内照片，净尺寸按影像推算"
    zy_changed.append(obj.name)
    return obj


def zy_cut(obj, predicate):
    """Remove connected primitives, including the old false wall batched with lamp 1."""
    assert obj.data.users==1
    xf=ZY.inverted() @ obj.matrix_world
    bm=bmesh.new()
    bm.from_mesh(obj.data)
    discard=[]
    for vertex in bm.verts:
        if vertex.tag:
            continue
        stack=[vertex]
        vs=[]
        while stack:
            u=stack.pop()
            if u.tag:
                continue
            u.tag=True
            vs.append(u)
            stack.extend(edge.other_vert(u) for edge in u.link_edges if not edge.other_vert(u).tag)
        pts=np.array([xf @ u.co for u in vs])
        lo, hi=pts.min(0),pts.max(0)
        material=obj.data.materials[vertex.link_faces[0].material_index].name
        if predicate(material,*((hi+lo)/2),*(hi-lo)):
            discard.extend(vs)
    assert discard, obj.name
    bmesh.ops.delete(bm,geom=discard,context="VERTS")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    zy_changed.append(obj.name)


def zy_light(label,x,y,z,w,h,day,night):
    name="卓越室内 · "+label
    light=bpy.data.lights.new(name,"AREA")
    light.shape="RECTANGLE"
    light.size,light.size_y=w,h
    light.color=(1.,.946,.866)
    light.energy=day
    ob=bpy.data.objects.new(name,light)
    collection.objects.link(ob)
    ob.matrix_world=ZY@pose(x,y,z)
    ob["灯组"]="卓越楼 · "+label.split()[0]
    driver=light.driver_add("energy").driver
    var=driver.variables.new()
    var.name="h"
    var.targets[0].id=s.objects["HHUC · 环境控制"]
    var.targets[0].data_path='["当地时间"]'
    driver.expression=f"{day}+({night-day})*min(1,max(0,abs(h-12)-5))"
    zy_lamps.append(name)


def zy_caption(text,xf,width,height,material):
    global T
    old=T
    cu=bpy.data.curves.new("卓越临时字形","FONT")
    cu.font=next(f for f in bpy.data.fonts if f.name.startswith("SimHei"))
    cu.body=text
    cu.resolution_u=5
    cu.extrude=.006
    obj=bpy.data.objects.new(cu.name,cu)
    collection.objects.link(obj)
    bpy.context.view_layer.update()
    evaluated=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    tmp=evaluated.to_mesh()
    p=np.array([v.co[:] for v in tmp.vertices])
    p-=np.mean([p.min(0),p.max(0)],axis=0)
    p[:,:2]*=np.array([width,height])/np.ptp(p[:,:2],axis=0)
    p[:,2]*=.24
    T=xf@Matrix.Rotation(pi/2,4,"X")
    build(p,[tuple(f.vertices) for f in tmp.polygons],material)
    evaluated.to_mesh_clear()
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(cu)
    T=old


def zy_local_uv(ob):
    """Anchor floors to the straight wall, maintaining tile courses across slabs."""
    xf=ZY.inverted()@ob.matrix_world
    mesh=ob.data
    layer=mesh.uv_layers.active.data
    for face in mesh.polygons:
        if abs(face.normal.z)<.999:
            continue
        for li,vi in zip(face.loop_indices,face.vertices):
            p=xf@mesh.vertices[vi].co
            layer[li].uv=(p.x,p.y-ZY0)
    mesh.update()
