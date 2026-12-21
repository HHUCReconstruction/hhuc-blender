fig = Mesh13()
rn = 200
ar = []
for z, u in [
    (592, 0.952),
    (585, 0.99),
    (576, 1),
    (567, 1.005),
    (558, 1),
    (549, 0.993),
    (544, 0.989),
    (539, 0.963),
    (535, 0.923),
    (532, 0.865),
    (531, 0.73),
    (531, 0.54),
    (531, 0.25),
]:
    row = []
    for j in range(rn):
        a = tau * j / rn
        r = u * (1 + 0.017 * cos(3 * a) + 0.012 * sin(6 * a) + 0.007 * sin(14 * a + z * 0.01))
        x = 253 + 155 * r * math.copysign(abs(cos(a)) ** 0.495, cos(a))
        y = 74 * r * math.copysign(abs(sin(a)) ** 0.52, sin(a))
        row.append(P15(x + R(-1.79, 1.79), z + R(-1.54, 1.54), y + R(-1.6, 1.6)))
    ar.append(row)
rows15(ar, rn, basemt)
ob = finish14(fig, "师生 · 凿毛整石座", False, statbase)
md = ob.modifiers.new("錾刻", "SUBSURF")
md.subdivision_type = "SIMPLE"
md.levels = 3
md.render_levels = 3
bpy.context.view_layer.objects.active = ob
bpy.ops.object.modifier_apply(modifier=md.name)
me = ob.data
ns = np.empty((len(me.vertices), 3), "f")
me.vertices.foreach_get("normal", ns.ravel())
for v in me.vertices:
    x, y, z = v.co
    w = mn.noise_vector(vv(33 * x - 22 * z, 33 * y, 13 * z))[0]
    w2 = mn.noise_vector(v.co * 87)[1]
    v.co += Vector(ns[v.index]) * (w * 0.017 + w2 * 0.006) * min(1, max(0.06, (0.394 - z) * 14))
me.update()
proj15(ob)
T = statbase
box(0.033, 0.387, 0.125, 0.405, 0.031, 0.148, gran2)
flush("师生 · 石座背面嵌牌", 0.003)
nm = "西园 · 背面原捐赠牌"
p = mat(nm, "a09889", 0.58, 0.24)
im = node("TexImage", -463, 200)
im.image = bpy.data.images.load(str(D / "refs/gift.jpg"), check_existing=True)
link(im.outputs[0], p.inputs[0])
build(
    [(0.23, 0.404, 0.128), (-0.164, 0.404, 0.128), (-0.164, 0.404, 0.271), (0.23, 0.404, 0.271)],
    [(0, 1, 2, 3)],
    nm,
    [(0, 0), (1, 0), (1, 1), (0, 1)],
)
flush("师生 · 赠牌原纹未补字")
T = W
