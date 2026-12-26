"""Houde survey pass. Local metres: +x west, +y south. Floor 1 is at +0.616."""
component("geometry")
component("east_palette")
component("facade")
C = {c.name: c for c in bpy.data.collections}
M = {m.name: m for m in bpy.data.materials}
HD = W @ pose(358.5, 30.6, 0, pi)
HD_OVAL = HD @ pose(18.41, -3.02, 0, -.7)
HD_FLOORS = [.616 + 4.02*i for i in range(5)]
HD_BACK = 22.16
# The barrel roof is visible in the two aerial passes. Extents of the
# intermediate landings are estimates, kept separate from the room plan.
HD_WELLS = [(-36.77,-25.89),(-24.13,-20.66),(-18.86,-8.93)]
T = HD
hd_fabric = "礼堂 · 藏蓝布绒"
hd_shell = "礼堂 · 炭灰布绒"
hd_paint = "馆内 | 米白乳胶漆"
hd_tile = "门厅 · 亮面"
hd_floor = "厚德东梯 · 水磨石"
hd_ceiling = "门厅 · 天花"
hd_wood = "英才内装 · EC深色木门"
hd_birch = "为学 · 浅榉木桌椅"
hd_legs = "为学 · 灰色粉末喷涂桌架"
hd_tube = "为学 · 乳白荧光灯管"
hd_glass = "厚德东梯 · 青灰夹胶"
hd_clear = "门厅 · 无色夹胶"
hd_tilewall = "现场 · 厚德 大厅 · 米黄石灰岩"
hd_wash = "现场 · 厚德 东区 · 釉白外墙"
hd_ice = "现场 · 厚德 厚德 · 浅蓝氟碳板"
hd_changed = []
hd_lights = []


def hd_batch(label, note, bevel=0, replace=False):
    """Keep stable scene labels, including those already used by tour bookmarks."""
    if replace:
        ob = s.objects[label]
        old_mesh = ob.data
        assert old_mesh.users == 1
        bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.meshes.remove(old_mesh)
    assert label not in s.objects
    if T.to_3x3().determinant() < 0:
        # Reverse both loops and UV corners for a mirrored teaching room.
        first = 0
        for i,face in enumerate(faces):
            end = first + len(face)
            faces[i] = face[::-1]
            uvs[first:end] = uvs[first:end][::-1]
            first = end
    ob = flush(label, bevel)
    ob['厚德复核'] = note
    hd_changed.append(ob.name)
    return ob


def hd_cut(label, drop):
    """Remove whole connected components, never rely on Blender's polygon indices."""
    ob = s.objects[label]
    mesh = ob.data
    assert mesh.users == 1
    xf = HD.inverted() @ ob.matrix_world
    bm = bmesh.new()
    bm.from_mesh(mesh)
    remove = []
    for v in bm.verts:
        if v.tag:
            continue
        stack = [v]
        island = []
        while stack:
            u = stack.pop()
            if u.tag:
                continue
            u.tag = True
            island.append(u)
            stack.extend(e.other_vert(u) for e in u.link_edges if not e.other_vert(u).tag)
        points = np.array([xf @ u.co for u in island])
        low, high = points.min(0), points.max(0)
        if drop(*((high+low)*.5), *(high-low)):
            remove.extend(island)
    assert remove, label
    bmesh.ops.delete(bm, geom=remove, context='VERTS')
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    ob["厚德复核"] = "按大厅全景和教学楼外观复核，去除挡路的封板。"
    hd_changed.append(label)


def hd_lamp(name, x, y, z, w, h, day, night, tint=(1.,.946,.86)):
    label = "厚德室内 · " + name
    assert label not in s.objects
    lamp = bpy.data.lights.new(label, 'AREA')
    lamp.shape = 'RECTANGLE'
    lamp.size, lamp.size_y = w, h
    lamp.color = tint
    lamp.energy = day
    ob = bpy.data.objects.new(label, lamp)
    collection.objects.link(ob)
    xf = T @ pose(x,y,z)
    if abs(abs(xf.to_3x3().determinant()) - 1) > .001:
        xf = Matrix.Translation(xf.translation) @ HD.to_quaternion().to_matrix().to_4x4()
    ob.matrix_world = xf
    ob["灯组"] = "厚德楼 · " + name.split()[0]
    v = lamp.driver_add("energy").driver
    var = v.variables.new()
    var.name = 'h'
    var.targets[0].id = s.objects["HHUC · 环境控制"]
    var.targets[0].data_path = '["当地时间"]'
    v.expression = f"{day}+({night-day})*min(1,max(0,abs(h-12)-5))"
    hd_lights.append(label)


def hd_span(a,b,y,z,d,h,m):
    if b-a > .002 and h > .002:
        box((a+b)/2, y, z, b-a, d, h, m)


def hd_window(a,b,y,z,h,count,glass=hd_glass,cross=.56,material=jade):
    w = (b-a)/count
    for i in range(count):
        plane(a+(i+.5)*w,y,z+.023,w-.021,h-.046,glass)
    for i in range(count+1):
        box(a+i*w,y,z,.044,.066,h,material)
    for dz in ([0,h-.047]+([h*cross] if cross else [])):
        hd_span(a,b,y,z+dz,.068,.047,material)
    hd_span(a-.04,b+.04,y-.042,z-.058,.284,.061,metal)


