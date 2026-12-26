"""The sunken stair only extends to the visible landing. No basement plan is assumed."""
T=HD
group("244 | 厚德楼 · 东南角室外下行梯")
# Restrict cuts to the two existing ground slabs. Split only the paired faces
# that enclose this rectangle and keep interpolated UVs on their outer strips.
pit=(-57.014,-55.386,22.436,27.286)
def hd_open_ground(name):
    ob=s.objects[name]
    assert ob.data.users==1
    bm=bmesh.new()
    bm.from_mesh(ob.data)
    xf=HD.inverted()@ob.matrix_world
    local=xf.inverted()
    inside=[]
    for f in bm.faces:
        if len(f.verts)>14:continue
        pts=[xf@v.co for v in f.verts]
        if max(v.z for v in pts)>.11 or min(v.z for v in pts)<-.62:continue
        if all(min(v[j] for v in pts)<pit[2*j] and max(v[j] for v in pts)>pit[2*j+1] for j in range(2)):
            from mathutils.geometry import intersect_point_tri_2d
            point=Vector((-56.2,24.86))
            if abs(f.normal.z)>.9 and any(intersect_point_tri_2d(point,
                    pts[0].xy,pts[k].xy,pts[k+1].xy) for k in range(1,len(pts)-1)):
                inside.append(f)
    assert len(inside)==2,(name,len(inside))
    for j,edge in enumerate(pit):
        axis=j//2
        n=Vector((float(axis==0),float(axis==1),0))
        keep=1 if j%2==0 else -1
        geom=set(inside)
        for f in inside:
            geom.update(f.verts)
            geom.update(f.edges)
        result=bmesh.ops.bisect_plane(bm,geom=list(geom),plane_co=local@(n*edge),
                   plane_no=local.to_3x3()@n,dist=.00002)
        inside=[f for f in result['geom'] if isinstance(f,bmesh.types.BMFace) and
                keep*((xf@f.calc_center_median())[axis]-edge)>0]
        assert len(inside)==2
    bmesh.ops.delete(bm,geom=inside,context='FACES_ONLY')
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()
    hd_changed.append(name)


for name in ("厚德楼 · 四层球灯花架","校道与楼群外缘"):
    hd_open_ground(name)
x=-56.2
for sign in [-1,1]:
    box(x+.884*sign,24.862,-2.22,.182,5.109,2.852,hd_paint)
    box(x+.884*sign,24.862,.632,.226,5.14,.061,hd_floor)
box(x,22.446,-2.213,1.824,.21,2.86,hd_paint)
box(x,23.24,-2.152,1.62,1.587,.189,hd_floor)
box(x,23.025,-.234,1.633,1.194,.247,hd_floor)
for j in range(12):
    box(x,27.147-.275*j,-2.178,1.607,.276,2.147-.161*j,hd_floor)
    for dy in [-.099,-.077]:
        box(x,27.147-.275*j+dy,-.029-.161*j,1.502,.011,.002,dark)
for h in [-1.76,-1.561,-.434]:
    y=22.75 if h<-1 else 23.624
    rod((x-.8,y,h),(x+.8,y,h),.077,"刀齿 · 朱红漆",18)
    for xx in [-.518,.516]:
        rod((x+xx-.015,y,h),(x+xx+.015,y,h),.091,slate,16)
rod((x-.424,22.758,-1.566),(x-.424,22.758,-.097),.047,"刀齿 · 朱红漆",14)
build([(x+.788,yy,zz) for yy,zz in [(26.54,.336),(24.956,-.448),(24.956,-.176),
      (24.183,-.977),(24.956,-1.266),(24.956,-.991),(26.54,-.193)]],[tuple(range(7))],"英才内装 · 橙黄曲木")
box(x-.791,25.199,-.263,.015,.514,.171,"东门 · 旧搪瓷蓝")
for k in range(76):
    j=(k*7+int(k/5))%12
    u=x+.735*sin(k*2.404)
    v=27.14-.275*j+.079*cos(k*4.18)
    z=-.026-.161*j+.002*(k%3)
    build([(u+.066*cos(a+k*2.8),v+.056*sin(a+k*2.8),z+.004*(i%2))
          for i,a in enumerate([0,.39,pi,pi+.44])],[(0,1,2,3)],"为学 · 榉木压边")
hd_batch("厚德 · 东南角下行梯和红管","P1046210。按东南角标注推定具体位置。止于画面可见的平台。",.002)


hd_caption("防空地下室",HD@pose(-56.979,25.199,-.181, pi/2),.401,.087,"白漆")
T=HD_OVAL
box(-9.162,1.213,3.23,.004,.586,.239,"东门 · 旧搪瓷蓝")
hd_caption("M112",HD_OVAL@pose(-9.16445,1.213,3.3495,-pi/2),.402,.122,"白漆")
hd_batch("厚德 · M112与防空地下室标识","报告厅编号据财务处2023年通知。防空地下室据 P1046210 可辨字样。")
T=HD
bpy.context.view_layer.update()
