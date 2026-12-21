def rgb(st):
    return tuple(((int(st[i : i + 2], 16) / 255 + 0.055) / 1.055) ** 2.4 for i in (0, 2, 4)) + (1.0,)


M = {}


def nodes(m):
    global N, L
    N = m.node_tree.nodes
    L = m.node_tree.links


def node(t, x=0, y=0):
    n = N.new("ShaderNode" + t)
    n.location = (x, y)
    return n


def link(o, i):
    L.new(o, i)


def mat(n, c, r=0.6, metal=0):
    a = bpy.data.materials.new(n)
    M[n] = a
    a.diffuse_color = rgb(c)
    a.use_nodes = True
    nodes(a)
    p = N.get("Principled BSDF")
    p.inputs["Base Color"].default_value = rgb(c)
    p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = r
    return p


def ramp(src, c, d, x=-470, y=230, lo=0.22, hi=0.8):
    q = node("ValToRGB", x, y)
    link(src, q.inputs[0])
    for i, v, pt in zip(q.color_ramp.elements, [c, d], [lo, hi]):
        i.color = rgb(v)
        i.position = pt
    return q.outputs["Color"]


def noise(vec, f, x=-900, y=0, detail=5):
    q = node("TexNoise", x, y)
    link(vec, q.inputs["Vector"])
    q.inputs["Scale"].default_value = f
    q.inputs["Detail"].default_value = detail
    q.inputs["Roughness"].default_value = 0.66
    return q.outputs[0]


def mult(a, b, fac=1, x=-290, y=10):
    q = node("MixRGB", x, y)
    q.blend_type = "MULTIPLY"
    q.inputs[0].default_value = fac
    link(a, q.inputs[1])
    if type(b) == str:
        q.inputs[2].default_value = rgb(b)
    else:
        link(b, q.inputs[2])
    return q.outputs[0]


def bump(p, src, d=0.002, st=0.38, normal=None):
    b = node("Bump", -250, -315)
    b.inputs["Strength"].default_value = st
    b.inputs["Distance"].default_value = d
    link(src, b.inputs["Height"])
    if normal:
        link(normal, b.inputs["Normal"])
    link(b.outputs[0], p.inputs["Normal"])
    return b.outputs[0]


def grain(n, c, d, r=0.7, f=7, dep=0.002):
    p = mat(n, c, r)
    v = node("TexCoord", -1200, 0).outputs["Object"]
    q = noise(v, f)
    j = noise(v, 120, -900, -280, 3)
    z = ramp(q, c, d)
    link(mult(z, ramp(j, "85827d", "ffffff", -555, -135), 0.38), p.inputs[0])
    bump(p, j, dep, 0.46)
    return p


def imagefile(fn, normal=False):
    a = bpy.data.images.load(str(A / fn), check_existing=True)
    if normal:
        a.colorspace_settings.name = "Non-Color"
    return a


def pbr(n, key, c, sz, shade, st=1):
    p = mat(n, c)
    tc = node("TexCoord", -1500, 0)
    v = node("VectorMath", -1270, 90)
    v.operation = "SCALE"
    v.inputs[3].default_value = 1 / sz
    link(tc.outputs["UV"], v.inputs[0])

    def tex(k, y):
        a = node("TexImage", -980, y)
        a.image = imagefile(next(A.glob(key + "_" + k + "_1k.*")).name, k != "diff")
        link(v.outputs[0], a.inputs[0])
        return a.outputs[0]

    diff = tex("diff", 650)
    rough = tex("rough", 250)
    no = tex("nor_gl", -90)
    q = node("NormalMap", -540, -180)
    q.inputs[0].default_value = st
    link(no, q.inputs[1])
    link(q.outputs[0], p.inputs["Normal"])
    link(rough, p.inputs["Roughness"])
    gr = noise(tc.outputs["Object"], 0.47, -970, -435)
    col = mult(diff, shade, 1, -570, 450)
    col = mult(col, ramp(gr, "79736b", "fffef3", -565, -484), 0.47, -230, 400)
    link(col, p.inputs[0])


def tile(n, c, d, g, w, h, gap):
    p = mat(n, c, 0.54)
    v = node("TexCoord", -1510, 10)
    q = node("TexBrick", -960, 330)
    q.offset = 0
    q.offset_frequency = 2
    link(v.outputs["UV"], q.inputs["Vector"])
    for k, val in [
        ("Color1", rgb(c)),
        ("Color2", rgb(d)),
        ("Mortar", rgb(g)),
        ("Scale", 1.0),
        ("Mortar Size", gap),
        ("Mortar Smooth", 0.0028),
        ("Brick Width", w),
        ("Row Height", h),
    ]:
        q.inputs[k].default_value = val
    z = noise(v.outputs["Object"], 1.6, -1200, -210)
    f = noise(v.outputs["Object"], 92, -820, -420)
    a = mult(q.outputs[0], ramp(z, "aa9f92", "ffffff", -727, -182), 0.33, -473, 254)
    link(mult(a, ramp(f, "b9b3ad", "ffffff", -568, -418), 0.34, -235, 242), p.inputs[0])
    b = node("Bump", -448, -118)
    b.invert = True
    b.inputs["Distance"].default_value = 0.0024
    b.inputs["Strength"].default_value = 0.54
    link(q.outputs[1], b.inputs["Height"])
    bump(p, f, 0.00047, 0.28, b.outputs[0])
