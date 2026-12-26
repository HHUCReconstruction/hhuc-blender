"""Match the seven existing street trees and ironwork to the adjoining paving."""
component("area_lights")


def engineering_street():
    global T,collection
    old = T, globals().get("collection")
    T = W
    collection = next(c for c in bpy.data.collections if c.name.startswith("147 |"))
    assert not verts

    def update_points(name, callback):
        o = s.objects[name]
        mesh = o.data
        local = inv @ o.matrix_world
        back = local.inverted()
        for v in mesh.vertices:
            xyz = local @ v.co
            if callback(xyz):
                v.co = back @ xyz
        mesh.update()

    # Keep the collars and cover ribs within a few millimetres of the road.
    # The northwest cover was over the planted strip. Move it clear of the kerb.
    def yard(pt):
        x,y,z = pt
        if z<.147:
            return
        for cx in (213.643,239.128,292.103):
            for cy in (-60.566,-48.37,-33.412):
                if (x-cx)**2+(y-cy)**2 < .396**2:
                    bed = cx==213.643 and cy==-33.412
                    if bed:
                        pt.y -= 2.51
                    grade = .134 if bed else .153
                    pt.z = grade+.001+(z-.151)*.114
                    return True
        if 236.6<x<302.2 and abs(y+32.104)<.201 and z>=.1539:
            pt.z=.154+(z-.154)*.134
            return True
    update_points("实训场 · 现浇板缝、补缝、雨篦和车位标线",yard)

    def entry(pt):
        x,y,z = pt
        for cx,cy in ((174.352,.316),(173.098,-13.31),(173.238,24.881),(173.784,31.476)):
            if abs(y-cy)<.223 and cx-.019<x<cx+.391:
                pt.x += 175.037-cx
                pt.z = (.14 if cy<-12 else .079)+.001+.28*(z-.144)
                return True
        for cx,cy,grade in [(189.524,-10.44,.131),(219.651,-14.133,.131),
                            (233.27,23.5,.126),(235.335,-8.909,.103)]:
            if (x-cx)**2+(y-cy)**2 < .348**2:
                if cy==-8.909:
                    pt.y -= 8.021
                pt.z = grade+.001+.115*(z-.137)
                return True
    update_points("工训 · 场边树床、门前雨水篦与井盖",entry)

    # At the south bay the tree pit belongs on the pier axis, outside
    # both the roller shutter and the projection of its rain hood.
    def tree_pit(pt):
        if abs(pt.x-209.13)<.813 and abs(pt.y+8.762)<.659:
            pt.x-=1.47
            pt.y-=.872
            return True
    update_points("工场 · 南通道、两扇菱格铁门与门垛",tree_pit)
    for tree in s.objects:
        if tree.name.startswith("工场 · 车道边树"):
            centre=inv@tree.matrix_world.translation
            if abs(centre.x-209.13)<.05:
                tree.location+=W.to_3x3()@Vector((-1.47,-.872,0))

    # Pano at the curb shows a circular cover near the left inscription.
    x,y=174.475,24.248
    iron="工训 · 槽缝"
    cyl(x,y,.078,.318,.003,iron,48)
    cyl(x,y,.081,.284,.0016,"东区 · 灰黑铝板",48)
    for a in (pi/4,-pi/4):
        T=W@pose(x,y,0,a)
        for j in range(-6,7):
            u=j*.039
            box(u,0,.0824,.007,2*sqrt(.266**2-u*u),.0014,iron)
    T=W
    for cx,cy in ((175.225,.316),(175.225,-13.31),(175.225,24.881),(175.225,31.476)):
        z=.14 if cy<-12 else .079
        box(cx,cy,z,.469,.484,.0008,iron)
        for dy in (-.222,.222):
            box(cx,cy+dy,z+.001,.481,.024,.002,"东区 · 灰黑铝板")

    # Copy only the bark triangles up to the irregular whitewash line.
    # Linked crowns and all their source trunk meshes remain untouched.
    trees=[o for o in s.objects if o.name.startswith("工训 · 西侧校道行道树")]
    assert len(trees)==7
    for n,tree in enumerate(sorted(trees,key=lambda o:o.name)):
        xf=inv@tree.matrix_world
        top=1.194+.086*sin(n*2.31)
        for face in tree.data.polygons:
            if "trunk" not in tree.data.materials[face.material_index].name:
                continue
            src=[xf@tree.data.vertices[i].co for i in face.vertices]
            if min(pt.z for pt in src)>top:
                continue
            pts=[]
            for a,b in zip(src,src[1:]+src[:1]):
                if a.z<top:
                    pts.append(a)
                if (a.z<top)!=(b.z<top):
                    pts.append(a.lerp(b,(top-a.z)/(b.z-a.z)))
            if len(pts)<3:
                continue
            # Expand out from the surveyed stem. Small offsets hide the bark
            # without creating the smooth cylinder of an external sleeve.
            for pt in pts:
                pt.xy=xf.translation.xy+(pt.xy-xf.translation.xy)*1.034
                pt.z += .012*sin(pt.x*52+pt.y*39)
            build(pts,[tuple(range(len(pts)))],"水池边 · 树干刷白")
    # Narrow conifers line the left jamb in the view through the iron gate.
    conifer=next(o for o in s.objects if o.name.startswith("为学楼环岛 · 塔状常绿树"))
    for j,(x,y,h) in enumerate(((184.55,-9.04,7.75),(187.74,-9.19,8.28),(191.08,-9.17,7.28))):
        o=bpy.data.objects.new("工训南门 · 通道针叶树",conifer.data)
        collection.objects.link(o)
        o.matrix_world=W@pose(x,y,.151,.81+j*1.73)@Matrix.Diagonal((.375,.39,h/14.08,1))
        box(x,y,.131,1.13,1.08,.009,"绿地 | 裸土")
    flush("工训门外 · 树干石灰涂层与嵌平井盖")
    collection=next(c for c in bpy.data.collections if c.name.startswith("141 |"))
    T=W@pose(180.7,21.05,0,-pi/2)
    for i,z in enumerate((4.197,8.051,11.981)):
        # On the intermediate landings the underside of the return flight is
        # close overhead. A recessed source sits on the half-landing wall.
        level=(.551,4.405,8.259)[i]
        if i<2:
            ht=level+3.49
            box(1.832,5.052,ht,.893,.068,.149,"工训 · 铝合金")
            box(1.832,5.002,ht+.026,.806,.052,.081,"东区 · 背光")
            pos=(1.84,4.936,ht+.05)
            look=(1.77,1.817,level+1.416)
            day,night=13.4,16.1
        else:
            pos=(1.81,3.97,z-.108)
            look=(1.817,3.36,8.36)
            box(1.81,3.97,z,.864,.24,.06,"工训 · 铝合金")
            box(1.81,3.97,z-.016,.811,.207,.021,"东区 · 背光")
            day,night=7.1,12.8
        area("工训楼梯 · 平台灯",pos,day,.876,(1,.976,.936),look)
        lamp=collection.objects[-1]
        lamp["灯组"]="工训 · 楼梯照明（位置推定）"
        dr=lamp.data.driver_add("energy").driver
        v=dr.variables.new()
        v.name="h"
        v.type="SINGLE_PROP"
        v.targets[0].id=s.objects["HHUC · 环境控制"]
        v.targets[0].data_path='["当地时间"]'
        dr.expression=f"{day}+{night-day:.3f}*min(1,max(0,abs(h-12)-5))"
    flush("工训楼梯 · 三层平台灯具",.003)
    T,collection=old


engineering_street()
