"""Full-length west garden studies. Coordinates are (right, down, towards
the viewer) in the approved elevations. Both surfaces of every section are
built in space. Only the visible front receives the measured incisions.
"""
component("survey_detail")
from pathlib import Path


def stone_curve(keys, t):
    """Shape-preserving Hermite sections, including the tips of fingers."""
    a = np.asarray(keys, dtype=float)
    x, y = a[:, 0], a[:, 1:]
    dt = np.diff(x)[:, None]
    slopes = np.diff(y, axis=0)/dt
    m = np.vstack((slopes[0], (slopes[:-1]+slopes[1:])*.5, slopes[-1]))
    m[1:-1] = np.where(slopes[1:]*slopes[:-1] <= 0, 0, np.sign(m[1:-1]) *
                       np.minimum(abs(m[1:-1]), 2*np.minimum(abs(slopes[1:]), abs(slopes[:-1]))))
    i = np.clip(np.searchsorted(x, t)-1, 0, len(x)-2)
    f = (t-x[i])[:, None]/dt[i]
    return y[i]+(y[i+1]-y[i])*f*f*(3-2*f)+f*(1-f)*dt[i]*((1-f)*m[i]-f*m[i+1])


def stone_lookup(a, x, y):
    x, y = np.clip(x, 0, a.shape[1]-1.01), np.clip(y, 0, a.shape[0]-1.01)
    i, j = x.astype('i'), y.astype('i')
    u, v = x-i, y-j
    return ((a[j,i]*(1-u)+a[j,i+1]*u)*(1-v)+(a[j+1,i]*(1-u)+a[j+1,i+1]*u)*v)


def stone_fade(x):
    a = np.clip(x, 0, 1)
    return a*a*(3-2*a)


def stone_noise(x,y,z,period,seed):
    """Continuous, non-repeating value noise in carving space."""
    x,y,z = [q/period for q in (x,y,z)]
    ix,iy,iz = [np.floor(q).astype("i") for q in (x,y,z)]
    u,v,w = [stone_fade(q-np.floor(q)) for q in (x,y,z)]
    def val(i,j,k):
        h = (ix+i)*21347+(iy+j)*7231+(iz+k)*47389+seed
        h = (h^(h>>13))*1274126177
        return ((h^(h>>16))&65535)/32767.5-1
    def plane(k):
        return ((1-u)*val(0,0,k)+u*val(1,0,k))*(1-v)+((1-u)*val(0,1,k)+u*val(1,1,k))*v
    return (1-w)*plane(0)+w*plane(1)


def stone_rock(x,t,z):
    return sum(gain*stone_noise(x,t,z,period,seed) for period,gain,seed in
               ((67,9.8,719),(29,6,819),(14,3,721),(6.4,1.9,491),(3.2,.86,501)))


