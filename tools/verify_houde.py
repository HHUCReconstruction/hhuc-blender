"""Read-only geometry checks for a compiled Houde building. Run inside Blender."""
import sys
from math import pi
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD, pose


scene = bpy.context.scene
local = WORLD @ pose(358.5, 30.6, pi)
# Include the earlier shell as well as new walls, furniture, stairs and slabs.
groups = {"80", "81", "82", "239", "240", "241", "242", "243", "244", "245"}
parts = [(obj, obj.matrix_world.inverted() @ local) for c in bpy.data.collections
         if c.name.split()[0] in groups for obj in c.objects
         if obj.type == "MESH" and not obj.hide_render]
apron = scene.objects["厚德 · 北翼梯前石坪与三道斜园路"]
parts.append((apron, apron.matrix_world.inverted() @ local))


depsgraph = bpy.context.evaluated_depsgraph_get()


def first(a, b):
    hits = []
    for obj, transform in parts:
        origin = transform @ Vector(a)
        delta = transform @ Vector(b) - origin
        hit, point, _, face = obj.ray_cast(origin, delta.normalized(), distance=delta.length, depsgraph=depsgraph)
        if hit:
            slot = obj.evaluated_get(depsgraph).data.polygons[face].material_index
            hits.append(((point-origin).length, obj.name, obj.material_slots[slot].name))
    return min(hits) if hits else None


def clear(a, b):
    hit = first(a, b)
    assert hit is None, (a, b, hit)


def finish(a, b, expected):
    hit = first(a, b)
    assert hit and hit[2] == expected, (a, b, hit, expected)


# No hidden ceiling over a well. The transparent barrel roof begins above 20.94.
for lo, hi in [(-36.77, -25.89), (-24.13, -20.66), (-18.86, -8.93)]:
    for x in (lo+.15, (lo+hi)/2, hi-.15):
        for y in (8.16, 8.82, 9.46):
            clear((x, y, .84), (x, y, 20.94))

for y in (7.18, 7.62, 8.65, 9.77, 10.66, 11.19):
    clear((-6.44, y, 6.123), (6.44, y, 6.123))
for z in (4.636, 8.656, 12.676, 16.696):
    clear((-37.95, 10.164, z+1.47), (-7.68, 10.164, z+1.47))
clear((-57.73, 12.77, 2.1), (22.231, 12.77, 2.1))
clear((0, -1.93, 2.13), (0, 8.58, 2.13))
for height in (.032, .72, 1.73):
    clear((-23.59,11.31,4.636+height), (-23.59,12.67,4.636+height))
print("HOUDE: clear bridge, corridors and three open light wells")

# Check the width at three heights including below the top of the desks.
for y in (14.54, 18.831):
    for offset in (-.29, 0, .29):
        for h in (.86, 1.26, 1.81):
            clear((-21.78, y+offset, 4.636+h), (-7.69, y+offset, 4.636+h))
for z in (8.656, 12.676, 16.696):
    for y in (14.37, 19.295):
        for offset in (-.36, 0, .36):
            for h in (.32, .73, 1.67):
                clear((-27.49, y+offset, z+h), (-18.03, y+offset, z+h))
print("HOUDE: paired aisles on the stepped floor and all three upper teaching floors")

# Look towards the board from the photographed aisle. Probe the actual materials
# in the front and back doors, transom and vision slit, not just their bounds.
finish((-21.66, 12.16, 5.71), (-21.66, 11.20, 5.71), "馆内 | 蜂蜜色木皮")
finish((-21.934, 12.16, 6.11), (-21.934, 11.20, 6.11), "厚德东梯 · 青灰夹胶")
finish((-21.66, 12.16, 6.91), (-21.66, 11.20, 6.91), "馆内 | 烟灰窗玻璃")
finish((-7.68, 20.71, 6.47), (-6.85, 20.71, 6.47), "馆内 | 蜂蜜色木皮")
# At this height the left whiteboard is raised and the right backing is exposed.
for y, material in [(15.58, "英才内装 · 瓷瓶白釉"), (17.91, "窗内 · 灰白粉刷")]:
    finish((-22.11, y, 7.66), (-22.8, y, 7.66), material)
for y in (15.58, 17.91):
    finish((-22.11, y, 6.39), (-22.8, y, 6.39), "英才内装 · 瓷瓶白釉")
