group("183 | 露天泳池 · 池体、配水沟、膜棚和围网")
T = W
random.seed(6721458)
srcP = "《小破河海》1458、1587、1744、1889 帧与《可每水塔旋转一分钟》686 帧"
x0, x1, y0, y1 = PX0, PX1, PY0, PY1
px = (x0 + x1) * 0.5
py = (y0 + y1) * 0.5
wtgreen = "泳池 · 低风速绿水"
p = mat(wtgreen, "465d24", 0.112, 0.033)
v = node("TexCoord", -1699, 278).outputs["Object"]
fc = noise(v, 0.127, -1295, 473, 4)
link(ramp(fc, "253f1d", "66712b"), p.inputs["Base Color"])
p.inputs["Coat Weight"].default_value = 0.511
p.inputs["Coat Roughness"].default_value = 0.054
p.inputs["IOR"].default_value = 1.333
p.inputs["Transmission Weight"].default_value = 0.148
sc = node("VectorMath", -1360, -257)
sc.operation = "MULTIPLY"
sc.inputs[1].default_value = (1.41, 3.561, 0.582)
link(v, sc.inputs[0])
bump(p, noise(sc.outputs[0], 2.31, -917, -411, 4), 0.013, 0.218)
tile("泳池 · 防滑池砖", "c5b9a6", "e0d7c6", "877d69", 0.488, 0.488, 0.009)
tile("泳池 · 旧蓝面砖", "68889b", "aebbc0", "576269", 0.146, 0.146, 0.006)
mPool = "泳池 · 防滑池砖"
mTile = "泳池 · 旧蓝面砖"
for a, b, c, d in [
    (-89.486, x0, 185.867, 238.272),
    (x1, -49.576, 185.867, 238.272),
    (x0, x1, 185.867, y0),
    (x0, x1, y1, 238.272),
]:
    pad17(a, b, c, d, 0.211, mPool, 0.315)
pad17(x0 - 0.051, x1 + 0.051, y0 - 0.073, y1 + 0.073, -1.877, mTile)
for j in range(8):
    x = x0 + (j + 0.5) * (x1 - x0) / 8
    box(x, py, -1.876, 0.196, 41.516, 0.015, bd17)
    for k in [-1, 1]:
        box(x, py + k * 20.739, -1.874, 1.174, 0.151, 0.017, bd17)
for k in [-1, 1]:
    for a, d, rot in [
        (px + (x1 - x0) * 0.5 * k, y1 - y0, pi / 2),
        (py + (y1 - y0) * 0.5 * k, x1 - x0, 0),
    ]:
        T = W @ pose(a, py, 0, rot) if rot else W @ pose(px, a)
        k0 = -k if rot else k
        box(0, 0, -1.898, d + 0.162, 0.274, 2.111, mTile)
        box(0, k0 * 0.241, 0.184, d + 0.023, 0.158, 0.071, slate)
        for c in np.arange(-d / 2 + 0.021, d / 2, 0.046):
            box(c, k0 * 0.241, 0.246, 0.022, 0.163, 0.018, metal)
        for j in range(ceil(d / 0.759)):
            step = d / ceil(d / 0.759)
            u = -d / 2 + (j + 0.5) * step
            box(u, -k0 * 0.028, 0.195, step - 0.007, 0.394, 0.089, slab)
            if j % 3 == 0:
                box(u, -k0 * 0.143, -0.157, 0.063, 0.019, 0.295, bd17)
T = W
meta17("泳池 · 下沉池底、八道池底线与格栅溢水槽", srcP, 0.002)
mm = Mesh13()
w0 = 136
h0 = 255
for j in range(h0 + 1):
    for i in range(w0 + 1):
        xx = x0 + (x1 - x0) * i / w0
        yy = y0 + (y1 - y0) * j / h0
        mm.v.append(
            (
                xx,
                yy,
                0.052
                + 0.0051 * sin(0.559 * xx + 2.114 * yy)
                + 0.0029 * sin(4.247 * xx - 0.53 * yy)
                + 0.0021 * sin(yy * 5.255 + xx * 2.85),
            )
        )
for i in range(h0):
    for j in range(w0):
        v = i * (w0 + 1) + j
        mm.f.append((v, v + 1, v + w0 + 2, v + w0 + 1))
        mm.mm.append(0)
