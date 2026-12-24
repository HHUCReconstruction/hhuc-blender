"""Extract the library from the actual campus without changing the blend file.
Run with Blender in background mode. Coordinates and picking distances are metres.
"""
import base64
import gzip
import json
import re
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from cameras import WORLD

OUT = HERE.parents[1] / "build/library-web"
OUT.mkdir(exist_ok=True, parents=True)
INV = WORLD.inverted()
rng = np.random.default_rng(196204)
blob, objects = bytearray(), []
site = (-75, 108, 20, 219)
core = set("02 03 13 14 61 62 63 64 65 66 67 68 201 202 203 204 205 206 207 208 209".split())


def pack(array, dtype):
    blob.extend(bytes((-len(blob)) % 4))
    start = len(blob)
    blob.extend(np.ascontiguousarray(array, dtype=dtype).tobytes())
    return start


def part(kind, xyz, faces, col, uv=None):
    assert np.isfinite(xyz).all()
    return [kind, pack(xyz, '<f4'), len(xyz), pack(faces, '<u4'), faces.size,
            pack(col, 'u1'), pack(uv, '<f4') if uv is not None else -1]


def color(c):
    a = np.clip(np.array(c[:3]), 0, 1)
    return np.rint(255*np.where(a <= .0031308, 12.92*a, 1.055*a**(1/2.4)-.055)).astype('u1')


def finish(material):
    if not material:
        return "solid", [164, 159, 147]
    s = material.name
    rgb = color(material.diffuse_color)
    if s.startswith("校园影像 · "):
        return "print"+s[-2:], [255]*3
    if "夜间发光边缘" in s: return "bronze",[202,151,85]
    if s.startswith("梯间 · 校园影像"):return "print"+s.split()[-1].zfill(2),[255]*3
    if "防水卷材" in s:return "solid",rgb
    if "远窗微光" in s or re.search('玻璃[0-9]|阅览窗[0-9]',s):return "darkglass",rgb
    if re.search("清玻|玻璃|透明|窗玻|采光板|阅览窗|茶玻|透光",s) and not re.search("框|横档|封边|暗窗|不透|背衬|胶条|窗帘",s):
        if "烟灰" in s or "阅览窗" in s:
            return "tint", [69,87,96]
        if "采光" in s:
            return "skylight",[163,192,205]
        return "glass",[190,211,217]
    if "沥青" in s:
        return "road",[212,213,211]
    if re.search("草地|草坪|冷季草",s):
        return "grass",[148,172,110]
    if re.search("水磨石|方砖步道|防滑面层|广场拼方|灰色踏面|人行道|联锁砖",s):
        return ("paving" if re.search("步道|人行道|联锁砖",s) else "stone"),rgb
    if re.search("小面砖|象牙白釉|釉面横砖|白面砖|瓷砖|墙砖|白色面砖",s):
        return "tile",rgb
    if re.search("檐口蓝白|灯管|灯罩|射灯发光|格栅灯|读卡灯|通行提示|日光灯|灯芯|灯带|发光面",s):
        return "lamp",rgb
    if re.search("蜂蜜色|木皮|实木|木饰",s):
        return "oak",rgb
    if re.search("铜字|铜面|鎏金|金字|金属字|金箔|旧铜|亮铜|黄铜|铜壳",s):
        return "bronze",[192,139,65]
    if re.search("不锈钢|拉丝|铝合金|金属|镀锌|银灰|氧化铝|黑铝|铝框",s):
        return "metal",rgb
    if re.search("灌木|树叶|绿篱|盆栽叶|竹叶|绿叶|绿荫|灌丛|枝叶|小叶|叶丛|树冠|leaf|foliage|leaves|shrub|fern_",s,re.I):
        return "plant",rgb if rgb[1]>rgb[0] else [73,99,48]
    return "solid",rgb


def arrays(mesh):
    xyz=np.empty((len(mesh.vertices),3),'f')
    mesh.vertices.foreach_get("co",xyz.ravel())
    mesh.calc_loop_triangles()
    tri=np.empty((len(mesh.loop_triangles),3),np.int32)
    mesh.loop_triangles.foreach_get("vertices",tri.ravel())
    ids=np.empty(len(tri),np.int32)
    mesh.loop_triangles.foreach_get("material_index",ids)
    return xyz,tri,ids


