"""Seat repeated joinery in its own opening, in original component coordinates.

Only match stock rectangular joinery with a pane and both jambs. Quantities
below are the offsets used in the source builders, in millimetres. A balcony
rail, a curtain wall or a projecting masonry pilaster is not a window frame.
"""
from collections import Counter


def sash_profile(batch, width, depth, height):
    g=batch.zone
    if g in ("26","27","37") and width==45 and depth==59:
        return "classroom", .052, .141
    if g in {str(i) for i in range(112,133)}:
        if width==46 and depth==69:return "housing", .063, .127
        if width==62 and depth==74 and 1.8<height<2:return "graduate", .085, .152
    if g in ("142","143","145") and width==43 and depth==76:
        return "workshop", .055, .122
    if g in ("182","184","185","186","187") and width==41 and depth==73:
        return "annex", .090, .168
    if g=="80" and width==44 and depth==66:
        # Distances to the outer wall skin in hd_envelope. The south ribbon
        # and oval curtain wall already have a deep enough rebate.
        if batch.name.startswith("北翼 · 第"):return "houde",-.04,.042
        if "顶层退窗" in batch.name:return "houde",-.01,.078
        if "西翼 · 楼梯" in batch.name:return "houde",-.01,.068
        if "东翼 · 四层" in batch.name:return "houde",-.033,.052
    if g=="86" and (width,depth)==(55,68):
        # Wings, centre and south windows stand on five different planes.
        # Preserve the full-height stair glazing and the east curtain wall.
        stand={1953:.053,1972:.145,1988:.0495,1682:.0955,1980:.0975,2121:.0585}.get(round(1000*height))
        if stand is not None:return "zhuoyue",stand+.016,stand+.081
    return None