mm.materials = {wtgreen: 0}
oo = finish14(mm, "泳池 · 低位水面与风纹", True, W)
oo["影像依据"] = srcP
oo["模型水面尺寸 m"] = [x1 - x0, y1 - y0]
# Paired rolled stair rails, anchored into the coping on the two long edges.
for x, k in [(x0, 1), (x1, -1)]:
    for y in [195.148, 229.76]:
        for j in [-1, 1]:
            yy = y + 0.293 * j
            for i in range(16):

                def arcR(n):
                    return (
                        x + k * (-0.219 - 0.552 * cos(n * pi / 16)),
                        yy,
                        0.617 + 0.515 * sin(n * pi / 16),
                    )

                rod(arcR(i), arcR(i + 1), 0.026, gm, 10)
            cyl(x - k * 0.771, yy, 0.201, 0.028, 0.425, gm, 12)
            cyl(x - k * 0.771, yy, 0.211, 0.084, 0.042, alu)
            cyl(x + k * 0.333, yy, -1.316, 0.027, 1.941, gm, 12)
        for i in range(5):
            box(x + k * 0.333, y, 0.011 - i * 0.306, 0.082, 0.63, 0.029, gm)
meta17("泳池 · 四组弧形不锈钢爬梯", srcP, 0.002)
# Shallow longitudinal barrel awning on the west edge and post bracing, as seen from the volleyball courts.
for j in range(12):
    y = 187.366 + j * 4.319
    for k in [-1, 1]:
        x = -85.491 + k * 1.679
        cyl(x, y, 0.153, 0.052, 2.659, metal)
        cyl(x, y, 0.166, 0.112, 0.213, cement17)
        rod((x, y, 2.092), (x - k * 0.784, y, 3.011), 0.027, alu, 7)
        if j < 11:
            rod((x, y, 2.774), (x, y + 4.319, 2.774), 0.046, metal, 8)
    for i in range(15):

        def roofP(u, yy):
            return (-87.268 + 3.561 * u / 15, yy, 2.826 + 0.498 * sin(pi * u / 15))

        rod(roofP(i, y), roofP(i + 1, y), 0.038, alu, 8)
        if j < 11:
            build(
                [roofP(i, y), roofP(i + 1, y), roofP(i + 1, y + 4.319), roofP(i, y + 4.319)],
                [(0, 1, 2, 3)],
                cloth,
            )
    if j < 11:
        for x in [-87.23, -83.752]:
            rod((x, y, 2.727), (x, y + 4.322, 2.727), 0.04, metal, 8)
        for v in [0, 0.182, 0.364]:
            box(-86.179 + v, y + 2.138, 0.579, 0.172, 4.251, 0.049, wood)
        for yb in [y + 0.834, y + 3.29]:
            box(-86.002, yb, 0.221, 0.507, 0.067, 0.376, slate)
meta17("泳池 · 西侧白色长棚、弧形肋和长凳", srcP, 0.002)


def meshfence17(x, y, L, az, h, mt, bl=False):
    global T
    T = W @ pose(x, y, 0, az)
    n = round(L / 2.81)
    st = L / n
    for i in range(n + 1):
        x = st * i
        cyl(x, 0, 0.057, 0.058, h + 0.085, gr17, 10)
        cyl(x, 0, h + 0.14, 0.067, 0.067, steel0, 10)
        if i < n:
            box(x + st * 0.5, 0, 0.05, st, 0.166, 0.273, cement17)
            if bl:
                box(x + st * 0.5, 0, 0.331, st - 0.053, 0.055, 1.157, bd17)
    for z in [0.328, 1.507, h + 0.073]:
        rod((0, 0, z), (L, 0, z), 0.038, mt, 8)
    for j in np.arange(0, L, 0.118):
        box(j, 0, 0.312, 0.007, 0.008, h - 0.228, mt)
    for z in np.arange(0.38, h + 0.059, 0.135):
        box(L * 0.5, 0, z, L, 0.008, 0.007, mt)
    T = W


meshfence17(-89.019, 185.695, 49.452, pi / 2, 3.981, gr17)
meshfence17(-89.019, 185.695, 39.294, 0, 2.514, gr17, True)
meshfence17(-49.721, 185.695, 27.023, pi / 2, 2.009, gr17)
meshfence17(-49.721, 215.126, 20.04, pi / 2, 2.009, gr17)
for y in [212.836, 215.04]:
    box(-49.724, y, 0.137, 0.166, 0.166, 2.186, off17)
for j in range(2):
    for i in range(10):
        box(-49.729, 212.993 + 1.017 * j + i * 0.106, 0.198, 0.026, 0.024, 1.909, gr17)
    for z in [0.215, 1.046, 2.05]:
        box(-49.731, 213.469 + 1.017 * j, z, 0.069, 1.014, 0.052, gr17)
for j in range(2):
    x = -88.613
    y = 196.821 + j * 25.996
    cyl(x, y, 0.139, 0.089, 7.257, alu, 12)
    for k in [-1, 1]:
        rod((x, y, 7.091), (x + 0.32, y + k * 0.433, 7.478), 0.032, gm, 7)
        box(x + 0.323, y + k * 0.433, 7.451, 0.438, 0.557, 0.137, slate)
        box(x + 0.329, y + k * 0.433, 7.413, 0.401, 0.527, 0.045, lampglass)
meta17("泳池 · 场间隔网、蓝围板、双扇门和灯杆", srcP, 0.001)
T = W
