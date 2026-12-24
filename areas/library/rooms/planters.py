"""Register the entrance planting with the diagonal facade and its raised pavement."""
import bmesh

# The original porch, bamboo, pots and ramp were drawn in the front elevation's
# local frame. Keep the pot, soil and roots together on the new stair landing.
front = FR.inverted()
pots = (5.28, 6.62, 7.17)
centres = [(47.82,95.72),(49.14,95.72),(50.12,95.72)]


def pot_at(u):
    i = min(range(3),key=lambda j:abs(pots[j]-u))
    return pots[i],centres[i]


def edit_cluster(name, change):
    ob = s.objects[name]
    mesh = ob.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    to_front = front @ ob.matrix_world
    back = ob.matrix_world.inverted()
    discard = []
    for v in bm.verts:
        p = change(to_front @ v.co)
        if p is None:
            discard.append(v)
        else:
            v.co = back @ p
    if discard:
        bmesh.ops.delete(bm,geom=discard,context="VERTS")
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def pots_and_ramp(pt):
    x,y,z = pt
    if x<4:
        return FR @ pt
    u, (a,b) = pot_at(x)
    return W @ Vector((a+(x-u)*1.19,b+(y-0.57)*1.19,0.707+1.185*(z-0.59)))


def stems(pt):
    x,y,z = pt
    if z>5:
        # Unanchored grass from the old solid roof has no soil on the new flashing.
        return None
    if x>4:
        u,(a,b) = pot_at(x)
        return W @ Vector((a+(x-u)*1.19,b+(y-0.57)*1.19,1.073+max(0,z-0.88)*1.19))
    return FR @ Vector((-4.27+(x+4.56)*0.535,-0.75+(y-0.30)*0.47,0.705+(z-0.566)*0.91))


edit_cluster("无障碍坡道 · 不锈钢栏杆", pots_and_ramp)
edit_cluster("竹枝与新叶 · 屋顶野草", stems)
s.objects["竹枝与新叶 · 屋顶野草"].name = "馆前 · 入口竹枝与盆栽新叶"
for ob in list(s.objects):
    if ob.type!="MESH" or not ob.name.startswith(("shrub_02","fern_02")):
        continue
    u,v,h = front @ ob.matrix_world.translation
    if -10.7<u<4.8 and 0.77<v<1.53 and abs(h-5.47)<0.005:
        removed.append(ob.name)
        bpy.data.objects.remove(ob,do_unlink=True)
        continue
    if -5.3<u<-3.3 and -0.34<v<0.52 and 0.50<h<0.60:
        # Preserve distinct heights and silhouettes within the narrow bed. The
        # two limits keep the crown off both the gable and the cantilever.
        x = -4.23+(u+4.46)*0.59
        y = -0.73+(v-0.09)*0.47
        local = front @ ob.matrix_world
        extent = np.array([tuple(local @ Vector(q)) for q in ob.bound_box])
        dx,dy = np.abs(extent[:,:2]-(u,v)).max(0)
        spread = min(0.74,(x+5.19)/dx,(-0.135-y)/dy,0.70/dy)
        ob.scale.x *= spread
        ob.scale.y *= spread
        ob.scale.z *= 0.749 if ob.name.startswith("shrub") else 0.94
        ob.location = FR @ Vector((x,y,0.699))
        adjusted.append(ob.name)
    if 5.1<u<7.2 and abs(v-0.57)<0.01 and 0.85<h<0.88:
        _, (a,b) = pot_at(u)
        # Fit each nursery asset to the same soil level even when its origin
        # is above the bottom of the root ball. Ground the lowest point in soil.
        lowest = min((ob.matrix_world.to_3x3() @ q.co).z for q in ob.data.vertices)
        ob.location = W @ Vector((a,b,1.0705-0.79*lowest))
        ob.scale *= 0.79
        adjusted.append(ob.name)
T = FR
box(-4.21,-0.74,0.596,1.94,1.152,0.106,stonewall)
box(-4.21,-0.74,0.701,1.84,1.052,0.012,"绿地 | 裸土")
flush("馆前 · 入口竹丛花台",0.009)
T = W

# Litter was scattered before the splayed side door was surveyed. Remove only
# whole leaves beneath the masonry and the camera post, keeping every tree trunk.
ob = s.objects["馆前 · 白灰树干与路旁落叶"]
bm = bmesh.new()
bm.from_mesh(ob.data)
xf = inv @ ob.matrix_world
drop = []
for v in bm.verts:
    x,y,z = xf @ v.co
    if z<0.077 and ((x>-29.2 and y>85.45) or hypot(x+17.887,y-73.926)<0.34):
        drop.append(v)
drop = {u for v in drop for f in v.link_faces for u in f.verts}
drop = {u for v in drop for f in v.link_faces for u in f.verts}
bmesh.ops.delete(bm,geom=list(drop),context="VERTS")
bm.to_mesh(ob.data)
bm.free()
ob.data.update()
bpy.context.view_layer.update()
