"""Regression checks for the two paths, pool, service doors and bath frontage."""
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD


def sample(name, origin, direction=(0, 0, -1)):
    obj = bpy.context.scene.objects[name].evaluated_get(bpy.context.evaluated_depsgraph_get())
    frame = WORLD.inverted() @ obj.matrix_world
    inv = frame.inverted()
    hit, p, _, face = obj.ray_cast(inv @ Vector(origin), inv.to_3x3() @ Vector(direction))
    assert hit, (name, origin)
    return frame @ p, obj.material_slots[obj.data.polygons[face].material_index].name


pool = "为学楼南 · 围网水池、弯管与杂草"
garden = "西园 · 花廊垂藤、弧形铺地与木箱松"
bath = "浴室 · 北门、磨砂窗带和楼梯间"
for x in (-81.2, -78, -73.1, -70.2):
    for y in (-57.4, -60, -62.5):
        p, m = sample(pool, (x, y, 6))
        assert m == "镜水 · 树荫与微波" and .12 < p.z < .22, (x, y, m, p)
assert "南沿矮房 · 深绿顶院落" not in bpy.context.scene.objects
assert sample(garden, (-87.85, -46.17, .5))[1] == "工训 · 旧混凝土"
for x in (-107.17, -106.68, -106.32):
    heights = [sample(garden, (x, y, .45))[0].z for y in np.linspace(-47.955, -44.91, 121)]
    assert max(abs(np.diff(heights))) < .002
    assert abs(heights[0]-.098)<.001 and abs(heights[-1]-.154)<.001
    end = sample("西园 · 南坡岔路与草坪弯道", (x, -44.85, .45))[0]
    assert abs(end.z-heights[-1]) < .005

for x in (-16.16, -12.53, -8.96, -5.2):
    p, m = sample("南沿矮房 · 中段红色坡顶", (x, -49, 1.56), (0,-1,0))
    assert m == "沿墙矮房 · 卷帘门" and -52.44 < p.y < -52.29, (x, m, p)
for y, z in ((177.58, .305), (177.22, .441), (176.9, .577)):
    p, m = sample(bath, (-21.0, y, 1.4))
    assert abs(p.z-z) < .003, (m, p)
for z in (2.35, 6.35):
    p, m = sample(bath, (.44, 177, z), (0,-1,0))
    assert m == "为学 · 窗下磨砂玻璃" and 175.55 < p.y < 175.68, (m, p)
# At the oblique junction the last row used to sit above the through path.
branch = "西园 · 南坡岔路与草坪弯道"
for y in (-36.95, -36.63, -36.31):
    p, m = sample(branch, (-70.62, y, .5))
    assert abs(p.z-.072) < .012, (y, p.z, m)
for name in (garden, "西园 · 池岸与林下连坡", "水园 · 林地草坡与花田地表"):
    obj = bpy.context.scene.objects[name]
    mesh = obj.data
    turf = mesh.materials.find("若水广场 · 夏草")
    assert turf >= 0, name
    uv = mesh.uv_layers.active.data
    frame = WORLD.inverted() @ obj.matrix_world
    face = next(f for f in mesh.polygons if f.material_index == turf)
    for vi, li in zip(face.vertices, face.loop_indices):
        point = frame @ mesh.vertices[vi].co
        delta = Vector((point.x+144, point.y+64))-144*uv[li].uv
        assert delta.length < .001, (name, delta)
print("SERVICE LANE VERIFIED", flush=True)
