"""Measure the box primitives retained by the campus batch builder.

Operate on the original component axes, including mirrored modules. A casing,
its glazing, text and trim are positioned together relative to the support.
"""
class FittingBatch:
    def __init__(self, ob):
        self.ob = ob
        mesh = ob.data
        self.zone = ob.users_collection[0].name.split()[0]
        self.name = ob.name
        self.stats = {}
        self.raw = np.empty((len(mesh.vertices),3),np.float32)
        mesh.vertices.foreach_get("co",self.raw.ravel())
        self.points = self.raw.astype(float)
        self.starts = np.empty(len(mesh.polygons),np.int32)
        mesh.polygons.foreach_get("loop_start",self.starts)
        vi = np.empty(len(mesh.loops),np.int32)
        mesh.loops.foreach_get("vertex_index",vi)
        slot = np.empty(len(mesh.polygons),np.int32)
        mesh.polygons.foreach_get("material_index",slot)
        # Recognise complete box() face blocks. Avoid matching strips of
        # quads on cylinders, window decals, reliefs or curved surfaces.
        count = np.diff(np.r_[self.starts,len(vi)])
        p = np.where((self.starts[:-5]+23<len(vi)) & (count[:-5]==4)
                     & (count[5:]==4) & (slot[:-5]==slot[5:]))[0]
        a = self.starts[p]
        base = np.minimum(vi[a],vi[a+3])
        ok = (base+7<len(self.raw)) & (vi[a]+vi[a+3]==2*base+3)
        ok &= (np.minimum(vi[a+4],vi[a+7])==base+4)
        ok &= (np.minimum(vi[a+20],vi[a+23])==base+3)
        self.ids = base[ok]
        self.mats = np.array([m.name if m else '' for m in mesh.materials],object)[slot[p[ok]]]
        v = self.points[self.ids[:,None]+np.array([0,1,3,4])]
        length = np.linalg.norm(v[:,1:]-v[:,:1],axis=2)
        self.dims = np.rint(length*1000).astype(int)

    def find(self, material, w=0, d=0, h=0):
        mask = self.mats==material
        for col,value in enumerate((w,d,h)):
            if value:
                mask &= self.dims[:,col]==value
        return self.ids[mask]

    def mark(self,kind,n=1):
        if n:
            self.stats[kind] = self.stats.get(kind,0)+int(n)

    def fit(self, section, axis, back, face, label):
        # 'back' is the signed displacement of the support from the old
        # rear edge. 'face' is the finished projection, in metres.
        pts = self.points[section]
        axis = np.asarray(axis)
        axis = axis/np.linalg.norm(axis)
        u = (pts-pts[0])@axis
        depth = np.ptp(u)
        assert .004 < depth < .18, (self.name,label,depth)
        pts += (back+(u-u.min())*(face/depth-1))[:,None]*axis
        self.points[section] = pts
        self.mark(label)

    def commit(self):
        if not self.stats:
            return
        assert np.isfinite(self.points).all()
        self.ob.data.vertices.foreach_set('co',self.points.astype(np.float32).ravel())
        self.ob.data.update()


def fit_windows(b):
    # Width of member seen from the front, depth normal to glass, new depth.
    # Only paired jamb/head profiles are eligible. Curtain-wall mullions,
    # double-track sashes, sills and door lining through a wall stay intact.
    profiles = {
        '馆 | 黑铝': [(55,122,78)],
        '为学 | 静电喷涂铝框': [(49,135,80),(43,117,106)],
        '厚德 · 深绿窗框': [(55,92,66),(55,98,68)],
        '东区 · 氧化铝': [(55,92,68),(61,122,78),(47,84,64)],
        '深灰包边': [(55,92,68),(62,111,74)],
        '公寓 · 银灰铝框': [(55,92,68)],
        '细框': [(55,92,68)],
        '工训 · 铝合金': [(42,83,62)],
        '厚德 · 银白金属': [(55,92,68),(55,126,78),(47,84,64)],
        '东区 · 灰黑铝板': [(55,92,68)],
    }
    w,d,h = b.dims.T
    for mat,rules in profiles.items():
        if b.ob.data.materials.find(mat)<0:
            continue
        for width,depth,target in rules:
            match = (b.mats==mat)&(d==depth)
            upright = match&(w==width)&(h>=240)
            crossbar = match&(h==width)&(w>=240)
            if not upright.any() or not crossbar.any():
                continue
            ids = b.ids[upright|crossbar]
            loc = ids[:,None]+np.arange(8)
            pts = b.points[loc]
            # Library awin has offset glazing. The rebate is 53 mm behind
            # the original centre. Preserve the inside edge against the pane.
            direction = pts[:,3]-pts[:,0]
            shift = (1-target/depth)*direction
            if mat=='馆 | 黑铝':
                pts[:,[0,1,4,5]] += shift[:,None]
            else:
                pts[:,[0,1,4,5]] += shift[:,None]*.5
                pts[:,[2,3,6,7]] -= shift[:,None]*.5
            b.points[loc] = pts
            b.mark('窗框杆件',len(ids))


