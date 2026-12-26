"""Planting observed from the lawn and in the reverse view of the jets."""
def rs_finish_rocks():
    # Project by dominant face direction, including the shoulder and back.
    # Preserve every engraved triangle and its separate gold assignment.
    ob = s.objects["若水广场 · 原笔阴刻与圆拱石背"]
    to_rock = ob.matrix_world.inverted()
    flank = sorted((p for p in s.objects if p.name.startswith("若水广场 · 入土配石")), key=lambda p:p.name)
    for i,ob in enumerate([ob]+flank):
        mesh = ob.data
        xyz = np.empty((len(mesh.vertices),3),"f")
        mesh.vertices.foreach_get("co",xyz.ravel())
        n = np.empty((len(mesh.polygons),3),"f")
        mesh.polygons.foreach_get("normal",n.ravel())
        count = np.empty(len(n),"i")
        mesh.polygons.foreach_get("loop_total",count)
        direction = np.argmax(abs(n),axis=1)
        if i==0:
            # Use a stable projection on the reading face even on the
            # nearly vertical return inside each individual engraved cut.
            direction[:ob["正面三角面数"]] = 1
        axis = np.repeat(direction,count)
        idx = np.empty(len(mesh.loops),"i")
        mesh.loops.foreach_get("vertex_index",idx)
        uv = np.column_stack((xyz[idx,(axis==0).astype(int)],xyz[idx,np.where(axis==2,1,2)]))
        # The stone foot uses world height, independent of lean or burial.
        # Keep one continuous projection through all of the carved strokes.
        uv[:,0] += (1.79,.79,2.52,1.23)[i]
        surface_z = xyz @ np.array(ob.matrix_world[2][:3]) + ob.matrix_world[2][3]
        if i==0:
            uv[:,1] = np.where(axis==2,1.13+xyz[idx,1],.45+surface_z[idx])
        else:
            uv[:,1] = np.where(axis==2,2.98+.76*xyz[idx,1],2.69+surface_z[idx])
        (mesh.uv_layers.active or mesh.uv_layers.new(name="Stone metres")).data.foreach_set("uv",uv.astype("f").ravel())
        mesh.update()
        ob.material_slots[0].material = M[rs_rock]
    gold = M["碑文 | 描金"]
    leaf = gold.node_tree.nodes["Principled BSDF"]
    gold.diffuse_color = leaf.inputs["Base Color"].default_value = rgb("d6ae68")
    leaf.inputs["Roughness"].default_value = .495
    leaf.inputs["Metallic"].default_value = .42
    leaf.inputs["Coat Weight"].default_value = .035

    # Keep the tufts low and broken up, clear of the inscription.
    for ob in s.objects:
        if ob.name.startswith("石根 · 麦冬"):
            x = (to_rock @ ob.matrix_world.translation).x
            ob.scale.x *= .66
            ob.scale.y *= .63
            ob.scale.z *= .21+.17*abs(x)/2.6
            ob.location.z = -.006