def reduce_trunk(pos,tri,divisions):
    # Snap fine twigs together, retaining the actual trunk and major branch axes.
    low=pos.min(0)
    grid=np.floor((pos-low)*(divisions/max(.001,np.ptp(pos,axis=0).max()))).astype('i8')
    keys=grid[:,0]+grid[:,1]*4096+grid[:,2]*(4096**2)
    _,mapid,counts=np.unique(keys,return_inverse=True,return_counts=True)
    mapid=mapid.reshape(-1)
    points=np.stack([np.bincount(mapid,weights=pos[:,j])/counts for j in range(3)],axis=1)
    mapped=mapid[tri]
    a,b,c=mapped.T
    mapped=mapped[(a!=b)&(a!=c)&(b!=c)]
    return points,mapped


def canopy(pos,tri,amount,branch=False):
    # Use the source foliage locations, with a cutout spray per sample.
    pick=rng.choice(len(tri),min(amount,len(tri)),replace=False)
    centers=pos[tri[pick]].mean(1)
    span=np.ptp(pos,axis=0)
    n=len(centers)
    h=span.max()
    scale=h*(.107 if branch else .20)*(rng.random((n,1))*.7+.7)
    theta=rng.uniform(0,2*np.pi,(n,1))
    f=rng.uniform(-.86,.86,(n,1))
    right=np.hstack((np.cos(theta),np.sin(theta),np.zeros_like(f)))*scale*.5
    up=np.hstack((-f*np.sin(theta),f*np.cos(theta),np.sqrt(1-f*f)))*scale*.51
    verts=np.stack([centers-right-up,centers+right-up,centers+right+up,centers-right+up],axis=1)
    faces=(np.arange(n)[:,None]*4+np.array([0,1,2,0,2,3])).reshape(-1,3)
    uv=np.tile([[0,0],[1,0],[1,1],[0,1]],(n,1))
    albedo=(.71+.28*(centers[:,2:3]-pos[:,2].min())/max(0.001,span[2]))*rng.uniform(.77,1.23,(n,1))
    cols=np.clip(albedo*[100,130,63],0,255).astype('u1').repeat(4,0)
    return part("leaves",verts.reshape(-1,3),faces,cols,uv)


def tree_parts(mesh,materials,big):
    pos,tri,mid=arrays(mesh)
    bark=np.array([bool(m and re.search('wood|trunk|branch|bark|树皮|树干|枝干|主干|树枝|刷白|树身',m.name,re.I)) for m in materials])
    parts=[]
    wood=bark[mid]
    if wood.any():
        tr=tri[wood]
        j,rev=np.unique(tr.ravel(),return_inverse=True)
        p,t=reduce_trunk(pos[j],rev.reshape(-1,3),51 if big else 14)
        if len(t):
            parts.append(part("bark",p,t,np.tile([100,85,68],(len(p),1))))
    if (~wood).any():
        parts.append(canopy(pos,tri[~wood],900 if big else 120,big))
    return parts