def fit_lights(b):
    pts = b.points
    down = (0,0,-1)
    for i in b.find('为学 · 哑光灯盘',d=347,h=50):
        # The ends of the nine louvres delimit both the 8- and 12-sided
        # tube versions. Recess the tray without flattening the round tubes.
        tail = b.find('为学 · 格栅反光铝',6,329,25)
        last = tail[np.searchsorted(tail,i)+8]
        assert last-i in (152,200), (b.name,last-i)
        pts[i:last+8,2] += .062
        b.mark('为学格栅灯')
    for i in b.find('英才内装 · 暖白钢板',1230,316,52):
        # Keep the circular tube section. Mount its carrier flush with the
        # plaster, and shorten only the vertical skirts and end caps.
        part = pts[i:i+80]
        assert abs(np.ptp(part[:,2])-.104)<.001
        top = part[:,2].max()
        part[:,2] = top+.014-(top-part[:,2])*.48
        for j in [16,44]:
            tube = part[j:j+20,2]
            tube[:] = top-.014+(tube-np.mean(tube))/.48*.72
        b.mark('英才双管灯')
    for i in b.find('工训 · 铝合金',1220,211,54):
        # The roof soffit sits 3 mm above the old tray, intermediate floors 8.
        gap = .003 if pts[i,2]+b.ob.location.z>10 else .008
        b.fit(slice(i,i+24),down,-gap-.001,.034,'工训吸顶灯')
    for length in (2980,2190):
        for i in b.find('馆内 | 缎面不锈钢',192,length,54):
            # Recess the steel trough. The two glass tubes and louvres
            # keep their full cross section under the plaster ceiling.
            part = pts[i:i+168]
            assert abs(np.ptp(part[:,2])-.078)<.001
            part[:,2] += (.069 if length==2980 else .077)-.015
            b.mark('图书馆阅览灯')


def fit_displays(b):
    pts = b.points
    if b.name.startswith('门厅 · 五联山水画'):
        # At x=-6.615 in the Houde local frame, 10.5 mm behind the old panel.
        for i in range(0,60,12):
            assert i in b.ids
            b.fit(slice(i,i+12),pts[i]-pts[i+3],-.011,.019,'厚德五联画')
    if '梯间挂画' in b.name:
        for i in b.find('馆内 | 搪瓷白',d=44):
            b.fit(slice(i,i+60),pts[i]-pts[i+3],0,.022,'图书馆挂画')
    if b.name.startswith('为学西天井'):
        for i in b.find('窗内 · 隐框',42,804,1186):
            b.fit(slice(i,i+12),pts[i+1]-pts[i],-.008,.018,'为学外廊画框')
    if b.name.startswith('英才科协 · 会议长桌'):
        for i in b.find('英才内装 · 白色印字',351,21,257):
            b.fit(slice(i-32,i+8),pts[i]-pts[i+3],-.006,.016,'英才会议室相框')
    if b.name.startswith('英才科协 · 咖啡屋创梦墙'):
        for size in [(23,185,143),(33,263,203)]:
            for i in b.find('英才内装 · 暖白钢板',*size):
                b.fit(slice(i,i+16),pts[i]-pts[i+1],0,.013,'咖啡屋相框')
    if b.name.startswith('英才大厅 · 门贴校徽'):
        for i in b.find('英才内装 · 疏散绿',377,80,154):
            b.fit(slice(i,None),pts[i+3]-pts[i],0,.024,'英才出口牌')
    if b.name.startswith('英才北翼') and '走廊与门窗' in b.name:
        for i in b.find('英才内装 · 疏散绿',549,37,216):
            b.fit(slice(i,None),pts[i]-pts[i+3],.007,.021,'英才层号')
    if b.zone=='223':
        for i in b.find('为学 · 通道门牌',363,42,124):
            b.fit(slice(i,i+16),pts[i]-pts[i+3],-.007,.014,'为学门牌')
    if b.name.startswith('英才大厅 · 机电学院双语展墙'):
        # Both walls are one batch. Split at actual panel backings so the
        # lettering, crest, borders and corner screws move with each panel.
        sections = []
        for size,depth,gap,kind in [
            ((2201,54,2648),.021,.0075,'院名展板'),((830,42,1188),.024,.0045,'机电展板'),
            ((1033,43,434),.019,.004,'银底蓝匾'),((815,73,1702),.029,0,'楼层索引'),
            ((10794,137,2820),0,0,'wall')]:
            for i in b.ids[(b.dims==size).all(axis=1)]:
                sections.append((i,depth,gap,kind))
        sections.sort()
        assert len(sections)==33
        for n,(i,depth,gap,kind) in enumerate(sections):
            if depth:
                end = sections[n+1][0] if n+1<len(sections) else None
                b.fit(slice(i,end),pts[i]-pts[i+3],-gap-.0005,depth,kind)


def fit_campus():
    changes = {}
    zones = set("41 44 61 62 63 64 80 82 84 86 91 92 93 99 100 121 122 123 124 125 126 127 132 140 141 184 185 186 187 204 206 222 223".split())
    for ob in s.objects:
        if ob.type!='MESH' or ob.hide_render or ob.data.users!=1 or not ob.users_collection:
            continue
        if ob.users_collection[0].name.split()[0] not in zones or len(ob.data.polygons)<6:
            continue
        batch = FittingBatch(ob)
        fit_windows(batch)
        fit_lights(batch)
        fit_displays(batch)
        batch.commit()
        if batch.stats:
            changes[ob.name] = batch.stats
    return changes


fitting_changes = fit_campus()