def rs_site():
    for label,surface in (("红砖园路 · 竹林与多处分岔",rs_brick),("卵石园路 · 绕树环道",rs_pebble),
                          ("林下休憩 · 弧脚水磨石长凳",rs_seat)):
        ob = s.objects[label]
        ob.material_slots[0].material = M[surface]
        if "园路" in label:
            rs_uv(ob,pi/4 if surface==rs_brick else 0.)

    rs_finish_rocks()

    for ob in list(s.objects):
        x,y,z = P.inverted() @ ob.matrix_world.translation
        if 43<y<57 and abs(x)<17 and z>4.4 and ob.name.startswith("tree_small_02"):
            # In the 2023 aerial the row behind the sign has joined, tall crowns.
            # Keep the matched forks on their original trunks.
            ob.scale.x *= 1.26+.08*cos(x)
            ob.scale.y *= 1.22+.10*sin(x)
            ob.scale.z *= 1.38+.14*sin(1.7*x)
        if 46.1<y<49.51 and -11.8<x<11.1 and ob.name.startswith("shrub_02"):
            ob.scale *= .61
            if abs(x)<1.6:
                ob.location += P.to_3x3() @ Vector((-.37 if x<0 else .37,.34,0))
        if 46.3<y<49.8 and abs(x)<10.8 and ob.name.startswith("绿篱 · 修剪灌木"):
            ob.scale.z *= .75 if ob.scale.z>1.25 else .92

    # The low, clipped hedge flanks the narrow gap to the pebble walk.
    # Four round bushes stand proud of it, two at the entrance to the walk.
    source = s.objects["绿篱 · 修剪灌木.190"]
    for i,(x,y,w,h) in enumerate([(-7.23,46.12,1.51,1.04),(-1.57,46.89,1.68,1.12),
                                  (1.61,46.94,1.64,1.11),(9.18,45.78,1.51,1.04)]):
        ob = bpy.data.objects.new("若水园路 · 门径球灌",source.data)
        collection.objects.link(ob)
        ob.matrix_world = P @ pose(x,y,-.018,2.73*i) @ Matrix.Diagonal((w,.89*w,h,1))
    # Leaves scattered over the whole grove used the path elevation, also
    # over bare turf. Snap each intact blade to its actual support triangle.
    from mathutils.bvhtree import BVHTree
    support = []
    for k in ("红砖园路 · 竹林与多处分岔","卵石园路 · 绕树环道","沿路红砖侧石",
              "若水旱喷 · 火烧石分块与深色嵌带","椭圆广场 · 周圈"):
        obj = s.objects[k]
        surface = obj.data
        world = obj.matrix_basis
        support.append(BVHTree.FromPolygons([world@v.co for v in surface.vertices],
                                            [tuple(p.vertices) for p in surface.polygons]))
    rs_verge(support)
    leaves = s.objects["树下零散落叶"]
    mesh = leaves.data
    assert len(mesh.vertices)%7==0
    for k in range(0,len(mesh.vertices),7):
        center = leaves.matrix_world @ mesh.vertices[k].co
        start = Vector((center.x,center.y,.16))
        z = max([-.001]+[hit.z for tree in support
                         if (hit:=tree.ray_cast(start,Vector((0,0,-1)),.19)[0]) is not None])
        for j in range(7):
            mesh.vertices[k+j].co.z += z+.0008-center.z
    mesh.update()
    # Extend the root flare of the most exposed trees, rather than
    # terminating every trunk as a straight pipe in the grass.
    rng = np.random.default_rng(2306)
    for x,y,r in [(5.65,53.1,.26),(-8.,47.62,.207),(-4.79,48.5,.20),
                  (2.9,48.1,.207),(5.62,48.76,.207),(7.85,48.78,.20),
                  (11.08,47.17,.21),(-12.15,45.97,.203)]:
        for j in range(7):
            a = tau*j/7+rng.uniform(-.22,.22)
            span = rng.uniform(.46,.77)
            rod((x+r*.59*cos(a),y+r*.59*sin(a),rng.uniform(.12,.34)),
                (x+span*cos(a),y+span*sin(a),-.035),r*.61,"树身 | 悬铃木",8,.022)
    roots = flush("若水林下 · 主干根张")
    for trunk in (roots,s.objects["林下乔木 · 主干和分杈"]):
        trunk.material_slots[0].material = M[rs_plane]


def rs_ground_grove():
    """Put the complete bark mesh at the surveyed foot of each raised crown.

    The earlier pass records a tree as one or two tapered segments below a
    full tree asset. Use the segment ends as survey marks. Keep each crown
    apex in position and reuse the lower mesh only for the flared root collars.
    """
    bpy.context.view_layer.update()
    stems = s.objects["林下乔木 · 主干和分杈"]
    data = stems.data
    caps = [stems.matrix_world @ face.center for face in data.polygons if len(face.vertices)>8]
    lines = list(zip(caps[::2],caps[1::2]))
    trees = [o for o in s.objects if o.name.startswith("tree_small_02")
             and o.users_collection[0]==stems.users_collection[0] and o.location.z>4.4]
    axis = Vector((0,0,1))
    bottom = stems.matrix_world.inverted()
    coords, faces, uv = [], [], []
    for base,tip in lines:
        if base.z>.1:
            continue
        if tip.z<4:
            tip, = [b for a,b in lines if (a-tip).length<.01]
        tree = min(trees,key=lambda o:(o.location-tip).length)
        assert (tree.location-tip).length<.65
        trees.remove(tree)
        height = max(p[2] for p in tree.bound_box)
        crown = tree.matrix_world @ (axis*height)
        base.z = -.072
        rise = crown-base
        tree.location = base
        tree.rotation_euler = (axis.rotation_difference(rise.normalized())
                               @ tree.rotation_euler.to_quaternion()).to_euler()
        tree.scale.z = rise.length/height
        tree["若水树根标高"] = base.z
        width = .085*(tree.scale.x+tree.scale.y)/2
        start = len(coords)
        for h,gain in [(-.06,1.96),(.062,1.51),(.18,1.18),(.36,.92),(.51,.63)]:
            for i in range(24):
                a = tau*i/24
                flare = 1.+(.13*cos(5*a+tip.x)+.09*sin(7*a+tip.y))*max(0,1-2*h)
                root = base+rise.normalized()*(h-base.z)+Vector((cos(a),sin(a),0))*width*gain*flare
                coords.append(bottom@root)
        for j in range(4):
            for i in range(24):
                a = start+j*24+i
                b = start+j*24+(i+1)%24
                faces.append((a,b,b+24,a+24))
                uv.extend([(width*tau*k/24,coords[t].z) for k,t in
                           ((i,a),(i+1,b),(i+1,b+24),(i,a+24))])
    assert not trees and len(coords)==31*120
    data.clear_geometry()
    data.from_pydata(coords,[],faces)
    data.polygons.foreach_set("use_smooth",np.ones(len(faces),dtype=bool))
    (data.uv_layers.active or data.uv_layers.new(name="Survey UV")).data.foreach_set(
        "uv",np.asarray(uv,"f").ravel())
    data.update()
    stems["连续树干数量"] = len(coords)//120
    bpy.context.view_layer.update()


rs_site()
rs_ground_grove()
