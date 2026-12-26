"""Check the saved Zhuoyue model in local metres with Blender ray casts."""
import sys
from math import pi
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path.cwd() / "demo"))
from cameras import WORLD, pose

scene = bpy.context.scene
datum = WORLD @ pose(381, -40.5, pi)
levels = [.582, 4.455] + [8.312 + 3.688*i for i in range(9)]
for sign, school in ((-1, "商学院"), (1, "河海大学物联网工程学院")):
    plaque = scene.objects["卓越 · 北门院牌 · " + school]
    assert plaque["中文"] == school and "Hohai University" in plaque["英文"]
    assert plaque["金属折边深度毫米"] == 32 and plaque["含背板凸出毫米"] == 35
    frame = datum.inverted() @ plaque.matrix_world
    metal = plaque.material_slots["卓越门厅 · 院牌银色拉丝不锈钢"].material
    assert metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value > .8
    mesh = plaque.data
    slot = mesh.materials.find(metal.name)
    depths = [-(frame @ mesh.vertices[i].co).y - .402 for f in mesh.polygons
              if f.material_index == slot for i in f.vertices]
    assert abs(max(depths)-.035)<.0001 and abs(min(depths)-.003)<.0001, (min(depths),max(depths))
    xs = [sign * (frame @ vertex.co).x for vertex in plaque.data.vertices]
    assert 5.3 < min(xs) < max(xs) < 5.9, (school, min(xs), max(xs))
objects = []
for ob in scene.objects:
    if ob.type != "MESH" or ob.hide_render:
        continue
    if not any(c.name.partition(" ")[0] in {"86","87","246","247","248","249","250"}
               for c in ob.users_collection):
        continue
    matrix = datum.inverted() @ ob.matrix_world
    bounds = [matrix @ Vector(x) for x in ob.bound_box]
    limits = [(min(v[j] for v in bounds),max(v[j] for v in bounds)) for j in range(3)]
    objects.append((ob, matrix.inverted_safe(), limits))


def hits(a,b):
    for o,xf,box in objects:
        if any(max(a[j],b[j]) < lo or min(a[j],b[j]) > hi for j,(lo,hi) in enumerate(box)):
            continue
        start = xf @ Vector(a)
        ray = xf @ Vector(b) - start
        hit,point,normal,index = o.ray_cast(start,ray.normalized(),distance=ray.length)
        if hit:
            yield o.name, round((point-start).length,3)


errors = []
routes = 0


def passage(a,b):
    global routes
    routes += 1
    blocked = list(hits(a,b))
    if blocked:
        errors.append((a,b,blocked[:4]))


for z in levels:
    for dz in (.17,1.62,2.02):
        h = z + dz
        for side in (-1,1):
            for off in (-.34,.34):
                x = side*6.05 + off
                y = 10.56 + off
                passage((side*24.95,y,h),(side*5.87,y,h))
                passage((x,7.01,h),(x,14.13,h))
                passage((-6.12,14.16+off,h),(6.12,14.16+off,h))
                if z > 1:
                    passage((-6.12,6.95+off,h),(6.12,6.95+off,h))
    for x,y in ((-6.15,10.6),(6.15,10.6),(0,14.25),(-22,10.56),(22,10.56)):
        assert list(hits((x,y,z+.14),(x,y,z-.24))), ("floor",x,y,z)

for k in (-1,1):
    for z in (1.03,2.22,2.64):
        for offset in (-.44,0,.44):
            passage((k*2.412+offset,-.82,z),(k*2.412+offset,3.72,z))
        passage((k*2.412,3.72,z),(k*4.47,3.72,z))
        passage((k*4.47,3.72,z),(k*4.47,10.56,z))
        passage((k*4.47,10.56,z),(k*3.67,10.56,z))
for k in (-1,1):
    for level,z in enumerate(levels):
        passage((k*8.77,10.56,z+1.59),(k*8.77,14.45,z+1.59))
        if level==10:
            continue
        dz=(levels[level+1]-z)/22
        for run,y in enumerate((12.914,14.443)):
            for j in range(11):
                x=k*(9.61+(j+.5)*3.38/11 if run==0 else 12.99-(j+.5)*3.38/11)
                step=z+dz*(run*11+j+1)
                passage((x,y,step+.046),(x,y,step+2.07))
                assert list(hits((x,y,step+.026),(x,y,step-.055))), ("step",level,j,k)
        h=z+11*dz+1.59
        passage((k*13.55,12.914,h),(k*13.55,14.443,h))
for x in (-4.75,-2.6,-.56,.53,2.63,4.75):
    for y in (8.84,10.48,12.39):
        passage((x,y,1.2),(x,y,43.2))
        assert list(hits((x,y,43.21),(x,y,43.91))), ("skylight",x,y)
# Interior construction must stay clear of the original 1.82 m window reveals.
# Check the new infill independently of the curtains and the transparent leaves.
def clear_reveal(a,b):
    blocked=[name for name,_ in hits(a,b) if name=="卓越 · 门厅地坪与外围墙身"]
    assert not blocked, (a,b,blocked)


for level in range(9):
    for x in (1.77,5.208,11.92,13.12):
        for sign in (-1,1):
            z=10.53+3.688*level
            clear_reveal((sign*x,-.29,z),(sign*x,1.835,z))
for level in range(11):
    for sign in (-1,1):
        for x in (17.29,20.88,25.61):
            z=2.04+3.784*level
            clear_reveal((sign*x,-.72,z),(sign*x,1.35,z))
        for y in (4.3,13.36,18.05):
            z=1.81+3.78*level
            clear_reveal((sign*28.45,y,z),(sign*26.48,y,z))
    z=1.84+3.816*level
    for j in range(-6,7):
        clear_reveal((j*4.224,22.69,z),(j*4.224,20.78,z))
seats=scene.objects["卓越 · HHUC · 蓝色软包字母座凳"]
assert seats["座凳数量"]==4 and len(seats.data.materials)==1
assert seats.data.materials[0].name=="卓越实材 · 湖蓝细纹软包"
assert scene.objects["卓越 · 先師孔子 · 红木题座和隶书金字"]
assert scene.objects["卓越 · 方鼎 · 四面铸纹浮雕"].dimensions.z>.27
print("ZHUOYUE window reveals, upholstered letters and bronze relief verified",flush=True)
assert all(img.packed_file for img in bpy.data.images if img.name.startswith(("ZY_","zy_foyer")))
print("ZHUOYUE",len(levels),"floors",routes,"rays",flush=True)
print("BLOCKED",errors[:12],flush=True)
assert not errors, len(errors)

for label, count in (("中柱两侧 · 落地木质陈列柜与青花瓶壁龛", 28),
                     ("西侧服务窗查询台与东侧校园展架", 12)):
    display = scene.objects["卓越 · " + label].data
    assert not any(m.name.startswith("校园影像 · ") for m in display.materials)
    slot = display.materials.find("校园渲染 · 走廊画芯与画册")
    assert slot >= 0 and sum(p.material_index == slot for p in display.polygons) == count
print("ZHUOYUE: 28 covers and 12 display prints use the campus render atlas")
