"""Run in Blender with the finished campus open. Read only."""
import sys
from pathlib import Path
from math import pi

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD, pose


scene = bpy.context.scene
origin = WORLD @ pose(180.7, 21.05, -pi/2)
trees = []
for ob in scene.objects:
    if ob.type != "MESH" or not ob.users_collection[0].name.startswith(("140 |", "141 |")):
        continue
    local = origin.inverted() @ ob.matrix_world
    trees.append((ob.name, BVHTree.FromPolygons(
        [local @ v.co for v in ob.data.vertices], [p.vertices[:] for p in ob.data.polygons])))


def contact(start, direction, length):
    hits = []
    for title, tree in trees:
        point, normal, index, dist = tree.ray_cast(Vector(start), Vector(direction), length)
        if point is not None:
            hits.append((dist, title, point))
    return min(hits) if hits else None


# Check the installed projection and fixing heads independently of the construction code.
for x in (-3.483, 3.483):
    for offset, z, projection in ((0, 2.33, .012), (.148, 1.075, .014), (.219, 2.33, 0)):
        hit = contact((x+offset, -4.1, z), (0, 1, 0), .4)
        assert hit and abs(hit[2].y + 3.8445 + projection) < .00025, (x, offset, hit)
# An orphaned notice backplate would also intercept these rays.
for x, y in ((0, -.1495), (-.566, .0005)):
    for z in (1.83, 2.06):
        hit = contact((x, -.45, z), (0, 1, 0), .6)
        assert hit and abs(hit[2].y - y) < .00025, (x, y, z, hit)
assert not any(m.name in {"工训实拍 · blue12", "工训实拍 · sticker"} and m.users
               for m in bpy.data.materials)
print("ENGINEERING ENTRY VERIFIED: 12 mm folded plaques, 2 mm caps, both notice locations clear")


def tread(x,y,z):
    # Check both foot contact and standing height, away from the nosing.
    foot = contact((x,y,z+.1), (0,0,-1), .17)
    assert foot and abs(foot[2].z-z)<.009, (x,y,z,foot)
    obstacle = contact((x,y,z+.02), (0,0,1), 1.91)
    assert not obstacle, (x,y,z,obstacle)


for floor in (.551,4.405):
    rise = 3.854/22
    for i in range(10):
        tread(2.735,1.348+.255*(i+.5),floor+(i+1)*rise)
        tread(1.011,3.898-.255*(i+.5),floor+(12+i)*rise)
    for x in (1.011,1.85,2.735):
        tread(x,4.482,floor+11*rise)
    for x in (-.57,1.011,2.735):
        tread(x,.795,floor+3.854)
for x in (-18,-10,-3,0,3,10,26):
    tread(x,7.15,8.259)
for y in (1.644,7.822):
    for height in (.88,1.56,2.35):
        hit = contact((-3.241,y,height),(-1,0,0),1.28)
        assert hit is None, (y,height,hit)
for height in (.81,1.42,2.33):
    assert not contact((-1.829,-2.43,height),(0,1,0),10.28)
for key in ("象牙抹灰","青灰墙裙","灰麻石踏步","门厅水磨石","旧混凝土","旧场地0","坡道挡墙","彩钢","沥青防水层1"):
    m = bpy.data.materials["工训 · "+key]
    maps = {n.label:n.image for n in m.node_tree.nodes if n.type=="TEX_IMAGE" and n.label.startswith("HHUC_")}
    assert set(maps)=={"HHUC_D","HHUC_N","HHUC_R"} and all(i.packed_file for i in maps.values()), key
# A correct file count does not detect a packed copy of an obsolete nameplate.
refs = Path(__file__).resolve().parents[1] / "areas/engineering/inputs/refs"
for key in ("left12", "right12", "work12", "badge12", "intro12", "show12", "plan12", "bin12"):
    nodes = bpy.data.materials["工训实拍 · " + key].node_tree.nodes
    assert nodes["Principled BSDF"].inputs["Emission Strength"].default_value == 0
    card, = [n.image for n in nodes if n.type == "TEX_IMAGE" and n.image]
    assert card.packed_file and card.packed_file.data == (refs / (key + ".jpg")).read_bytes(), key

# Cast through the front face in glyph-local metres. The old photo masks lost
# the top stroke of 厚 and the left radical of 博, despite a correct bounding box.
for char in "求实创新厚德博学":
    glyph = scene.objects[f"{char} · 立体字 {char}"]
    assert glyph.users_collection[0].name.startswith("141 |")
    assert abs(glyph.dimensions.z - .033) < .0002
    assert glyph.active_material.name == "工训 · 蓝字烤漆"
    if char in "厚博":
        mesh = glyph.data
        shape = BVHTree.FromPolygons([v.co for v in mesh.vertices], [f.vertices[:] for f in mesh.polygons])
        samples = [(0,.153), (-.116,.093)] if char=="厚" else [(-.115,.104),(-.114,-.091)]
        for x, y in samples:
            point = shape.ray_cast(Vector((x, y, .05)), Vector((0, 0, -1)), .055)[0]
            assert point is not None and point.z > .014, (char, x, y)
print("ENGINEERING SIGNAGE VERIFIED: 8 printed maps and 8 dimensional letters")
assert len([o for o in scene.objects if o.name.startswith("工训 · 西侧校道行道树")])==7
assert len([o for o in scene.objects if o.name.startswith("工训南门 · 通道针叶树")])==3
print("ENGINEERING VERIFIED: 40 treads, landings, upper corridor, open shop doors, packed maps and roadside trees")
