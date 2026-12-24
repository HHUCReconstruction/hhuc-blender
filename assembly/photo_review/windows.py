"""Open the opaque massing at actual sash locations after all photo corrections.
No object splits, changes to survey transforms or cuts in the modelled reading rooms.
"""
from collections import defaultdict, Counter
from math import atan2, cos, sin, pi
from mathutils import Vector
import itertools


def subtract_rect(rect, hole):
    l,r,b,t = rect
    a,c,z,h = hole
    a,c,z,h=max(l,a),min(r,c),max(b,z),min(t,h)
    if c-a<.000015 or h-z<.000015:
        return [rect]
    return [(x,y,i,j) for x,y,i,j in ((l,r,b,z),(l,r,h,t),(l,a,z,h),(c,r,z,h))
            if y-x>.00002 and j-i>.00002]


class WindowBay:
    def __init__(self,host,index,pts,group):
        self.host,self.index,self.group=host,index,group
        axis=pts[1,:2]-pts[0,:2]
        theta=atan2(axis[1],axis[0])
        # Standard facade axes, including rotated campus wings. Quantisation
        # only groups coplanar panes. Cut positions use original mesh points.
        self.angle=round(theta*720/pi)%1440
        theta=self.angle*pi/720
        self.u=np.array((cos(theta),sin(theta)))
        self.n=np.array((self.u[1],-self.u[0]))
        xx=pts[:,:2]@self.u
        self.d=float(pts[:,:2].mean(axis=0)@self.n)
        self.rect=(float(xx.min()),float(xx.max()),float(pts[:,2].min()),float(pts[:,2].max()))
        self.tower=group=='45' and self.rect[3]-self.rect[2]>3
        self.tall=group in ('178','184') and self.rect[3]-self.rect[2]>4.3
        self.depth=1.82 if group in ('26','80','41','42','43','44','86','140') else 1.29
        if self.tower:
            self.depth=.94
        if self.rect[3]-self.rect[2]<.67:
            self.depth=.39
        self.hit=False

    def world(self,x,y,z):
        u,n=self.u,self.n
        return (u[0]*x+n[0]*(self.d-y),u[1]*x+n[1]*(self.d-y),z)

    def merge(self,other):
        if abs(self.d-other.d)>.014:
            return False
        l,r,b,t=self.rect
        x,y,z,h=other.rect
        if (max(l,x)>min(r,y)+.068 or max(b,z)>min(t,h)+.087
                or max(r,y)-min(l,x)>7.1 or max(t,h)-min(b,z)>(5.5 if self.tall else 3.58)):
            return False
        # A stepped opening is not one large rectangular hole.
        if not ((abs(l-x)<.09 and abs(y-r)<.09) or (abs(b-z)<.08 and abs(t-h)<.08)):
            return False
        if self.tower!=other.tower:
            return False
        self.rect=(min(l,x),max(r,y),min(b,z),max(t,h))
        self.depth=max(self.depth,other.depth)
        return True


