"""Headless walk-through checks against the actual room, stair and gallery meshes."""
from math import atan2, cos, sin, pi, ceil, floor
from collections import defaultdict
import bpy
from mathutils import Vector, Matrix


def verify_weixue_inside():
    def pose(x, y, z, a=0.):
        return Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z')
    frame = (pose(0, 13.78, 0, -.123).inverted() @ pose(89.5, -71.3, 0, atan2(.844, .536))
             @ pose(-63, 159, 0, -pi/2))
    local = frame.inverted()
    hall = pose(42.75, 35.7, 0, pi-atan2(98, 167))
    scene = bpy.context.scene
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    cells = defaultdict(list)
    rooms, stairs, errors = [], [], {}
    samples = 0
    surveyed=[]
    def span(a, b):
        return range(floor(min(a,b)/5), floor(max(a,b)/5)+1)

    for ob in scene.objects:
        if ob.type != 'MESH' or ob.hide_render or not ob.data.polygons:
            continue
        xf = local @ ob.matrix_world
        bounds = list(zip(*(xf @ Vector(c) for c in ob.bound_box)))
        (a,b),(c,d),(e,f) = [(min(p),max(p)) for p in bounds]
        if b < -63 or a > 59 or c > 46 or d < -48 or e > 18 or f < .15:
            continue
        if '门外点' in ob:
            rooms.append(ob)
        if '梯间坐标' in ob:
            stairs.append(ob)
        for x in span(max(a,-64), min(b,60)):
            for y in span(max(c,-49),min(d,47)):
                cells[x,y].append((ob,xf.inverted_safe(),xf,a,b,c,d,e,f))
    def cast(p, q):
        nonlocal samples
        samples += 1
        delta=q-p
        if delta.length < .001:
            return None
        low=[min(i,j)-.001 for i,j in zip(p,q)]
        high=[max(i,j)+.001 for i,j in zip(p,q)]
        seen=set()
        for x in span(p.x,q.x):
            for y in span(p.y,q.y):
                for ob,back,xf,a,b,c,d,e,f in cells[x,y]:
                    if (a>high[0] or b<low[0] or c>high[1] or d<low[1] or e>high[2] or f<low[2]
                            or ob.name in seen):
                        continue
                    seen.add(ob.name)
                    origin=back@p
                    toward=back@q-origin
                    ok,pt,_,_=ob.ray_cast(origin,toward.normalized(),distance=toward.length,depsgraph=dg)
                    if ok:
                        return ob.name,xf@pt
    def note(route, name, pt):
        errors.setdefault((route,name),tuple(round(n,3) for n in pt))
    def check(route,pts,clearance=.275,width=.235,support=.26):
        surveyed.append((route,[[round(float(t),4) for t in p] for p in pts]))
        for p,q in zip(pts,pts[1:]):
            p,q=Vector(p),Vector(q)
            n=Vector((p.y-q.y,q.x-p.x,0)).normalized()
            for offset in (-width,0,width):
                for height in (clearance,1.,1.8):
                    disp=n*offset+Vector((0,0,height))
                    hit=cast(p+disp,q+disp)
                    if hit:note(route,*hit)
            steps=max(1,ceil((q-p).length/.35))
            for j in range(steps+1):
                u=p.lerp(q,j/steps)
                if not cast(u+Vector((0,0,support)),u-Vector((0,0,support))):
                    note(route,'NO FLOOR',u)
    levels=(.392,4.032,7.32,10.61,13.90)
    network=[]
    for k,z in enumerate(levels):
        def path(lab, *pts):
            route=[Vector((x,y,z)) for x,y in pts]
            network.extend(zip(route,route[1:]))
            check(lab+str(k+1),route)
        path('北楼',(-59.91,10.55),(6.66,10.55))
        path('南楼',(-10.3,-19.52),(57.13,-19.52))
        if k<2:
            path('北院',(-18.7,33.18),(28.1,33.18))
            path('北横',(-22.87,10.55),(-22.87,28.35),(-18.83,28.35),(-18.83,33.18))
            path('西院',(-55.04,10.55),(-55.04,-24.52),(-56.33,-24.52),(-56.33,-37.43))
            path('西南',(-55.04,-18.23),(-12.1,-18.23),(-12.1,-19.52),(-9.8,-19.52))
            if k==0:
                path('南院',(-60.86,-37.43),(16.25,-37.43),(17.02,-36.13),(18.93,-36.13),(20.2,-36.13))
                path('南横',(20.2,-36.13),(20.2,-19.52))
            else:
                path('南院',(-60.86,-37.43),(16.66,-37.43),(17.68,-37.01),(19.7,-37.01),(21.43,-37.43))
                path('南横',(20.2,-37.43),(20.2,-19.52))
            path('东北',(6.66,10.55),(6.66,16.32),(9.03,16.32),(9.03,21.05),(52.24,21.05))
            path('东侧',(52.24,24.91),(52.24,-19.52))
            path('西桥',(-22.51,10.55),(-22.51,-18.23))
            path('东桥',(22,-19.52),(22,5.59),(27.45,5.59),(27.45,21.05))
    check('南连廊',[(-7.74,-19.52,.392),(-7.74,-37.43,.392)])
    check('后门',[(19.485,-44.,.486),(19.485,-38.25,.486),(18.93,-37.51,.486),(18.93,-36.13,.486)])
    # Test the whole silhouette above the plinth. Walking rays alone missed
    # the old cut that left the last letters in midair.
    wall=scene.objects['为学衔接 · 青年之家过厅与南院']
    wall_inv=(local@wall.matrix_world).inverted()
    for height in (1.72,2.08,2.58,2.96,3.26):
        for j in range(55):
            a=wall_inv@Vector((17.81,-42.31+j*.098,height))
            b=wall_inv@Vector((17.61,-42.31+j*.098,height))
            ok,_,_,_=wall.ray_cast(a,(b-a).normalized(),distance=(b-a).length,depsgraph=dg)
            assert ok,('后厅背墙缺口',j,height)
    print('Rear exhibit backing: 275/275')
    check('商院',[(-17.694,41.11,.612),(-17.694,33.18,.612),(-18.83,33.18,.612)])
    for sign,target in [(-1,(41.63,21.05,.392)),(1,(28.1,33.18,.392))]:
        pts=[hall@Vector(v) for v in ((2.165,-1.3,.654),(2.165,3.45,.654),
                                      (6.418*sign,3.45,.654),(6.418*sign,7.32,.654),
                                      (6.418*sign,9.3,.392))]
        check('正厅'+str(sign),pts+[target])
    def join(lab,v):
        p=Vector(v)
        def project(a,b):
            d=b-a
            return a+d*max(0,min(1,(p-a).dot(d)/d.length_squared))
        q=min((project(a,b) for a,b in network if abs(a.z-p.z)<.05),key=lambda v:(v-p).length)
        assert (p-q).length<4.3,(lab,tuple(p),tuple(q))
        if (p-q).length>.001:
            check(lab+'接入',[p,q],.235,.205)
    for ob in rooms:
        join(ob.name,ob['门外点'])
        check(ob.name,[ob[k] for k in ('门外点','门内点','室内点')],.23,.207,.12)
        if '后门外点' in ob:
            join(ob.name+'后门',ob['后门外点'])
            check(ob.name+'后门',[ob[k] for k in ('后门外点','后门内点')],.23,.207,.12)
    for ob in stairs:
        data=ob['梯间坐标']
        xf=Matrix([data[i:i+4] for i in range(0,16,4)])
        h=ob['下层高差']
        pts=[(.865,-.58,0),(.865,.21,0),(.865,3.07,h/2),(.865,3.68,h/2),
             (2.531,3.68,h/2),(2.531,3.07,h/2),(2.531,.21,h),(2.531,-.58,h)]
        join(ob.name+'下',xf@Vector(pts[0]))
        join(ob.name+'上',xf@Vector(pts[-1]))
        check(ob.name,[xf@Vector(p) for p in pts],.25,.24,.23)
    print('ROUTE CHECKS',len(rooms),'rooms',len(stairs),'stair runs',samples,'rays',len(errors),'failures',flush=True)
    for (route,name),pt in errors.items():
        print('OBSTRUCTED',route,name,pt,flush=True)
    assert len(rooms)>=145 and len(stairs)>=20
    assert not errors, list(errors)[:3]
    # The optional floor diagram uses the same polylines as the tests.
    import os
    if target:=os.environ.get('HHUC_WALK_PROOF'):
        import json
        from pathlib import Path
        result=dict(paths=surveyed,levels=levels,rays=samples,
                    rooms=len(rooms),doors=sum(1+int('后门外点' in ob) for ob in rooms),
                    stairs=len(stairs),failures=len(errors))
        Path(target).write_text(json.dumps(result,ensure_ascii=False,indent=1),'utf8')


if __name__=='__main__':
    verify_weixue_inside()
