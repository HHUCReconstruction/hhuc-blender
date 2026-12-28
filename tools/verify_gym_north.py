"""Validate the three reconstructed exteriors in a saved campus file.
Run with Blender -b build/HHUC.blend -P tools/verify_gym_north.py.
"""
import sys
from math import pi
from pathlib import Path

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD, pose


def verify():
    scene = bpy.context.scene
    obs = scene.objects
    gym = WORLD @ pose(-183.05, 9.8, pi)
    graph = bpy.context.evaluated_depsgraph_get()
    for i, char in enumerate("文体馆"):
        ob = obs["文体馆 · 立体字 " + char]
        assert ob["字面"] == "文體館"[i]
        assert ob["内外轮廓数"] == (3, 12, 4)[i]
        xf = gym.inverted() @ ob.matrix_world
        pts = [xf @ v.co for v in ob.data.vertices]
        lo, hi = (list(map(fn, zip(*pts))) for fn in (min, max))
        assert abs((hi[0]+lo[0])/2 - (i-1)*7.26) < .001
        assert .14 < hi[1]-lo[1] < .155 and 3.2 < hi[2]-lo[2] < 3.7
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bad = sum(not e.is_manifold for e in bm.edges)
        bm.free()
        assert not bad, (char, bad)
    def probe(xf, p, v, length):
        hit, loc, _, _, obj, _ = scene.ray_cast(
            graph, xf @ Vector(p), xf.to_3x3() @ Vector(v), distance=length)
        return (obj.name, xf.inverted() @ loc) if hit else None
    for y in (-3.89, -3.16, -2.58):
        for z in (.39, 1.62, 2.02):
            block = probe(gym, (-17.78, y, z), (1, 0, 0), 35.56)
            assert block is None, (y, z, block)
    assert sum(k.name.startswith("文体馆架空层 · 顶灯组") for k in obs)==5
    for level in (0,1):
        for i in range(18):
            y = -19.46+level*7.198+i*.322+.191
            expected = .048+level*3.15+(i+1)*.175
            for x in (-6.27,6.27):
                name, loc = probe(gym,(x,y,expected+.48),(0,0,-1),.7)
                assert name.startswith("文体馆 · ") and abs(loc.z-expected)<.004, (name,loc,expected)
    assert sum(o.name.startswith(("中轴 · 流水叠石","中轴水景 · 填缝碎石")) for o in obs)==354
    east = obs["北门东侧 · 四列机架与门厅"]
    west = obs["北门西侧 · 屋面格架与长条窗"]
    assert west["屋顶净格数"]==7 and west["建筑"]!=east["建筑"]
    for x, y, base in ((71.822,229.291,.686),(45.933,232.236,.541)):
        for dx in (-1,0,1):
            assert probe(WORLD,(x+dx,y-3.44,base+1.12),(0,1,0),3.21) is None
    # Mid-pane samples are recessed behind the exposed face by at least 8 cm.
    for x,y,z in ((69.48,229.291,5.98),(79.63,228.598,8.67),(49.939,232.236,1.98)):
        name, loc = probe(WORLD,(x,y-.39,z),(0,1,0),.926)
        assert .078 < loc.y-y < .19,(x,y,z,name,loc)
    print("GYM NORTH VERIFIED", "3 closed letters / 72 treads / 9 clear sightlines / 2 entry bays")


if __name__ == "__main__":
    verify()
