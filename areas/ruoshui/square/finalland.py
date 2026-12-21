# Mid-storey, visual boundary and the characteristic clumps of strap-leaved ground cover.
T = P
group("20 | 林下 · 麦冬与次生林")
random.seed(6671)
p = M["树身 | 悬铃木"]
nodes(p)
pb = N.get("Principled BSDF")
t = node("TexCoord", -1730, -825)
v = node("VectorMath", -1500, -753)
v.operation = "MULTIPLY"
v.inputs[1].default_value = (1, 1, 0.12)
link(t.outputs["Object"], v.inputs[0])
n = noise(v.outputs[0], 27, -1260, -740, 6)
aa = ramp(n, "36271d", "8a725b", -950, -702, 0.27, 0.7)
f = noise(t.outputs["Object"], 121, -1333, -1030, 3)
link(mult(aa, ramp(f, "72573f", "fff9ef", -814, -1192), 0.52, -475, -670), pb.inputs[0])
bump(pb, n, 0.015, 0.61)
for pi2, col in enumerate(["2d421b", "4f5d26", "526c27", "778044", "395429", "494c1b", "7e7a3e"]):
    mat("林下麦冬" + str(pi2), col, 0.73)
grassforms = []
for j in range(2):
    for k in range(365):
        a = R(0, tau)
        x = R(-0.105, 0.105)
        y = R(-0.112, 0.112)
        r = R(0.17, 0.41)
        h = R(0.16, 0.415)
        w = R(0.005, 0.016)
        m = "林下麦冬" + str(random.randrange(7))
        pts = []
        for i in range(6):
            t = i / 5
            z = h * (1.85 * t - 1.38 * t * t)
            q = t * t * r
            for sg in [-1, 1]:
                pts.append(
                    (
                        x + cos(a) * q + sg * sin(a) * w * (1 - 0.86 * t),
                        y + sin(a) * q - sg * cos(a) * w * (1 - 0.86 * t),
                        z,
                    )
                )
        build(pts, [(l, l + 1, l + 3, l + 2) for l in range(0, 10, 2)], m)
    ob = flush("树池地被")
    me = ob.data
    me.transform(P.inverted() @ Matrix.Translation(ob.location.copy()))
    grassforms.append(me)
    bpy.data.objects.remove(ob, do_unlink=True)


def sedge(x, y, sz, z=0.01):
    b = bpy.data.objects.new("麦冬 · 林缘", choice(grassforms))
    collection.objects.link(b)
    b.matrix_world = P @ pose(x, y, z, R(0, tau)) @ Matrix.Diagonal((sz, sz, sz, 1))


for x, y, r in plan["islands"]:
    for j in range(23):
        a = tau * j / 23
        u = R(0.48, 0.85) * r
        sedge(x + u * cos(a), y + u * sin(a), R(0.82, 1.55))
for j in range(23):
    x = R(2.44, 10.2)
    y = R(45.45, 46.32)
    if (x / 12.62) ** 2 + ((y - 38.86) / 7.73) ** 2 > 1:
        sedge(x, y, R(0.24, 0.58), -0.004)
for j in range(37):
    x = R(-20, 22)
    y = R(67.7, 76)
    if -10 < x < -3.4 or 6 < x < 12:
        continue
    bush(x, y, R(1.9, 3.4), R(1.3, 2.54), 1)
for a, b in [
    (4.03, 48.59),
    (6.86, 48.94),
    (9.27, 48.36),
    (-4.55, 48.7),
    (-10.37, 47.58),
    (16.45, 34.91),
    (17.2, 36.72),
    (15.44, 36.79),
    (15.21, 35.79),
    (18.52, 37.89),
]:
    bush(a, b, 1.61, 1.16 if b < 40 else R(1.81, 2.51), 1 if b > 40 else 2)
for j in range(2):
    for k in range(43):
        x = -42.22 - j * 1.78 + R(-0.84, 0.53)
        y = -10 + k * 2.22
        if 8 < y < 28:
            continue
        trees(x, y, R(7, 14), 0 if k % 4 else 1)
        bush(x + R(1.3, 2.5), y, R(2.3, 3.67), R(1.6, 3.72), 1)
for j in range(73):
    x = R(-39, 47)
    y = R(86.68, 89.2)
    bush(x, y, R(2.13, 4.7), R(1.9, 3.9), 1)
# Darker undergrowth at the lawn edges.
for j in range(52):
    x = R(-31.55, -28.9)
    y = R(-13, 13.6)
    bush(x, y, R(1.25, 2.15), R(0.7, 1.46), 1)
for x, y, w in [
    (3.45, 47.9, 1.69),
    (8.83, 47.85, 1.91),
    (10.73, 46.9, 1.48),
    (-1.9, 47.2, 1.42),
    (-6.47, 48, 1.7),
]:
    for j in range(6):
        plant("shrub_02", x + R(-0.73, 0.66), y + R(-0.45, 0.47), w * R(0.67, 1.26))
# Dirt and local weathering in the paved court
p = M["花岗石 | 灰白"]
nodes(p)
pb = N.get("Principled BSDF")
orig = pb.inputs[0].links[0].from_socket
t = node("TexCoord", -1523, -592)
var = ramp(noise(t.outputs["Object"], 0.48, -1137, -647, 7), "796854", "fffffb", -670, -660, 0.29, 0.7)
link(mult(orig, var, 0.59, -199, -687), pb.inputs[0])
# Low layer along the far campus boundary.
for j in range(53):
    x = -39 + j * 1.5
    y = R(-28.1, -23.1)
    bush(x, y, R(2.23, 3.4), R(1.45, 2.69), 1)
# A large, continuous grass apron prevents a skyline slit in the low, outward-facing views.
T = P
box(0, 0, -0.65, 495, 495, 0.602, "草地 | 冷季草")
flush("外缘草地")
T = pose()
