"""Inspect registered tree wells and spring plant drivers on the assembled campus."""
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"demo"))
from cameras import WORLD

scene=bpy.context.scene
local=WORLD.inverted()
plants=[o for o in scene.objects if '花木部位' in o]
street=[o for o in scene.objects if '求是树位' in o and o.get('求是部位')!='上部枝组']
tags={o['求是树位']:o for o in street}
assert len(street)==len(tags)==27
assert all(o.data.users==1 and o["树群依据"] for o in street)
assert len(plants)==88
assert all(o.data.users==1 and o["植被依据"] for o in plants)


def xyz(ob):
    v=np.empty((len(ob.data.vertices),3),'f')
    ob.data.vertices.foreach_get("co",v.ravel())
    m=np.asarray(local @ ob.matrix_world)
    return v @ m[:3,:3].T+m[:3,3]


last=63.
for i in range(1,7):
    ob=tags["Q%02d"%i]
    x,y,z=local @ ob.matrix_world.translation
    assert 67.6<x<68.2 and 4.2<last-y<7.1
    last=y
    assert ob["冠形"]=="Q"
    v=xyz(ob)
    assert np.min(v[:,2])<z and np.min(v[v[:,2]<2.2,0])>66.7
    if i in (3,4):
        for mat in ("水池边 · 树干刷白","校道 · 林下腐殖土","校道 · 麦冬 0"):
            assert ob.data.materials.find(mat)>=0

walk=scene.objects["若水广场 · 南北沿街树池与步道接头"]
end=walk["求是路铺地北端"]
xf=local @ walk.matrix_world
back=xf.inverted()
for y in np.linspace(38.,end-.01,260):
    for x in (66.63,68.73,69.1,69.54):
        hit,pt,_,_=walk.ray_cast(back @ Vector((x,y,.4)),back.to_3x3() @ Vector((0,0,-1)))
        assert hit and .148<(xf @ pt).z<.167,(x,y,hit,(xf @ pt).z)
for ob in scene.objects:
    if ob.type=='MESH' and ob.data.name.startswith("求是路 · 绿篱退界"):
        assert xyz(ob)[:,0].min()>70.96

flowers=set()
for ob in plants:
    label=ob["花木部位"]
    flowers.update(ob.data.materials)
    v=xyz(ob)
    assert np.isfinite(v).all()
    # A quad with a repeated corner can still have positive area in Blender
    # but loses an edge on export to Unreal.
    m=ob.data
    corners=np.empty(len(m.loops),'i')
    counts=np.empty(len(m.polygons),'i')
    m.loops.foreach_get("vertex_index",corners)
    m.polygons.foreach_get("loop_total",counts)
    for size in np.unique(counts):
        starts=(np.cumsum(counts)-counts)[counts==size]
        indices=corners[starts[:,None]+np.arange(size)]
        assert (np.diff(np.sort(indices,axis=1),axis=1)>0).all(),label
    if label=="紫藤 蓝面连廊":
        assert v[:,2].min()<0 and 5.7<v[:,2].max()<6.9
        assert v[:,0].min()>-20.40 and v[:,0].max()<-16.4
        assert v[:,1].min()>-8.8 and v[:,1].max()<-3.5
        assert ob["花序或花朵数"]>=250
    elif label.startswith("紫藤"):
        assert v[:,2].min()>1.9 and v[:,2].max()<5.35, (label,v[:,2].min(),v[:,2].max())
        if label.startswith(("紫藤 架顶","紫藤 垂缘")):
            assert ob["花序或花朵数"]>=24
            assert v[:,2].max()>3.55
    if label.startswith("梅花"):
        assert v[:,2].min()<0 and v[:,2].max()>2.5
        assert ob["花序或花朵数"]>1000
    if label.startswith("红梢"):
        assert v[:,2].max()<1.4
assert sum(o["花木部位"].startswith("梅花") for o in plants)==7
vines=[o for o in plants if o["花木部位"].startswith("紫藤")]
assert len(vines)==77
assert sum(o["花木部位"]=="紫藤 蓝面连廊" for o in vines)==1
assert sum(o["花序或花朵数"] for o in vines if o["花木部位"]!="紫藤 蓝面连廊")>=2100
assert sum(o["花木部位"].startswith("红梢") for o in plants)==4
assert len([m for m in flowers if m["rs_meadow"][0]!='B'])==29
ctrl=scene.objects["HHUC · 环境控制"]
original=ctrl["季节"]
try:
    for value,visible in ((3.82,"R"),(.17,"WFS"),(.42,"FSI"),(1.,"F"),(3.,"")):
        ctrl["季节"]=value
        ctrl.update_tag()
        bpy.context.view_layer.update()
        for m in flowers:
            role=m["rs_meadow"][0]
            alpha=m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value
            assert (alpha>.255)==(role in visible+"B"),(m.name,value,alpha)
finally:
    ctrl["季节"]=original
    ctrl.update_tag()
    bpy.context.view_layer.update()
print("QIUSHI VERIFIED",len(street),"roots and",len(plants),"flowering plant sections")
