"""Check the assembled Weixue crowns and the four whitewashed street trees."""
from collections import defaultdict
from pathlib import Path
import sys

import bpy
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"demo"))
from cameras import WORLD

scene = bpy.context.scene
frame = WORLD.inverted()
parts = defaultdict(list)
for ob in scene.objects:
    if "为学树号" in ob:
        parts[ob["为学树号"]].append(ob)
assert len(parts) == 152
assert sum(len(group)==2 for group in parts.values()) == 52


def coordinates(ob):
    xyz = np.empty((len(ob.data.vertices),3),'f')
    ob.data.vertices.foreach_get('co',xyz.ravel())
    xf = frame @ ob.matrix_world
    return xyz @ np.asarray(xf.to_3x3()).T + np.asarray(xf.translation)


for number, group in parts.items():
    root, = [ob for ob in group if ob["树体部位"] in ("主干与偏梢","主干与外枝","整株")]
    base = np.asarray((frame @ root.matrix_world).translation)
    for ob in group:
        mesh = ob.data
        assert mesh.users==1 and ob["树群依据"] and "若水树号" not in ob
        assert len(mesh.uv_layers.active.data)==len(mesh.loops)>0
        assert [m.get('rs_phenology') for m in list(mesh.materials)[1:]] == [ob["冠形"]+k for k in "01"]
        xyz = coordinates(ob)-base
        assert np.isfinite(xyz).all()
        assert -.19 < xyz[:,2].min() < 0 if ob == root else xyz[:,2].min()>.65, ob.name
        if ob != root:
            # Each secondary bough must begin on the same scaffold.
            assert np.linalg.norm(xyz[:8,:2].mean(axis=0)) < 2., ob.name

    if number == 22:
        assert len(group) == 3 and np.linalg.norm(base-[53.3,54.9,.235])<.002
        xyz = np.vstack([coordinates(ob)-base for ob in group])
        lateral = xyz[:,:2] @ np.array((.885,-.466))
        assert 10.7 < xyz[:,2].max() < 11.1
        assert 8.4 < np.ptp(lateral) < 10.6
        assert 1.1 < lateral[xyz[:,2].argmax()] < 1.4
        # Dense twig geometry can still be visually sparse. Check how far
        # the bare ribs reach in the entrance view and keep the tip tapered.
        ribs = (xyz[:,2]>9.3) & (xyz[:,2]<10.05)
        assert 1.05 < np.ptp(lateral[ribs]) < 2.
        assert np.ptp(lateral[xyz[:,2]>10.65]) < .7

for name, pairs in (
    ("求是路 · 人文河海树干刷白及路边长椅",((144,1.17),(160,1.17))),
    ("若水广场 · 南北沿街树池与步道接头",((146,1.229),(161,1.335))),
):
    obj = scene.objects[name]
    slot = obj.data.materials.find("水池边 · 树干刷白")
    indices = {k for f in obj.data.polygons if f.material_index==slot for k in f.vertices}
    coords = coordinates(obj)[list(indices)]
    for number,top in pairs:
        tree, = parts[number]
        base = np.asarray((frame @ tree.matrix_world).translation)
        coat = coords[np.linalg.norm(coords[:,:2]-base[:2],axis=1)<1.4]
        assert abs(coat[:,2].max()-top)<.003
        bark = coordinates(tree)
        bark = bark[bark[:,2]<top+.02]
        for v in coat[coat[:,2]<top-.01]:
            gap = np.linalg.norm(bark-v,axis=1).min()
            assert .0035 < gap < .0045, (number,gap)
print("WEIXUE TREES VERIFIED",len(parts),"roots, 52 secondary crowns, four bark coatings")
