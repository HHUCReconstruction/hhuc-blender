"""Cut branch paving to the continuous path, using the actual surviving mortar beds.

The campus road passes bisect paths at the two avenues. Reading those trimmed
sections here keeps their ends intact. All coordinates and tolerances in metres.
"""
import math
import numpy as np
import bmesh
from mathutils import Vector
from collections import defaultdict, Counter

PJ_LABELS = (
    "乐水园 · 树荫红砖路及圆心拼花节点", "水园 · 曲线步道 12",
    "水园 · 曲线步道 21", "海苑 · 滨水红砖道和花田外圈浅石路",
    "水园 · 亭前和廊下接道", "乐水园 · 两端桥引道",
    "西园 · 随坡青砖路 05", "西园 · 南坡岔路与草坪弯道")
PJ_DISKS = [(212.82,99.6), (238.34,115.06), (218.48,96.85),
            (284.7,101.1), (269.17,98.35), (336.75,110.91),
            (339.53,155.39), (345.76,83.2)]
PJ_CHANGED = set()


def pj_cross(a,b,p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])


def pj_area(poly):
    return .5*sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1]))


def pj_half(poly,a,b):
    inside,outside=[],[]
    prev=poly[-1]
    d=pj_cross(a,b,prev)
    for p in poly:
        e=pj_cross(a,b,p)
        if (d>=0)!=(e>=0):
            u=d/(d-e)
            v=tuple(x+u*(y-x) for x,y in zip(prev,p))
            inside.append(v)
            outside.append(v)
        (inside if e>=0 else outside).append(p)
        prev,d=p,e
    return inside,outside


def pj_difference(poly,clip):
    # The residual inside every half-plane is the only part to discard.
    result=[]
    remain=poly
    for a,b in zip(clip,clip[1:]+clip[:1]):
        remain,part=pj_half(remain,a,b)
        if len(remain)<3:
            return [poly]
        if len(part)>2 and abs(pj_area(part))>1.e-6:
            result.append(part)
    return result if abs(pj_area(remain))>1.e-7 else [poly]


def pj_bounds(points):
    x,y=zip(*(p[:2] for p in points))
    return min(x),min(y),max(x),max(y)


def pj_hits(a,b):
    return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]


def pj_bins(bb):
    for i in range(math.floor(bb[0]),math.floor(bb[2])+1):
        for j in range(math.floor(bb[1]),math.floor(bb[3])+1):
            yield i,j


def pj_data(ob):
    mesh=ob.data
    xf=W.inverted() @ ob.matrix_world
    co=np.empty((len(mesh.vertices),3),'f')
    mesh.vertices.foreach_get('co',co.ravel())
    co=co @ np.array(xf.to_3x3(),dtype=float).T+np.array(xf.translation,dtype=float)
    count=len(mesh.polygons)
    start,size,slots=(np.empty(count,np.int32) for i in range(3))
    for name,arr in (('loop_start',start),('loop_total',size),('material_index',slots)):
        mesh.polygons.foreach_get(name,arr)
    ids=np.empty(len(mesh.loops),np.int32)
    mesh.loops.foreach_get('vertex_index',ids)
    rows=np.flatnonzero(size==4)
    vv=ids[start[rows,None]+np.arange(4)]
    q=co[vv]
    wide=np.ptp(q[:,:,0],axis=1)+np.ptp(q[:,:,1],axis=1)
    take=(wide>.083)&(np.ptp(q[:,:,2],axis=1)<.55)
    return co,rows[take],vv[take],q[take],slots[rows[take]],xf


def pj_strip(corners,west):
    # The two long edges are the transverse ends of a mortar panel.
    p=corners[:,:2]
    if np.linalg.norm(p[1]-p[0])>np.linalg.norm(p[2]-p[1]):
        p=np.roll(p,1,axis=0)
    a,b,c,d=p
    u,v=(a+d)*.5,(b+c)*.5
    direction=v-u
    length=np.linalg.norm(direction)
    if length<.056 or length>.58:return
    unit=direction/length
    half=(np.linalg.norm(d-a)+np.linalg.norm(c-b))*.25
    if not .49<half<1.4:return
    off=.135 if west else .078
    def mask(inset):
        # Extend through the end joint, but do not expand across the verge.
        k=inset/half
        poly=[tuple(a+(u-a)*k),tuple(b+(v-b)*k),tuple(c+(v-c)*k),tuple(d+(u-d)*k)]
        return poly if pj_area(poly)>0 else poly[::-1]
    outer,inner=mask(0),mask(off-.0006)
    return outer,inner,pj_bounds(outer),tuple((u+v)*.5),tuple(unit),half


