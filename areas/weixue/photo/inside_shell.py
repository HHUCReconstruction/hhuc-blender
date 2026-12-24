"""Open the old solid masses. Dimensions are in the survey frame, in metres."""
from math import *
from collections import defaultdict
import numpy as np
import bmesh
import bpy
from mathutils import Vector, Matrix

# In plan, +x faces the main entry and +y faces the School of Business.
# The letter identifies the open side of a gallery, if present.
wx_blocks = {
    '西北外廊':(-60.6,-21.07,9.43,17.57,5,17.18,'S'),
    '北楼教室':(-21.07,7.90,9.43,17.57,5,17.31,''),
    '东北阶梯教室':(7.91,29.99,15.11,22.88,2,7.672,''),
    '东侧报告厅':(30,51.09,15.11,26.04,2,8.62,''),
    '东天井敞廊':(51.09,57.65,-12.16,26.05,2,7.672,'W'),
    '西天井敞廊':(-60.62,-53.91,-25.52,9.425,2,7.672,'E'),
    '西南阶梯教室':(-53.905,-32.7,-28.05,-17.03,2,8.47,''),
    '西南教室':(-32.7,-10.78,-25.44,-17.03,2,7.22,''),
    '南楼教室':(-10.78,28.81,-20.69,-12.13,5,17.14,'S'),
    '东南教室':(28.81,57.64,-20.69,-12.13,5,17.26,''),
    '北侧联络楼':(-14.97,-2.94,32.07,39.88,2,7.672,'S'),
    '北侧教学楼':(-2.94,33.84,31.79,42.75,2,8.64,''),
    '北横廊':(-27.41,-21.65,17.6,32.064,2,7.672,'E'),
    '南横廊':(19.04,24.97,-35.27,-20.7,2,7.672,'W'),
    '西横廊':(-61.68,-55.22,-43.4,-25.526,2,7.672,'E'),
    '南院西楼':(-61.68,-43.51,-45.04,-36.33,2,7.34,''),
    '南院西厅':(-43.51,-29.28,-47.11,-35.75,2,8.43,''),
    '南院主楼':(-29.28,-10.38,-47.11,-34.6,2,8.75,''),
    '南院东厅':(-10.38,.4,-46.42,-34.6,2,8.43,''),
    '南院东楼':(.4,22.85,-42.43,-35.29,2,7.31,''),
}
wx_floor = [0.392,4.032,7.32,10.61,13.90]
wx_tile='现场 · 为学 为学 | 白釉条砖'
wx_coat='为学 | 暖白粉刷'
wx_base='为学 | 青灰踢脚'
wx_flooring='为学 | 天然石地坪'
wx_skirt='为学 | 浅米护墙砖'
wx_blue='为学 | 湖蓝漆门'
wx_al='为学 | 静电喷涂铝框'
wx_glass='窗玻璃 | 3'
wx_dark='深灰包边'
wx_frame=W@pose(42.75,35.7,0,pi-atan2(98,167))
wx_shells=[]
wx_surfaces=defaultdict(list)
wx_changed=[]
wx_mouths={
    ('北横廊','E'):[(28.34,1.56,2)],
    ('西南教室','E'):[(-19.3,2.40,2)],('南楼教室','W'):[(-19.3,2.40,2)],
    ('西天井敞廊','E'):[(-18.25,2.40,2)],('东天井敞廊','W'):[(21.10,2.25,2)],
    ('西横廊','E'):[(-37.43,2.32,2)],
    ('西北外廊','N'):[(-22.90,2.34,2)], ('西北外廊','S'):[(-22.51,2.74,2),(-55.02,2.27,2)],
    ('北楼教室','E'):[(16.32,2.15,2)],('东北阶梯教室','W'):[(16.32,2.15,2)],
    ('东北阶梯教室','S'):[(27.48,2.65,2)], ('南楼教室','N'):[(22,2.65,2)],
    ('南楼教室','S'):[(20.23,2.32,2),(-7.74,2.39,1)],
    ('东南教室','N'):[(52.25,2.22,2)],('西南教室','N'):[(-22.51,2.59,2)],
    ('南院东楼','N'):[(20.05,2.13,2)], ('南院东厅','N'):[(-7.74,2.5,1)],
    ('南院西楼','N'):[(-56.33,2.26,2)],('北侧联络楼','W'):[(33.35,2.22,2)],
    ('北侧教学楼','S'):[(28.2,3.3,1)], ('南院东楼','S'):[(19.49,3.02,1)],
}
# Discard only the presentation bays and former infill. Keep roof joints,
# window frames, glazing, drainage pipes, grilles and the exterior equipment.
def wx_arrays(ob):
    me=ob.data
    xf=np.asarray(inv@ob.matrix_world)
    def read(seq,key,n=1,t=np.int32):
        b=np.empty(len(seq)*n,t)
        seq.foreach_get(key,b)
        return b.reshape(-1,n) if n>1 else b
    v=read(me.vertices,'co',3,np.float32)@xf[:3,:3].T+xf[:3,3]
    p=v[read(me.loops,'vertex_index')]
    start=read(me.polygons,'loop_start')
    return (np.minimum.reduceat(p,start,axis=0),np.maximum.reduceat(p,start,axis=0),
            read(me.polygons,'material_index'),[slot.material.name if slot.material else '' for slot in ob.material_slots])

