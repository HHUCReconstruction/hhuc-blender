"""Reconcile the court lanes and planting with the final, assembled ground.

Panoramas 6, 7, 35, 36 and 41 show the fence returns and the low hedge.
31, 32 and 40 show the approach to the auditorium and the canteen frontage.
Individual root centres, kerb widths and transition grades are estimates.
"""
import bmesh
import numpy as np
from math import sin, pi
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

NET_TRACK = "运动场 · 围墙、树带及南北校道"
NET_POOL = "北区 · 窄路、泳池周界、后勤院车位和排水"
NET_HALL = "活动中心 · 林荫路、门前网格线与长廊下的排水井"
NET_ENTRY = "活动中心 · 林荫路沥青、黄网格与嵌平检修井"
NET_HE = "河苑 · 入口道路、公告栏、落叶与单车"
NET_NORTH = "北区 · 外围校道与北排球场参照"
NET_RES = "公寓区 · 楼间横道、草坪晾晒架、路沿和铺装"
NET_SOUTH = "南区 · 后巷、小路、屋后围墙和分段压顶"
NET_YARD = "校道 · 广场南缘道路、为学楼东侧路口与西门铺地"
NET_ASPH = "路面 | 沥青"
NET_OLD = "沿墙场地 · 旧混凝土"
NET_GRASS = "草地 | 冷季草"
NET_KERB = "校道 · 路缘石"
NET_EDITED = set()