print("HOUDE: glazed front door, transom, window-side rear door and staggered whiteboards verified")
# The teacher must be able to stand behind the console. The photographed
# cabinet is freestanding and the doorway remains on the lower floor.
finish((-20.62,16.51,5.21),(-22.51,16.51,5.21),"英才内装 · EC暖灰封边")
clear((-22.14,14.1,5.60),(-22.14,19.35,5.60))
for y,top in [(12.47,4.636),(14.71,4.764),(17.39,4.764)]:
    hit = first((-21.96,y,5.0),(-21.96,y,4.5))
    assert hit and abs(5.0-hit[0]-top)<.003, (y, hit)
print("HOUDE: separate lectern, teacher space and tiled platform verified")


# The black reveals either side of the clock have different functions.
finish((-4.70,10.,2.),(-4.70,11.38,2.),"厚德实材 · 暖白细孔石灰岩")
finish((0,10.,2.3),(0,11.17,2.3),"厚德 · 时钟屏")
for h in (.667,1.1,2.33):
    clear((-2.58,10.43,h),(-2.58,11.01,h))
assert not bpy.data.materials.get("厚德 · 易拉宝")
for x in (4.61,4.99,5.37):
    clear((x,10.,2.1),(x,13.62,2.1))
# Sample both flights at every tread. Check standing clearance over the
# full route including the half landing and the crossover to the bridge.
for x,y0,y1,z in [(4.993,13.645,17.135,.616),(3.094,17.135,13.645,2.626)]:
    for i in range(12):
        y=y0+(i+.5)*(y1-y0)/12
        top=z+2.01*(i+1)/12
        for u in (x-.45,x,x+.45):
            hit=first((u,y,top+.055),(u,y,top-.055))
            assert hit and abs(hit[0]-.055)<.005 and hit[2]=="厚德实材 · 银灰水磨石",(u,y,top,hit)
            clear((u,y,top+.05),(u,y,top+2.02))
for h in (.21,1.65,1.96):
    clear((3.094,18.01,2.626+h),(4.993,18.01,2.626+h))
    clear((3.094,13.78,4.636+h),(3.094,13.067,4.636+h))
    clear((3.094,13.067,4.636+h),(4.83,13.067,4.636+h))
    clear((4.83,13.067,4.636+h),(4.83,10.51,4.636+h))
print("HOUDE: solid left bay, open right stair, 24 treads and clear bridge exit")

# Cycles shows both sides of a painted slab. UE culls reversed faces, leaving
# the individual stair blocks exposed when viewed from below a return run.
for name, expected in (("厚德 · 时钟屏左侧实墙与右侧楼梯", 2),
                       ("厚德 · 中梯与西端折返梯", 14),
                       ("厚德东梯 · 弧窗平台与双跑梯", 6)):
    obj = scene.objects[name]
    mesh = obj.data
    paint = mesh.materials.find("厚德实材 · 室内米白细涂料")
    normal_matrix = obj.matrix_world.to_3x3().inverted().transposed()
    count = 0
    for face in mesh.polygons:
        if face.material_index != paint or len(face.vertices) != 4:
            continue
        nz = (normal_matrix @ face.normal).normalized().z
        if not .81 < abs(nz) < .92:
            continue
        heights = [(obj.matrix_world @ mesh.vertices[i].co).z for i in face.vertices]
        if abs(max(heights) - min(heights) - 2.01) < .001:
            assert nz < 0, (name, face.index, nz)
            count += 1
    assert count == expected, (name, count, expected)
print("HOUDE: all 22 stair soffits face down for single-sided rendering")

assert "厚德 · 椭圆附楼二层会议室" not in scene.objects
for label in ("M112","二层报告厅"):
    seats=scene.objects["厚德 · "+label+"白椅套、翻座与连排书桌"]
    assert seats["估排座数"]==162
    assert "厚德实材 · 校名棉布椅套" in seats.material_slots
    stage=scene.objects["厚德 · "+label+"木饰面、窗帘、舞台与条形吊顶"]
    assert "厚德实材 · 报告厅穿孔吸声板" in stage.material_slots
    assert sum(o.name.startswith("厚德室内 · "+label) for o in scene.objects if o.type=='LIGHT')==9
    assert "厚德实材 · 报告厅灰褐座面" in seats.material_slots
    assert "厚德实材 · 报告厅棕色褶帘" in stage.material_slots
