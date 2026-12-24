"""Align the two inherited rows with the grass verges along the courts."""
import bmesh

# L1 and the view from the business school show the large, whitewashed
# trunk on the southern lip of the island. The inherited main and companion
# meshes shared a station in the middle of the asphalt. Move them as a pair.
island_tree = [o for o in s.objects if o.name.startswith("图书馆树群") and
               ((inv @ o.matrix_world.translation).xy-Vector((-41.336,71))).length < 0.2]
assert len(island_tree)==2
for ob in island_tree:
    ob.location += W.to_3x3() @ Vector((8.41,6.32,0))
    adjusted.append(ob.name)
bpy.context.view_layer.update()

# In the 2022 oblique view, the lane between the two rows of mature
# trees stays open all the way to the square. Retire only the original
# unregistered entrance scatter between those two surveyed rows.
for ob in list(s.objects):
    if ob.type!="MESH" or not ob.name.startswith(
            ("tree_small_02","jacaranda_tree","shrub_02","fern_02","为学 · tree_small")):
        continue
    x,y,z = inv @ ob.matrix_world.translation
    if not (0<x<25 and 61.0<y<70.97 and z<0.15):
        continue
    if ob.users_collection[0].name[:2] in ("08","09"):
        removed.append(ob.name)
        bpy.data.objects.remove(ob,do_unlink=True)
    elif ob.name.startswith("为学 · tree_small"):
        ob.location += W.to_3x3() @ Vector((0,72.16-y,0))
        adjusted.append(ob.name)

# The old activity-centre hedge ran across the service lane instead of
# around the green beside it. Keep its length and the individual shrubs.
# Stations on either side of the lane are approximate, based on the
# pre-move view from the north-west, not the later drone vegetation.
north_plants = []
for ob in s.objects:
    if ob.type!="MESH":
        continue
    x,y,z = inv @ ob.matrix_world.translation
    delta = None
    if ob.name.startswith("组团 · 灌木"):
        if 24.92<x<25.29 and 119.2<y<126:
            delta = (26.68+y-119.36-x,126.23+0.12*sin(y)-y)
        elif 22.7<x<24 and 127.8<y<130:
            delta = (1.38,0)
    elif ob.name.startswith(("图书馆树群","tree_small_02","jacaranda_tree","宿舍 · 乔木")):
        # Each pair is located by the trunk, preserving the original
        # 104 mm offset of the secondary crown.
        for a,b,u,v in [
            (20.596,127.555,27.08,128.49),(22.706,127.608,31.09,132.03),
            (23.208,126.967,34.46,128.26),(31.400,122.818,29.43,126.76),
            (54.514,126.205,50.47,128.71),(53.624,132.729,50.28,132.43),
            (56.32,126.60,47.53,128.47),(57.25,125.20,44.25,124.83),
            (-42.857,129.9,-44.71,131.09),(-9.957,122.589,-6.93,120.51),
        ]:
            if hypot(x-a,y-b)<0.19:
                delta = (u-a,v-b)
                break
    if delta:
        ob.location += W.to_3x3() @ Vector((*delta,0))
        north_plants.append(ob)
        adjusted.append(ob.name)
bpy.context.view_layer.update()

# This part runs before the building clearance and mesh intersection tests.
# Keep the surveyed longitudinal stations. Paired crowns follow their parent.
for ob in list(s.objects):
    if ob.type != "MESH" or not ob.name.startswith(("图书馆树群","宿舍 · 乔木")):
        continue
    x, y, _ = inv @ ob.matrix_world.translation
    if not (-47.5 < x < -33.5 and 75 < y < 121):
        continue
    if x < -40.6:
        target = min(x, -44.74 + 0.15*sin(y))
    else:
        target = max(-37.33, min(x, -36.34 + 0.15*sin(y)))
    if target != x:
        ob.location += W.to_3x3() @ Vector((target-x,0,0))
        adjusted.append(ob.name)

# A freestanding cylinder at the axis can miss an angled trunk. Apply limewash
# to the bark itself using world height while retaining the normal map.
def limewash(material):
    coat = material.copy()
    coat.name = "馆前 · 树干刷白与树皮纹理"
    nodes(coat)
    p = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    base = p.inputs["Base Color"]
    pos = node("NewGeometry",-1370,-780).outputs["Position"]
    split = node("SeparateXYZ",-1130,-715)
    link(pos,split.inputs[0])
    height = node("Math",-883,-684)
    height.operation = "LESS_THAN"
    link(split.outputs["Z"],height.inputs[0])
    height.inputs[1].default_value = 1.165
    paint = ramp(noise(pos,21,-1110,-1000,3),"868272","dbdad0",-748,-966)
    mix = node("MixRGB",-401,-703)
    link(height.outputs[0],mix.inputs[0])
    if base.is_linked:
        link(base.links[0].from_socket,mix.inputs[1])
    else:
        mix.inputs[1].default_value = base.default_value
    link(paint,mix.inputs[2])
    link(mix.outputs[0],base)
    return coat