def windows_for(obj,group,slots,coords,loops,starts,sizes,mats,discard):
    mesh=obj.data
    face_ids=np.flatnonzero(np.isin(mats,slots))
    bands=defaultdict(list)
    n=0
    for k in face_ids:
        k=int(k)
        if k in discard or sizes[k]!=4:
            continue
        ids=loops[starts[k]:starts[k]+4]
        pts=coords[ids]
        w=float(np.linalg.norm(pts[1,:2]-pts[0,:2]))
        h=float(pts[:,2].max()-pts[:,2].min())
        # The box helper stores bottom, top, front, right, back and left.
        # Keep just the exposed broad face, never two coincident interfaces.
        if h<.001 and k+5<len(mats) and np.all(mats[k:k+6]==mats[k]) and np.all(sizes[k:k+6]==4):
            indices=loops[starts[k]:starts[k]+24].reshape(6,4)
            if len(set(indices.ravel()))!=8 or set(indices[0]) & set(indices[1]):
                continue
            front=k+2
            fp=coords[indices[2]]
            width=float(np.linalg.norm(fp[1,:2]-fp[0,:2]))
            height=float(np.ptp(fp[:,2]))
            thickness=float(np.linalg.norm(pts[2,:2]-pts[1,:2]))
            # The former curtain overlay was outside the glass. Replace its
            # streaks and low spandrel duplicates with geometry inside the bay.
            is_ying='英才 | 玻璃' in mesh.materials[mats[k]].name
            if is_ying and ((thickness<.012 and height>1.) or
                    (group=='45' and (abs(height-1.151)<.01 or abs(height-2.135)<.01))):
                discard.update(range(k,k+6))
                continue
            if height<.22 or width<.16 or thickness>min(.24,width*.8):
                continue
            discard.update(i for i in range(k,k+6) if i!=front)
            continue
        max_height=5.5 if mesh.materials[mats[k]].name in ('北门 · 翠色反射玻璃','北排楼 · 绿玻璃') else 4.3
        if w<.165 or h<.22 or h>max_height or w>7.2 or abs(pts[0,2]-pts[1,2])>.001:
            continue
        if len(set(ids))!=4:
            continue
        if mesh.materials[mats[k]].name==FROST or (group=='26' and h<.37 and w<.48):
            continue
        pane=WindowBay(obj,k,pts,group)
        bands[pane.angle].append(pane)
        n+=1
    result=[]
    for items in bands.values():
        # Merge upper/lower lights in pairs first, followed by adjacent pairs.
        # This also groups the multiple panes in a door and a ribbon window.
        items.sort(key=lambda q:(round(q.rect[0],2),q.rect[2]))
        pending=[]
        for item in items:
            for q in reversed(pending):
                if item.rect[0]-q.rect[1]>.1:
                    continue
                if q.merge(item):
                    break
            else:
                pending.append(item)
        merged=[]
        for q in pending:
            if not any(a.merge(q) for a in reversed(merged)):
                merged.append(q)
        for q in merged:
            # The stair was cut out of a regular window grid. A half-light
            # without its original frame remains hidden in each return wall.
            if (obj.name=='东翼 · 四层教室与半圆玻璃楼梯间' and q.angle==720
                    and abs(q.d-25.975)<.01 and q.rect[1]-q.rect[0]<.91):
                discard.add(q.index)
                n-=1
            else:
                result.append(q)
    return result,n


def mesh_arrays(obj):
    mesh=obj.data
    xf=inv@obj.matrix_world
    def read(seq,attr,count,typ=np.int32):
        a=np.empty(len(seq)*count,dtype=typ)
        seq.foreach_get(attr,a)
        return a if count==1 else a.reshape(-1,count)
    coords=read(mesh.vertices,'co',3,np.float32)
    mx=np.asarray(xf,dtype=float)
    return (coords@mx[:3,:3].T+mx[:3,3],read(mesh.loops,'vertex_index',1),
            read(mesh.polygons,'loop_start',1),read(mesh.polygons,'loop_total',1),
            read(mesh.polygons,'material_index',1))


def wall_cuts(obj, arrays, bays, ignore, discard):
    """Subtract rectangles on parallel wall skins; keep original UV interpolation.
    This catches both faces of a thin backing and the structural wall behind it.
    """
    coords,loops,starts,sizes,mats=arrays
    good=np.flatnonzero((sizes==4) & ~np.isin(mats,ignore))
    quads=coords[loops[starts[good,None]+np.arange(4)]]
    p0,p1,p2,p3=quads.transpose(1,0,2)
    vertical=((np.abs(p0[:,2]-p1[:,2])<.0007) & (np.abs(p2[:,2]-p3[:,2])<.0007)
              & (np.max(np.abs(p0[:,:2]-p3[:,:2]),axis=1)<.0008)
              & (np.max(np.abs(p1[:,:2]-p2[:,:2]),axis=1)<.0008)
              & (p2[:,2]-p0[:,2]>.20)
              & (np.linalg.norm(p0[:,:2]-p1[:,:2],axis=1)>.15))
    good=good[vertical]
    walls=quads[vertical]
    cuts=defaultdict(list)
    translucent=np.array([bool(m and (m.get('HHUC_window') or
        any(nd.type=='BSDF_TRANSPARENT' for nd in m.node_tree.nodes))) if m and m.node_tree else False
        for m in obj.data.materials],dtype=bool)
    for angle,row in itertools.groupby(sorted(bays,key=lambda q:q.angle),key=lambda q:q.angle):
        row=list(row)
        u,n=row[0].u,row[0].n
        dev=walls[:,:2,:2]@n
        match=np.abs(dev[:,1]-dev[:,0]) < .001 + .0023*np.linalg.norm(walls[:,1,:2]-walls[:,0,:2],axis=1)
        inds=good[match]
        coords2=walls[match]
        xx=coords2[:,:2,:2]@u
        lo=xx.min(axis=1)
        hi=xx.max(axis=1)
        bot=coords2[:,0,2]
        top=coords2[:,2,2]
        xy=dev[match].mean(axis=1)
        for bay in row:
            l,r,b,t=bay.rect
            # Wall intruding over the sashes on the two sides of Houde stair.
            reach=.035 if bay.group=='80' else .004
            hits=np.flatnonzero((xy>bay.d-min(.68,bay.depth-.015)) & (xy<bay.d+reach)
                & (hi>l+.015) & (lo<r-.015) & (bot<t-.03) & (top>b+.03))
            for j in hits:
                k=int(inds[j])
                if translucent[mats[k]]:
                    continue
                name=obj.data.materials[mats[k]].name
                if '窗帘' in name or '帘' in name or '百叶' in name:
                    continue
                x0,x1=xx[j]
                # Avoid opening incidental small equipment and edge trims.
                if min(hi[j],r)-max(lo[j],l)<.10 or min(top[j],t)-max(bot[j],b)<.18:
                    continue
                if abs((lo[j]+hi[j]-l-r)*.5)<.5*(hi[j]-lo[j]) and bot[j]<(b+t)*.5<top[j]:
                    bay.hit=True
                # Store in the original quad's UV domain [0,1] x [0,1].
                a,c=sorted(((l+.006-x0)/(x1-x0),(r-.006-x0)/(x1-x0)))
                cuts[k].append((a,c,(b+.007-bot[j])/(top[j]-bot[j]),(t-.007-bot[j])/(top[j]-bot[j])))
    return cuts


