C = {}
verts = []
faces = []
ids = []
uvs = []
T = Matrix.Identity(4)


def group(n):
    global collection
    if n not in C:
        C[n] = bpy.data.collections.new(n)
        s.collection.children.link(C[n])
    collection = C[n]


def pose(x=0, y=0, z=0, a=0):
    return Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, "Z")


def build(points, polys, m, uv=None):
    k = len(verts)
    pp = [tuple(T @ Vector(pt)) for pt in points]
    verts.extend(pp)
    for i, poly in enumerate(polys):
        faces.append(tuple(k + v for v in poly))
        ids.append(m)
        if uv is not None:
            uvs.extend(uv)
            continue
        p0, p1, p2 = [Vector(pp[v]) for v in poly[:3]]
        no = (p1 - p0).cross(p2 - p0)
        if abs(no.z) > 0.8 * no.length:
            uvs.extend((pp[v][0], pp[v][1]) for v in poly)
        else:
            t = Vector((-no.y, no.x, 0)).normalized()
            uvs.extend((t.dot(Vector(pp[v])), pp[v][2]) for v in poly)


def flush(name, bevel=0):
    if not verts:
        return
    me = bpy.data.meshes.new(name)
    d = np.array(verts, dtype=np.float32)
    o = (d.max(axis=0) + d.min(axis=0)) * 0.5
    o[2] = d[:, 2].min()
    me.from_pydata((d - o).tolist(), [], faces)
    idx = {m: i for i, m in enumerate(dict.fromkeys(ids))}
    for n in idx:
        me.materials.append(M[n])
    me.polygons.foreach_set("material_index", np.array([idx[j] for j in ids], dtype=np.int32))
    lay = me.uv_layers.new(name="Survey UV")
    lay.data.foreach_set("uv", np.array(uvs, dtype=np.float32).ravel())
    me.update()
    b = bpy.data.objects.new(name, me)
    b.location = o
    collection.objects.link(b)
    if bevel:
        q = b.modifiers.new("实尺度倒角", "BEVEL")
        q.width = bevel
        q.segments = 2
        q.harden_normals = True
        q.limit_method = "ANGLE"
        q.angle_limit = radians(28)
    verts.clear()
    faces.clear()
    ids.clear()
    uvs.clear()
    return b


def box(x, y, z, w, d, h, m):
    a = x - w / 2
    b = x + w / 2
    c = y - d / 2
    e = y + d / 2
    build(
        [
            (a, c, z),
            (b, c, z),
            (b, e, z),
            (a, e, z),
            (a, c, z + h),
            (b, c, z + h),
            (b, e, z + h),
            (a, e, z + h),
        ],
        [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)],
        m,
    )


def poly(p, z, h, m):
    if sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1])) < 0:
        p = p[::-1]
    n = len(p)
    build(
        [(x, y, f) for f in [z, z + h] for x, y in p],
        [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
        + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)],
        m,
    )


def rod(a, b, r, m, n=10, r2=None):
    a = Vector(a)
    b = Vector(b)
    t = (b - a).normalized()
    u = t.orthogonal().normalized()
    v = t.cross(u)
    build(
        [
            tuple(k + (u * cos(i * tau / n) + v * sin(i * tau / n)) * w)
            for k, w in [(a, r), (b, r if r2 == None else r2)]
            for i in range(n)
        ],
        [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
        + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)],
        m,
    )


def cyl(x, y, z, r, h, m, n=24):
    rod((x, y, z), (x, y, z + h), r, m, n)


def frame(x, y, z, w, h, b, d, m):
    for t in [-1, 1]:
        box(x + t * (w - b) / 2, y, z, b, d, h, m)
        box(x, y, z + (h - b) * (t + 1) / 2, w, d, b, m)


wall = "瓷砖 | 象牙白釉"
side = "瓷砖 | 背阴面"
horizontal = "瓷砖 | 横贴"
steel = "拉丝不锈钢"
dark = "深灰包边"
seal = "黑色密封胶"
stone = "台阶 | 火烧花岗岩"
