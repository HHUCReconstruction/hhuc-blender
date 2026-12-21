class Mesh13:
    def __init__(self):
        self.v = []
        self.f = []
        self.mm = []
        self.materials = {}

    def fill(self, pts, ff, m):
        k = len(self.v)
        self.v.extend(pts)
        self.f.extend([tuple(j + k for j in f) for f in ff])
        self.mm.extend([self.materials.setdefault(m, len(self.materials))] * len(ff))

    def polygon(self, pts, m):
        k = len(self.v)
        self.v.extend(pts)
        self.f.append(tuple(range(k, k + len(pts))))
        self.mm.append(self.materials.setdefault(m, len(self.materials)))

    def tube(self, points, rads, m, n=6, noise0=0.0):
        if len(points) < 2:
            return
        p0 = points[0]
        rows = []
        aa = None
        rr = [R(1 - noise0, 1 + noise0) for _ in range(n)] if noise0 else [1] * n
        cvx = [(cos(i * tau / n) * rr[i], sin(i * tau / n) * rr[i]) for i in range(n)]
        for q, p in enumerate(points):
            d = (points[min(len(points) - 1, q + 1)] - points[max(0, q - 1)]).normalized()
            if aa is None:
                aa = d.orthogonal().normalized()
            bb = d.cross(aa).normalized()
            aa = bb.cross(d).normalized()
            r = rads[q]
            rows.extend([p + (aa * i + bb * j) * r for i, j in cvx])
        self.fill(
            rows,
            [
                (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)
                for i in range(len(points) - 1)
                for j in range(n)
            ],
            m,
        )

    def ell(self, o, n, w, h, m, k=7):
        a, b = basis(n)
        d = n.normalized() * h
        self.tube(
            [o - d, o - d * 0.55, o + d * 0.09, o + d * 0.69, o + d],
            [w * 0.07, w * 0.8, w, w * 0.75, w * 0.07],
            m,
            k,
        )

    def mesh(self, name, smooth=True):
        me = bpy.data.meshes.new(name)
        me.from_pydata(self.v, [], self.f)
        for m in self.materials:
            me.materials.append(M[m])
        me.polygons.foreach_set("material_index", np.array(self.mm, np.int32))
        if smooth:
            me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), dtype=bool))
        me.update()
        return me


def assign13(name, me, xf=None, col=None):
    o = bpy.data.objects.new(name, me)
    (col or collection).objects.link(o)
    o.matrix_world = G13 if xf is None else xf
    return o


def instance13(title, assets, cheap=None):
    ng = bpy.data.node_groups.new(title, "GeometryNodeTree")
    ng.interface.new_socket(name="Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket(name="Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")

    def new(t, x, y):
        nd = ng.nodes.new(t)
        nd.location = x, y
        return nd

    def con(a, b):
        ng.links.new(a, b)

    start = new("NodeGroupInput", -675, 270)
    end = new("NodeGroupOutput", 345, 240)
    inst = new("GeometryNodeInstanceOnPoints", 40, 264)
    inst.inputs["Pick Instance"].default_value = True
    con(start.outputs[0], inst.inputs["Points"])
    con(inst.outputs["Instances"], end.inputs[0])

    def src(c, y):
        nd = new("GeometryNodeCollectionInfo", -872, y)
        nd.inputs["Collection"].default_value = c
        nd.inputs["Separate Children"].default_value = True
        nd.inputs["Reset Children"].default_value = True
        return nd.outputs[0]

    content = src(assets, 102)
    if cheap:
        sw = new("GeometryNodeSwitch", -367, 96)
        sw.input_type = "GEOMETRY"
        con(new("GeometryNodeIsViewport", -659, 183).outputs[0], sw.inputs["Switch"])
        con(content, sw.inputs["False"])
        con(src(cheap, -183), sw.inputs["True"])
        content = sw.outputs[0]
    con(content, inst.inputs["Instance"])
    for j, (key, ty, label) in enumerate(
        [
            ("index13", "INT", "Instance Index"),
            ("rot13", "FLOAT_VECTOR", "Rotation"),
            ("size13", "FLOAT_VECTOR", "Scale"),
        ]
    ):
        nd = new("GeometryNodeInputNamedAttribute", -342, -155 - j * 163)
        nd.data_type = ty
        nd.inputs["Name"].default_value = key
        if label == "Rotation":
            v = new("FunctionNodeEulerToRotation", -116, -247)
            con(nd.outputs["Attribute"], v.inputs[0])
            con(v.outputs[0], inst.inputs[label])
        else:
            con(nd.outputs["Attribute"], inst.inputs[label])
    return ng


def pointset(name, items):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(p[0]) for p in items], [], [])
    for nm, i, kind, k, dtype in [
        ("rot13", 1, "FLOAT_VECTOR", "vector", np.float32),
        ("size13", 2, "FLOAT_VECTOR", "vector", np.float32),
        ("index13", 3, "INT", "value", np.int32),
    ]:
        at = me.attributes.new(nm, kind, "POINT")
        at.data.foreach_set(k, np.asarray([t[i] for t in items], dtype=dtype).ravel())
    me.update()
    return me


def scatter(name, me, graph, xf=None):
    ob = assign13(name, me, xf)
    md = ob.modifiers.new("枝花实例 · 可编辑", "NODES")
    md.node_group = graph
    return ob


def blade13(mm, o, n, l, w, mt, curve=0.23):
    d = n.normalized()
    a, b = basis(d)
    ang = R(0, tau)
    u = a * cos(ang) + b * sin(ang)
    v = d.cross(u)
    mid = o + d * l * 0.537
    tip = o + d * l + v * curve * l
    mm.fill(
        [o, mid - u * w + v * 0.11 * w, mid + v * 0.43 * w, mid + u * w + v * 0.11 * w, tip],
        [(0, 1, 2), (0, 2, 3), (1, 4, 2), (2, 4, 3)],
        mt,
    )
