"""Check the finished grove from Blender in the assembled campus."""
from collections import Counter
from pathlib import Path
import sys
import bpy
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"demo"))
from cameras import WORLD

scene = bpy.context.scene
frame = WORLD.inverted()
trees = [o for o in scene.objects if "醉花樱树位" in o]
roots = {o["醉花樱树位"]:o for o in trees}
assert len(trees)==len(roots)==133 and set(roots)==set(range(1,134))
assert all(o.data.users==1 and o["影像索引"] for o in trees)
assert Counter(roots[i]["树形记录"] for i in range(1,55)) == dict(W=32,H=12,L=5,D=4,E=1)


def coords(obj):
    verts = np.empty((len(obj.data.vertices),3),'f')
    obj.data.vertices.foreach_get("co",verts.ravel())
    m = np.asarray(frame @ obj.matrix_basis)
    return verts @ m[:3,:3].T + m[:3,3]


paving = np.concatenate([coords(scene.objects["醉花樱 · "+name]) for name in
    ("四向汀步与草缝","绕花坛的环形砖路","逐砖铺设的外围园路与两处入口")])
gaps = []
for n,ob in roots.items():
    origin = np.asarray((frame @ ob.matrix_basis).translation)
    verts = coords(ob)
    foot = verts[verts[:,2]<.19]
    assert len(foot)>8 and foot[:,2].min()<0 and abs(origin[2]-.08)<.001,ob.name
    reach = np.linalg.norm(foot[:,:2]-origin[:2],axis=1).max()
    gap = np.linalg.norm(paving[:,:2]-origin[:2],axis=1).min()-reach
    gaps.append((float(gap),n))
    assert gap>.05,(ob.name,gap)
    assert all(m.get("rs_phenology") for m in list(ob.data.materials)[1:3]),ob.name
    if n in (28,30,31):
        assert ob["护带依据"] and len(ob.data.materials)==4
        assert sum(f.material_index==3 for f in ob.data.polygons)>450
sprays = [o for o in scene.objects if "花枝树位" in o]
assert len(sprays)==54
assert {o["花枝树位"] for o in sprays}=={n for n,t in roots.items() if t["树形记录"] in "WH"}
for o in sprays:
    tree = roots[o["花枝树位"]]
    assert np.allclose(np.asarray(o.matrix_basis),np.asarray(tree.matrix_basis)),o.name
    assert o["HHUC_grove"].startswith("White" if tree["树形记录"]=="W" else "Pink")
    assert o.data.users==1 and o["花朵数"]>0
    species = "早樱" if tree["树形记录"]=="W" else "海棠"
    counts = [bpy.data.objects[f"{species} · 花枝 {i:02d}盛花"]["花朵"]
              for i in range(8 if species=="早樱" else 5)]
    assert o["花朵数"] == sum(counts[k.value] for k in o.data.attributes["index13"].data)
    assert (coords(o)[:,2]>.5).all(),o.name
waves = [o for o in scene.objects if o.get("HHUC_grove")]
assert len(waves)==57
controller = scene.objects["HHUC · 环境控制"]
original = controller["季节"]
try:
    for season,expected in ((.06,{"White","WhiteLate","Violets"}),(.12,{"White","WhiteLate",
                            "Pink","PinkLate","Litter","Violets"}),(.17,{"WhiteLate","Pink",
                            "PinkLate","Litter","Violets"}),(1.,set()),(2.38,set()),(3.,set())):
        controller["季节"] = season
        controller.update_tag()
        bpy.context.view_layer.update()
        for obj in waves:
            assert obj.hide_render==obj.hide_viewport==(obj["HHUC_grove"] not in expected),(obj.name,season)
        for mat in {m for o in trees for m in list(o.data.materials)[1:3]}:
            alpha, = [n.inputs[1].default_value for n in mat.node_tree.nodes if n.type=='MATH']
            kind = mat["rs_phenology"][0]
            if season in (1.,3.):
                assert alpha==float(kind in 'EC' or season==1.),(season,mat.name,alpha)
            if kind=="B" and season==.12:
                assert alpha<.255,(mat.name,alpha)
            if season==.06 and kind=="J":
                assert alpha==0
finally:
    controller["季节"] = original
    controller.update_tag()
    bpy.context.view_layer.update()
print("GROVE VERIFIED",len(trees),"trees",len(waves),"seasonal meshes, min paving gap",min(gaps),flush=True)
