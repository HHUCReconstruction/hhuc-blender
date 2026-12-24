"""Check actual crown vertices in campus coordinates. Keep shared tree meshes linked."""
T=W
# The west face of the cross-passage shared a full-height end wall with the
# original closed wing. Keep its upper floor and open the gap behind the foyer.
def open_cross_passage():
    ob=s.objects["南横廊 · 西立面"]
    xf=inv@ob.matrix_world
    back=xf.inverted()
    changed=0
    for vertex in ob.data.vertices:
        point=xf@vertex.co
        if (18.88<point.x<21.23 and -35.28<point.y<-35.05 and abs(point.z-.064)<.002):
            point.z=3.313
            vertex.co=back@point
            changed+=1
    assert changed==4,changed
    ob.data.update()


open_cross_passage()
# The lower and upper passages need clearance. Above the parapet, keep overhanging branches.
protected_wx=[
    (19.84,24.16,-12.16,3.96,.22,6.61),(20.02,29.43,3.57,7.58,.22,6.61),
    (25.29,29.61,7.25,15.18,.22,6.61),(-24.69,-20.33,-17.14,9.49,.22,6.61),
    (13.55,24.32,-46.4,-42.38,.12,4.74),(24.28,27.92,-46.08,-35.19,.08,3.02),
    (-60.77,8.01,9.22,17.83,.1,17.84),(-10.92,57.83,-20.91,-11.86,.1,17.89),
    (-54.03,-32.67,-28.13,-16.86,.1,9.11),(-32.7,-10.76,-25.55,-16.86,.1,7.85),
    (7.91,51.05,14.92,22.8,.1,8.29),(51.13,57.66,-12.1,25.99,.1,8.1),
    (-60.62,-53.81,-25.43,9.38,.1,8.1),(13.79,22.92,-42.56,-35.28,.1,7.91),
    (18.91,25.08,-35.23,-20.75,.1,8.12),(-9.35,-6.13,-34.66,-20.72,.1,4.17),
]


def clear_trees():
    cache={}
    adjusted=[]
    # Shift a few stems to the garden side of the kerb before narrowing the crown.
    offsets={92:(-.46,.68),96:(-1.03,0),81:(0,-.78),98:(0,.57),137:(-2.91,0),138:(2.26,0)}
    for ob in s.objects:
        if ob.type!="MESH" or not ob.name.startswith(("树冠 ","复冠 · ","为学 · ")):
            continue
        xf=inv@ob.matrix_world
        root=np.array(xf.translation)
        if not (-76<root[0]<68 and -57<root[1]<31):
            continue
        k=int(ob.name[3:6]) if ob.name.startswith("树冠 ") and ob.name[3:6].isdigit() else None
        if ob.name=="复冠 · 南沿线.003":
            k=137
        if ob.name=="复冠 · 南沿线.004":
            k=138
        if k in offsets:
            root[:2]+=offsets[k]
        if ob.name.startswith("为学 · shrub") and 57.7<root[0]<59.3 and -20.9<root[1]<26:
            root[0]=max(59.27,root[0])
        if ob.name.startswith("为学 · 绿篱"):
            # Follow the outside edge of the balustrade, including the dog-leg.
            if -20.33<root[0]<-19.9:
                root[0]+=.86
            if -25.25<root[0]<-24.69:
                root[0]-=.68
            if 19.1<root[0]<19.84:
                root[0]-=.63
            if 28.4<root[0]<30.49 and 2.4<root[1]<14.9:
                root[0]=30.64+.17*(root[0]-29.45)
        bounds=np.array([tuple(xf.to_3x3()@Vector(pt)) for pt in ob.bound_box])+root
        low,high=bounds.min(0),bounds.max(0)
        zones=[b for b in protected_wx if all(low[j]<b[j*2+1] and high[j]>b[j*2] for j in range(3))]
        ratio=1.
        if zones:
            if ob.data.name not in cache:
                points=np.empty((len(ob.data.vertices),3),np.float32)
                ob.data.vertices.foreach_get("co",points.ravel())
                cache[ob.data.name]=points
            dx,dy,dz=(cache[ob.data.name]@np.asarray(xf.to_3x3(),dtype=np.float32).T).T
            for a,b,c,d,e,f in zones:
                if a<root[0]<b and c<root[1]<d:
                    raise ValueError(("Tree base inside Weixue",ob.name,root))
                z=(dz+root[2]>e)&(dz+root[2]<f)
                x=dx[z]
                y=dy[z]
                if not x.size:
                    continue
                def touches(r):
                    u,v=x*r+root[0],y*r+root[1]
                    return ((u>a)&(u<b)&(v>c)&(v<d)).any()
                if not touches(ratio):
                    continue
                l,r=0.,ratio
                for _ in range(11):
                    mid=(l+r)*.5
                    if touches(mid):
                        r=mid
                    else:
                        l=mid
                ratio=l*.976
        if ratio<.999 or np.linalg.norm(root-np.array(xf.translation))>.001:
            assert ratio>.21,(ob.name,ratio)
            ob.scale.x*=ratio
            ob.scale.y*=ratio
            ob.location=W@Vector(root)
            if "树干坐标 m" in ob:
                ob["树干坐标 m"]=[float(v) for v in root[:2]]
            adjusted.append((ob.name,round(ratio,3)))
    print("WEIXUE CLEAR",len(adjusted),adjusted,flush=True)
    bpy.context.view_layer.update()


clear_trees()
# The hall circuits were being attenuated twice by the outdoor, indirect-light driver.
for light in s.objects:
    if light.type!="LIGHT" or not light.name.startswith(("门厅 · 柔光","陶板画 · 洗墙","商院 · 室内天光")):
        continue
    floor_watts=48. if light.name.startswith("门厅 · 柔光") else 31. if light.name.startswith("陶板画") else 26.
    curve=next(c for c in light.data.animation_data.drivers if c.data_path=="energy")
    curve.driver.expression=f"{floor_watts}*(1+.27*min(1,max(0,abs(h-12)-5)))"
# 79: hardstanding between the granite landing, the cycle shelter and the lane.
collection=s.objects["南院东楼 · 南立面"].users_collection[0]
T=W
box(20.9,-45.39,-.038,14.69,5.96,.085,"铺地 | 刷面")
box(26.23,-39.03,-.041,4.08,7.31,.087,"铺地 | 刷面")
box(20.94,-48.26,.033,14.73,.318,.018,"勒脚 | 旧水泥")
for x in (14.68,25.29):
    box(x,-47.48,.045,.594,.41,.014,"深灰包边")
    for i in range(11):
        box(x-.255+.051*i,-47.48,.059,.025,.37,.006,"铝窗")
for x in (22.994,24.092):
    for j in range(1,7):
        cyl(x,-39.59+4.87*j/6,.48-.425*j/6,.024,.932,steel,12)
    for h in (.338,.609,.912):
        rod((x,-39.63,.486+h),(x,-34.72,.061+h),.025,steel,12)
flush("为学后门 · 硬地、雨篦和下行扶手",.003)
bpy.context.view_layer.update()
