"""Check the finished Xuehai carriageway against other meshes, in metres."""
from pathlib import Path
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD

scene = bpy.context.scene
lane = scene.objects["学海路 · 卓越楼至北二门水泥板路"]
paint = scene.objects["学海路 · 行道树白灰与林缘落叶"]
cross = scene.objects["两条校道 · 路面与缩缝"]
apron = scene.objects["北二门 · 接坡、过街白线与监控杆"]
data = np.array(lane["路幅控制点"]).reshape(-1, 4)
assert len(paint["行道树"]) >= 50
assert np.all(np.diff(data[:,0]) > 0)
assert data[4,2]-data[4,1] >= 6.8
assert data[-1,0] > 238 and data[0,0] < -7
assert np.all(data[2:-3,2]-data[2:-3,1] > 6.48)


def edge(y, col):
    return np.interp(y,data[:,0],data[:,col])


def samples():
    y = np.arange(-7.83,244.18,.159)
    l,r = edge(y,1),edge(y,2)
    for i in range(17):
        yield np.stack((l+.21+(r-l-.42)*i/16,y),axis=-1)


def audit():
    # Test downward from above head height, so a passing ray cannot silently
    # accept grass, a raised wall, or a tree crown as its only ground hit.
    pts = np.vstack(list(samples()))
    xs,ys = pts.T
    zmax = np.full(len(pts),-100.)
    winner = np.full(len(pts),-1)
    obs = []
    wood = {}
    contacts = []
    inv = WORLD.inverted()
    for ob in scene.objects:
        if ob.type!="MESH" or ob.hide_render or not len(ob.data.polygons):
            continue
        xf = inv @ ob.matrix_world
        bb = np.array([xf @ Vector(p) for p in ob.bound_box])
        lo,hi = bb.min(0),bb.max(0)
        if (hi[0]<300 or lo[0]>312 or hi[1]<-8 or lo[1]>244.25 or
                lo[2]>2.40 or hi[2]<.08):
            continue
        # Test the entire lower part of shared vegetation, including root
        # flares and branches, without rebuilding the BVH of each crown.
        if ob.data.users>3 and hi[2]>.25:
            key = ob.data.as_pointer()
            if key not in wood:
                xyz = np.empty(len(ob.data.vertices)*3,'f')
                ob.data.vertices.foreach_get('co',xyz)
                wood[key] = xyz.reshape(-1,3)
            xyz = wood[key]
            m = np.array(xf.to_3x3(),'f')
            height = (xyz*m[2]).sum(axis=1)+xf.translation.z if abs(m[2,0])+abs(m[2,1])>.00001 else xyz[:,2]*m[2,2]+xf.translation.z
            part = xyz[(height>.198)&(height<2.40)] @ m.T+np.array(xf.translation)
            x,y,z = part.T
            inside = (y>-7.93)&(y<244.24)&(x>edge(y,1)+.10)&(x<edge(y,2)-.10)
            if inside.any():
                contacts.append((ob.name,len(part[inside]),part[inside].mean(0).round(3).tolist()))
            continue
        if ob.name=="水园 · 小径两侧麦冬和草尖":
            continue
        local = xf.inverted_safe()
        ray = local.to_3x3() @ Vector((0,0,-1))
        selection = np.flatnonzero((xs>=lo[0])&(xs<=hi[0])&(ys>=lo[1])&(ys<=hi[1]))
        if not len(selection):
            continue
        for j in selection:
            x,y = pts[j]
            ok,v,n,idx = ob.ray_cast(local @ Vector((x,y,2.4)),ray,distance=3.)
            if not ok:
                continue
            z = (xf @ v).z
            if z>zmax[j]:
                winner[j],zmax[j] = len(obs),z
        obs.append(ob.name)
    valid = {lane.name,paint.name,cross.name,apron.name,"校道 · 路缘与板缝间的落叶","学海路 · 侧石、井盖、减速带与灯杆"}
    problems = {}
    for j,idx in enumerate(winner):
        name = obs[idx] if idx>=0 else "missing"
        if name not in valid or not .098<zmax[j]<.205:
            problems.setdefault(name,[]).append(j)
    for k,indices in problems.items():
        print("INTRUSION",k,len(indices),np.round(pts[indices].min(0),3),np.round(pts[indices].max(0),3),
              np.round(zmax[indices].max(),3),flush=True)
    print("LOW CONTACTS",contacts,flush=True)
    # Independently check the path across the rear junction to Zhuoyue.
    rear = scene.objects["厚德楼 · 两侧道路、园路斜线与花池"]
    for y in (-6.3,-4.28,-2.1):
        for x in np.arange(306.,382.,.171):
            heights = []
            for ob in (lane,rear):
                local = ob.matrix_world.inverted() @ WORLD
                ok,v,_,_ = ob.ray_cast(local @ Vector((x,y,1)),Vector((0,0,-1)))
                if ok:
                    heights.append((local.inverted()@v).z)
            assert heights and .015<max(heights)<.18,(x,y,heights)
    scatter = scene.objects["水园 · 小径两侧麦冬和草尖"]
    xf = inv @ scatter.matrix_world
    for v in scatter.data.vertices:
        x,y,z = xf @ v.co
        if 64<y<181:
            assert not edge(y,1)<x<edge(y,2),(x,y)
    assert not problems and not contacts
    print("XUEHAI VERIFIED",len(pts),"points along 17 lines plus Zhuoyue and plant checks",flush=True)


audit()
