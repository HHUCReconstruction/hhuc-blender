# CC0 plants by Poly Haven, instantiated from shared LOD meshes
group("08 | 乔木 · 真实枝叶")
assets = {}
for key in ["tree_small_02", "jacaranda_tree", "shrub_02", "grass_medium_02", "fern_02"]:
    with bpy.data.libraries.load(str(A / (key + "_1k.blend")), link=False) as (src, out):
        if "tree" in key:
            out.objects = [key + "_LOD1"]
        elif key == "shrub_02":
            out.objects = [n for n in src.objects if n.endswith("_LOD1")]
        else:
            out.objects = [n for n in src.objects if n[-2:] in ["_a", "_b", "_c", "_d"]]
    assets[key] = [o.data for o in out.objects]
    for o in out.objects:
        bpy.data.objects.remove(o, do_unlink=True)
for i in bpy.data.images:
    if i.source == "FILE" and not i.packed_file:
        fn = A / Path(i.filepath).name
        if fn.exists():
            i.filepath = str(fn)
            i.reload()
        else:
            print("MISSING", i.filepath)


def plant(key, x, y, h, z=0, sx=1, sy=1):
    me = choice(assets[key])
    b = bpy.data.objects.new(key, me)
    collection.objects.link(b)
    b.matrix_world = T @ pose(x, y, z, R(0, tau)) @ Matrix.Diagonal((h * sx, h * sy, h, 1))
    b.display_type = "TEXTURED"


def trees(x, y, h, kind=0, z=-0.07):
    if kind == 0:
        plant("tree_small_02", x, y, h / 4.56, z, R(0.78, 1.11), R(0.82, 1.08))
    else:
        plant("jacaranda_tree", x, y, h / 19.47, z, R(0.83, 1.05), R(0.84, 1.06))


T = pose()
for x, y, h, t in [
    (-22, 19, 11, 0),
    (-21.8, 14, 10, 1),
    (-24, 5, 11, 1),
    (-25, 25, 14, 1),
    (-32, 24, 13, 0),
    (-39, 29, 11, 0),
    (-28, 37, 9, 1),
    (-28, 9, 15, 1),
    (25, 18, 12, 0),
    (28, 12, 12, 1),
    (25.1, 4, 14, 1),
    (24, 29, 12, 1),
    (32, 32, 16, 1),
    (31, 19, 11, 0),
    (30, 41, 9, 1),
    (28, 52, 17, 1),
    (-16, -12, 12, 1),
    (18, -8, 11, 0),
    (15.5, -6, 12, 1),
    (-10, -23, 13, 0),
    (-4, -21, 12, 1),
    (8, -24, 17, 1),
]:
    trees(x, y, h, t)
for j in range(26):
    trees(R(31, 61), R(11, 39), R(9, 15), j % 2)
T = G
group("09 | 入口竹丛、盆栽和树下地被")
for i in range(23):
    plant("shrub_02", R(-5.03, -3.75), R(-0.31, 0.49), R(2.19, 3.98), 0.53, 0.53, 0.48)
for x in [5.28, 6.62, 7.17]:
    plant("shrub_02", x, 0.57, R(0.38, 0.63), 0.86, 0.68, 0.68)
for i in range(60):
    x = R(-13.91, -10.34)
    plant("grass_medium_02", x, R(-2.98, -2.73), R(0.21, 0.57), -0.02)
for k in range(34):
    x = R(-9, 7)
    y = (
        -3.7
        if -5.34 < x < 5.94
        else (-3.6 + abs(x + 5.36) * 0.55 if x < 0 else -3.57 + (x - 5.92) * 1.1)
    )
    if abs(x) < 3 and k % 4:
        continue
    plant("grass_medium_02", x, y, R(0.15, 0.34), -0.008)
T = pose()
for x in [-22.8, 22.8]:
    for i in range(32):
        y = R(0, 28)
        plant("shrub_02", x + R(-1, 1), y, R(0.72, 1.44))
        plant("fern_02", x + R(-1.2, 1.2), y, R(1, 2))
# Grove around the green
T = P
group("10 | 若水广场 · 林缘与树阵")
for side in [-1, 1]:
    for i in range(16):
        y = -22 + i * 4.9
        trees(side * R(22.2, 29), y, R(9.5, 15.3), i % 2)
    for j in range(53):
        plant("shrub_02", side * R(20.5, 25.9), R(-17, 41), R(1.28, 2.45))
    for j in range(10):
        trees(R(-31, 31), side * R(4, 10) + (44 if side == 1 else -24), R(10, 16), j % 2)
for j in range(45):
    x = R(-35, 35)
    y = R(44, 59)
    trees(x, y, R(10, 18), j % 2)
for j in range(16):
    trees(-39 + j * 5.13, 40.8 + R(-0.64, 0.64), R(13, 18), 0)
for j in range(80):
    x = R(-31, 31)
    y = R(37.2, 40.5)
    plant("shrub_02", x, y, R(1.6, 2.68))
T = pose()
print("Planted", len(bpy.data.objects), flush=True)
