"""Lay horizontal floor courses in architectural metres, across slab boundaries."""
def floor_courses():
    # These finishes use the Survey UV in metres. Keep painted paths, roof
    # membranes, ceramic wall cladding and hand-mapped images out of the pass.
    floors = {
        '门厅 · 亮面', '内厅 | 磨光花岗岩', '为学 | 天然石地坪',
        '馆内 | 磨光水磨石', '公寓 · 旧地板', '公寓 · 广场浅砖',
        '步廊 | 防滑面层', '步廊 | 窄条陶砖', '泳池 · 防滑池砖',
        '泳池 · 旧蓝面砖', '馆 | 灰色踏面', '馆 | 广场拼方',
        '广场 · 烧面石', '广场 · 浅粉花岗岩', '广场 · 深分格',
    }
    changes = {}
    for obj in s.objects:
        if obj.type != 'MESH' or obj.hide_render:
            continue
        mesh = obj.data
        if mesh.users != 1 or not mesh.uv_layers or mesh.uv_layers.active.name != 'Survey UV':
            continue
        slots = [i for i,m in enumerate(mesh.materials) if m and m.name in floors]
        if not slots:
            continue
        layer = mesh.uv_layers.active.data
        xf = W.inverted() @ obj.matrix_world
        count = 0
        for face in mesh.polygons:
            if face.material_index not in slots or face.normal.z < .9999 or face.area < .01:
                continue
            indices = list(face.loop_indices)
            pts = [xf @ mesh.vertices[i].co for i in face.vertices]
            edges = [q-p for p,q in zip(pts,pts[1:]+pts[:1])]
            j = max(range(len(edges)),key=lambda i: edges[i].length_squared)
            delta = layer[indices[(j+1)%len(pts)]].uv - layer[indices[j]].uv
            if delta.length < .01:
                continue
            # Work relative to the long wall, not the Blender world axes. A
            # diagonal course or an existing orthogonal projection is intentional.
            uv_angle = atan2(delta.y,delta.x)
            if abs(sin(4*uv_angle)) < .014:
                continue
            angle = (atan2(edges[j].y,edges[j].x)+pi/4)%(pi/2)-pi/4
            origin = (0.,0.)
            if obj.name.startswith('厚德 · 椭圆厅') and len(pts)>8:
                # The longest chord of an ellipse is not its principal axis.
                angle,origin = -.7,(340.09,33.62)
            elif obj.name.startswith('中庭 · 双层回廊') or abs(angle)<.003:
                angle = 0.
            else:
                angle = round(angle,3)
            c,t = cos(angle),sin(angle)
            for index,p in zip(indices,pts):
                x,y = p.x-origin[0],p.y-origin[1]
                layer[index].uv = (x*c+y*t,y*c-x*t)
            count += 1
        if count:
            mesh.update()
            changes[obj.name] = count
    return changes


bpy.context.view_layer.update()
course_changes = floor_courses()
