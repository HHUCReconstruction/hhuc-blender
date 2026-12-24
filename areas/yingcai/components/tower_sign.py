"""West tower sign. Heavy, square-ended 黑体, measured against the central tile pier.

Profiles are in a 100 × 100 box, top left origin. The front view (p342) and
the roof view (portal) show heavier uprights than crossbars. Draw the returns
and counters explicitly so outward font offsets cannot close or fold them.
"""
import bmesh
from mathutils import Matrix


def yingcai_profiles():
    # Width and height include the narrow rolled edge. The old centre spacing
    # and the 140 mm deep enamel shells are independent of the stroke weight.
    return {
        "英": (1.81, 1.77, [
            [(3,9),(24,9),(24,0),(37,0),(37,9),(63,9),(63,0),(76,0),(76,9),
             (97,9),(97,20),(76,20),(76,28),(63,28),(63,20),(37,20),(37,28),
             (24,28),(24,20),(3,20)],
            [(43,24),(57,24),(57,34),(86,34),(86,60),(100,60),(100,71),
             (62,71),(66,75),(71,78.5),(77,81.5),(84,84),(91,86),(100,88),
             (94,100),(86,98),(77,95),(69,91.5),(62,87),(55,81.5),(50,76),
             (45,81.5),(39,86.5),(32,91),(24,94.5),(15,97.5),(6,100),(0,88),
             (10,86),(18,83.5),(25,81),(31,78),(36,74.5),(39,71),(0,71),
             (0,60),(14,60),(14,34),(43,34)],
            [(27,45),(27,60),(42.5,60),(43,45)],
            [(57,45),(56.5,60),(73,60),(73,45)],
        ]),
        "才": (1.79, 1.74, [
            [(3,20),(56,20),(56,0),(73,0),(73,20),(99,20),(99,33),(73,33),
             (73,87),(72.7,91.5),(71.6,95),(69.5,97.5),(66.2,99),(61.5,99.8),
             (56,100),(43,100),(40,86),(52.5,86),(54.8,85.6),(55.8,84.4),
             (56,82.5),(56,49),(50,56.5),(43,64.5),(36,71.6),(28,78.7),
             (19,85.6),(10,91.5),(0,80),(9,74.5),(17.5,68.5),(25.5,62),
             (33.5,54.5),(41.5,46),(47.5,38.5),(51,33),(3,33)],
        ]),
        "楼": (1.86, 1.78, [
            [(13,0),(25,0),(25,21),(36,21),(36,31),(25,31),(25,37),(30,41),
             (37,47.5),(30,57),(25,50),(25,100),(13,100),(13,62),(10,69),
             (6,75.5),(0,64),(4,57),(7.5,49),(10,41),(12,31),(3,31),(3,21),(13,21)],
            [(61,0),(73,0),(73,19),(96,19),(96,29),(81,29),(85,32.5),(91,36.5),
             (100,40.5),(94,50),(86,45),(79,39.5),(73,33),(73,48),(61,48),
             (61,34),(55,40),(48,46),(41,50.5),(35,41.5),(42,38),(48,33.8),
             (53,29),(39,29),(39,19),(61,19)],
            [(41,6),(50,1),(59,13),(49,18)],
            [(75,13),(84,1),(94,6),(84.5,18)],
            [(57,49.5),(69,52),(66,58),(99,58),(99,68),(89,68),(86,74),
             (82,79),(78,83),(87,86.5),(99,91.5),(92,100),(81,95),(68,89.5),
             (61,93),(54,95.7),(46,98),(36,100),(31,90),(41,88.6),(49,86.7),
             (55,85),(37,79),(45,68),(33,68),(33,58),(51.5,58)],
            [(59,68),(54,74.5),(66,78.5),(71,75.2),(75,71),(77,68)],
        ]),
    }


def yingcai_sign_mesh(char, material):
    from mathutils.geometry import delaunay_2d_cdt
    width, height, loops = yingcai_profiles()[char]
    coords, segments = [], []
    for path in loops:
        start = len(coords)
        for j, (x, y) in enumerate(path):
            coords.append(Vector(((x / 100 - .5) * width, (.5 - y / 100) * height)))
            segments.append((start + j, start + (j + 1) % len(path)))
    # The aligned crossbars must share their cap edges with the sidewalls.
    # Triangulate with outline constraints and retain odd-parity regions.
    points, _, tris, *_ = delaunay_2d_cdt(coords, segments, [], 0, 1e-6)
    assert len(points) == len(coords)
    def inside(x, y):
        hits = 0
        for i, j in segments:
            a, b = coords[i], coords[j]
            if (a.y > y) != (b.y > y) and x < a.x + (y-a.y)*(b.x-a.x)/(b.y-a.y):
                hits += 1
        return hits % 2

    n = len(points)
    center = (min(v.x for v in points) + max(v.x for v in points)) / 2
    verts = [(v.x-center, v.y, z) for z in (-.070, .070) for v in points]
    faces, rim = [], set()
    for tri in tris:
        a, b, c = tri
        if not inside(*((points[a] + points[b] + points[c]) / 3)):
            continue
        faces.extend([(c, b, a), (a+n, b+n, c+n)])
        for i, j in ((a, b), (b, c), (c, a)):
            if (j, i) in rim:
                rim.remove((j, i))
            else:
                rim.add((i, j))
    assert len(rim) == len(segments)
    faces.extend((i, j, j+n, i+n) for i, j in sorted(rim))
    mesh = bpy.data.meshes.new(char)
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(material)
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.normal_update()
    edges = [e for e in bm.edges if e.calc_face_angle() > 1.5
             and abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6]
    bmesh.ops.bevel(bm, geom=edges, offset=.006, segments=3, profile=.5, affect='EDGES')
    assert all(e.is_manifold for e in bm.edges), char
    bm.normal_update()
    # Planar projection per face keeps the tangent basis valid on the returns.
    uv = bm.loops.layers.uv.new("Sign")
    for f in bm.faces:
        axis = max(range(3), key=lambda i: abs(f.normal[i]))
        for loop in f.loops:
            p = loop.vert.co
            loop[uv].uv = (p[(axis+1) % 3], p[(axis+2) % 3])
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    return mesh


def yingcai_sign(frame, material):
    for i, char in enumerate("英才楼"):
        mesh = yingcai_sign_mesh(char, material)
        ob = bpy.data.objects.new("英才楼黑体 · " + char, mesh)
        collection.objects.link(ob)
        ob.matrix_world = (frame @ pose(0, -.159, 24.179 - i * 2.817)
                           @ Matrix.Rotation(pi / 2, 4, "X"))
        ob["字形"] = "黑体 · 按西立面实拍修正笔画"