def pj_mesh_info(i):
    ob=s.objects[PJ_LABELS[i]]
    co,rows,vv,q,slots,xf=pj_data(ob)
    # Exclude vertical returns, the backs of prisms, and isolated lettering.
    area=.5*np.sum(q[:,:,0]*np.roll(q[:,:,1],-1,axis=1)-q[:,:,1]*np.roll(q[:,:,0],-1,axis=1),axis=1)
    z=np.mean(q[:,:,2],axis=1)
    west=i>=6
    select=(np.abs(area)>.00007)
    if not west:
        select &= (z>.137)&(z<.169)&(np.ptp(q[:,:,2],axis=1)<.0002)
    names=[m.name for m in ob.data.materials]
    parts=[]
    rec={}
    prev=None
    route=-1
    for j in np.flatnonzero(select):
        name=names[slots[j]]
        h=z[j]
        if west:
            if name=='水园 · 风化石缝' and abs(area[j])>.15:
                kind='base'
            elif name in ('园景实材 · 园路水洗石','园景实材 · 条石凿纹') or '青灰地砖' in name:
                kind='tile'
            elif .009<abs(area[j])<.076 and name=='园景实材 · 桥柱青麻':
                kind='rim'
            else: continue
            key=None
        else:
            if name=='醉花樱 · 灰缝' or (name=='水园 · 风化石缝' and area[j]>.12):
                kind='base'
            elif '烧结砖' in name or '红砖 0' in name or '浅石板' in name:
                kind='tile'
            elif name in ('水园 · 斧凿灰麻','石材 | 青灰','水园 · 风化石缝','园景实材 · 桥柱青麻'):
                kind='rim'
            else: continue
            layer=(h-{'base':.141,'tile':.149,'rim':.153}[kind])/.00134
            if not -.03<layer<11.03 or abs(layer-round(layer))>.04:continue
            key=(i,round(layer))
            if key in ((0,0),(2,0)):continue  # flattened bedding at avenue cuts
            if key==(2,8) and q[j,:,1].mean()>161 and q[j,:,0].mean()<368:
                # The east loop doubles back on its approach at the north junction.
                d=q[j,1,:2]-q[j,0,:2]
                if kind=='base':d=q[j,2,:2]-q[j,1,:2] if np.linalg.norm(d)>1 else d
                if .20*abs(d[1])<abs(d[0])<.50*abs(d[1]) and q[j,:,1].mean()<164.46:key=(2,20)
        if kind=='base':
            strip=pj_strip(q[j],west)
            if strip is None:continue
            if west:
                center=strip[3]
                if prev is None or math.dist(center,prev)>.49:route+=1
                prev=center
                key=(i,route)
            parts.append((key,strip))
        rec[j]=key,kind
    return co,rows,vv,q,xf,parts,rec

def pj_owner(pts,grid,parts):
    # The pitched western walks have no constant elevation. Match each paver
    # to its own cross-section by longitudinal station and tangent.
    p=pts[:,:2]
    x,y=p.mean(axis=0)
    dx,dy=p[1]-p[0]
    length=math.hypot(dx,dy)
    choices=[]
    for j in grid[math.floor(x),math.floor(y)]:
        key,(_,_,bb,(u,v),(a,b),half)=parts[j]
        if not bb[0]-.002<x<bb[2]+.002 or not bb[1]-.002<y<bb[3]+.002:continue
        r,t=x-u,y-v
        score=abs(r*a+t*b)+.25*abs(dx*b-dy*a)/max(.01,length)
        choices.append((score,key))
    return min(choices)[1] if choices else None


def pj_extend(data):
    # The P097 spur stopped near the outside edge. Continue its last courses
    # into the through path before cutting, so the acute corner has a full bed.
    co,rows,vv,q,xf,parts,rec=data
    key=(0,4)
    first=min((v for k,v in parts if k==key),key=lambda v:v[3][0])
    center=np.array(first[3])
    axis=np.array(first[4])
    if axis[0]<0:axis=-axis
    assert math.dist(center,(278.7,80.89))<.2
    # Advance each course square to the path, then trim the fan at the
    # centreline of the through road. Shearing the end row distorts its bond.
    for j,(owner,kind) in rec.items():
        if owner!=key:continue
        p=q[j,:,:2]-center
        factor=np.clip(1-(p@axis+.115)/12.,0,1)
        q[j,:,:2]-=(factor*1.32)[:,None]*axis
    data[5][:]=[(k,p) for k,p in parts if k!=key]
    for j,(owner,kind) in rec.items():
        if owner==key and kind=='base':
            strip=pj_strip(q[j],False)
            if strip:
                outer,inner,bb,*rest=strip
                outer=pj_half(outer,(280,81.5),(277,81.5))[0]
                inner=pj_half(inner,(280,81.5),(277,81.5))[0]
                if len(inner)>=3:parts.append((key,(outer,inner,pj_bounds(outer),*rest)))


