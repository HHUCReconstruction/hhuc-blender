"""One continuous east pavement, from the inscribed wall to the end of the cases.

The pre-move aerial and panoramas 59 / 60 show asphalt directly against
the stairs. The obsolete local pavements must be removed, not paved over.
"""
import bmesh


def retire_footways(obj, original):
    # Materials and surveyed extents identify the obsolete solids. Keep the
    # manholes, all unrelated stonework and the earlier junction on the west.
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    xf = inv @ obj.matrix_world
    remove = set()
    count = 0
    for face in bm.faces:
        if face.normal.z < 0.8:
            continue
        material = obj.data.materials[face.material_index].name
        if material not in {"石材 | 青灰", "铺地 | 刷面", "人行道 | 灰色联锁砖"}:
            continue
        x,y,z = xf @ face.calc_center_median()
        if original:
            take = (material == "石材 | 青灰" and 57.81<x<59.35 and 65<y<121
                    or material == "铺地 | 刷面" and 58<x<62 and 89<y<110)
        else:
            take = (material in {"人行道 | 灰色联锁砖","石材 | 青灰"}
                    and 56.6<x<57.5 and 96<y<122)
        if take:
            count += 1
            remove.update(face.verts)
    # Each kerbstone and pavement sheet is its own closed, eight-vertex island.
    remove = {u for v in remove for f in v.link_faces for u in f.verts}
    assert len(remove)==count*8 and count>=16, (obj.name,count,len(remove))
    bmesh.ops.delete(bm,geom=list(remove),context="VERTS")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    return count


def make_east_approach():
    legacy = s.objects["沥青与路缘 · 铸铁检修井"]
    junction = s.objects["路口 · 停车线、树池与石材侧石"]
    retired = [retire_footways(legacy,True),retire_footways(junction,False)]
    name = "转角圆弧路缘和东侧人行道"
    old = s.objects[name]
    old_mesh = old.data
    bpy.data.objects.remove(old,do_unlink=True)
    assert not old_mesh.users
    bpy.data.meshes.remove(old_mesh)
    # The outermost stair is x=54.175. Use the very same arc stations for
    # the tiles and both kerb edges. No geometry crosses the open forecourt.
    x0, start, stop = 54.175,95.62,123.46
    east, width, radius = 58.555,0.165,1.735
    cx,cy = east-radius,start+radius
    curb = "石材 | 青灰"
    def arc(r,a):
        return (cx+r*cos(a),cy+r*sin(a))
    def strip(a,b,c,d):
        poly([a,b,c,d],0.045,0.111,curb)
    curve = list(np.linspace(-pi/2,0,41))
    outline = [(x0,start+width)] + [arc(radius-width,a) for a in curve]
    outline += [(east-width,stop),(54.42,stop),(54.42,98.26),(x0,98.26)]
    poly(outline,0.041,0.104,paving)
    for a,b in zip(curve,curve[1:]):
        strip(arc(radius,a),arc(radius,b),arc(radius-width,b),arc(radius-width,a))
    # Stone joints follow the tangent on both sides. The cap ends at the
    # stair cheek, not at the unconnected edge of the old straight road.
    for xa,xb in zip(np.linspace(x0,cx,4),np.linspace(x0,cx,4)[1:]):
        block(xa,xb,start,start+width,0.045,0.156,curb)
    stations = np.linspace(cy,stop,28)
    for a,b in zip(stations,stations[1:]):
        block(east-width,east,a,b,0.045,0.156,curb)
    joint_material = "缝隙"
    for x in np.linspace(x0,cx,4)[1:]:
        block(x-0.002,x+0.002,start,start+width,0.155,0.1565,joint_material)
    for a in curve[8::8]:
        span(arc(radius-width,a),arc(radius,a),0.155,0.004,0.0015,joint_material)
    for y in stations[1:-1]:
        block(east-width,east,y-0.002,y+0.002,0.155,0.1565,joint_material)
    # Blend the carriageway into the same asphalt surface as the plaza.
    # The broad cross-street at the north end sits slightly higher.
    # Start below the existing surface to avoid a vertical seam at the plaza.
    top = [(east,96.20,0.056),(68.764,96.20,0.056),
           (68.764,123.9,0.098),(east,123.9,0.098)]
    bottom = [(x,y,0.012) for x,y,z in top]
    build(bottom+top,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),
                     (2,3,7,6),(3,0,4,7)],"广场西路 · 补面沥青")
    # Drain slots are set in the vertical curb face below the paving.
    for y in (103.64,116.30):
        for j in range(8):
            box(east+0.001,y-0.218+0.061*j,0.101,0.005,0.036,0.033,seal)
    result = flush(name,0.0018)
    result["参考"] = "搬迁前航拍、图书馆与图书馆东边大路全景 59 / 60"
    result["旧步道与侧石清理"] = retired
    return result


T = W
group("206 | 图书馆 · 东侧橱窗与室内展墙")
east_approach = make_east_approach()