class StoneStudy:
    """Loft components along either drawing axis, or along a 3D curve.
    Each component is capped. Front visibility is shared across object slots.
    """
    def __init__(self, key, frame, scale, mid, floor):
        self.key, self.frame, self.scale = key, frame, scale
        self.mid, self.floor = mid, floor
        self.slots = {}
        self.shirts = []
        self.trousers = set()
        self.slot = 'body'
        with np.load(Path(__file__).parent/'stone-forms.npz') as data:
            self.relief = data[key+'_chisel'].astype('f')/15
        self.atlas_x = 0 if key=='pair' else 975

    def grid(self, xyz, strength=1):
        xyz = np.asarray(xyz, dtype='f')
        # Orient both the shell and its end caps in the left-handed drawing frame.
        u = np.roll(xyz,-1,axis=1)-xyz
        v = np.gradient(xyz,axis=0)
        if np.sum(np.cross(u,v)*(xyz-xyz.mean(axis=1,keepdims=True))) > 0:
            xyz = xyz[:, ::-1].copy()
        self.slots.setdefault(self.slot, []).append((xyz,strength))

    def loft(self, levels, n=96, step=1.75, *, cross=False, shape=1, flutes=0,
             skew=0, sculpt=None, strength=1, shirt=False):
        # Stations: drawing ordinate, left and right edges, centre depth, half depth.
        t = np.linspace(levels[0][0], levels[-1][0], max(9, round((levels[-1][0]-levels[0][0])/step)+1))
        lo, hi, mid, thick = stone_curve(levels,t).T[:,:,None]
        t = t[:,None]
        a = np.arange(n)[None,:]*tau/n
        u, c = np.sin(a), np.cos(a)
        # Radial superellipse sampling avoids a long, flat central polygon on
        # the stone when a nearly rectangular cross-section is requested.
        factor = (abs(u)**(2/shape)+abs(c)**(2/shape))**(-shape*.5)
        def power(z):
            return z*factor
        wave = flutes*(np.sin(9*a+.013*t)+.57*np.sin(15*a-.017*t)+.26*np.cos(23*a+.041*t))
        width = np.maximum(.15,(hi-lo)*.5)
        x = (lo+hi)*.5+power(u)*(width+wave*np.minimum(1,width/32))
        z = mid+power(c)*(np.maximum(.16,thick)+wave*np.minimum(1,thick/34))+skew*(x-(lo+hi)*.5)
        t = np.broadcast_to(t,x.shape).copy()
        if cross:
            x,t = t,x
        if sculpt:
            x,t,z = sculpt(x,t,z,u,c)
        self.grid(np.stack((x,t,z),axis=-1),strength)
        if shirt:
            self.shirts.append(self.slots[self.slot][-1][0])

    def cord(self, path, radius, n=14, steps=5, strength=.3):
        p = np.column_stack((path,np.broadcast_to(radius,len(path))))
        dist = np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,:3],axis=0),axis=1))]
        q = stone_curve(np.column_stack((dist,p)),np.linspace(0,dist[-1],steps*(len(p)-1)+1))
        axis = np.gradient(q[:,:3],axis=0)
        axis /= np.maximum(1e-8,np.linalg.norm(axis,axis=1,keepdims=True))
        side = np.eye(3)[np.argmin(abs(axis[0]))]
        frames = []
        for direction in axis:
            other = np.cross(direction,side)
            other /= max(1e-8,np.linalg.norm(other))
            side = np.cross(other,direction)
            frames.append([side,other])
        a = np.arange(n)*tau/n
        ring = np.einsum('rki,kn->rni',np.array(frames),np.array([np.cos(a),np.sin(a)]))
        self.grid(q[:,None,:3]+q[:,None,3:]*ring,strength)

    def oval(self, pos, size, n=36, strength=.75):
        t = np.linspace(-pi/2+.025,pi/2-.025,n//2+1)[:,None]
        a = np.arange(n)*tau/n
        unit = np.stack(np.broadcast_arrays(np.cos(t)*np.sin(a), np.sin(t), np.cos(t)*np.cos(a)),axis=-1)
        self.grid(np.array(pos)+np.array(size)*unit,strength)

    def button(self,x,t,radius):
        """Seat each button in its shirt, including the local cloth relief."""
        nearest = None
        for grid in self.shirts:
            xx,tt,zz = grid.reshape(-1,3).T
            distance = (xx-x)**2+(tt-t)**2
            loc = (distance<26)&(zz>0)
            if not np.any(loc):
                continue
            weight = 1/(.24+distance[loc])
            local = np.average(zz[loc],weights=weight)
            nearest = local if nearest is None else max(nearest,local)
        assert nearest is not None,(x,t)
        surface = nearest+float(stone_lookup(self.relief,np.asarray(x),np.asarray(t)))
        self.oval((x,t,surface-.45),(radius,radius*1.04,3.4),28,.05)

    def carve(self, labels, material):
        # Keep the faces behind the book, bird and hands free from ghost patterns.
        depth = np.full_like(self.relief,-2000)
        for parts in self.slots.values():
            for q,_ in parts:
                x,y,z = q.reshape(-1,3).T
                np.maximum.at(depth,(np.rint(y).astype('i'),np.rint(x).astype('i')),z)
        for axis in (0,1):
            depth = np.maximum.reduce([np.roll(depth,k,axis) for k in (-1,0,1)])
        for slot,parts in self.slots.items():
            points, masks, indices, sizes = [],[],[],[]
            at = 0
            for pts, strength in parts:
                rows,n = pts.shape[:2]
                xyz = pts.reshape(-1,3).copy()
                x,t,z = xyz.T
                facing = -np.cross(np.roll(pts,-1,axis=1)-np.roll(pts,1,axis=1),
                                   np.gradient(pts,axis=0)).reshape(-1,3)
                dot = facing[:,2]/np.maximum(1e-7,np.linalg.norm(facing,axis=1))
                gap = stone_lookup(depth,x,t)-z
                cover = stone_fade((17-gap)/12)*stone_fade((dot+.04)/.48)
                z += strength*cover*stone_lookup(self.relief,x,t)
                front = (dot>.015)&(gap<9)&(strength>.09)
                if id(pts) in self.trousers:
                    # No silhouettes of the hands, cane or flight feathers in
                    # the trouser fabric, even at grazing camera angles.
                    rear = (1-stone_fade((x-390)/95))*stone_fade((t-826)/47)*stone_fade((1110-t)/54)
                    cane = stone_fade((38-abs(x-(445+.022*(t-725))))/17)*stone_fade((1345-t)/43)
                    hand = stone_fade((83-abs(x-459))/28)*stone_fade((868-t)/57)
                    coat = stone_fade((x-695)/30)*stone_fade((1120-t)/56)
                    k = np.maximum.reduce((rear,cane,hand,coat))
                    front &= k<.48
                    z += (pts.reshape(-1,3)[:,2]-z)*k
                if self.key=="reader":
                    # Do not emboss the edge of the book onto the blouse or
                    # the outline of the legs onto the rock behind them.
                    if strength>1.2:
                        seat = (z<247)&(x>439)&(x<674)&(t>775)&(t<1110)
                        front &= ~seat
                        z[seat] = pts.reshape(-1,3)[seat,2]
                    if any(pts is field for field in self.shirts):
                        # Blend back a continuous, unprinted shirt beneath the book.
                        k = stone_fade((t-365)/36)*stone_fade((516-t)/29)
                        z += (pts.reshape(-1,3)[:,2]-z)*k
                masks.append(front)
                points.append(xyz)
                base = np.arange((rows-1)*n,dtype='i').reshape(-1,n)+at
                nxt = np.roll(base,-1,axis=1)
                indices.extend((np.stack([base,nxt,nxt+n,base+n],axis=-1).ravel(),
                                at+np.arange(n-1,-1,-1,dtype='i'),at+(rows-1)*n+np.arange(n,dtype='i')))
                sizes.extend((np.full(base.size,4,'i'),np.array([n,n],'i')))
                at += len(x)
            self.finish(labels[slot],material,np.concatenate(points),np.concatenate(masks),
                        np.concatenate(indices),np.concatenate(sizes),len(parts))

    def finish(self, label, material, xyz, visible, indices, sizes, count):
        old = s.objects.get(label)
        if not old and label=="西园 · 捧书坐像":
            old = s.objects["西园 · 林间坐像轮廓推定"]
        me = bpy.data.meshes.new("白石精雕")
        if old:
            prior = old.data
            old.data = me
            old.name = label
            old.modifiers.clear()
            if not prior.users:
                bpy.data.meshes.remove(prior)
        else:
            old = bpy.data.objects.new(label,me)
            s.objects["西园 · 捧书坐像"].users_collection[0].objects.link(old)
        me.name = label
        old.matrix_world = self.frame
        old["全景对照"] = "scRight" if self.key=="pair" else "scLeft"
        old["造型依据"] = "确认的全身造型图与实拍，背面、厚度、被遮挡处推定"
        old["实体分件"] = count
        x,t,z = xyz.T
        co = np.stack((x-self.mid,-z,self.floor-t),axis=1)*self.scale
        starts = (np.cumsum(sizes)-sizes).astype('i')
        me.vertices.add(len(x))
        me.vertices.foreach_set("co",co.astype('f').ravel())
        me.loops.add(len(indices))
        me.loops.foreach_set("vertex_index",indices)
        me.polygons.add(len(starts))
        me.polygons.foreach_set("loop_start",starts)
        me.polygons.foreach_set("use_smooth",sizes==4)
        me.materials.append(material)
        me.update(calc_edges=True)
        # Reverse, hidden faces and steep tangent areas use neutral mineral grain.
        norm = np.empty((len(starts),3),'f')
        me.polygons.foreach_get("normal",norm.ravel())
        axis = np.repeat(np.argmax(abs(norm),axis=1),sizes)
        p = xyz[indices]
        xy = np.stack((np.where(axis==0,p[:,2],p[:,0]),np.where(axis==2,p[:,2],p[:,1])),axis=1)
        tile = np.floor(xy[starts]/186)
        rough = label=="师生 · 凿毛整石座"
        stone_base = np.where((rough | ((self.key=="reader") & (p[:,1]>680) & (p[:,2]<204))),1420,420)
        uv = np.clip(xy-np.repeat(tile,sizes,axis=0)*186,-46,236)+[0,1660]
        uv[:,0] += stone_base
        face = np.logical_and.reduceat(visible[indices],starts)&(norm[:,1]<-.04)
        use = np.repeat(face,sizes)
        uv[use] = p[use,:2]+[self.atlas_x+.5,.5]
        uv[:,1] = 2048-uv[:,1]
        assert np.isfinite(uv).all() and uv.min()>0 and uv.max()<2048, label
        me.uv_layers.new(name="Carving").data.foreach_set("uv",(uv/2048).astype('f').ravel())
        me.update()
        print("WEST STONE",label,len(x),"vertices",count,"parts",flush=True)
        return old