def pj_order(k):
    # Through routes keep their bond. Curbs give way to *all* running surfaces.
    return ({(1,10):0,(1,11):1,(1,0):2,(2,8):0,(2,6):1,(2,9):2,
             (0,1):3,(0,2):4,(2,20):.5}.get(k,6),k)


def pj_network(data):
    pj_extend(data[0])
    for i in (6,7):
        co,rows,vv,q,xf,parts,rec=data[i]
        grid=defaultdict(list)
        for j,(k,strip) in enumerate(parts):
            for cell in pj_bins(strip[2]):grid[cell].append(j)
        for j,(key,kind) in list(rec.items()):
            if key is None:
                owner=pj_owner(q[j],grid,parts)
                if owner is not None:rec[j]=(owner,kind)
                else:del rec[j]
    beds=[part for mesh in data for part in mesh[5]]
    cells=defaultdict(list)
    for idx,(k,strip) in enumerate(beds):
        for cell in pj_bins(strip[2]):cells[cell].append(idx)
    # Only index cells shared by distinct paths.
    cells={c:items for c,items in cells.items() if len({beds[j][0] for j in items})>1}
    tie=set()
    for entries in cells.values():
        for j in entries:
            key,(outer,inner,bb,(x,y),_,_)=beds[j]
            if key[0]>=6:continue
            for h in entries:
                k,t=beds[h]
                if k!=key and pj_hits(bb,t[2]):
                    if pj_difference(outer,t[0])!=[outer]:
                        tie.add((round(x,1),round(y,1)))
                        break
    disks=[]
    for j,(x,y) in enumerate(PJ_DISKS):
        r,n=(1.975,44) if j<5 else (2.04,47)
        # Match cyl()/rod()'s first radial direction, including the 47-sided nodes.
        start=Vector((0,0,1)).orthogonal().normalized()
        phase=math.atan2(start.y,start.x)
        poly=[(x+r*math.cos(phase+math.tau*k/n),y+r*math.sin(phase+math.tau*k/n)) for k in range(n)]
        disks.append((poly,pj_bounds(poly),x,y,r,.168 if j<5 else .172))
    return cells,beds,sorted(tie),disks


def pj_clip(points,key,kind,network):
    cells,beds,tie,disks=network
    bb=pj_bounds(points)
    ids=set(h for c in pj_bins(bb) for h in cells.get(c,()))
    cut=[]
    if key==(0,4) and bb[3]>81.50:
        cut.append([(275,81.5),(282,81.5),(282,84),(275,84)])
    for disk,bounds,x,y,r,h in disks:
        if not pj_hits(bb,bounds):continue
        if all(math.hypot(a-x,b-y)<r-.008 for a,b,*_ in points):return []
        cut.append(disk)
    for j in sorted(ids):
        k,(outer,inner,bounds,*_)=beds[j]
        if k==key or not pj_hits(bb,bounds):continue
        higher=pj_order(k)<pj_order(key)
        if higher or kind=='rim':
            cut.append(outer if higher and kind=='rim' else inner)
    pieces=[points]
    for clip in cut:
        pieces=[p for part in pieces for p in pj_difference(part,clip)]
        if not pieces:break
    return pieces


def pj_grade(q,network):
    # Ease the former per-path height offsets into one surface at intersections.
    _,_,tie,disks=network
    x,y=q[:,:,0],q[:,:,1]
    target=np.full(x.shape,.154)
    dist=np.full(x.shape,99.)
    for u,v in tie:
        mask=(abs(x-u)<2.35)&(abs(y-v)<2.35)
        dist[mask]=np.minimum(dist[mask],np.hypot(x[mask]-u,y[mask]-v))
    w=np.clip((2.35-dist)/1.35,0.,1.)
    for _,_,u,v,r,h in disks:
        t=np.clip((r+1.22-np.hypot(x-u,y-v))/1.16,0,1)
        target+=(h-target)*t
        w=np.maximum(w,t)
    return target,w*w*(3-2*w)

