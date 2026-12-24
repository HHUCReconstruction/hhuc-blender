"""Validate source placements and FBX coordinates independently of Unreal."""
import json
from math import cos, sin, tau
from mathutils.bvhtree import BVHTree
import os
from pathlib import Path
import numpy as np
from io_scene_fbx import parse_fbx

root = Path(os.environ["HHUC_EXCHANGE"])
data = json.loads((root/"library.json").read_text(encoding="utf8"))
records = data['meshes']
materials = data['materials']
lights = data['lights']
assert data['units']=='m' and data['fbx_units']=='cm' and data['axes']=='RH_Z_UP'
assert len({l['name'] for l in lights})==len(lights)==131
assert sum(l['name'].startswith('窗内 · 格栅灯组') for l in lights)==18
assert not any(m['name'].startswith('阅览 · 远窗微光') for m in materials.values())
assert all(0<=l["watts"]["day"]<=l["watts"]["night"] for l in lights)
assert len(set(l['circuit'] for l in lights))==6
profiles=np.asarray(data['profiles'])
assert profiles.ndim==3 and profiles.shape[1:]==(3,3) and len(profiles)>20
lengths=profiles[:,1]-profiles[:,0]
assert np.isfinite(profiles).all() and np.min(np.linalg.norm(lengths,axis=1))>.01
assert np.allclose(np.linalg.norm(profiles[:,2],axis=1),1,atol=.0001)
assert np.max(np.abs(np.sum(lengths*profiles[:,2],axis=1)))<.0001
assert any(s['name']=='馆外 | 檐口蓝白灯带' and s['emission']['night']>s['emission']['day']==0
           for s in materials.values())
facades=[s for s in materials.values() if s['name'].startswith('图书馆 · 瓷砖')]
assert len(facades)>=3 and all(set(s['textures'])=={'D','N','R'} for s in facades)
assert len({s['textures']['D'] for s in materials.values() if s['kind']=='print'})==24
assert len([s for s in materials.values() if s['kind']=='glass'])==4
assert all((root/'Textures'/f).stat().st_size>1024 for s in materials.values() for f in s['textures'].values())
assert all(set(s['textures'])=={'D','N','R'} for s in materials.values() if s['name']=='路面 | 沥青')
for road in ('路面 | 沥青','广场西路 · 补面沥青'):
    surface,=[s for s in materials.values() if s['name']==road]
    assert all('asphalt_02_' in surface['textures'][k] for k in 'DNR')
# Check the actual triangulated FBX in metres, after cropping and unit
# conversion. The four outlying covers in the campus build are off-map here.
inlets = {
    "路口 · 停车线、树池与石材侧石": (.058, [(x,73.33,.329,0) for x in (30.55,52.96)]),
    "转角圆弧路缘和东侧人行道": (.145, [(56.50,97.92,.282,0)] +
        [(x,y,r,d) for y in (103.64,116.30) for x,r,d in ((56.88,.365,0),(57.934,.2885,.356))]),
    "活动中心 · 林荫路、门前网格线与长廊下的排水井": (.102, [(x,178.725,.32,0) for x in (3.671,-16.31,-30.576)]),
}
def check_inlets(name, vertices, geometry, transform):
    height, covers = inlets[name]
    coord = (vertices * .01) @ transform[:3,:3].T + transform[:3,3]
    raw = next(el for el in geometry.elems if el.id == b'PolygonVertexIndex').props[0]
    idx = np.array(raw).reshape(-1,3)
    assert (idx[:,2]<0).all()
    idx[:,2] = ~idx[:,2]
    tree = BVHTree.FromPolygons(coord.tolist(),idx.tolist(),all_triangles=True)
    for x,y,r,d in covers:
        for i in range(24):
            u,v = cos(tau*i/24),sin(tau*i/24)
            if d:
                m = max(abs(u),abs(v))
                u,v = u/m,v/m
            for offset in (.018,-.015,-.032,-.07):
                start = (x+(r+offset)*u, y+((d or r)+offset)*v, height+.06)
                hit = tree.ray_cast(start,(0,0,-1),.07)[0]
                assert hit is not None, (name,start)
                diff = (hit.z-height)*1000
                assert -4.1 < diff < .08, (name,start,diff)
                if offset==-.032:
                    assert diff < -3.3, (name,"missing seam",start,diff)
    return len(covers)


verified_covers=0
names=set()
triangles=0
for key,spec in records.items():
    path=root/'Meshes'/(key+'.fbx')
    doc,version=parse_fbx.parse(str(path))
    children=next(el for el in doc.elems if el.id==b'Objects').elems
    geo,=[el for el in children if el.id==b'Geometry']
    verts=np.asarray(next(el for el in geo.elems if el.id==b'Vertices').props[0]).reshape(-1,3)
    assert np.isfinite(verts).all()
    bounds=np.array([verts.min(axis=0),verts.max(axis=0)])*.01
    assert np.allclose(bounds,spec['bounds'],atol=.0001),key
    models=[el for el in children if el.id==b'Model']
    assert len(models)==1
    for n in models[0].elems:
        if n.id!=b'Properties70':
            continue
        for p in n.elems:
            if p.props[0]==b'Lcl Scaling':
                assert np.allclose(p.props[-3:],[1,1,1]),(key,p.props)
    slots={el.props[1].split(b'\0')[0].decode() for el in children if el.id==b'Material'}
    assert slots==set(spec['slots']) and slots<=materials.keys(),key
    for ob in spec['instances']:
        name=ob['name']
        if name in ('东阅览室 · 三开间和退台','东阅览室 · 北窗','后翼 · 圆角窗侧阅览室',
                    '后院 · 三列连续窗','塔楼 · 两列高窗向采光顶','塔楼 · 后院五列方窗',
                    '塔楼 · 背部上层窗','五层阅览室 · 八开间逐层出挑'):
            palette={materials[t]['name'] for t in spec['slots']}
            assert '馆内 | 烟灰窗玻璃' in palette and '黑色密封胶' not in palette,name
        assert name not in names
        names.add(name)
        m=np.asarray(ob['matrix'])
        if name in inlets:
            verified_covers += check_inlets(name,verts,geo,m)
        assert np.isfinite(m).all() and np.linalg.det(m[:3,:3])>0
        basis=m[:3,:3]/np.linalg.norm(m[:3,:3],axis=0)
        assert np.allclose(basis.T@basis,np.eye(3),atol=.0001),name
    triangles+=spec['triangles']
for label in ('基站塔 · 钢桁架','圆弧塔内双跑楼梯','信箱','斜切蓝灰采光顶','退廊','馆名 01','校训 01'):
    assert any(label in n for n in names),label
assert verified_covers==10
print('VERIFIED',verified_covers,'inset covers in the library exchange')
print('VERIFIED',len(records),'FBX',len(names),'instances',triangles,'source triangles',
      len(materials),'materials',len(lights),'lights',len(profiles),'trim segments')
