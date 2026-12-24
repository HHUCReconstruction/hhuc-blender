"""Check plant triangles against the angled walls, canopy, fittings and display cases."""
from mathutils.bvhtree import BVHTree


def triangulated(obj):
    points = coords(obj)
    triangles = np.empty((len(obj.data.loop_triangles), 3), np.int32)
    obj.data.loop_triangles.foreach_get("vertices", triangles.ravel())
    corners = points[triangles]
    return points, triangles, corners.min(1), corners.max(1)


def surface(points, triangles):
    # Keep only potentially overlapping triangles. One shared crown can exceed
    # half a million vertices and only a few leaves may be close to the building.
    unique, remap = np.unique(triangles.ravel(), return_inverse=True)
    return BVHTree.FromPolygons(points[unique].tolist(), remap.reshape(-1,3).tolist(),
                                all_triangles=True)


def touches_soil(plant, fixed, triangles):
    # Three pots share a mesh with the ramp. Roots may enter the soil, but
    # no triangle can pass out through the side of the pot or reach the ramp.
    if not fixed.name.startswith("无障碍坡道") or not plant.name.startswith(
            ("shrub_02", "fern_02", "馆前 · 入口竹枝")):
        return False
    for x,y in centres:
        radius = np.linalg.norm(triangles[:,:2]-(x,y), axis=1)
        if radius.max() < 0.19 and triangles[:,2].min() > 0.91 and triangles[:,2].max() < 1.12:
            return True
    return False


def contact_scan():
    structures = []
    for obj in s.objects:
        if obj.type != "MESH":
            continue
        part = obj.users_collection[0].name.partition(" |")[0]
        if part in ("02","03","61","62","63","64","65","201","202","209") or obj.name.startswith(
                ("东廊 · 第","东廊 · 北端","东廊 · 黄色信箱","架空检修管","低窗屋面","转角 · 双臂灯")):
            v, tr, lo, hi = triangulated(obj)
            structures.append((obj, v, tr, lo, hi, lo.min(0), hi.max(0)))
    hits = []
    samples = 0
    roots = 0
    for plant in s.objects:
        if not (nearby(plant) or plant.name.startswith(
                ("东廊 · 沿线盆栽","馆前 · 入口竹枝","馆前 · 白灰树干"))):
            continue
        samples += 1
        transform = inv @ plant.matrix_world
        bounds = np.array([tuple(transform @ Vector(p)) for p in plant.bound_box])
        low, high = bounds.min(0), bounds.max(0)
        points = None
        for obj, v, tr, lo, hi, lower, upper in structures:
            if (low > upper).any() or (high < lower).any():
                continue
            mask = (lo <= high).all(1) & (hi >= low).all(1)
            if not mask.any():
                continue
            if points is None:
                points, tri, pmin, pmax = triangulated(plant)
            a, b = lo[mask].min(0), hi[mask].max(0)
            keep = (pmin <= b).all(1) & (pmax >= a).all(1)
            if not keep.any():
                continue
            pairs = surface(points, tri[keep]).overlap(surface(v, tr[mask]))
            if pairs:
                contact = points[tri[keep][[i for i,j in pairs]]].reshape(-1,3)
                if touches_soil(plant, obj, contact):
                    roots += 1
                else:
                    print("Plant contact",plant.name,obj.name,contact.min(0),contact.max(0),flush=True)
                    hits.append((plant.name, obj.name))
    return dict(plant_objects=samples, structures=len(structures),
                root_contacts=roots, surface_conflicts=hits)


contact_report = contact_scan()
print("LIBRARY SURFACES", contact_report, flush=True)
assert not contact_report["surface_conflicts"], contact_report