def seat_joinery(b):
    mesh=b.ob.data
    glass_slots={i for i,m in enumerate(mesh.materials) if m and
                 (m.get("HHUC_window") or m.name in ("厚德东梯 · 青灰夹胶","卓越外墙 · 蓝灰镀膜玻璃"))}
    if not glass_slots:return
    w,d,h=b.dims.T
    p=b.points
    surface=np.empty(len(mesh.polygons),np.int32)
    mesh.polygons.foreach_get("material_index",surface)
    vi=np.empty(len(mesh.loops),np.int32)
    mesh.loops.foreach_get("vertex_index",vi)
    sizes=np.diff(np.r_[b.starts,len(vi)])
    q=np.flatnonzero((sizes==4)&np.isin(surface,list(glass_slots)))
    if not len(q):return
    panes=vi[b.starts[q,None]+np.arange(4)]
    xyz=p[panes]
    mid=xyz.mean(axis=1)
    span=np.ptp(xyz[:,:,2],axis=1)
    lengths=np.linalg.norm(xyz[:,1,:2]-xyz[:,0,:2],axis=1)
    boxes=p[b.ids[:,None]+np.arange(8)]
    centre=boxes.mean(axis=1)
    inside=boxes[:,3]-boxes[:,0]
    inside/=np.maximum(1.e-7,np.linalg.norm(inside,axis=1))[:,None]
    uprights=np.flatnonzero((w>=38)&(w<=62)&(h>=345)&(d>=53)&(d<=94))
    moved=set()
    fixed=set()
    # A horizontal frame member across the bottom of both jambs anchors
    # a full band. The final room pass may have split the backing into faces.
    for i in uprights:
        if i in fixed:continue
        profile=sash_profile(b,w[i],d[i],h[i]*.001)
        if not profile:continue
        kind,projection,shift=profile
        u=inside[i]
        a=np.array([u[1],-u[0],0.])
        z0=boxes[i,:,2].min()
        z1=boxes[i,:,2].max()
        cross=(h==w[i])&(d==d[i])&(w>245)&(b.mats==b.mats[i])&(abs(centre[:,2]-z0-h*.0005)<.003)
        if kind=="classroom":
            cross=(h>=37)&(h<=46)&(d==59)&(w>245)&(b.mats==b.mats[i])&(abs(centre[:,2]-z0-h*.0005)<.003)
        if kind=="houde":cross=(h==47)&(d==68)&(w>245)&(b.mats==b.mats[i])&(abs(centre[:,2]-z0-.0235)<.003)
        rows=np.flatnonzero(cross)
        if not len(rows):continue
        dist=(centre[rows]-centre[i])@a
        edge=0.5*(w[rows]*.001-(w[i]*.001 if kind=="classroom" else .01 if kind!="houde" else 0))
        rows=rows[(abs(abs(dist)-edge)<.006)&(abs((centre[rows]-centre[i])@u)<.003)&((inside[rows]@u)>.999)]
        if not len(rows):continue
        j=rows[0]
        c=centre[j]
        half=w[j]*.0005
        # Adjacent same-sized lights may share a reveal. Match by projected
        # position, not by object order or world X/Y.
        near=(abs(mid[:,2]-(z0+z1)/2)<(z1-z0)/2)&(lengths>.145)&(span>.19)
        face_ids=np.flatnonzero(near)
        dif=mid[face_ids]-c
        panel_offset=-.0025 if kind=="classroom" else 0 if kind=="houde" else .017
        face_ids=face_ids[(abs(dif@a)+lengths[face_ids]/2<half+.012)&
                          (abs(dif@u-panel_offset)<.004)&(span[face_ids]<z1-z0+.01)]
        if not len(face_ids):continue
        sel=np.flatnonzero((centre[:,2]>=z0-.093)&(centre[:,2]<=z1+.097)&(h<=h[i]+160)&(w<=w[j]+340))
        x=(centre[sel]-c)@a
        y=(centre[sel]-c)@u
        take=(abs(x)+w[sel]*.0005<half+.15)&(inside[sel]@u>.999)
        x,y,sel=x[take],y[take],sel[take]
        same=(b.mats[sel]==b.mats[i])&(abs(y)<.004)&(d[sel]==d[i])&((w[sel]==w[i])|(h[sel]==w[i]))
        if kind=="houde":same|=(b.mats[sel]==b.mats[i])&(abs(y)<.003)&(d[sel]==68)&(h[sel]==47)
        if kind=="classroom":
            same|=(b.mats[sel]==b.mats[i])&(abs(y)<.036)&np.isin(d[sel],[36,58,59,73])
        if kind=="annex":
            same|=(b.mats[sel]==b.mats[i])&(abs(y+.008)<.003)&np.isin(d[sel],[64,84])
        members=sel[same]
        if len(members)<4 or i not in members or j not in members:continue
        if any(k in fixed for k in members):continue
        v=np.unique(panes[face_ids].ravel())
        if any(k in moved for k in v):continue
        non_overlap=abs((centre[members]-c)@a)
        if max(non_overlap)<half-.077:continue
        v=np.r_[v,(b.ids[members,None]+np.arange(8)).ravel()]
        p[v]+=shift*u
        moved.update(v)
        fixed.update(members)
        # Tuck the sill under the frame; retain a 20 mm drip and the
        # grilles in front. Their depth is independent of the sash section.
        sill_specs={"classroom":(250,59),"housing":(216,61),"annex":(288,76),
                    "workshop":(230,73),"houde":(284,61)}
        if kind in sill_specs:
            sd,sh=sill_specs[kind]
            for k in sel[(d[sel]==sd)&(abs(h[sel]-sh)<=(8 if kind=="classroom" else 0))&(abs(centre[sel,2]-z0)<.092)]:
                ids=b.ids[k]+np.arange(8)
                if k in fixed:continue
                depths=(p[ids]-c)@u
                target=projection-.021+(depths-depths.min())*.19/(sd*.001)
                p[ids]+=(target-depths)[:,None]*u
                fixed.add(k)
        # Avoid a second projecting frame around the classroom windows. The
        # main wall pass cut the old plaster box into individual return faces.
        if kind=="classroom":
            for k in sel[(d[sel]==174)&(abs(y+.031)<.003)]:
                if k in fixed:continue
                ids=b.ids[k]+np.arange(8)
                p[ids]+=.18*u
                fixed.add(k)
        b.mark("窗组")
        b.mark("玻璃",len(face_ids))
        b.mark("窗框",len(members))
    if b.zone in ("26","27","37") and b.stats:
        # Incomplete casing faces are left by the storey-height adjustment.
        # Project onto the local wall normal, keeping each vertex in its own bay.
        casing=[i for i,m in enumerate(mesh.materials) if m and "白釉条砖" in m.name]
        chosen=np.flatnonzero(np.isin(surface,casing))
        if len(chosen):
            idx=np.unique(np.concatenate([vi[b.starts[k]:b.starts[k]+sizes[k]] for k in chosen]))
            for i in uprights[(w[uprights]==45)&(d[uprights]==59)]:
                if i not in fixed:continue
                u=inside[i]
                proj=(p[idx]-centre[i])@u
                loc=idx[(abs(proj+.118)<.0008)&(abs(p[idx,2]-centre[i,2])<h[i]*.0005+.117)]
                p[loc]+=.157*u
    return b.stats


def seat_campus_windows():
    changes={}
    scanned=Counter()
    seen=set()
    for obj in sorted(s.objects,key=lambda o:o.name):
        if obj.type!="MESH" or obj.hide_render or obj.data in seen or not obj.users_collection:continue
        mesh=obj.data
        if not any(m and (m.get("HHUC_window") or "玻璃" in m.name or "夹胶" in m.name) for m in mesh.materials):continue
        seen.add(mesh)
        zone=obj.users_collection[0].name.split()[0]
        scanned[zone]+=1
        if zone not in {"26","27","37","80","86","142","143","145","182","184","185","186","187"} and not (zone.isdigit() and 112<=int(zone)<=132):continue
        batch=FittingBatch(obj)
        if seat_joinery(batch):
            batch.commit()
            obj["窗框内退复核"]=batch.stats["窗组"]
            changes[obj.name]={**batch.stats,"instances":mesh.users,"zone":zone}
    print("SASH REVIEW",sum(scanned.values()),len(changes),
          sum(r["窗组"]*r["instances"] for r in changes.values()),flush=True)
    return changes


sash_changes=seat_campus_windows()