def mesh_parts(mesh,mats,xf,group,name):
    pos,tri,mid=arrays(mesh)
    if not len(tri):return []
    actual=np.asarray(xf,dtype='f')
    use=np.arange(len(tri))
    if group not in core:
        p=pos@actual[:3,:3].T+actual[:3,3]
        if np.ptp(p,axis=0).max()>65:
            lo,hi=p[tri].min(1),p[tri].max(1)
            use=use[(lo[:,0]<112)&(hi[:,0]>-77)&(lo[:,1]<220)&(hi[:,1]>19)]
        if len(use)>20000 and re.search("落叶|麦冬|草尖|灌木|细砾|草甸|独立小叶|枝新叶",name):
            use=use[::max(2,len(use)//1600)]
    idx=tri[use]
    mat=mid[use]
    defs=[finish(m) for m in mats]
    if not defs:defs=[("solid",[160,156,147])]
    classes=np.array([kind for kind,c in defs])
    palette=np.asarray([c for kind,c in defs],dtype='u1')
    result=[]
    for kind in set(classes[mat]):
        mask=classes[mat]==kind
        if kind.startswith("print"):
            loops=np.empty((len(tri),3),np.int32)
            mesh.loop_triangles.foreach_get("loops",loops.ravel())
            coords=np.empty((len(mesh.loops),2),'f')
            mesh.uv_layers.active.data.foreach_get("uv",coords.ravel())
            uv=coords[loops[use[mask]].ravel()]
            v=idx[mask].ravel()
            result.append(part(kind,pos[v],np.arange(len(v)),np.full((len(v),3),255),uv))
        else:
            # Keep material boundaries at corners and sharp edges.
            keys=idx[mask].astype('i8')+mat[mask,None].astype('i8')*len(pos)
            unique,reverse=np.unique(keys.ravel(),return_inverse=True)
            vertices=pos[unique%len(pos)]
            col=palette[unique//len(pos)]
            result.append(part(kind,vertices,reverse,col))
    return result


groups={}
graph=bpy.context.evaluated_depsgraph_get()
for ob in bpy.context.scene.objects:
    if ob.type not in ("MESH","CURVE","FONT") or ob.hide_render:
        continue
    g=ob.users_collection[0].name.split(" ")[0]
    xf=INV@ob.matrix_world
    bounds=[xf@Vector(c) for c in ob.bound_box]
    low,high=[list(map(f,zip(*bounds))) for f in (min,max)]
    if low[0]>site[1] or high[0]<site[0] or low[1]>site[3] or high[1]<site[2]:
        continue
    name=ob.name
    outside=low[0]>85 or high[0]<-62 or low[1]>147 or high[1]<48
    if outside and (high[2]-low[2] < 4 or high[1]<31 and high[2]<8):
        continue
    if g not in core and (ob.type!="MESH" or g in ("74","75","76","77","78","161","165","168")):
        continue
    if any(t in name for t in ("草甸","草尖","麦冬","草花","grass_medium","fern_02","落叶与枯梗")):continue
    mats=[slot.material for slot in ob.material_slots]
    kind="building" if g in core else "site"
    size=high[2]-low[2]
    big=ob.type=="MESH" and len(ob.data.polygons)>180000 and size>2.0
    plant=big or bool(re.search("绿篱|灌木|shrub_|矮篱|树丛|乔木|枝干|竹枝|盆栽|树冠|树群|常绿树|枝叶",name))
    small=plant and ob.type=="MESH" and len(ob.data.polygons)>1300 and not big and size>0.2 and not re.search("入口竹枝|枝干|盆栽|树干",name)
    if plant:
        kind="plant"
        x,y=xf.translation.xy
        if big and not (-62<x<92 and 37<y<186):
            continue
        if small and not (-56<x<80 and 53<y<143):
            continue
    if g in ("203","204","205") and "楼板" not in name:
        kind="furniture"
    if g in ("13","14"):
        kind="letters"
    if g=="202" or "斜切蓝灰采光顶" in name:kind="skylight"
    if ob.type=="MESH" and len(ob.data.polygons)>65000 and g not in core and not (big or small) and size>1.5:continue
    # Share repeated bookcases, seats and trees. Do not merge distinct transforms.
    key=(ob.data.name,tuple(m.name if m else "" for m in mats),kind)
    if key not in groups:
        if big or small:
            segments=tree_parts(ob.data,mats,big)
        elif ob.type=="MESH":
            segments=mesh_parts(ob.data,mats,xf,g,name)
        else:
            actual=ob.evaluated_get(graph)
            try:
                segments=mesh_parts(actual.to_mesh(),mats,xf,g,name)
            finally:actual.to_mesh_clear()
        if not segments:continue
        item=dict(parts=segments,kind=kind,items=[],group=g)
        groups[key]=item
        objects.append(item)
    groups[key]["items"].append([name,[round(float(x),7) for row in xf for x in row]])
    if len(groups[key]["items"])==1 and (big or small):
        print('VEG',name,[(p[0],p[4]//3) for p in segments],flush=True)

assert any('信箱' in o[0] for a in objects for o in a["items"])
assert any('退廊' in o[0] for a in objects for o in a["items"])
assert len({p[0] for a in objects for p in a["parts"] if p[0].startswith("print")})==24
count=sum(len(a["items"]) for a in objects)
triangles=sum(len(a["items"])*sum(p[4]//3 for p in a["parts"]) for a in objects)
data=gzip.compress(bytes(blob),compresslevel=4,mtime=0)
meta=dict(objects=objects,count=count,triangles=triangles)
with (OUT/"geometry.js").open("w",encoding="utf8",newline="\n") as f:
    f.write("window.HHUC_MODEL="+json.dumps(meta,ensure_ascii=False,separators=(',',':'))+";\n")
    f.write("window.HHUC_DATA='"+base64.b64encode(data).decode()+"';\n")
print("LIBRARY WEB",count,triangles,len(blob),len(data),flush=True)
