"""Verify the actual B-wing route and the approach on the gym side of the west gate."""
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD


scene = bpy.context.scene
dg = bpy.context.evaluated_depsgraph_get()
rooms = ["为学室内 · B218 · 团委办公室", "为学室内 · B219 · 传媒中心"]
flight = "为学楼梯 · 下行平台与百年主题侧墙"
upper = "为学楼梯 · 二层半平台门窗及物联院牌"
floor = "为学楼板 · 西天井敞廊"
station = "西门 · 文体馆西侧菜鸟驿站"


def segment(names, start, delta):
    hits = []
    for name in names:
        obj = scene.objects[name].evaluated_get(dg)
        xf = WORLD.inverted() @ obj.matrix_world
        inv = xf.inverted()
        v = inv.to_3x3() @ Vector(delta)
        ok, q, _, _ = obj.ray_cast(inv @ Vector(start), v.normalized(), distance=v.length)
        if ok:
            hits.append((name, xf @ q))
    return hits


def clear(names, start, delta):
    hits = segment(names, start, delta)
    assert not hits, (start, delta, hits)


assert "为学室内 · 西南阶梯 2F-01 · 阶梯教室" in scene.objects
route = rooms + [flight, upper, floor, "为学围护 · 西天井敞廊", "为学西天井 · B216与B217门扇和直廊展窗",
                 "为学室内 · 西天井 2F-03 · 办公室", "为学室内 · 西天井 2F-04 · 办公室",
                 "为学西天井 · 首层水磨石与二层蓝色外廊"]
assert tuple(scene.objects[rooms[0]]["开间与进深"])==tuple(scene.objects[rooms[1]]["开间与进深"])
doors=[-2.492,-8.998]+[scene.objects[name]["门外点"][1] for name in rooms]
assert doors[0]>doors[1]>-12.12>doors[2]>doors[3]
for h in (.15, .93, 1.72):
    for dx in (-.29, 0, .29):
        # One uninterrupted ray for the entire route. No turn at the end of the blue surface.
        clear(route, (-55.04+dx, .17, 4.032+h), (0, -24.84, 0))
        for y in doors:
            clear(route, (-55.04, y+dx, 4.032+h), (-2.60, 0, 0))
        clear([station], (-219.46, 27.31+dx, .115+h), (-8.42, 0, 0))
    assert segment(rooms, (-58.15, -18.5, 4.032+h), (0, -2.2, 0))
# Verify equal physical widths by measuring both finished walls.
widths=[]
for key in rooms:
    x,y,z=scene.objects[key]["室内点"]
    hits=[segment(rooms,(x,y,z+1.2),(0,dy,0)) for dy in (-3.3,3.3)]
    widths.append(sum(min(abs(p.y-y) for _,p in hit) for hit in hits))
    for u in (-56.9,-58.32,-60.11):
        hit, = segment([floor], (u, y, 4.32), (0, 0, -.5))
        assert abs(hit[1].z-4.032) < .002, hit
assert abs(widths[0]-widths[1])<.001 and min(widths)>5.6,widths

# West-facing B219. Use the actual blades, glazing, partitions and furniture,
# so a closed-off opening or a chair in the door path cannot pass on metadata.
media = "为学室内 · B219 · 窗帘、文件柜与工作桌"
skin = "为学围护 · 西天井敞廊"
sash = "西天井敞廊 · 西立面"
for label in (skin, sash):
    assert scene.objects[label].data.uv_layers.get("HHUC_Drips")


def office_point(u, depth, h):
    return Vector((-56.23-depth, -25.34+u, 4.032+h))


for u in (1.34, 1.96, 4.22, 5.02):
    start = office_point(u, 4.15, 1.74)
    clear([skin], start, (-.32, 0, 0))
    assert segment([sash], start, (-.32, 0, 0))
for u in (2.8, 3.34, 5.74):
    assert segment([skin], office_point(u, 4.15, 1.74), (-.32, 0, 0))
# The two openings belong to the same room. Check the partition, both
# thresholds, the route between the doors and the aisle to the window.
ends = (.79, 4.95)
assert all(abs(a-b)<.002 for a,b in zip(scene.objects[rooms[1]]["走廊门轴线"],
                                      [-25.34+u for u in ends],strict=True))
for h in (.09, .43, .745, 1.03, 1.72, 2.03):
    for d in (-.3, 0, .3):
        for u in ends:
            clear([media]+route, office_point(u+d, -.88, h), (-1.82, 0, 0))
        clear([media, rooms[1]], office_point(.79, .54+d, h), (0, 4.16, 0))
        clear([media, rooms[1]], office_point(3.175+d, .54, h), (-2.92, 0, 0))
    for u in (1.45, 2.87, 4.29):
        assert segment([rooms[1]], office_point(u, -.19, h), (-.4, 0, 0))
for u in ends:
    assert segment([rooms[1]], office_point(u, -.15, 2.31), (-.3, 0, 0))
    assert segment([rooms[1]], office_point(u, 0, .03), (0, 0, -.045))
assert segment([media], office_point(5.56, 2.17, 1.60), (0, .12, 0))
assert segment([media], office_point(5.53, 2.449, 2.515), (0, .14, 0))
panel = scene.objects[media]
art = panel.data.materials.find("传媒中心 · 物联网院彩带标志")
assert art >= 0
sheet, = [f for f in panel.data.polygons if f.material_index == art]
texture, = [n.image for n in panel.data.materials[art].node_tree.nodes if n.type == 'TEX_IMAGE']
assert tuple(texture.size) == (1536, 1024) and texture.packed_file
frame = WORLD.inverted() @ panel.matrix_world
for vi, li in zip(sheet.vertices, sheet.loop_indices):
    u,v = panel.data.uv_layers.active.data[li].uv
    pos = frame @ panel.data.vertices[vi].co
    assert (pos-office_point(5.649, 2.532-.90*u, 1.154+.60*v)).length < .001