def net_edit(label, operation):
    """Work in surveyed metres, leaving the original object and pivot intact."""
    ob = s.objects[label]
    mesh = ob.data
    assert mesh.users == 1
    xf = W.inverted() @ ob.matrix_world
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.transform(xf)
    bm.normal_update()
    uv = bm.loops.layers.uv.verify()

    def face(points, material):
        slot = mesh.materials.find(material)
        if slot < 0:
            slot = len(mesh.materials)
            mesh.materials.append(bpy.data.materials[material])
        f = bm.faces.new([bm.verts.new(p) for p in points])
        f.material_index = slot
        f.normal_update()
        tangent = Vector((-f.normal.y,f.normal.x,0)).normalized()
        for loop in f.loops:
            v = loop.vert.co
            loop[uv].uv = (v.x,v.y) if abs(f.normal.z)>.8 else (v.dot(tangent),v.z)

    def plate(x0,x1,y0,y1,z,m=NET_ASPH,base=None):
        if x1-x0<.0005 or y1-y0<.0005:
            return
        top = [(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]
        face(top,m)
        if base is not None:
            for p,q in zip(top,top[1:]+top[:1]):
                face([(*p[:2],base),(*q[:2],base),q,p],m)

    def trim(material, plan):
        # Subtract rectangles from horizontal faces only. Keep drain surrounds,
        # painted markings, slab returns and any graded transition intact.
        count = 0
        for f in list(bm.faces):
            if f.normal.z<.995 or mesh.materials[f.material_index].name != material or len(f.verts)!=4:
                continue
            pts = [v.co for v in f.verts]
            a,c,z = map(min,zip(*pts))
            b,d,h = map(max,zip(*pts))
            if h-z>.0003 or (b-a)*(d-c)<.2 or abs((b-a)*(d-c)-f.calc_area())>.003*f.calc_area():
                continue
            cuts = plan(a,b,c,d,z)
            if not cuts:
                continue
            rects = [(a,b,c,d)]
            for l,r,south,north in cuts:
                keep = []
                for x,u,y,v in rects:
                    i,j = max(l,x),min(r,u)
                    k,t = max(south,y),min(north,v)
                    if i>=j or k>=t:
                        keep.append((x,u,y,v))
                        continue
                    keep.extend([(x,i,y,v),(j,u,y,v),(i,j,y,k),(i,j,t,v)])
                rects = keep
            if rects == [(a,b,c,d)]:
                continue
            bm.faces.remove(f)
            count += 1
            for rect in rects:
                plate(*rect,z,material)
        assert count, (label,material)

    operation(bm,face,plate,trim)
    bm.transform(xf.inverted())
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    NET_EDITED.add(label)


def net_track():
    def track(bm,face,plate,trim):
        # Former north-south slab crossed both the volleyball fence and the
        # practice court. The way in is at the opening between the tree pits.
        def cuts(a,b,c,d,z):
            if abs(a+135.53)<.005:
                return [(a,b,c,d)]
            if abs(a+250.323)<.005:
                return [(-251,-234.216,72.41,76.33)]
        trim(NET_ASPH,cuts)
        sections = [(80.01,-141.30,-135.81,.083),
                    (81.16,-139.68,-133.27,.089),
                    (83.90,-136.78,-132.62,.092),
                    (86.40,-136.59,-132.62,.092),
                    (163.356,-136.59,-132.62,.111),
                    (168.083,-136.59,-132.62,.111),
                    (176.84,-136.59,-132.62,.092),
                    (180.75,-138.49,-134.28,.092),
                    (184.284,-138.49,-134.28,.092),
                    (226.8,-139.95,-134.30,.092),
                    (230.10,-139.95,-134.30,.092),
                    (234.7,-139.95,-134.30,.092)]
        for (y,l,r,h),(v,i,j,t) in zip(sections,sections[1:]):
            if y==163.356:
                continue
            face([(l,y,h),(r,y,h),(j,v,t),(i,v,t)],NET_ASPH)
        # Bring the end of the track-side lane back to the paved return.
        plate(-134.30,-132.27,229.564,231.938,.092)
        # Short splay joining the open gate to the lane. The old apron was
        # almost 4 cm below the main carriageway along a sharp vertical seam.
        face([(-144.55,74.50,.121),(-136.36,74.50,.121),
              (-136.36,80.01,.083),(-144.55,80.01,.083)],NET_ASPH)
    net_edit(NET_TRACK,track)

    def pool(bm,face,plate,trim):
        def court(a,b,c,d,z):
            if abs(c-180.75)<.01:
                return [(-136,-133.56,180,185),(-46.522,-41.,180,185)]
            if abs(a+41.91)<.01:
                return [(a,b,c,d)]
            if abs(c-189.404)<.01:
                return [(a,b,c,190.564)]
            if abs(a+22.104)<.01:
                return [(a,-21.291,208.211,d)]
            if abs(a+9.285)<.01:
                return [(3.048,b,c,d)]
        trim(NET_ASPH,court)
        def west(a,b,c,d,z):
            if abs(a+133.662)<.01:
                return [(a,b,c,d)]
            if abs(a+135.261)<.01:
                return [(a,-134.30,c,d)]
        trim(NET_OLD,west)
        # Pano 35: concrete goes right up to the tarmac by the open gate.
        face([(-48.03,184.284,.071),(-46.179,184.284,.071),
              (-46.179,185.746,.053),(-48.03,185.746,.053)],NET_OLD)
        face([(-134.28,180.75,.092),(-133.56,180.75,.071),
              (-133.56,184.284,.071),(-134.28,184.284,.092)],NET_ASPH)
        # Panorama 41: one continuous turn, with a curved return on the lawn
        # side. Share every change of grade across the full width, including
        # the strip between the two old, offset road edges.
        for v in bm.verts:
            p = v.co
            if -44.14<p.x<-43.28 and 183.63<p.y<184.12 and .06<p.z<.115:
                p.z += .102-(p.y-181.624)*.021/2.66-.100
            elif -133<p.x<-46.522 and 183.63<p.y<184.12 and .06<p.z<.115:
                p.z -= .029
        for y,v,h,t in [(180.75,181.624,.102,.102),(181.624,184.284,.102,.081)]:
            face([(-46.522,y,.071),(-44.522,y,h),(-44.522,v,t)],NET_ASPH)
            face([(-46.522,y,.071),(-44.522,v,t),(-46.522,v,.071)],NET_ASPH)
            edge = -42.637 if y==180.75 else -32.75
            face([(-44.522,y,h),(edge,y,h),(edge,v,t),(-44.522,v,t)],NET_ASPH)
        plate(-41.91,-32.75,184.284,184.533,.081)
        plate(-41.91,-41.59,184.533,189.651,.081)
        plate(-43.422,-42.637,176.546,180.75,.102)
        # The arc is tangent to both old straight runs. Cap the road edge
        # down to the soil, so there is no exposed underside at eye level.
        turn = [(-44.522+1.1*sin(i*pi/24),179.65+1.1*sin((12-i)*pi/24),.102)
                for i in range(13)]
        border = [(-46.522,180.75,.071)] + turn + [(-43.422,176.546,.102)]
        for u,v in zip(turn,turn[1:]):
            face([u,v,(-43.422,180.75,.102)],NET_ASPH)
        for u,v in zip(border,border[1:]):
            face([(*u[:2],-.02),(*v[:2],-.02),v,u],NET_ASPH)
        # Seat the verge against a continuous stone edge, following the
        # arc rather than exposing a vertical asphalt fascia above the lawn.
        def band(a,b,c,d):
            face([a,b,c,d],NET_KERB)
            face([(*a[:2],-.013),(*b[:2],-.013),b,a],NET_KERB)
            face([(*c[:2],-.013),(*d[:2],-.013),d,c],NET_KERB)
        outer = [(-44.522+.968*sin(i*pi/24),179.65+.968*sin((12-i)*pi/24),.164)
                 for i in range(13)]
        rim = [(*p[:2],.164) for p in turn]
        for a,b,c,d in zip(outer,outer[1:],rim[1:],rim):
            band(a,b,c,d)
            face([(-44.522,179.65,.121),(*b[:2],.121),(*a[:2],.121)],NET_GRASS)
        band((-43.554,179.65,.164),(-43.554,82.13,.164),
             (-43.422,82.13,.164),(-43.422,179.65,.164))
        # All turf panels share the same elevations at the arc centre.
        # End the bank at the fence and grade the last two metres up to it.
        bank = [(-48.92,-.011),(-46.84,-.011),(-46.522,.007),
                (-44.522,.121),(-43.554,.121)]
        for (x,h),(u,t) in zip(bank,bank[1:]):
            if x>=-46.84:
                face([(x,82.13,h),(u,82.13,t),(u,179.65,t),(x,179.65,h)],NET_GRASS)
            if u<=-44.522:
                r = .121 if u==-44.522 else .088
                face([(x,179.65,h),(u,179.65,t),(u,180.618,r),(x,180.618,.088)],NET_GRASS)
        for x,u,h,t in [(-48.92,-46.522,.131,.131),(-46.522,-44.522,.131,.164)]:
            band((x,180.618,h),(u,180.618,t),(u,180.75,t),(x,180.75,h))
        face([(-46.179,184.284,.065),(-41.91,184.284,.073),
              (-41.91,185.746,.057),(-46.179,185.746,.049)],NET_GRASS)
        face([(-46.179,185.746,.049),(-41.91,185.746,.057),
              (-41.91,187.87,-.011),(-46.179,187.87,-.011)],NET_GRASS)
        for i in range(83):
            x = -132.50 + i*1.012
            plate(x,x+1.008,180.642,180.748,.111,NET_KERB,-.015)
            if not -92.8<x<-89.4:
                plate(x,x+1.008,184.285,184.385,.106,NET_KERB,-.015)
        plate(-131.79,-48.93,179.46,180.641,.075,NET_GRASS,-.018)
        for x,u in [(-131.77,-92.17),(-89.48,-49.63)]:
            plate(x,u,184.386,184.98,.076,NET_GRASS,-.017)
        # Keep the drainage grates and the access to the equipment yard clear.
        plate(-32.75,-10.41,181.624,184.533,.111,NET_GRASS,-.013)
        plate(-32.75,-10.41,181.624,181.75,.173,NET_KERB,.083)
    net_edit(NET_POOL,pool)


def net_frontage():
    def foyer(bm,face,plate,trim):
        # The canteen apron used to bury the lawn, end benches and the
        # planters of the auditorium under 6 mm of asphalt on BOTH verges.
        def drive(a,b,c,d,z):
            if abs(a-51.37)<.005:
                return [(a,57.431,c,152.845),(a,52.451,228.147,d),
                        (55.78,66.04,182.355,d),(a,58.499,176.546,181.624)]
            if abs(a-3.048)<.005:
                return [(a,b,c,181.624),(51.37,b,c,d)]
            if abs(a+10.41)<.005:
                return [(a,b,c,181.624),(a,-7.616,184.533,190.564)]
        trim(NET_ASPH,drive)
        trim("广场 · 烧面石",lambda a,b,c,d,z:[(a,b,c,181.624)] if c<181 else [])
        # Pull the exposed kerb back to the actual grass line at the east end.
        for v in bm.verts:
            p=v.co
            if 176.86<p.y<177.11 and 15.30<p.x<53.4 and .085<p.z<.21:
                p.x = 15.38+(p.x-15.38)*.932
        for y,v in [(124.015,135.605),(141.615,152.845)]:
            plate(57.431,57.571,y,v,.184,"英才 · 旧花岗岩边石",.062)
        plate(51.37,57.571,152.845,152.988,.184,"英才 · 旧花岗岩边石",.062)
        plate(41.67,50.74,175.78,176.546,.106,NET_GRASS,.066)
        plate(41.67,50.74,176.546,176.88,.11,NET_GRASS,.076)
        plate(15.38,41.67,176.546,176.88,.111,NET_GRASS,.076)
    net_edit(NET_HE,foyer)

    def approach(bm,face,plate,trim):
        # Preserve all six yellow grid panels. The original short ramp fell
        # below the main road, leaving exposed ends of two stone kerbs.
        kerb = s.objects[NET_ENTRY].data.materials.find("英才 · 旧花岗岩边石")
        ends = {v for f in bm.faces if f.material_index==kerb for v in f.verts}
        for v in bm.verts:
            p=v.co
            if v in ends:
                if p.z>.24:
                    p.z=.184
                # Terminate both courses against the same inside face.
                if p.x>58.34:
                    p.x=57.431
                    continue
            if p.x>22.50:
                if p.x>58.70 and p.z<.08:
                    p.z=.098
                p.x=22.50+(p.x-22.50)*(57.431-22.50)/(58.784-22.50)
    net_edit(NET_ENTRY,approach)

    def hall(bm,face,plate,trim):
        def cuts(a,b,c,d,z):
            if abs(a+8.046)<.005:
                return [(a,11.197,c,d)]
            if abs(a-3.211)<.005:
                return [(a,b,c,181.624)]
            if abs(a+43.422)<.005:
                return [(a,b,176.546,d)]
            if abs(a+42.63)<.005:
                return [(a,b,176.546,d)]
        trim(NET_ASPH,cuts)
        for v in bm.verts:
            p=v.co
            # Two street lamp bases were still set in the through lane.
            if abs(p.x+40.01)<.36 and abs(p.y-137.01)<.36:
                p.x-=4.23
            elif abs(p.x+42)<.36 and abs(p.y-165.41)<.36:
                p.x-=2.15
    net_edit(NET_HALL,hall)

def net_joins():
    def dorm(bm,face,plate,trim):
        # Trim the three transverse carriageways at every through lane,
        # without disturbing the pale paved entrances beside the buildings.
        trim(NET_ASPH,lambda a,b,c,d,z: [(55.78,66.04,182.355,261.11),
              (112.893,116.989,118.61,246.618),(174.822,180.453,116.397,258.523),
              (236.544,240.664,121.673,219.712)] if b-a>120 else [])
    net_edit(NET_RES,dorm)

    def outer(bm,face,plate,trim):
        def cut(a,b,c,d,z):
            if abs(a-55.28)<.005:
                return [(55.28,66.196,124.015,235.826),
                        (55.78,66.04,182.355,261.11),(58.555,66.224,112.148,123.9)]
            if abs(a-387.17)<.005:
                return [(a,b,260.342,283.29)]
        trim(NET_ASPH,cut)
        # Short transition into the northern avenue. It previously exposed
        # a 115 mm strip of lower, old tarmac right across the carriageway.
        face([(58.555,123.90,.095),(66.196,123.90,.095),
              (66.196,124.015,.098),(58.555,124.015,.098)],NET_ASPH)
    net_edit(NET_NORTH,outer)

    def south(bm,face,plate,trim):
        def drives(a,b,c,d,z):
            if abs(a+60.176)<.004:
                return [(-49.894,b,c,d)]
            if abs(a+49.894)<.004 or abs(a-10.614)<.004:
                return [(-39.596,16.978,-52.436,-51.031)]
        trim(NET_OLD,drives)
        # Seat the drain grilles in the finished concrete, not above it.
        for v in bm.verts:
            p=v.co
            if -51.612<p.y<-51.149 and .062<p.z<.104 and any(
                    abs(p.x-x)<.42 for x in (-119.24,-86.401,-72.485,-55.88,-39.3,-23.212,
                                              -6.91,10.581,39.651,48.71)):
                p.z -= .021 if -39.596<p.x<16.978 else .026
        face([(-128.508,-51.056,.072),(-110.077,-51.056,.072),
              (-110.077,-50.715,.098),(-128.508,-50.715,.098)],NET_OLD)
    net_edit(NET_SOUTH,south)

    def yard(bm,face,plate,trim):
        def cut(a,b,c,d,z):
            if abs(a-61.58)<.005 and b>100:
                return [(61.58,66.6,21.995,26.415),(171.38,175.641,21.995,26.175),
                        (137.16,141.57,21.995,22.187)]
            if abs(a-61.58)<.005 and d-c>90:
                return [(62.16,66.6,-68.975,-64.305)]
        trim(NET_ASPH,cut)
    net_edit(NET_YARD,yard)

    def gym(bm,face,plate,trim):
        trim(NET_ASPH,lambda a,b,c,d,z:[(-219.519,-213.581,58.265,58.37),
                    (-152.519,-146.581,58.265,58.37)] if b-a>100 else [])
    net_edit("文体馆 · 附属用房、广场嵌带、旗杆与校道",gym)



def net_apron():
    # The porch is rotated relative to the street. Clip the old rectangular
    # wearing courses to its actual footprint, not its axis-aligned bounds.
    porch = s.objects["为学正门 · 四级折角台阶"]
    xf = W.inverted() @ porch.matrix_world
    slab = next(f for f in porch.data.polygons if f.area>500 and f.normal.z>.9
                and porch.data.materials[f.material_index].name==NET_ASPH)
    outline = [(xf @ porch.data.vertices[i].co).xy for i in slab.vertices]

    def outside(polygon,clip):
        # Intersect with each inward half-plane in turn. The rejected strips
        # form a disjoint partition of the difference of two convex polygons.
        for a,b in zip(clip,clip[1:]+clip[:1]):
            if len(polygon)<3:
                return
            inner,outer = [],[]
            for p,q in zip(polygon,polygon[1:]+polygon[:1]):
                u,v = (b-a).cross(p-a),(b-a).cross(q-a)
                (inner if u>=0 else outer).append(p)
                if (u<0)!=(v<0):
                    t = p.lerp(q,u/(u-v))
                    inner.append(t)
                    outer.append(t)
            if len(outer)>=3:
                yield outer
            polygon=inner

    def cut_apron(bm,face,plate,trim):
        for f in list(bm.faces):
            if (f.normal.z<.99 or f.calc_area()<70 or
                    bm_materials[f.material_index].name!=NET_ASPH):
                continue
            z=f.verts[0].co.z
            if not .0205<z<.0225:
                continue
            poly=[v.co.xy for v in f.verts]
            if min(v.x for v in poly)<28:
                continue
            parts=[poly]
            boxes=[(61.67,66.57,-66.28,65.72)]
            if min(v.x for v in poly)>42:
                boxes.append((29.085,63.915,32.865,61.355))
            if z<.0215:
                boxes.append((42.345,61.655,30.915,39.945))
            for a,b,c,d in boxes:
                clip=[Vector(p) for p in ((a,c),(b,c),(b,d),(a,d))]
                parts=[piece for old in parts for piece in outside(old,clip)]
            bm.faces.remove(f)
            for poly in parts:
                for piece in outside(poly,outline):
                    for i in range(1,len(piece)-1):
                        p,q,r=piece[0],piece[i],piece[i+1]
                        if (q-p).cross(r-p)>.00001:
                            face([(*p,z),(*q,z),(*r,z)],NET_ASPH)
    def old_road(bm,face,plate,trim):
        trim(NET_ASPH,lambda a,b,c,d,z:[(61.67,66.57,61.27,65.72)]
             if z>.042 and a<-100 else [])
        cut_apron(bm,face,plate,trim)
    for name,operation in [("校道与楼群外缘",old_road),("林带 · 路口树池和停车标线",cut_apron)]:
        bm_materials=s.objects[name].data.materials
        net_edit(name,operation)



def net_south_walk():
    # P1032244 looks back along the rear path. Both the service yards and
    # the narrow side paths meet a continuous, weathered concrete surface.
    paving = "若水路 · 风化混凝土"
    def lane(bm,face,plate,trim):
        trim("铺地 | 刷面",lambda a,b,c,d,z: [(a,b,c,d)] if abs(a+104.5)<.005 else [])
        # Subdivide at the surveyed yard ends. Do not put a second road
        # through a yard, the grey brick junction or the east through lane.
        sections = [(-98.368,.098),(-97.04,.072),(-87.65,.072),(-67.979,.072),
                    (-60.176,.072),(-39.596,.072),(-38.82,.077),(16.978,.077),
                    (18.312,.072),(31.731,.072),(57.419,.072),(61.58,.077)]
        for (x,h),(u,t) in zip(sections,sections[1:]):
            south = -52.1345
            if x in (-87.65,-60.176,16.978,31.731):
                south = -51.056
            if -39.596<=x<16.978:
                south = -51.031
            face([(x,south,h),(u,south,t),(u,-48.2455,t),(x,-48.2455,h)],paving)
            if south < -52:
                face([(x,south,-.09),(u,south,-.09),(u,south,t),(x,south,h)],paving)
        # Close the short return at the western end and the narrow grass
        # slit along the first planting bed. The existing path is 98 mm high.
        plate(-104.5,-98.368,-51.056,-50.715,.098,paving)
        plate(-102.802,-98.368,-52.265,-51.056,.098,paving)
        face([(-98.368,-52.265,.098),(-97.04,-52.265,.072),
              (-97.04,-52.1345,.072),(-98.368,-52.1345,.098)],paving)
        plate(-97.04,-94.35,-52.265,-52.1345,.072,paving)
        # Two unrelated base planes ended halfway through this verge.
        # Grade one continuous lawn from the footpath up into the bank,
        # meeting the existing eastern lawn along its entire end edge.
        for x,u,h,t in [(-109.0,-105.5,-.029,.062),(-105.5,-98.368,.062,.062),
                        (-98.368,-97.04,.062,.052),(-97.04,-77.0,.052,.052),
                        (-77.0,-73.5,.052,.028)]:
            y = -47.956 if u<=-98.368 else -48.2455
            face([(x,y,h),(u,y,t),(u,-45.1,t),(x,-45.1,h)],NET_GRASS)
        for x,u in [(-94.35,-87.65),(-67.979,-60.176)]:
            face([(x,-55.52,-.081),(u,-55.52,-.081),
                  (u,-54.387,.054),(x,-54.387,.054)],NET_GRASS)
            face([(x,-54.387,.054),(u,-54.387,.054),
                  (u,-52.1345,.056),(x,-52.1345,.056)],NET_GRASS)
    net_edit("校道与楼群外缘",lane)

    # The end of the grey paving used to sit across the centre of the walk.
    # Preserve its existing solidify modifier and the parallel stone courses.
    def end(bm,face,plate,trim):
        for v in bm.verts:
            p=v.co
            if p.y < -49.8:
                p.y = -48.2455 if p.y < -49.96 else -48.1065
                p.z = .072
    for suffix in (""," · 收边"):
        net_edit("路网 · 西侧灰砖路"+suffix,end)


    # The original ground and the later pond bank both intruded through
    # the same 3.01 m paved path. Grade both layers below the western rim.
    def edge(bm,face,plate,trim):
        for v in bm.verts:
            p=v.co
            if -72.5<p.x<-68 and -47<p.y<57:
                if abs(p.x+70.30)<.006:
                    p.x=-71.68
                elif abs(p.x+68.93)<.006:
                    p.x=-70.75
    net_edit("水园 · 林地草坡与花田地表",edge)
    bank = s.objects["西园 · 池岸与林下连坡"]
    assert bank.data.users==1
    mat = W.inverted() @ bank.matrix_world
    back = mat.inverted()
    for v in bank.data.vertices:
        p=mat @ v.co
        if p.x>-71.72 or p.y<-44.40:
            t = min(1.,max(0.,(p.x+71.72)/.995,(-44.40-p.y)/.60))
            p.z += t*(.020-p.z)
            v.co = back @ p
    bank.data.update()
    NET_EDITED.add(bank.name)


def net_coats():
    # The previous paint was modelled as independent vertical tubes. Retain
    # only surveyed stations with a trunk; clip its own bark at paint height.
    label = "球场边缘树列 · 树干刷白"
    def coats(bm,face,plate,trim):
        stations = [f.calc_center_median() for f in bm.faces
                    if f.normal.z>.9 and f.calc_center_median().z>1 and len(f.verts)>5]
        assert stations
        bmesh.ops.delete(bm,geom=list(bm.verts),context="VERTS")
        cached = {}
        count = 0
        for ob in s.objects:
            if not ob.name.startswith("图书馆树群 · 馆前乔木"):
                continue
            matrix = W.inverted() @ ob.matrix_world
            if not any((p.xy-matrix.translation.xy).length<.06 for p in stations):
                continue
            mesh = ob.data
            if mesh not in cached:
                slots = [i for i,m in enumerate(mesh.materials) if m and "trunk" in m.name]
                assert slots, mesh.name
                tris = np.empty((len(mesh.loop_triangles),3),dtype=np.int32)
                idx = np.empty(len(tris),dtype=np.int32)
                mesh.loop_triangles.foreach_get("vertices",tris.ravel())
                mesh.loop_triangles.foreach_get("material_index",idx)
                co = np.empty((len(mesh.vertices),3),dtype='f')
                mesh.vertices.foreach_get("co",co.ravel())
                cached[mesh] = (tris[np.isin(idx,slots)],co)
            tris,co = cached[mesh]
            z = co @ np.asarray(matrix[2][:3],dtype='f') + matrix[2][3]
            top = 1.16+.033*sin(matrix.translation.y)
            near = tris[(z[tris].min(1)<top)&(z[tris].max(1)>-.05)]
            normals = matrix.to_3x3().inverted().transposed()
            coords = {}
            for i in np.unique(near):
                v = mesh.vertices[int(i)]
                coords[i] = matrix @ v.co + .0026*(normals @ v.normal).normalized()
            for tri in near:
                polygon = [coords[i] for i in tri]
                part = []
                for p,q in zip(polygon,polygon[1:]+polygon[:1]):
                    if p.z<top:
                        part.append(p)
                    if (p.z<top)!=(q.z<top):
                        part.append(p.lerp(q,(top-p.z)/(q.z-p.z)))
                if len(part)>2 and (part[1]-part[0]).cross(part[2]-part[0]).length>1e-8:
                    face(part,"白漆")
            count += 1
        assert count>=10
        print("TREE COATS",count,flush=True)
    net_edit(label,coats)

def net_planting():
    # Keep companion branches attached when shifting a trunk. The originals
    # carry both single side crowns and low branching secondary stems.
    campus = W.inverted()
    kids = {}
    for ob in s.objects:
        if ob.get("对应主干"):
            kids.setdefault(ob["对应主干"],[]).append(ob.name)

    def move(name,x,y,part=None):
        ob = s.objects[name]
        dx,dy,_ = campus @ ob.matrix_world.translation
        for key in [name]+kids.get(name,[])+([part] if part else []):
            plant = s.objects[key]
            assert not plant.parent and plant.data.users>3,key
            plant.location += W.to_3x3() @ Vector((x-dx,y-dy,0))
            plant["树位复核"] = "避让道路和围网，根位在邻接的种植带内推定。"

    # No full-height avenue at all between the two court fences in 35/41.
    # Reuse the existing linked hedge assets, preserving the gaps at the ends.
    row = [s.objects["图书馆树群 · 馆前乔木.%03d"%i] for i in range(129,143)]
    row.extend(s.objects["图书馆树群 · 侧枝.%03d"%i] for i in range(80,88))
    beds = s.objects["沿路绿化 · 篱段"].users_collection[0]
    for i,ob in enumerate(row):
        x,y,z = campus @ ob.matrix_world.translation
        assert -130<x<-48 and 180.75<y<184.284,ob.name
        ob.data = bpy.data.meshes["校门 · 实叶修剪冠 %d"%(2 if i%2 else 5)]
        for old in list(ob.users_collection):
            old.objects.unlink(ob)
        beds.objects.link(ob)
        h = .565+.024*sin(i*2.14)
        x = -131.18+(i+.5)*3.715
        ob.matrix_world = W @ pose(x,180.016,.075+h*.415,pi*(i%2)) @ Matrix.Diagonal((3.89,.92,h,1))
        ob["树位复核"] = "全景 35、41，南侧围网下的连续矮篱。保留旧实例编号。"

    for i,x,y in [(10,13.07,158.95),(31,11.82,174.73),(32,20.76,174.46),
                  (33,37.68,174.91),(34,44.55,174.52),(35,49.38,172.34),
                  (190,49.89,155.66),(543,-28.47,183.01),(338,181.87,251.28)]:
        move("北区 · 行道树.%03d"%i,x,y)
    for i,x,y,part in [(107,16.91,174.31,78),(108,18.45,171.75,79),
                       (22,52.73,143.43,18),(33,50.75,145.36,31),
                       (40,55.02,133.28,None),(123,-142.28,161.66,None)]:
        move("图书馆树群 · 馆前乔木.%03d"%i,x,y,
             "图书馆树群 · 侧枝.%03d"%part if part else None)
    move("图书馆树群 · tree_small.004",55.89,144.01,"图书馆树群 · 侧枝.012")
    move("泳池东与河苑西 · 院内树冠.017",-48.57,189.47)
    move("排球场 · 北边尖塔状树.004",-140.96,226.08)
    move("排球场 · 拱窗前树列",-130.63,230.74)
    move("宿舍 · 乔木.102",70.36,116.61)
    move("宿舍 · 乔木.156",182.04,246.20)
    move("树冠 147 · 东侧校道",59.87,28.54)
    move("水园 · 乔木.171",399.34,171.32)
    for i,y in [(28,-33.32),(39,-36.41)]:
        move("体育馆 · 林缘绿带.%03d"%i,-159.42,y)
    # Behind the workshop the old tree survey was a crown-centre trace.
    # Preserve the pairs in the verge south of the access drive.
    for i in range(172,180):
        key = "工训 · 林带树冠.%03d"%i
        x,y,z = campus @ s.objects[key].matrix_world.translation
        move(key,x,-70.92+(y+66.58)*.52)
    for i in (76,77):
        key = "工训 · 林带树冠.%03d"%i
        x,y,z = campus @ s.objects[key].matrix_world.translation
        move(key,x,y+2.13)
    # In 52–54 the low planting follows the sides of the dormitory lanes.
    # Translate each clump as one group, preserving its internal offsets.
    for lo,hi,dx,dy in [(1112,1118,-4.85,-6.19),(1154,1167,0,-2.13),
                        (1043,1045,.20,1.69),(1253,1254,2.29,0),(648,648,-.4,.75)]:
        for i in range(lo,hi+1):
            name="组团 · 灌木.%03d"%i
            x,y,_=campus @ s.objects[name].matrix_world.translation
            move(name,x+dx,y+dy)
    for ob in s.objects:
        if ob.name.startswith(("沿路绿化 · 灌丛","沿路绿化 · 篱段")):
            x,y,z=campus @ ob.matrix_world.translation
            if -49<x<-48 and 186<y<212.40:
                ob.scale.x*=.75
    # Library-side planting extends beyond the corner of the old slab.
    for ob in s.objects:
        if ob.name.startswith("组团 · 灌木") and ob.data.users>3:
            x,y,_ = campus @ ob.matrix_world.translation
            if 65.6<x<66.4 and 124<y<161:
                move(ob.name,67.61,y)
    bpy.context.view_layer.update()


def net_ground():
    """Seat linked trunks against the highest actual support at the roots."""
    inv_w = W.inverted()
    supports = ("草地 | 冷季草","若水广场 · 夏草","操场 · 干草区","绿地 | 裸土",
                "西园 · 草皮与树荫","溪岸 · 修剪草坪","醉花樱 · 草地微地形",
                "花坛 · 泥炭与碎叶","校道 · 林下腐殖土","铺地 | 刷面","广场 · 烧面石",
                NET_ASPH,NET_OLD,"广场西路 · 补面沥青","英才 · 树池覆土")
    points,triangles = [],[]
    for ob in s.objects:
        if ob.type!="MESH" or ob.hide_render or ob.data.users>3:
            continue
        mesh = ob.data
        slots = [i for i,m in enumerate(mesh.materials) if m and m.name in supports]
        if not slots:
            continue
        world = inv_w @ ob.matrix_world
        coords = np.empty((len(mesh.vertices),3),dtype='f')
        mesh.vertices.foreach_get('co',coords.ravel())
        coords = coords @ np.asarray(world.to_3x3(),dtype='f').T + np.asarray(world.translation,dtype='f')
        tri = np.empty((len(mesh.loop_triangles),3),dtype=np.int32)
        index = np.empty(len(tri),dtype=np.int32)
        mesh.loop_triangles.foreach_get('vertices',tri.ravel())
        mesh.loop_triangles.foreach_get('material_index',index)
        tris = coords[tri[np.isin(index,slots)]]
        normal = np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0])
        keep = (normal[:,2]>.004)&(tris[:,:,2].max(1)<.60)&(tris[:,:,2].min(1)>-.45)
        for t in tris[keep]:
            j = len(points)
            points.extend(t)
            triangles.append((j,j+1,j+2))
    surface = BVHTree.FromPolygons(points,triangles,all_triangles=True)
    models = ("英才树种 · 深绿","BezierCurve.003","天井 · 香樟",
              "jakaranda_01_remesh.003","NurbsPath.005","棕榈 · 掌叶、叶柄及纤维干")
    skip = ("侧冠","复冠","配冠","副冠","二层冠","同株","高冠","冠层","球冠",
            "填冠","树冠补","枝叶","花枝","下层平展枝","掌叶","英才 · 雪松","英才北门 · 雪松")
    moved = {}
    for ob in s.objects:
        if ob.type!="MESH" or ob.hide_render or ob.parent or ob.data.users<4:
            continue
        mesh = ob.data.name
        if mesh not in models and not mesh.startswith(("西路阔叶 ","醉花樱 · 主干与三级枝")):
            continue
        if ob.get("对应主干") or any(t in ob.name for t in skip):
            continue
        mat = inv_w @ ob.matrix_world
        x,y,z = mat.translation
        if not (-695<x<695 and -695<y<695):
            continue
        base = min((mat@Vector(v)).z for v in ob.bound_box)
        if base>.26 or ob.dimensions.z<1.90 or mat[2][2]<=0:
            continue
        hit = surface.ray_cast(Vector((x,y,.70)),Vector((0,0,-1)),1.16)[0]
        ground = hit.z if hit else -1.
        # The boundary pass builds these raised beds *after* the road pass.
        # Account for the final soil surface before lowering a street tree
        # to the older lawn underneath the west pavement or the north gate.
        if ob.name.startswith("北区 · 行道树"):
            tx, ty = y-100.61, -249.63-x
            if 0 < tx < 130.22 and 2.9 < ty < 5.05 and ty-min(ty,4.19) <= .5565:
                ground = max(ground, .144)
            if abs(x-304.603) < .572 and abs(y-237.585) < .478:
                ground = max(ground, .139)
        if not .003 < base-ground < .27:
            continue
        depth = .042
        dz = ground-base-depth
        if mesh=="NurbsPath.005":
            dz = min(dz,ground-.0125*ob.dimensions.z-z)
        moved[ob.name] = dz
    for ob in s.objects:
        dz = moved.get(ob.name,moved.get(ob.get("对应主干")))
        if dz is not None:
            ob.location += W.to_3x3() @ Vector((0,0,dz))
            ob["树根下移米"] = round(-dz,5)
    bpy.context.view_layer.update()
    print("NETWORK ROOTS",len(moved),flush=True)


net_track()
net_frontage()
net_joins()
net_apron()
net_south_walk()
net_planting()
net_ground()
net_coats()