def rebuild_window_mesh(obj, cuts, discard, rooms):
    mesh=obj.data
    bm=bmesh.new()
    bm.from_mesh(mesh)
    bm.faces.ensure_lookup_table()
    bm.faces.index_update()
    faces=list(bm.faces)
    layer=bm.loops.layers.uv.active
    local=(inv@obj.matrix_world).inverted()
    slots={m.name:i for i,m in enumerate(mesh.materials) if m}
    def emit(points,material):
        if material not in slots:
            slots[material]=len(mesh.materials)
            mesh.materials.append(bpy.data.materials[material])
        f=bm.faces.new([bm.verts.new(local@Vector(p)) for p in points])
        f.material_index=slots[material]
        if layer:
            a,b,c,d=map(Vector,points)
            for loop,uv in zip(f.loops,((0,0),((b-a).length,0),((b-a).length,(d-a).length),(0,(d-a).length))):
                loop[layer].uv=uv
    for k,holes in cuts.items():
        if k in discard:
            continue
        f=faces[k]
        patches=[(0.,1.,0.,1.)]
        for hole in sorted(holes,key=lambda a:(a[2],a[0])):
            patches=[part for p in patches for part in subtract_rect(p,hole)]
        discard.add(k)
        a,b,c,d=(v.co.copy() for v in f.verts)
        if layer:
            A,B,C,D=(loop[layer].uv.copy() for loop in f.loops)
        for l,r,z,t in patches:
            corners=((l,z),(r,z),(r,t),(l,t))
            new=bm.faces.new([bm.verts.new(a+(b-a)*x+(d-a)*y) for x,y in corners])
            new.material_index=f.material_index
            if layer:
                for loop,(x,y) in zip(new.loops,corners):
                    loop[layer].uv=A+(B-A)*x+(D-A)*y
    if discard:
        bmesh.ops.delete(bm,geom=[faces[k] for k in sorted(discard)],context='FACES')
    for bay in rooms:
        dress_bay(bay,emit)
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj['HHUC_openings']=len(rooms)
    obj['HHUC_cut_faces']=len(cuts)
    mesh['HHUC_glazed']=True


