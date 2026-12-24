"""Bake hemispherical sky access on a half-metre grid for real-time ambient light."""
import base64
import gzip
import json
import math
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import numpy as np

OUT = Path(__file__).resolve().parents[2] / "build/library-web"
with (OUT/"geometry.js").open(encoding="utf8") as stream:
    groups=json.loads(stream.readline().split("=",1)[1].strip()[:-1])["objects"]
    data=gzip.decompress(base64.b64decode(stream.readline().split("'")[1]))
points, triangles=[],[]
count=0
for group in groups:
    if group["kind"] not in ("building","skylight","site"): continue
    for key,vo,n,io,k,co,uv in group["parts"]:
        if key not in ("solid","tile","stone","oak","darkglass","metal"): continue
        xyz=np.frombuffer(data,'<f4',n*3,vo).reshape(-1,3)
        idx=np.frombuffer(data,'<u4',k,io).reshape(-1,3)
        for _,matrix in group["items"]:
            t=np.array(matrix).reshape(4,4)
            p=xyz@t[:3,:3].T+t[:3,3]
            # Remove bolts, rail fittings, isolated strokes and other sub-grid details.
            a,b,c=p[idx].transpose(1,0,2)
            keep=(np.linalg.norm(np.cross(b-a,c-a),axis=1)>.032)&(a[:,2]>.11)
            if not keep.any():continue
            v,ix=np.unique(idx[keep].ravel(),return_inverse=True)
            points.append(p[v]);triangles.append(ix.reshape(-1,3)+count);count+=len(v)
bvh=BVHTree.FromPolygons(np.concatenate(points).tolist(),np.concatenate(triangles).tolist(),all_triangles=True)
del points,triangles
nx,ny,nz=212,124,63
v=np.ones((nz,ny,nx),'f')
dirs=[]
for i in range(16):
    z=(i+.54)/16
    r=math.sqrt(1-z*z)
    dirs.append(Vector((r*math.sin(i*2.39996),r*math.cos(i*2.39996),z)))
ray=bvh.ray_cast
for k in range(nz):
    z=.25+.5*k
    for j in range(ny):
        y=68.25+.5*j
        for i in range(nx):
            x=-40.75+.5*i
            if z>20 and (x< -23 or x>48 or y<81):continue
            if z>10 and (y<71 or y>128):continue
            p=Vector((x,y,z))
            block=0.
            for d in dirs:
                distance=ray(p,d,30)[3]
                if distance is not None:block+=1./(1.+distance*.029)
            v[k,j,i]=1.-block/len(dirs)
    if k%10==0:print("Sky access slice",k,flush=True)
for ax in (0,1,2):
    v=.60*v+.20*np.roll(v,1,axis=ax)+.20*np.roll(v,-1,axis=ax)
(OUT/"sky-access.bin").write_bytes(np.rint(v*255).astype('u1').tobytes())
print("Sky access complete",v.shape,v.min(),v.max(),flush=True)
