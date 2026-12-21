random.seed(74728)
R = random.uniform
choice = random.choice
component("area_lights")


def shade(n, c, d, rough=0.66, scale=9, dep=0.0015, metal=0.0):
    p = grain(n, c, d, rough, scale, dep)
    p.inputs["Metallic"].default_value = metal
    return p


def roundo(ob, b=0.005, n=3):
    if b:
        q = ob.modifiers.new("实体棱边", "BEVEL")
        q.width = b
        q.segments = n
        q.limit_method = "ANGLE"
        q.angle_limit = 0.38
        q.harden_normals = True
    return ob


def mesh(n, v, f, mt, sm=False, bev=0, fix=True):
    me = bpy.data.meshes.new(n)
    me.from_pydata(v, [], f)
    mats = [mt] if type(mt) == str else list(dict.fromkeys(mt))
    for k in mats:
        me.materials.append(M[k])
    if type(mt) != str:
        tab = {m: i for i, m in enumerate(mats)}
        me.polygons.foreach_set("material_index", np.fromiter((tab[m] for m in mt), dtype=np.int32))
    me.update()
    if fix:
        buf = bmesh.new()
        buf.from_mesh(me)
        bmesh.ops.recalc_face_normals(buf, faces=list(buf.faces))
        buf.to_mesh(me)
        buf.free()
    if sm:
        me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), dtype=bool))
    ob = bpy.data.objects.new(n, me)
    collection.objects.link(ob)
    ob.matrix_world = T
    if sm and fix:
        me.update()
        for e in me.edges:
            pass
    return roundo(ob, bev)


def series(p, n=6):
    d = np.asarray([p[0]] + p + [p[-1]], float)
    ret = []
    for i in range(len(p) - 1):
        a, b, c, d0 = d[i : i + 4]
        for j in range(n):
            t = j / n
            ret.append(
                0.5
                * (
                    2 * b
                    + (c - a) * t
                    + (2 * a - 5 * b + 4 * c - d0) * t * t
                    + (3 * b - 3 * c + d0 - a) * t**3
                )
            )
    return ret + [d[-1]]


def rings(n, rows, mt, sm=False, bev=0, closed=False):
    r = len(rows)
    k = len(rows[0])
    v = [tuple(q) for row in rows for q in row]
    f = []
    mats = []
    for j in range(r if closed else r - 1):
        for i in range(k):
            a = j * k + i
            b = j * k + (i + 1) % k
            f.append((a, b, (b + k) % len(v), (a + k) % len(v)))
            mats.append(mt(i, j) if callable(mt) else mt)
    if not closed:
        f.extend([tuple(range(k))[::-1], tuple(range(len(v) - k, len(v)))])
        mats.extend([mats[0], mats[-1]])
    return mesh(n, v, f, mats, sm, bev)


def lathe(n, path, mt, res=120, bev=0.0):
    rows = [
        [(r * cos(t), r * sin(t), z) for r, z in path] for t in np.linspace(0, tau, res, endpoint=False)
    ]
    return rings(n, rows, mt, True, bev, True)


def vv(x, y, z):
    return Vector((x, y, z))


def linkrod(a, b, r, m):
    rod(tuple(a), tuple(b), r, m, 9)