coats = {}
for ob in s.objects:
    if ob.type != "MESH" or not ob.name.startswith("图书馆树群"):
        continue
    x,y,_ = inv @ ob.matrix_world.translation
    if not (-48 < x < 57 and 69 < y < 137 and ob.dimensions.z > 6.7):
        continue
    for slot in ob.material_slots:
        source = slot.material
        if not source or "trunk" not in source.name:
            continue
        if source.name not in coats:
            coats[source.name] = limewash(source)
        slot.link = "OBJECT"
        slot.material = coats[source.name]
assert coats

for name in ("馆前 · 白灰树干与路旁落叶","球场边缘树列 · 树干刷白"):
    ob = s.objects[name]
    xf = inv @ ob.matrix_world
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    candidates = set()
    for face in bm.faces:
        if ob.data.materials[face.material_index].name != "白漆":
            continue
        x,y,_ = xf @ face.calc_center_median()
        if -48 < x < 57 and 69 < y < 137:
            candidates.update(face.verts)
    # Include complete cylinders at the boundary of the selected area.
    candidates = {u for v in candidates for f in v.link_faces for u in f.verts}
    bmesh.ops.delete(bm,geom=list(candidates),context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()

T = W
group("208 | 图书馆 · 球场侧行道树与绿带")
# Two old square soil pads extend past the chamfered ends of the main
# verge. They have no trees and sit above the west entrance driveway.
def clear_driveway_pads():
    obj = s.objects["路口 · 停车线、树池与石材侧石"]
    xf = inv @ obj.matrix_world
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    pads = set()
    for face in bm.faces:
        if obj.data.materials[face.material_index].name != "绿地 | 裸土":
            continue
        x,y,z = xf @ face.calc_center_median()
        if abs(x+18.42)<0.001 and min(abs(y-72.01),abs(y-84.65))<0.001:
            pads.update(face.verts)
    assert len(pads)==16, len(pads)
    bmesh.ops.delete(bm,geom=list(pads),context="VERTS")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()


clear_driveway_pads()


# In the overhead photograph the north end of the tree island is clear of
# the opposite verge. Build both from one outline per bed, including the
# kerb returns. Shared mitre points prevent overlaps at curved corners.
def edged_bed(outline):
    points = [Vector(pt) for pt in outline]
    poly(outline,0.052,0.100,"草地 | 冷季草")
    normals = []
    for a,b in zip(points,points[1:]+points[:1]):
        v = (b-a).normalized()
        normals.append(Vector((-v.y,v.x)))
    offsets = [(n+normals[j-1])*(0.057/(1+n.dot(normals[j-1])))
               for j,n in enumerate(normals)]
    for j,a in enumerate(points):
        b = points[(j+1)%len(points)]
        u,v = offsets[j],offsets[(j+1)%len(points)]
        length = (b-a).length
        count = max(1,ceil(length))
        for k in range(count):
            f,g = k/count,(k+1)/count
            if length>0.45:
                g -= 0.004/length
            p,q = a.lerp(b,f),a.lerp(b,g)
            start,end = u.lerp(v,f),u.lerp(v,g)
            poly([tuple(p-start),tuple(q-end),tuple(q+end),tuple(p+start)],
                 0.048,0.129,"石材 | 青灰")


def verge(x0,x1,y0,y1,south=0):
    outline = []
    for x,y,r,a in ((x0+south,y0+south,south,pi),(x1-south,y0+south,south,-pi/2)):
        if r:
            outline.extend((x+r*cos(t),y+r*sin(t)) for t in np.linspace(a,a+pi/2,11))
        else:
            outline.append((x,y))
    edged_bed(outline+[(x1,y1),(x0,y1)])


def island_outline():
    # The inside edge follows the angled parking row. The outside edge
    # continues straight down the lane. Round the ends into these tangents.
    corners = [
        ((-37.942,76.82),(-37.942,75.26),(-36.38,75.26)),
        ((-30.34,75.44),(-28.32,75.50),(-29.16,77.58)),
        ((-31.77,84.02),(-32.35,85.45),(-33.96,85.45)),
        ((-36.87,85.45),(-37.942,85.45),(-37.942,84.35)),
    ]
    return [tuple((1-t)**2*Vector(p)+2*t*(1-t)*Vector(q)+t*t*Vector(r))
            for p,q,r in corners for t in np.linspace(0,1,15)]


verge(-47.23,-43.422,77.17,121.34)
lane_edge,apron_edge = -37.942,-35.62
edged_bed(island_outline())
verge(lane_edge,apron_edge,93.53,120.46,south=0.59)

# Leave a soil opening for the two trees in the paved inner courtyard
# and the established row in front of the activity centre.
for ob in s.objects:
    x,y,z = inv @ ob.matrix_world.translation
    if ob.type!="MESH" or not (
        ob.name.startswith("图书馆树群") and 0<x<12 and 105<y<109 or
        ob.name.startswith("北区 · 行道树") and -36<x<-4 and 126.5<y<128.4
    ):
        continue
    base = 0.07 if y<110 else 0.095
    box(x,y,base-0.018,1.22,1.22,0.033,"绿地 | 裸土")
    for side in (-1,1):
        box(x+side*0.641,y,base-0.011,0.072,1.35,0.049,"石材 | 青灰")
        box(x,y+side*0.641,base-0.011,1.21,0.072,0.049,"石材 | 青灰")

# Keep the hedge inside the island, leaving the north tip open.
# Translate the crown and its base together.
for plant in s.objects:
    if not plant.name.startswith(("图书馆 · 绿篱","图书馆 · shrub")):
        continue
    xf = inv @ plant.matrix_world
    x,y,z = xf.translation
    if not (-37.8<x<-30.3 and 80<y<86):
        continue
    # The 2022 overhead view shows an arc behind the two trunks, with
    # lawn between it and the parking edge. Keep each shrub with its base.
    angle = atan2(y-81.25,x+34.67)
    target = Vector((-34.65+2.22*cos(angle),79.55+2.73*sin(angle),z))
    plant.location += W.to_3x3() @ (target-xf.translation)
    plant.scale.z *= 0.69
    adjusted.append(plant.name)


def match_avenue():
    # Split just the two west-road faces at the approach. The rest of
    # the avenue retains its own material and all original road markings.
    obj = s.objects["两条校道 · 路面与缩缝"]
    xf = inv @ obj.matrix_world
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    old = obj.data.materials.find("西门 · 旧沥青")
    assert old >= 0
    obj.data.materials.append(M["路面 | 沥青"])
    new = len(obj.data.materials)-1
    faces = [f for f in bm.faces if f.material_index==old]
    geom = faces+list({e for f in faces for e in f.edges})+list({v for f in faces for v in f.verts})
    bmesh.ops.bisect_plane(bm,geom=geom,dist=0.00001,
                           plane_co=xf.inverted() @ Vector((-52,67,0)),
                           plane_no=xf.to_3x3().transposed() @ Vector((1,0,0)))
    part = [f for f in bm.faces if f.material_index==old and (xf @ f.calc_center_median()).x>-52]
    assert len(part)==2
    for face in part:
        face.material_index = new
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()


match_avenue()


def grade(top):
    build([(x,y,0.016) for x,y,z in top]+top,[(3,2,1,0),(4,5,6,7),(0,1,5,4),
          (1,2,6,5),(2,3,7,6),(3,0,4,7)],"路面 | 沥青")


# Tie the sports lane into the avenue to its south and the forecourt to
# its east. Each end meets the actual adjacent asphalt height.
grade([(-43.422,74.50,0.121),(lane_edge,74.50,0.121),
       (lane_edge,82.13,0.101),(-43.422,82.13,0.101)])
grade([(lane_edge,74.50,0.121),(-32,74.50,0.121),
       (-32,75.25,0.058),(lane_edge,75.25,0.058)])
# The last seven metres have crossfall as well as longitudinal slope.
# A single warped quad creates a diagonal ridge when triangulated.
points,quads = [],[]
for j in range(41):
    x = -32+7*j/40
    for k in range(5):
        f = k/4
        points.append((x,74.5+0.75*f,(0.121-0.060*j/40)*(1-f)+0.058*f))
        n = len(points)-1
        if j and k:
            quads.append((n-6,n-1,n,n-5))
build(points,quads,"路面 | 沥青")
grade([(lane_edge,84.35,0.101),(apron_edge,84.35,0.058),
       (apron_edge,94.20,0.058),(lane_edge,94.20,0.101)])
flush("图书馆 · 球场侧绿带和分段路缘石",0.005)
bpy.context.view_layer.update()
