"""Run on the assembled Blender scene. Check geometry and the season control."""
import bpy
import numpy as np
from collections import Counter
from mathutils import Vector

scene = bpy.context.scene
trees = [o for o in scene.objects if "若水树号" in o]
assert len(trees) == len({o["若水树号"] for o in trees}) == 128
assert len({o.data for o in trees}) == len(trees)
profiles = Counter()
deps = bpy.context.evaluated_depsgraph_get()
paths = [(obj.evaluated_get(deps), obj.matrix_world.inverted()) for obj in
         (scene.objects["红砖园路 · 竹林与多处分岔"], scene.objects["卵石园路 · 绕树环道"])]


def paved(x, y):
    for obj, inv in paths:
        start = inv @ Vector((x,y,1.0))
        down = inv.to_3x3() @ Vector((0,0,-1))
        ok, pt, _, idx = obj.ray_cast(start, down)
        if ok and (obj.matrix_world @ pt).z > .01:
            material = obj.data.materials[obj.data.polygons[idx].material_index]
            if material and material.name.startswith("若水园路 · "):
                return True
    return False


for tree in trees:
    mesh = tree.data
    assert mesh.users == 1 and len(mesh.uv_layers) and len(mesh.polygons)>5000
    xyz = np.empty(len(mesh.vertices)*3, 'f')
    mesh.vertices.foreach_get('co',xyz)
    mat = np.array(tree.matrix_world)
    coords = xyz.reshape(-1,3) @ mat[:3,:3].T + mat[:3,3]
    assert np.isfinite(coords).all()
    assert coords[:,2].min() < .001, tree.name
    assert 4 < np.ptp(coords[:,2]) < 26, (tree.name,np.ptp(coords[:,2]))
    assert not paved(*mat[:2,3]), (tree.name, 'root on paving')
    # Keep the central strip clear even when the foliage reaches over the kerb.
    low = coords[(coords[:,2]>.18) & (coords[:,2]<2.30)]
    for x,y,z in low:
        if paved(x,y):
            assert not all(paved(x+dx,y+dy) for dx,dy in
                           ((.35,0),(-.35,0),(0,.35),(0,-.35))), (tree.name,x,y,z)
    kind = tree['冠形']
    profiles[kind] += 1
    assert len(mesh.materials) == (5 if kind in "KL" else 3)
    for i,m in enumerate(mesh.materials[1:]):
        assert m["rs_phenology"] == kind+str(i)
        assert all(v.targets[0].data_path == '["季节"]' for driver in m.node_tree.animation_data.drivers
                   for v in driver.driver.variables)
patches = [o for o in scene.objects if '花茎数' in o and o.name.startswith("若水")]
assert len(patches) == 5
flowers = {m for obj in patches for m in obj.data.materials}
assert len(flowers) == 35
for obj in patches:
    assert obj["影像索引"] and obj["花茎数"] > 12
    co = np.empty((len(obj.data.vertices), 3), 'f')
    obj.data.vertices.foreach_get('co', co.ravel())
    assert np.isfinite(co).all()
    assert -.01 < co[:, 2].min() < -.002
    assert .05 < co[:, 2].max() < (.52 if obj.name.startswith("若水树池") else .17)
    roots = np.unique(co[co[:, 2] < -.002], axis=0)
    for root in roots:
        x, y, _ = obj.matrix_world @ Vector(root)
        assert not paved(x, y), (obj.name, x, y)

show = {0.: 'VHGB', 1.: 'TGB', 1.7: 'PGB', 2.1: 'APGB', 2.4: 'AGB', 3.: 'B', 4.: 'VHGB'}
ctrl = scene.objects['HHUC · 环境控制']
original = ctrl["季节"]
try:
    for value in (1.,1.7,2.1,2.4,3.,4.,0.):
        ctrl["季节"] = value
        ctrl.update_tag()
        bpy.context.view_layer.update()
        for m in flowers:
            alpha = m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value
            assert (alpha > .255) == (m['rs_meadow'][0] in show[value]), (m.name, value, alpha)
        for mat in {m for o in trees for m in o.data.materials[1:]}:
            kind,phase=mat["rs_phenology"]
            opacity, = [n.inputs[1].default_value for n in mat.node_tree.nodes if n.type=='MATH']
            assert 0 <= opacity <= 1
            if value in (1.,3.):
                assert opacity == float(phase in "01" and (value==1. or kind in "EC")), (kind,phase,value,opacity)
            if value in (0.,4.) and phase in '01' and kind not in 'EC':
                assert abs(opacity-(.20+.42*int(phase))) < .001, (kind,phase,value,opacity)
            if phase=='2' and value==1.7 or phase=='3' and value==2.1:
                assert opacity>.95
            if phase in '01' and value==2.4:
                tint, = [n for n in mat.node_tree.nodes if n.type=='MIX_RGB' and n.blend_type=='MIX']
                expected = min(1., ((.25 if kind in 'KL' else .43 if kind=='M' else .54)-.13*int(phase))*2.65)
                assert abs(tint.inputs[0].default_value-expected) < .001, (kind, phase, tint.inputs[0].default_value)
finally:
    ctrl["季节"] = original
    ctrl.update_tag()
    bpy.context.view_layer.update()
print("SQUARE TREES VERIFIED",len(trees),profiles,flush=True)
print("SQUARE MEADOW VERIFIED", len(patches), len(flowers), flush=True)