def wx_crop(ob,drop):
    if not drop.any():return
    bm=bmesh.new()
    bm.from_mesh(ob.data)
    fs=list(bm.faces)
    bmesh.ops.delete(bm,geom=[fs[int(j)] for j in np.nonzero(drop)[0]],context='FACES')
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    ob['为学改造']='保留外窗和屋面，内部按开间重建'
    wx_changed.append(ob.name)

def wx_strip(ob,name,side):
    a,b,c,d,n,h,walk=wx_blocks[name]
    lo,hi,ids,slots=wx_arrays(ob)
    mid=(lo+hi)*.5
    k=0 if side in 'SN' else 1
    level={'S':c,'N':d,'W':a,'E':b}[side]
    sign=1 if side in 'SW' else -1
    depth=(mid[:,1-k]-level)*sign
    def contains(word):return np.asarray([word in m for m in slots])[ids]
    roof=lo[:,2]>=h-.012
    # The first flushed side can also own a slab that spans the whole
    # building. Its faces were formerly split around individual windows.
    keep=roof | ((depth<.001)&(hi[:,1-k]-lo[:,1-k]<1.32))
    keep &= ~(contains('窗内 · ')|contains('暗部'))
    keep &= ~(contains('白釉条砖') & (mid[:,2]<h-.015) & (depth>-.024))
    if side==walk:
        # New gallery walls have operable-width openings, a continuous soffit
        # and correctly located jambs. Rebuild the separate parapet spans
        # below. Cutting an opening out of a box removed its entire long face.
        keep=roof|((depth<.12)&(hi[:,1-k]-lo[:,1-k]<.48)&(lo[:,2]>.31))
        keep &= ~(contains('窗内 · ')|contains('暗部'))
        keep &= ~((hi[:,2]-lo[:,2]>2.1)&~roof)
        for f in range(1,n):
            old=.392+3.64*f
            keep &= ~((lo[:,2]>=old-.065)&(hi[:,2]<=old+1.13)&(depth<.18)&~roof)
    if name=='西北外廊' and side=='S':
        # Disconnected plaster end faces of removed cross-beams, panorama 63.
        keep &= ~(contains('暖白粉刷') & (abs(mid[:,1]-9.368)<.013) &
                  (hi[:,0]-lo[:,0]<.19) & (lo[:,2]<3.745) & (hi[:,2]>3.5))
    if name=='西横廊':
        keep &= (mid[:,1]>-36.32)|roof
    if name=='北横廊':
        keep &= (mid[:,1]<28.38)|roof
    if name=='南院东楼':
        keep &= ~((mid[:,0]>13.76)&(mid[:,2]<3.72)&~roof)
    if wx_front(name,side):
        keep=roof.copy()
    if name=='东北阶梯教室' and side=='E':
        keep=roof.copy()
    for pos,width,count in wx_mouths.get((name,side),()):
        cut=(hi[:,k]>pos-width*.5+.015)&(lo[:,k]<pos+width*.5-.015)
        for f in range(count):
            z=wx_floor[f]
            keep &= ~(cut & (hi[:,2]>z+.033)&(lo[:,2]<z+2.76)&~roof)
    # Derive the openings from the actual pane rectangles in the final model.
    pane=keep & contains('窗玻璃 |') & (hi[:,k]-lo[:,k]>.14) & (hi[:,2]-lo[:,2]>.22)
    holes=[]
    for j in np.flatnonzero(pane):
        rect=(lo[j,k],hi[j,k],lo[j,2],hi[j,2])
        if depth[j]<-.2:continue
        holes.append(rect)
    # Mullions fill the gaps between lights. Group by overlapping extents.
    merged=[]
    for l,r,z,t in sorted(holes,key=lambda v:(v[2],v[0])):
        i=0
        while i<len(merged):
            x,y,u,v=merged[i]
            if min(y,r)>=max(x,l)-.074 and min(v,t)>=max(u,z)-.092:
                l,r,z,t=min(l,x),max(r,y),min(z,u),max(t,v)
                merged.pop(i)
                i=0
            else:i+=1
        merged.append((l,r,z,t))
    if wx_front(name,side):
        merged=list(wx_photographic_openings(name))
    wx_surfaces[name,side]=merged
    wx_crop(ob,~keep)

for ob in list(s.objects):
    if ob.type!='MESH' or not ob.name.endswith('立面'):continue
    name,_,suffix=ob.name.partition(' · ')
    if name in wx_blocks:
        wx_strip(ob,name,dict(南='S',北='N',西='W',东='E')[suffix[0]])