# Compare the finished meshes in world metres, so a shifted row or a
# difference in furniture spacing fails even if both counts still match.
def auditorium_points(room, part):
    obj = scene.objects["厚德 · " + room + part]
    vertices = np.empty(len(obj.data.vertices)*3, dtype=np.float32)
    obj.data.vertices.foreach_get("co", vertices)
    matrix = np.asarray(obj.matrix_world)
    return vertices.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]


for part in ("白椅套、翻座与连排书桌", "木饰面、窗帘、舞台与条形吊顶"):
    lower = auditorium_points("M112", part)
    upper = auditorium_points("二层报告厅", part)
    assert lower.shape == upper.shape
    drift = np.max(np.abs(upper - lower - (0., 0., 4.02)))
    assert drift < .001, (part, drift)
    print("HOUDE: matched vertices", part, len(lower), "max mm", drift*1000)

# On both floors, sightlines at the side windows must reach the glass.
ellipse = pose(18.41, -3.02, -.7)
for z in (2.10, 6.12):
    for side in (-1,1):
        for x in (-1.,1.):
            finish(ellipse @ Vector((x,side*5,z)), ellipse @ Vector((x,side*8.5,z)), "门厅 · 无色夹胶")
print("HOUDE: 8 clear sightlines through both auditorium window bays")
finishes=[mat for mat in bpy.data.materials if mat.name.startswith("厚德实材 · ")]
assert len(finishes)>=15
for mat in finishes:
    nodes={n.label:n.image for n in mat.node_tree.nodes if n.type=='TEX_IMAGE'}
    assert mat.get("HHUC_metric_span",0)>0 and set(nodes)=={"HHUC_D","HHUC_N","HHUC_R"},mat.name
    assert all(img.packed_file for img in nodes.values())
    assert all(nodes[k].colorspace_settings.name=="Non-Color" for k in ("HHUC_N","HHUC_R"))

# Repeated seams on neighbouring roof slabs use the same origin. Measuring
# UVs in building coordinates also catches accidental world-axis projection.
roof_obj = scene.objects["厚德 · 5层楼板与内廊"]
roof = roof_obj.data
slot = roof.materials.find("厚德实材 · 炭褐卷材屋面")
roof_frame = local.inverted() @ roof_obj.matrix_world
area = 0.
for face in roof.polygons:
    if face.material_index != slot or face.normal.z < .999:
        continue
    for li, vi in zip(face.loop_indices, face.vertices):
        p = roof_frame @ roof.vertices[vi].co
        uv = roof.uv_layers.active.data[li].uv
        assert (uv - Vector((p.y, -p.x))).length < .001, (face.index, uv, p)
    area += face.area
assert area > 500, area
assert abs(bpy.data.materials["厚德实材 · 北侧旧石坪"]["HHUC_metric_span"] - 12.41) < .001
print("HOUDE: roof courses follow the parapets and the apron map spans its full width")
for sign in (-1,1):
    for j in range(8):
        x=-22.8+sign*(3.13+(j+.5)*.317)
        h=1.26-(j+1)*(1.26-.062)/9
        hit=first((x,-1.588,h+.074),(x,-1.588,h-.074))
        assert hit and abs(hit[0]-.074)<.004,(x,h,hit)
    finish((-22.8+sign*8.,-1.,.30),(-22.8+sign*8.,.10,.30),"厚德实材 · 淡青灰窗下板")
for x in (-28.,-23.27,-17.7):
    finish((x,-5.27,.4),(x,-5.27,0.),"厚德实材 · 北侧旧石坪")
print("HOUDE: two auditoria, independent packed surface sets, raised entrance, plinth and forecourt")

# The public bridge prints are renders, independent of the library photo exhibit.
frames = scene.objects["厚德 · 二楼三幅校园照、墙裙与出口"].data
paper = frames.materials["校园渲染 · 走廊画芯与画册"]
assert not any(m.name.startswith("校园影像 · ") for m in frames.materials)
assert sum(p.material_index == frames.materials.find(paper.name) for p in frames.polygons) == 3
image, = [n.image for n in paper.node_tree.nodes if n.type == "TEX_IMAGE"]
source = Path(__file__).resolve().parents[1] / "shared/photo_review/inputs/campus_renders.jpg"
assert image.packed_file and image.packed_file.data == source.read_bytes()
print("HOUDE: three bridge prints use the packed render atlas")