def hd_wall(a,b,y,z,h,openings,m=hd_wash,depth=.24):
    """Each aperture has a real sill and lintel, so it also admits light from inside."""
    last = a
    for left,right,sill,height in sorted(openings):
        assert last <= left+.001 and right <= b+.001,(last,left,right,b)
        hd_span(last,left,y,z,depth,h,m)
        hd_span(left,right,y,z,depth,sill,m)
        hd_span(left,right,y,z+sill+height,depth,h-sill-height,m)
        last = right
    hd_span(last,b,y,z,depth,h,m)


def hd_fixture(x,y,soffit,w=1.19,wide=.39):
    # Dimension from the finished ceiling (or the end of a pair of hangers).
    box(x,y,soffit-.024,w,wide,.025,hd_legs)
    for side9 in [-1,1]:
        box(x,y+side9*wide*.216,soffit-.036,w-.09,wide*.32,.013,hd_tube)


def hd_door(x,y,z,w=1.04,opened=False,side=1):
    global T
    prev = T
    for i in [-1,1]:
        box(x+i*(w/2-.036),y,z,.072,.211,2.284,hd_wood)
    box(x,y,z+2.23,w,.214,.08,hd_wood)
    T = prev @ pose(x-w/2+.074,y,z,side*1.53 if opened else 0.)
    width = w-.148
    box(width/2,0,.011,width,.049,2.212,hd_wood)
    for i in [-1,1]:
        for dz in [.28,1.05,1.87]:
            cyl(.034,i*.028,dz,.009,.096,steel,8)
        rod((width-.104,i*.026,1.02),(width-.104,i*.091,1.02),.022,steel,12)
        rod((width-.104,i*.091,1.02),(width-.247,i*.091,1.02),.015,steel,10)
    T = prev
    box(x+w*.5+.165,y-side*.092,z+1.35,.09,.033,.09,"白漆")


def hd_rotate(x,y,a):
    global T
    T = HD @ pose(x,y,0,a)


def hd_steps(x,y,z,width,n,depth,rise):
    for j in range(n):
        top=z+(j+1)*rise
        box(x,y+(j+.5)*depth,top-.176,width,depth+.001,.176,hd_floor)
        for dy in [.03,.057]:
            box(x,y+j*depth+dy,top+.001,width-.065,.012,.002,dark)


def hd_flight(cx, y0, y1, z, width, rise, n=12, inside=1):
    step = (y1-y0)/n
    sign = 1 if step>0 else -1
    for i in range(n):
        y = y0+(i+.5)*step
        top = z+rise*(i+1)/n
        box(cx,y,top-.223,width,abs(step)+.001,.223,hd_floor)
        for offset in [.036,.059]:
            box(cx,y0+i*step+sign*offset,top+.0005,width-.075,.012,.002,dark)
        for dx in [-.065,.065]:
            cyl(cx+inside*(width/2-.052),y+dx,top,.009,.948,steel,7)
    x = cx+inside*(width/2-.052)
    for dz,r in [(.12,.014),(.975,.031)]:
        rod((x,y0,z+dz+rise/(2*n)),(x,y1,z+rise+dz+rise/(2*n)),r,steel,12)
    # Closed inclined soffit under the steps.
    for side9 in [-1,1]:
        u = cx+side9*width/2
        winding=(0,3,2,1) if side9==sign else (0,1,2,3)
        build([(u,y0,z+.01),(u,y1,z+rise+.01),(u,y1,z+rise-.27),(u,y0,z-.27)],[winding],hd_paint)
    # UE culls the reverse side. The soffit must face down on both runs.
    winding=(0,3,2,1) if sign<0 else (0,1,2,3)
    build([(u,y,v) for u,y,v in [(cx-width/2,y0,z-.27),(cx-width/2,y1,z+rise-.27),
          (cx+width/2,y1,z+rise-.27),(cx+width/2,y0,z-.27)]],[winding],hd_paint)


def hd_caption(text,xf,width,height,material):
    global T
    cu=bpy.data.curves.new("厚德字形临时","FONT")
    cu.body=text
    cu.font=next(f for f in bpy.data.fonts if f.name.startswith('SimHei'))
    cu.resolution_u=5
    cu.extrude=.008
    ob=bpy.data.objects.new(cu.name,cu)
    collection.objects.link(ob)
    bpy.context.view_layer.update()
    temp=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    pts=np.array([v.co[:] for v in temp.vertices])
    pts-=np.mean([pts.min(0),pts.max(0)],axis=0)
    pts[:,:2]*=np.array([width,height])/np.ptp(pts[:,:2],axis=0)
    pts[:,2]*=.059
    T=xf@Matrix.Rotation(pi/2,4,'X')
    build(pts,[tuple(f.vertices) for f in temp.polygons],material)
    bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.curves.remove(cu)
    T=HD
