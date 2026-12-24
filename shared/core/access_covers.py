"""Fit access covers after the final road grades and verges have been assembled."""
import bmesh
from mathutils.geometry import delaunay_2d_cdt
from mathutils.bvhtree import BVHTree


def fit_access_covers():
    plaza = "路口 · 停车线、树池与石材侧石"
    walk = "转角圆弧路缘和东侧人行道"
    display = "展廊 · 瓷砖台座、井盖与检修口"
    north = "活动中心 · 林荫路、门前网格线与长廊下的排水井"
    road = "两条校道 · 路面与缩缝"
    drains = "校道 · 井盖与雨水篦子"
    # For each surface, the height below selects its original top face only.
    # Actual rim heights are obtained by evaluating that face's fitted plane.
    bays = [(plaza,.058,[(30.55,73.33,.329,0),(52.96,73.33,.329,0)]),
            (walk,.145,[(56.50,97.92,.282,0)]+
             [(x,y,w,d) for y in (103.64,116.30)
              for x,w,d in ((56.88,.365,0),(57.934,.2885,.356))]),
            (north,.102,[(x,178.725,.32,0) for x in (3.671,-16.31,-30.576)]),
            (road,.121,[(-139,64.9,.392,0),(-96.77,66.4,.392,0)]),
            (road,.149,[(302.44,59.3,.392,0),(249.57,61.4,.392,0)])]
    old = {plaza:plaza, walk:display, north:north, road:drains}
    checks=[]

    def edit(obj):
        bm=bmesh.new()
        bm.from_mesh(obj.data)
        return bm, inv @ obj.matrix_world

    def commit(obj,bm):
        bm.normal_update()
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()

    def retire(name,footprints):
        obj=s.objects[name]
        bm,xf=edit(obj)
        discard=set()
        for v in bm.verts:
            x,y,z=xf @ v.co
            for cx,cy,r,d in footprints:
                if abs(x-cx)<r+.0003 and abs(y-cy)<(d or r)+.0003:
                    discard.add(v)
                    break
        # Do not cut a kerbstone, planting bed or survey polygon by accident.
        assert discard and all(e.other_vert(v) in discard for v in discard for e in v.link_edges),name
        bmesh.ops.delete(bm,geom=list(discard),context='VERTS')
        commit(obj,bm)

    for host in old:
        shapes=[cover for name,z,covers in bays if name==host for cover in covers]
        if host==plaza:
            # A third legacy disc was completely buried under the grass island.
            shapes.append((21.268,73.33,.329,0))
        retire(old[host],shapes)

    def inset(name,datum,shapes):
        obj=s.objects[name]
        bm,xf=edit(obj)
        back=xf.inverted()
        uv=bm.loops.layers.uv.active
        candidates=[f for f in bm.faces if f.normal.z>.9 and f.calc_area()>60
                    and abs((xf @ f.calc_center_median()).z-datum)<.0001]
        face=max(candidates,key=lambda f:f.calc_area())
        original=list(face.verts)
        surface=face.material_index
        points=np.array([xf @ v.co for v in original],dtype=float)
        design=np.column_stack([points[:,:2],np.ones(len(points))])
        plane=np.linalg.lstsq(design,points[:,2],rcond=None)[0]
        assert np.max(np.abs(design @ plane-points[:,2]))<.00003
        # Retain the original continuous texture projection across all triangles.
        mapping=np.linalg.lstsq(design,np.array([loop[uv].uv[:] for loop in face.loops]),rcond=None)[0]
        def level(x,y):
            return plane[0]*x+plane[1]*y+plane[2]
        def slot(label):
            index=obj.data.materials.find(label)
            if index<0:
                obj.data.materials.append(M[label])
                index=len(obj.data.materials)-1
            return index
        metal=slot("校道 · 铸铁")
        gap=slot("黑色密封胶")
        edge=slot("深灰包边")
        def vertex(x,y,depth=0):
            return bm.verts.new(back @ Vector((x,y,level(x,y)-depth)))
        def patch(vs,material):
            f=bm.faces.new(vs)
            f.material_index=material
            for loop in f.loops:
                x,y,z=xf @ loop.vert.co
                loop[uv].uv=tuple(np.array([x,y,1]) @ mapping)
        def outline(x,y,r,d,inset):
            if d:
                return [(x+a*(r-inset),y+b*(d-inset)) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
            return [(x+(r-inset)*cos(i*tau/64),y+(r-inset)*sin(i*tau/64)) for i in range(64)]
        outlines=[outline(*shape,0) for shape in shapes]
        # Retriangulate only the host top. Reuse the boundary vertices and
        # share the cut edges with the frames, avoiding coplanar decals.
        loops=[list(map(tuple,points[:,:2]))]+outlines
        xy=[]
        contours=[]
        for loop in loops:
            contours.append(list(range(len(xy),len(xy)+len(loop))))
            xy.extend(Vector(p) for p in loop)
        out,_,tris,sources,_,inside=delaunay_2d_cdt(xy,[],contours,1,.000003)
        assert len(out)==len(xy) and all(len(i)==1 for i in sources),name
        pool=original+[vertex(x,y) for loop in outlines for x,y in loop]
        bm.faces.remove(face)
        for tri,regions in zip(tris,inside):
            if set(regions)=={0}:
                patch([pool[sources[j][0]] for j in tri],surface)
        for index,(x,y,r,d) in enumerate(shapes):
            last=[pool[j] for j in contours[index+1]]
            # Millimetres below grade. The frame, seam, lid and raised grip
            # pattern never cross the surrounding finished surface.
            for inset_mm,depth_mm,mat_id in ((3,1.1,gap),(6,.25,edge),(26,.25,metal),
                                          (29,3.8,edge),(34,3.8,gap),(37,1.8,edge)):
                row=[vertex(a,b,depth_mm*.001) for a,b in outline(x,y,r,d,inset_mm*.001)]
                for i in range(len(last)):
                    patch([last[i-1],last[i],row[i],row[i-1]],mat_id)
                last=row
            patch(last,metal if not d else surface)
            def detail(cx,cy,width,length,depth,mat_id):
                pts=[(-width,-length),(width,-length),(width,length),(-width,length)]
                base=[vertex(cx+a,cy+b,.0018) for a,b in pts]
                cap=[vertex(cx+a*.88,cy+b*.86,depth) for a,b in pts]
                for i in range(4):
                    patch([base[i-1],base[i],cap[i],cap[i-1]],mat_id)
                patch(cap,mat_id)
            if not d:
                for j in range(-6,7):
                    for i in range(-6,7):
                        dx,dy=(i+.5*(j%2))*.056,j*.046
                        if hypot(dx,dy)>r-.07 or (j==0 and abs(dx)>.145):
                            continue
                        a,b=(.016,.0045) if (i+j)%2 else (.0045,.016)
                        detail(x+dx,y+dy,a,b,.00022,edge)
            for sign in (-1,1):
                detail(x+sign*(r-.088),y,.010,.024,.0011,gap)
            checks.append((name,x,y,r,d,tuple(plane)))
        commit(obj,bm)

    for name,datum,shapes in bays:
        inset(name,datum,shapes)
    limits=[]
    for name in old:
        obj=s.objects[name]
        xf=inv @ obj.matrix_world
        tree=BVHTree.FromPolygons([xf @ v.co for v in obj.data.vertices],
                                 [tuple(f.vertices) for f in obj.data.polygons])
        for host,x,y,r,d,plane in checks:
            if host!=name:
                continue
            for a in range(16):
                angle=tau*a/16
                for shift in (.012,-.012,-.032,-.065,-r):
                    px,py=x+(r+shift)*cos(angle),y+((d or r)+shift)*sin(angle)
                    z=plane[0]*px+plane[1]*py+plane[2]
                    hit=tree.ray_cast(Vector((px,py,z+.023)),Vector((0,0,-1)),.036)[0]
                    assert hit is not None,(name,x,y,a,shift)
                    limits.append(1000*(hit.z-z))
    assert len(checks)==14 and min(limits)>-4.1 and max(limits)<.08,(min(limits),max(limits))
    return dict(covers=len(checks),samples=len(limits),
                highest_mm=round(float(max(limits)),3),lowest_mm=round(float(min(limits)),3))


cover_report=fit_access_covers()
print("INSET ACCESS COVERS",cover_report,flush=True)
