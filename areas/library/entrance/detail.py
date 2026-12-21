T = G
group("02 | 图书馆 · 悬挑门廊与陶砖墙")
# Fixing rails and granite surface joints
for i in range(17):
    box(-10.74 + i * 0.514, -1.201, 0.009, 0.008, 0.015, 0.21, "勒脚 | 旧水泥")
for i in range(11):
    x = -9.24 + i * 0.86
    rod((x, 1.32, 5.61), (x, 1.32, 5.97 + R(0, 0.26)), 0.011, "锈铁", 6)
for x in [-4.4, -2.21, 0, 2.24, 4.46]:
    box(x, 2.578, 2.547, 0.21, 0.21, 0.034, "灯罩")
flush("雨篷灯具 · 屋顶绿化支架")
# Mown grass blades with many orientations. Repeated patches share mesh data.
T = pose()
group("11 | 若水广场 · 近景草叶与林下层")
for i, c in enumerate(["829346", "a1a356", "687535", "899336", "687c3c", "b3a064", "799246", "75863b"]):
    p = mat("叶片 %02d" % i, c, 0.85)
    p.inputs["Sheen Weight"].default_value = 0.15
patches = []
for j in range(3):
    for i in range(4100):
        x = R(-1.5, 1.5)
        y = R(-1.5, 1.5)
        ang = R(0, tau)
        l = R(0.029, 0.081)
        w = R(0.0025, 0.007)
        col = "叶片 %02d" % random.randrange(8)
        for k in range(3):
            a = ang + 2.1 * k
            h = l * R(0.5, 1.1)
            vx = w * cos(a)
            vy = w * sin(a)
            sx = R(0.008, 0.034) * sin(a)
            sy = -R(0.008, 0.034) * cos(a)
            build(
                [
                    (x - vx, y - vy, -0.005),
                    (x + vx, y + vy, -0.005),
                    (x + sx + vx * 0.62, y + sy + vy * 0.62, h * 0.6),
                    (x + sx - vx * 0.62, y + sy - vy * 0.62, h * 0.6),
                    (x + 2.1 * sx, y + 2.1 * sy, h),
                ],
                [(0, 1, 2, 3), (3, 2, 4)],
                col,
            )
    ob = flush("草叶样方 %02d" % j)
    me = ob.data
    me.transform(Matrix.Translation(ob.location.copy()))
    patches.append(me)
    bpy.data.objects.remove(ob, do_unlink=True)
T = P
for j in range(-5, 11):
    y = 3 * j - 1.91
    for k in range(1, 7):
        for sg in [-1, 1]:
            xx = 2.45 if y < -6.4 else (7.5 if y < 7.25 else 0.89)
            if y > 28.6 and k > 4:
                continue
            b = bpy.data.objects.new("草甸 · 修剪草", choice(patches))
            collection.objects.link(b)
            b.matrix_world = (
                T
                @ pose(sg * (xx + 1.5 + 3 * (k - 1)), y, -0.001, choice([0, pi * 0.5, pi, 1.5 * pi]))
                @ Matrix.Diagonal((1, 1, R(0.29, 0.63), 1))
            )
for j in range(700):
    x = R(-23, 23)
    y = R(-16.5, 30.8)
    if (
        (y < -6.51 and abs(x) < 2.41)
        or (abs(y) < 6.62 and abs(x) < 7.56)
        or (y > 6.48 and abs(x) < 0.95)
    ):
        continue
    plant("grass_medium_02", x, y, R(0.14, 0.41))
for sg in [-1, 1]:
    for i in range(84):
        plant("shrub_02", sg * R(19.8, 24.2), R(-27, 37), R(1.4, 2.88))
    for i in range(13):
        trees(sg * R(32, 37), -23 + i * 5.1, R(9, 18), i % 2)
for j in range(31):
    trees(-37 + j * 2.54, R(-37, -26), R(9.8, 16.3), j % 2)
for j in range(140):
    plant("shrub_02", R(-38, 38), R(-23, -20), R(1.2, 3.4))
for j in range(12):
    trees(-33 + j * 5.76, 41 + R(-1.6, 2.1), R(15, 21), 0)
for sg in [-1, 1]:
    for j in range(7):
        trees(sg * R(15.5, 19.9), R(9.75, 28), R(7, 11.8), j % 2)
# Framing foliage around the library, rear landscape and rooftop vines
T = pose()
group("09 | 入口竹丛、盆栽和树下地被")
for i in range(20):
    trees(R(-43, -26), R(11, 22), R(7, 12), i % 2)
for i in range(44):
    for sg in [-1, 1]:
        plant("shrub_02", sg * R(20, 24.5), R(9, 25), R(1.4, 3.1))
for x, y in [(-20.5, 19.8), (-26, 14), (20.5, 21.2), (25, 23), (28.5, 31), (37, 21)]:
    trees(x, y, R(8.4, 12), 0)
T = G
for i in range(29):
    plant("shrub_02", R(-10.63, 4.74), R(0.78, 1.52), R(0.2, 0.39), 5.47)
for i in range(8):
    plant("fern_02", R(-5.24, -3.39), R(-0.26, 0.4), R(1.1, 2.3), 0.575)
for x in [5.28, 6.62, 7.17]:
    plant("fern_02", x, 0.57, R(0.57, 0.8), 0.87)
T = pose()
# Small roughness breaks, dust, grit & granular aggregate
p = M["路面 | 沥青"]
nodes(p)
base = N.get("Principled BSDF")
src = base.inputs[0].links[0].from_socket
vec = node("TexCoord", -1420, -901).outputs["Object"]
f = noise(vec, 105, -1200, -910, 2)
e = noise(vec, 1.12, -1200, -1150, 6)
k = ramp(f, "1e2527", "fffefa", -840, -880, 0.37, 0.63)
k2 = ramp(e, "8c8883", "ffffff", -819, -1160, 0.32, 0.66)
col = mult(mult(src, k, 0.58, -575, -983), k2, 0.63, -267, -939)
adjust = node("BrightContrast", -95, -845)
adjust.inputs["Bright"].default_value = 0.006
link(col, adjust.inputs[0])
link(adjust.outputs[0], base.inputs[0])
normal = base.inputs["Normal"].links[0].from_socket
bump(base, f, 0.00235, 0.53, normal)
# information
group("00 | 图书馆 · 入口照明")


def aim(n, l, t, sz, energy, col):
    d = bpy.data.lights.new(n, "AREA")
    d.energy = energy
    d.shape = "DISK"
    d.size = sz
    d.color = col
    o = bpy.data.objects.new(n, d)
    collection.objects.link(o)
    o.location = l
    o.rotation_euler = (Vector(t) - Vector(l)).to_track_quat("-Z", "Y").to_euler()


aim("入口墙面漫反射", (0, 11.6, 1.92), (0, 17.6, 1.92), 3.3, 24, (0.81, 0.89, 1))
aim("门廊内部反射", (-2, 14.2, 2.35), (-1, 17.8, 1.2), 2.2, 8, (0.93, 0.91, 0.79))
