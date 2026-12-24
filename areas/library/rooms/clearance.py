"""Check real branch and leaf coordinates, not just origins, against library envelopes."""
T = W
# 2023 east-road view: clear carriageway, trees across the road. These were left
# over from the original local coordinate system, before the road was surveyed.
from mathutils import Vector


def coords(o):
    xf = np.asarray(inv @ o.matrix_world,dtype=np.float32)
    a = np.empty((len(o.data.vertices),3),np.float32)
    o.data.vertices.foreach_get("co",a.ravel())
    return a @ xf[:3,:3].T+xf[:3,3]


# Conservative envelopes include coping, sunshades, cabinet hood and shelf depth.
limits = np.array([
    (-20.88,86.17,0.07,23.55,100.06,18.48),
    (15.48,96.37,0.07,23.56,113.09,29.21),
    (0.12,109.35,0.07,22.67,118.83,25.64),
    (22.91,105.64,0.07,43.57,117.97,18.82),
    (43.13,98.23,0.07,54.56,113.21,11.27),
    (54.63,98.62,0.64,56.19,122.63,2.56),
    (23.39,91.13,0.68,43.41,105.88,7.15),
    (43.17,96.36,0.1,55.85,98.27,11.19),
    (-29.99,95.74,0.07,-20.67,101.32,14.72),
    (-35.27,94.68,2.4,-29.95,98.28,14.74),
    (-33.87,98.27,2.4,-29.95,101.81,14.74),
    (-31.89,101.80,2.4,-29.95,104.49,14.74),
    (7.28,99.56,3.08,10.21,109.91,15.73),
    (-0.91,99.86,2.91,6.14,105.02,3.57),
    (57.73,122.76,0.18,58.20,123.24,5.61),
    (56.73,122.71,5.24,58.20,123.29,6.03),
    (19.73,74.61,5.08,21.17,75.21,6.04),
],dtype=np.float32)


def exclusions(pos):
    lo,hi = pos.min(0),pos.max(0)
    for a in limits:
        if (hi<a[:3]).any() or (lo>a[3:]).any():
            continue
        # Component masks are faster than instantiating triangles from shared tree meshes.
        q = (pos[:,0]>=a[0]) & (pos[:,0]<=a[3])
        q &= (pos[:,1]>=a[1]) & (pos[:,1]<=a[4])
        q &= (pos[:,2]>=a[2]) & (pos[:,2]<=a[5])
        if q.any():
            return True
    return False


def nearby(o):
    if o.type!="MESH" or not o.name.startswith(
        ("tree_small","jacaranda","图书馆树群","图书馆 · shrub","图书馆 · 绿篱",
         "shrub_","fern_","宿舍 · 乔木","组团 · 灌木","树冠","复冠",
         "树穴 · 麦冬","绿篱 · 修剪灌木","北区 · 行道树","池后 · 林下小灌木",
         "池后 · 高低错落小乔木","为学 · tree_small","投光灯旁 · 行道树","花砖路 · 行道树")
    ):
        return False
    x,y,z = inv @ o.matrix_world.translation
    return -48<x<76 and 63<y<141 and z<3.6


for o in list(s.objects):
    if not nearby(o):
        continue
    x,y,z = inv @ o.matrix_world.translation
    origin = np.array((x,y,z),np.float32)
    legacy = o.users_collection[0].name[:2] in ("08","09")
    if legacy and 56.65<x<68.81 and 87.9<y<124.1:
        removed.append(o.name)
        bpy.data.objects.remove(o,do_unlink=True)
        continue
    if legacy and 53.45<x<55 and 119<y<123:
        o.location += W.to_3x3() @ Vector((-1.07,1.17,0))
    if 54.5 < x < 55.35 and 99 < y < 112:
        o.scale *= 0.82
        o.location += W.to_3x3() @ Vector((-0.062,0,0))
    trans = inv @ o.matrix_world
    bb = np.array([tuple(trans @ Vector(v)) for v in o.bound_box])
    if not any((bb.max(0)>=a[:3]).all() and (bb.min(0)<=a[3:]).all() for a in limits):
        continue
    source = coords(o)
    if not exclusions(source):
        continue
    # For shared plant data change just the instance spread, preserving the root and height.
    for scale in (0.95,0.87,0.79,0.71,0.62,0.54,0.46,0.38,0.29):
        trial = (source-origin)*(scale,scale,1)+origin
        if not exclusions(trial):
            o.scale.x *= scale
            o.scale.y *= scale
            adjusted.append(o.name)
            break
    else:
        removed.append(o.name)
        bpy.data.objects.remove(o,do_unlink=True)
bpy.context.view_layer.update()
remaining = []
for o in list(s.objects):
    if not nearby(o):
        continue
    bb = np.array([tuple(inv @ o.matrix_world @ Vector(v)) for v in o.bound_box])
    if any((bb.max(0)>=a[:3]).all() and (bb.min(0)<=a[3:]).all() for a in limits):
        if exclusions(coords(o)):
            remaining.append(o.name)
print("LIBRARY CLEARANCE",len(removed),len(adjusted),remaining,flush=True)
assert not remaining, remaining