def open_campus_windows():
    bpy.context.view_layer.update()
    make_windows()
    objects=sorted((o for o in s.objects if o.type=='MESH' and not o.hide_render
                    and not o.name.startswith(('远景体量 · ','南界外 · '))),
                   key=lambda o:o.name)
    sources=defaultdict(list)
    for o in objects:
        if o.name=='厚德东梯 · 弧窗平台与双跑梯' or any(m and m.get('HHUC_window') for m in o.data.materials):
            sources[o.data].append(o)
    work=[]
    lookup=defaultdict(list)
    stats=Counter()
    for mesh,users in sources.items():
        obj=users[0]
        group=obj.users_collection[0].name.split(' ')[0]
        slots=[i for i,m in enumerate(mesh.materials) if m and m.get('HHUC_window')]
        discard=set()
        arrays=mesh_arrays(obj)
        bays,num=windows_for(obj,group,slots,*arrays,discard)
        if group in ('41','42','43','44','45'):
            # Previous flat curtain graphics on the exterior face.
            old=[i for i,m in enumerate(mesh.materials) if m and m.name in ('英才 | 旧白窗帘','英才 | 窗帘背光')]
            discard.update(int(i) for i in np.flatnonzero(np.isin(arrays[-1],old)))
        stats['panes']+=num*len(users)
        stats['bays']+=len(bays)*len(users)
        work.append((obj,users,group,slots,discard,bays))
        for ob in users:
            # Balcony sections are linked meshes. Cut their host dormitory
            # wall for every placement, not just the first instance.
            target=ob.users_collection[0].name.split(' ')[0]
            if ob==obj:
                lookup[target].extend(bays)
                continue
            xf=inv@ob.matrix_world@obj.matrix_world.inverted()@W
            for bay in bays:
                l,r,b,t=bay.rect
                points=np.asarray([xf@Vector(bay.world(x,0,z)) for x,z in ((l,b),(r,b),(r,t),(l,t))])
                lookup[target].append(WindowBay(ob,bay.index,points,target))
    processed=[]
    for obj,users,group,slots,discard,bays in work:
        arrays=mesh_arrays(obj)
        # Sides of the same wing can be separate objects sharing one solid
        # infill. Solid dormitory bodies likewise sit behind linked balconies.
        across=group in ('26','80') or '楼体、山墙' in obj.name
        tests=lookup[group] if across else bays
        cuts=wall_cuts(obj,arrays,tests,slots,discard)
        processed.append((obj,users,group,discard,bays,cuts))
    for i,(obj,users,group,discard,bays,cuts) in enumerate(processed):
        rooms=[q for q in bays if q.hit or q.tower or '阳台组' in obj.name]
        if cuts or discard or rooms:
            rebuild_window_mesh(obj,cuts,discard,rooms)
            stats['meshes']+=1
            stats['insets']+=len(rooms)*len(users)
            stats['cut_faces']+=len(cuts)
        if i%25==0 or group in ('26','80','45'):
            print('HHUC WINDOWS',i,obj.name,len(bays),len(rooms),len(cuts),flush=True)
    bpy.context.view_layer.update()
    print('HHUC OPENINGS',dict(stats),flush=True)
    s['HHUC_window_stats']=dict(stats)


def open_special_bays():
    # The stadium-facing library return and the two green stair screens
    # have different material families and are independent of the sash pass.
    names=('北门 · 翡翠玻璃三列分格、线脚和十字圆窗',
           '后勤区 · 泳池北岸架空廊与绿色玻璃梯间',
           '商院门口所见 · 转角四层侧门、玻璃棚和台阶','球场端墙 · 转角窄窗')
    stats=Counter(dict(s['HHUC_window_stats']))
    for name in names:
        ob=s.objects[name]
        group=ob.users_collection[0].name.split(' ')[0]
        slots=[]
        for i,m in enumerate(ob.data.materials):
            if re.fullmatch(r'北门 · 翠色反射玻璃|北排楼 · 绿玻璃|阅览窗\d+',m.name):
                slots.append(i)
                if not m.get('HHUC_window'):
                    window_optics(m)
        arrays=mesh_arrays(ob)
        discard=set()
        bays,num=windows_for(ob,group,slots,*arrays,discard)
        # Open the adjacent end wall too, where it was flushed to a separate mesh.
        cut_hosts=[ob]
        if name.startswith('球场端墙'):
            cut_hosts.append(s.objects[names[2]])
        jobs=[]
        for host in cut_hosts:
            old=bool(host.data.get('HHUC_glazed'))
            info=arrays if host==ob else mesh_arrays(host)
            cuts=wall_cuts(host,info,bays,slots if host==ob else [],discard)
            jobs.append((host,cuts,old))
        rooms=[q for q in bays if q.hit]
        for host,cuts,old in jobs:
            if host!=ob and not cuts:
                continue
            previous=int(host.get('HHUC_openings',0)),int(host.get('HHUC_cut_faces',0))
            rebuild_window_mesh(host,cuts,discard if host==ob else set(),rooms if host==ob else [])
            host['HHUC_openings']+=previous[0]
            host['HHUC_cut_faces']+=previous[1]
            stats['meshes']+=int(not old)
            stats['cut_faces']+=len(cuts)
        stats['insets']+=len(rooms)
        stats['panes']+=num
        stats['bays']+=len(bays)
        print('HHUC SPECIAL',name,num,len(bays),len(rooms),flush=True)
    s['HHUC_window_stats']=dict(stats)
    print('HHUC FINAL WINDOWS',dict(stats),flush=True)
    bpy.context.view_layer.update()


open_campus_windows()
open_special_bays()
