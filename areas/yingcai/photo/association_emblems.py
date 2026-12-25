"""Blender reliefs for the two image-generated marks beside room 215.

Read the supplied alpha contours in their own pixel coordinates. The small
directory and the large wall sign use exactly the same ESTA outline.
"""


def yingcai_relief_loops(mask):
    # Follow the oriented boundary of occupied pixels, keeping internal voids.
    # The source PNG files are read-only. Only the 3D profile is simplified.
    h,w=mask.shape
    stride=w+1
    edges={}
    for axis,step in ((0,1),(1,-stride)):
        y,x=np.where(np.diff(mask,axis=axis))
        after=mask[y+(axis==0),x+(axis==1)]
        start=(y+1)*stride+x+1
        if axis==0:
            start-=1
        for i,r in zip(start.tolist(),after.tolist()):
            p,q=(i,i+step) if r else (i+step,i)
            edges.setdefault(p,[]).append(q)

    def simplify(vertices):
        # The tolerance is below one millimetre on both wall reliefs.
        if len(vertices)<3:
            return vertices[:-1].tolist()
        dx,dy=vertices[-1]-vertices[0]
        ux,uy=(vertices-vertices[0]).T
        distance=np.abs(ux*dy-uy*dx)
        pivot=distance.argmax()
        if distance[pivot]<1.75*max(1.,np.hypot(dx,dy)):
            return [vertices[0].tolist()]
        return simplify(vertices[:pivot+1])+simplify(vertices[pivot:])

    paths=[]
    while edges:
        first=p=next(iter(edges))
        points=[]
        while True:
            points.append((p%stride,p//stride))
            nxt=edges[p].pop()
            if not edges[p]:
                del edges[p]
            p=nxt
            if p==first:
                break
        if len(points)<32:
            continue
        v=np.asarray(points,dtype=np.int64)
        x,y=v.T
        if abs(x@np.roll(y,1)-y@np.roll(x,1))<240:
            continue
        k=((v-v[0])**2).sum(axis=1).argmax()
        path=simplify(v[:k+1])+simplify(np.vstack([v[k:],v[0]]))
        if len(path)>2:
            paths.append(path)
    return paths


def yingcai_relief_assets(folder):
    profiles={}
    for name in ('esta','mechanical'):
        image=bpy.data.images.load(str(folder/('yingcai-'+name+'.png')),check_existing=False)
        try:
            w,h=image.size
            pixels=np.empty(w*h*4,np.float32)
            image.pixels.foreach_get(pixels)
            rgba=pixels.reshape(h,w,4)[::-1]
            mask=rgba[:,:,3]>.5
            profiles[name]=yingcai_relief_loops(mask)
            if name=='mechanical':
                # The brighter blue face comes from the second ink in the PNG.
                profiles['cobalt']=yingcai_relief_loops(mask & (rgba[:,:,1]>.20))
        finally:
            bpy.data.images.remove(image)
    if not all(profiles.values()) or len(profiles['mechanical'])<3:
        raise ValueError('Missing sign profile or uncut mechanical emblem')
    return profiles


def yingcai_mount_relief(a,profiles,name,x,y,z,width,height,depth,ink,accent=None):
    def bounds(paths):
        pts=np.array([v for path in paths for v in path])
        return (pts.max(0)+pts.min(0))*.5,np.ptp(pts,axis=0)
    paths=profiles[name]
    a.caption('',x,y,z,width,height,ink,contours=[paths],depth=depth)
    if accent is not None:
        centre,size=bounds(paths)
        face=profiles['cobalt']
        fc,fs=bounds(face)
        dx,dz=(fc-centre)/size
        sx,sz=fs/size
        a.caption('',x+width*dx,y-depth+.0004,z-height*dz,width*sx,height*sz,
                  accent,contours=[face],depth=.0016)