def pj_fresh(bm,inv,layer,poly,kind,slot,west):
    points=[]
    for v in poly:
        if not points or math.dist(v[:2],points[-1][:2])>.00034:points.append(v)
    if len(points)>2 and math.dist(points[0][:2],points[-1][:2])<.00034:points.pop()
    if len(points)<3 or abs(pj_area(points))<.000003:return
    if pj_area(points)<0:points.reverse()
    def add(verts,uv):
        f=bm.faces.new(verts)
        f.material_index=slot
        if layer:
            for loop,t in zip(f.loops,uv):loop[layer].uv=t
    top=[bm.verts.new(inv@Vector(v[:3])) for v in points]
    uv=[v[3:5] for v in points]
    add(top,uv)
    if kind=='tile' or (kind=='base' and west):return
    h=.016 if kind=='base' else .086
    bottom=[bm.verts.new(inv@Vector((x,y,z-h))) for x,y,z,*_ in points]
    add(bottom[::-1],uv[::-1])
    for j,v in enumerate(top):
        a=math.dist(points[j-1][:2],points[j][:2])
        add([top[j-1],bottom[j-1],bottom[j],v],[(0,h),(0,0),(a,0),(a,h)])


def pj_component(vertices,remove):
    stack=list(vertices)
    while stack:
        v=stack.pop()
        if v in remove:continue
        remove.add(v)
        stack.extend(e.other_vert(v) for e in v.link_edges if e.other_vert(v) not in remove)



def pj_tiles(pieces,grid):
    # Very tight bends can fold a route over *itself*. Resolve the last few
    # cuts against the surviving brick outlines, including within one walk.
    clips=[]
    for part in pieces:
        bb=pj_bounds(part)
        cells=list(pj_bins(tuple(v*3 for v in bb)))
        seen=set()
        for cell in cells:
            for bounds,old in grid[cell]:
                if id(old) in seen or not pj_hits(bb,bounds):continue
                seen.add(id(old))
                leftover=pj_difference(part,old)
                if len(leftover)!=1 or leftover[0] is not part:
                    clips.append(old)
    for old in clips:
        pieces=[p for item in pieces for p in pj_difference(item,old)]
    for part in pieces:
        bb=pj_bounds(part)
        ccw=part if pj_area(part)>0 else part[::-1]
        for cell in pj_bins(tuple(v*3 for v in bb)):grid[cell].append((bb,ccw))
    return pieces,clips


def pj_apply(i,data,network,grid):
    ob=s.objects[PJ_LABELS[i]]
    co,rows,vv,q,xf,parts,rec=data
    edits=[]
    west=i>=6
    if not west:target,weight=pj_grade(q,network)
    for j,(key,kind) in rec.items():
        shifted=False
        if not west:
            h=.149+.00134*(key[1]%12)
            shifted=weight[j].max()>0 or key==(0,4) and np.max(abs(q[j,:,:2]-co[vv[j],:2]))>.00001
            q[j,:,2]+=(target[j]-h)*weight[j]
        points=[tuple(p) for p in q[j]]
        pieces=pj_clip(points,key,kind,network)
        clips=[]
        if kind=='tile' and pieces:pieces,clips=pj_tiles(pieces,grid)
        if len(pieces)==1 and pieces[0] is points:
            if shifted:edits.append((j,kind,None,[]))
            continue
        edits.append((j,kind,pieces,clips))
    bm=bmesh.new()
    bm.from_mesh(ob.data)
    bm.faces.ensure_lookup_table()
    bm.verts.ensure_lookup_table()
    original_faces=list(bm.faces)
    original_verts=list(bm.verts)
    uv=bm.loops.layers.uv.active
    inv=xf.inverted()
    remove=set()
    stats=Counter()
    for j,kind,pieces,clips in edits:
        f=original_faces[int(rows[j])]
        if pieces is None:
            # Move the soffit and both vertical returns with each cap corner.
            delta=q[j]-co[vv[j]]
            for index,change in zip(vv[j],delta):
                v=original_verts[int(index)]
                d=inv.to_3x3()@Vector(change)
                for edge in v.link_edges:
                    v2=edge.other_vert(v)
                    if v2 not in f.verts and (xf@v2.co).z<(xf@v.co).z-.009:v2.co+=d
                v.co+=d
            stats['grade']+=1
            continue
        slot=f.material_index
        poly=[tuple(p)+(tuple(loop[uv].uv) if uv else tuple(p[:2])) for p,loop in zip(q[j],f.loops)]
        pj_component(f.verts,remove)
        trimmed=pj_clip(poly,rec[j][0],kind,network) if pieces else []
        for old in clips:
            trimmed=[p for item in trimmed for p in pj_difference(item,old)]
        for piece in trimmed:
            pj_fresh(bm,inv,uv,piece,kind,slot,west)
        stats[kind]+=1
    if edits:
        bmesh.ops.delete(bm,geom=list(remove),context='VERTS')
        bm.to_mesh(ob.data)
        ob.data.update()
        ob['园路接缝']=str(dict(stats))
        PJ_CHANGED.add(ob.name)
    bm.free()
    print('JOINT',ob.name,dict(stats),flush=True)