# Wall strips around real openings. Splitting in z first leaves continuous
# floor and sill bands and does not introduce overlapping coplanar faces.
def wx_pieces(a,b,z,t,holes):
    cuts=[(max(x,a),min(y,b),max(u,z),min(v,t)) for x,y,u,v in holes
          if x<b-.001 and y>a+.001 and u<t-.001 and v>z+.001]
    levels=sorted({z,t,*[q for rec in cuts for q in rec[2:]]})
    for i,j in zip(levels,levels[1:]):
        if j-i<.0005:continue
        x=a
        for l,r,u,v in sorted(cuts):
            if u>=(j+i)/2 or v<=(j+i)/2:continue
            if l-x>.0005:yield x,l,i,j
            x=max(x,r)
        if b-x>.0005:yield x,b,i,j

def wx_wall(a,b,y,z,t,material,holes=(),thick=.13):
    for l,r,u,v in wx_pieces(a,b,z,t,holes):
        box((l+r)/2,y,u,r-l,thick,v-u,material)

# Shared internal abutments have no facade, the exposed portions of the
# staggered end walls have to be closed independently on each floor.
wx_abut={
 ('西北外廊','E'):[(9.43,17.57)],('北楼教室','W'):[(9.43,17.57)],
 ('东北阶梯教室','E'):[(15.11,22.88)],('东侧报告厅','W'):[(15.11,22.88)],
 ('东侧报告厅','E'):[(15.11,26.04)],('东天井敞廊','W'):[(15.11,26.04)],
 ('西天井敞廊','E'):[(-25.52,-17.03)],('西南阶梯教室','W'):[(-25.52,-17.03)],
 ('西南阶梯教室','E'):[(-25.44,-17.03)],('西南教室','W'):[(-25.44,-17.03)],
 ('南楼教室','E'):[(-20.69,-12.13)],('东南教室','W'):[(-20.69,-12.13)],
 ('北侧联络楼','E'):[(32.07,39.88)],('北侧教学楼','W'):[(32.07,39.88)],
}
wx_south=['南院西楼','南院西厅','南院主楼','南院东厅','南院东楼']
for left,right in zip(wx_south,wx_south[1:]):
    l,r=wx_blocks[left],wx_blocks[right]
    wx_abut[left,'E']=wx_abut[right,'W']=[(max(l[2],r[2]),min(l[3],r[3]))]

group('221 | 为学楼 · 实墙与通廊洞口')
def wx_outline(name,side):
    global T
    a,b,c,d,n,h,walk=wx_blocks[name]
    if name=='西横廊': c=-36.33
    if name=='北横廊': d=28.38
    y={'S':c,'N':d,'W':a,'E':b}[side]
    l,r=(a,b) if side in 'SN' else (c,d)
    normal=1 if side in 'SW' else -1
    holes=list(wx_surfaces[name,side])
    for center,width,num in wx_mouths.get((name,side),()):
        for z in wx_floor[:num]: holes.append((center-width/2,center+width/2,z-.04,z+2.8))
    for p,q in wx_abut.get((name,side),()):holes.append((p,q,0,30))
    if side==walk: return
    if name in ('西天井敞廊','东天井敞廊','西横廊','北横廊','南横廊') and side in 'NS':
        if (name,side) not in [('东天井敞廊','N'),('西天井敞廊','S')]:return
    if wx_front(name,side):
        # A single tile plane covers the slab edge and upstand, leaving a
        # continuous white strip above the independent louvre openings.
        y-=normal*.085
        h+=.573
    if name=='东侧报告厅' and side=='N':holes.append((37.1,49.45,0,4.015))
    if name=='北侧教学楼':
        if side=='E':holes.append((31.79,41.12,0,4.11))
        if side=='S':holes.append((27.42,33.84,0,4.11))
    if name=='南院东厅' and side=='N':
        holes.extend((x-1.034,x+1.034,1.368,3.075) for x in (-5.029,-2.056))
    if name=='南院东楼':
        if side in 'SN':holes.append((17.64,22.85,0,3.70))
        if side=='E':holes.append((c,d,0,3.70))
        if side=='S':
            for x in (15.11,15.82,16.53):holes.append((x-.25,x+.25,1.97,2.95))
    if name=='西天井敞廊' and side=='S':holes.append((-57.53,-54.1,0,7.6))
    if name=='西天井敞廊' and side=='N':return
    T=W if side in 'SN' else W@pose(0,0,0,pi/2)
    pos=(y+.075*normal)*(1 if side in 'SN' else -1)
    wx_wall(l,r,pos,.023,h,wx_tile,holes,.17)
    wx_wall(l,r,pos+.098*normal*(1 if side in 'SN' else -1),.16,h-.015,wx_coat,holes,.029)
    T=W
for name in wx_blocks:
    for side in 'SNWE':wx_outline(name,side)
    ob=flush('为学围护 · '+name)
    if ob:wx_shells.append(ob)
bpy.context.view_layer.update()
weixue_wear(s,wx_shells)
print('Rebuilt shell',len(wx_shells),'openings',sum(map(len,wx_surfaces.values())),flush=True)