assert segment([media], office_point(5.40, 3.74, 1.92), (0, 0, -.2))
# A solid front can pass a height test. Check the recessed air path between
# louvers and the new panel, and sample the clearance behind all three backs.
for j in range(6):
    h = 1.443+.051*j
    assert segment([media], office_point(5.205,3.752,h-.004), (0,.11,0))
    clear([media], office_point(5.205,3.752,h-.020), (0,.079,0))
assert segment([media], office_point(5.21,3.812,1.134), (0,.044,0))
for depth in (1.461,2.065,2.839):
    for h in (.72,.795,.800,.81,.818,.831,.844):
        for i in range(11):
            clear([media], office_point(5.157,depth-.205+.041*i,h), (0,.020,0))
# Extra continuous sweep through the space behind the black mesh chair.
for u in (5.131,5.153,5.178):
    for h in (.794,.805,.818):
        clear([media], office_point(u,2.60,h), (-.50,0,0))
# Stand clears the print table, and the air cabinet clears the chalk tray.
for h in (.75,.767,.812,.888):
    clear([media], office_point(4.78,3.465,h),(0,.382,0))
clear([media], office_point(5.599,3.678,.928),(0,0,.922))
for finish in ("柜机象牙白外壳","灰格织物","清漆木皮","矿棉吸音板","钢柜烤漆","墨绿板面"):
    mat = panel.data.materials["传媒中心 · "+finish]
    maps = {n.label:n.image for n in mat.node_tree.nodes if n.type=="TEX_IMAGE"}
    assert set(maps)=={"HHUC_D","HHUC_N","HHUC_R"} and mat["HHUC_metric_span"]>0
    assert all(im.packed_file and im.size[0]>=512 for im in maps.values())
print("B219 DETAILS VERIFIED chair gaps, printer, vent depth, packed D/N/R",flush=True)
assert segment([media], office_point(1.2, 1.65, 3.39), (0, 0, .09))
for u, depth, top in ((1.89, 3.88, .869), (2.75, 3.91, 1.869), (3.65, 3.94, 1.002),
                      (2.25, 1.50, .768), (4.29, 1.64, .775), (.37, 2.04, .768)):
    assert segment([media], office_point(u, depth, top+.006), (0, 0, -.013))
print("B219 VERIFIED two doors, continuous aisle, windows, board, clock, AC and tables", flush=True)


def landing_point(u, depth, h):
    return Vector((-56.23-depth, -13.82+u, 4.032+h))


core = [floor, upper, flight, skin]
# Sample the actual leaf above the landing, clear of the handle and oval.
door = scene.objects[upper].evaluated_get(dg)
local = door.matrix_world.inverted() @ WORLD
hit, _, _, face = door.ray_cast(local @ landing_point(.85, 3.04, 2.31),
                              local.to_3x3() @ Vector((-1, 0, 0)), distance=.21)
assert hit and door.material_slots[door.data.polygons[face].material_index].material.name == "球架绿漆"
headroom = []
for u, z0, delta, going, count in ((.86, 0, .18, .272, 8),
                                   (2.53, 0, -.182, .264, 10),
                                   (.86, -3.64, .182, .264, 10)):
    for j in range(count):
        z = z0+(j+1)*delta
        for offset in (-.47, 0, .47):
            for fraction in (.11, .51, .91):
                p = landing_point(u+offset, .16+(j+fraction)*going, z)
                hits = segment(core, p+Vector((0, 0, .065)), (0, 0, -.11))
                assert hits and abs(max(q.z for _, q in hits)-p.z)<.004, (u, j, p, hits)
                head = segment(core, p+Vector((0, 0, .01)), (0, 0, 4.2))
                if head:
                    available = min(q.z-p.z for _,q in head)
                    assert available > 2.01, (u, j, p, available)
                    if u>2 and p.x < -58.34:
                        headroom.append(available)
# A cross passage only exists on the lower landing. The sign backing
# blocks the same line of sight upstairs. Check the space up to the door.
for h in (.05, .95, 1.92):
    for y in (2.79, 3.19, 3.64):
        clear(core, landing_point(.86,y,-1.82+h),(0,1.67,0))
    clear(core, landing_point(.86,2.10,1.44+h),(-.98,0,0))
for x in (1.85,2.53,3.22):
    hit=segment([upper], landing_point(x,2.05,1.74),(-.13,0,0))
    assert hit and abs(hit[0][1].x+56.23+2.075)<.005
    assert segment([upper], landing_point(x,2.099,1.74),(-.05,0,0))
    assert segment([upper], landing_point(x,2.34,.99),(0,0,.15))
for x in (1.69,2.53):
    clear([skin, sash], landing_point(x,4,-.655),(-.49,0,0))
    assert segment([upper], landing_point(x,4,-.655),(-.49,0,0))
print("B STAIR VERIFIED", "green door, enclosed room and turn, min clearance below room",
      round(min(headroom), 3), flush=True)
for x in (-220., -221., -222., -223., -224., -225.):
    hit, = segment([station], (x, 27.31, .3), (0, 0, -.48))
    assert .03 < hit[1].z < .13, hit
for ob in scene.objects:
    if ob.type == "MESH" and ob.data.users >= 4:
        x,y,z = WORLD.inverted() @ ob.matrix_world.translation
        assert not (-232.1 < x < -223.86 and 23.48 < y < 31.17 and z < .5), ob.name
print("B CORNER VERIFIED", "B216, B217, landing, equal B218 / B219, stair clearance and parcel access", flush=True)