def pj_pebbles(network):
    # The pea gravel is independent geometry. Remove complete stones where
    # an edging strip now meets a branch, including the centre of each tee.
    cells,beds,_,_=network
    ob=s.objects['西园 · 青砖两侧嵌卵石']
    xf=W.inverted()@ob.matrix_world
    bm=bmesh.new()
    bm.from_mesh(ob.data)
    remove=set()
    for v in bm.verts:
        if v in remove:continue
        p=xf@v.co
        idx=cells.get((math.floor(p.x),math.floor(p.y)))
        if not idx:continue
        for j in idx:
            poly=beds[j][1][1]
            if all(pj_cross(a,b,p)>.0002 for a,b in zip(poly,poly[1:]+poly[:1])):
                pj_component([v],remove)
                break
    if remove:
        bmesh.ops.delete(bm,geom=list(remove),context='VERTS')
        bm.to_mesh(ob.data)
        ob.data.update()
        ob['园路接缝']=str({'pebble_vertices':len(remove)})
        PJ_CHANGED.add(ob.name)
    bm.free()
    print('PEBBLES',len(remove),flush=True)



def pj_support(ob):
    # A wide four-corner bed forms a chord across a non-planar hillside.
    # Retessellate only the beds that would break through the narrower stones.
    from mathutils.bvhtree import BVHTree
    xf=W.inverted()@ob.matrix_world
    inv=xf.inverted()
    mesh=ob.data
    pavers={'园景实材 · 园路水洗石','园景实材 · 条石凿纹'}
    coords=[xf@v.co for v in mesh.vertices]
    tris=[tuple(t.vertices) for t in mesh.loop_triangles
          if mesh.materials[t.material_index].name in pavers]
    tree=BVHTree.FromPolygons([(p.x,p.y,0.) for p in coords],tris,all_triangles=True)
    def clearance(p):
        near,_,j,distance=tree.find_nearest((p.x,p.y,0.),.045)
        if j is None:return None
        a,b,c=(coords[k] for k in tris[j])
        n=(b-a).cross(c-a)
        if abs(n.z)<.000001:return None
        return p.z-a.z+((near.x-a.x)*n.x+(near.y-a.y)*n.y)/n.z
    bm=bmesh.new()
    bm.from_mesh(mesh)
    bed=[]
    for f in bm.faces:
        if mesh.materials[f.material_index].name!='水园 · 风化石缝':continue
        corners=[xf@v.co for v in f.verts]
        if abs(pj_area(corners))<.0001:continue
        mid=xf@f.calc_center_median()
        samples=[mid]+[mid.lerp(v,t) for t in (.35,.7,1.) for v in corners]
        for a,b in zip(corners,corners[1:]+corners[:1]):
            samples.extend(a.lerp(b,t) for t in (.25,.5,.75))
        if any((h:=clearance(p)) is not None and h>-.0025 for p in samples):bed.append(f)
    if bed:
        faces=bmesh.ops.triangulate(bm,faces=bed)['faces']
        edges=list(dict.fromkeys(e for f in faces for e in f.edges))
        bmesh.ops.subdivide_edges(bm,edges=edges,cuts=10,use_grid_fill=True)
        for v in bm.verts:
            if v.link_faces and mesh.materials[v.link_faces[0].material_index].name=='水园 · 风化石缝':
                p=xf@v.co
                h=clearance(p)
                if h is not None and h>-.009:
                    p.z-=h+.009
                    v.co=inv@p
        bm.to_mesh(mesh)
        mesh.update()
    bm.free()
    print('MORTAR',ob.name,len(bed),flush=True)


def pj_resolve():
    data=[pj_mesh_info(i) for i in range(len(PJ_LABELS))]
    network=pj_network(data)
    print('JOINT NETWORK',len(network[1]),len(network[2]),flush=True)
    grid=defaultdict(list)
    for i,mesh in enumerate(data):pj_apply(i,mesh,network,grid)
    for label in PJ_LABELS[6:]:pj_support(s.objects[label])
    pj_pebbles(network)


pj_resolve()
