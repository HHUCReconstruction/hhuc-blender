group("78 | 若水广场 · 溪岸植被与行道树")
T = A
ix = 10.823
iy = -13.584
iz = -0.131
basecedar = next(ob for ob in s.objects if ob.name.startswith("树冠 ") and "入口前单株" in ob.name)
xy0 = local @ basecedar.matrix_world.translation
print("island", basecedar.name, tuple(xy0), flush=True)
assert abs(xy0.x - ix) + abs(xy0.y - iy) < 0.2
changed.append(basecedar.name)
bpy.data.objects.remove(basecedar, do_unlink=True)
# Use an evergreen with a spreading crown as a proxy for the tree in panorama 70.
with bpy.data.libraries.load(str(assets8 / "fir_tree_01_1k.blend")) as (aa, bb):
    bb.objects = ["fir_tree_01_b_LOD1"]
tree = bb.objects[0]
collection.objects.link(tree)
tree.name = "为学楼环岛 · 塔状常绿树"
s.view_layers[0].update()
for im in bpy.data.images:
    if im.source == "FILE" and not im.packed_file:
        fp = assets8 / Path(im.filepath).name
        if fp.is_file():
            im.filepath = str(fp)
            im.reload()
pt0 = np.array(tree.bound_box)
sz = pt0.max(0) - pt0.min(0)
print("fir", sz, len(tree.data.vertices), flush=True)
tree.matrix_world = (
    A @ pose(ix, iy, 0.081, 0.54) @ Matrix.Diagonal((10.39 / sz[0], 10.19 / sz[1], 13.416 / sz[2], 1))
)
tree["航拍树心"] = [53.3, 54.9]
run_part("fir8")
T = A @ pose(ix, iy, iz)
mats8 = []
for c, d in [
    ("4d504c", "908b7f"),
    ("464942", "807d71"),
    ("55574e", "9c9586"),
    ("464948", "9a9988"),
    ("4d4d46", "847e72"),
]:
    n0 = "环岛 · 旧石条 " + str(len(mats8))
    mats8.append(n0)
    shade(n0, c, d, 0.761, 11, 0.003)


def wedge(i, j, r, rr, z, h, mat0, delta=0.0021):
    a = i * tau / j + delta
    b = (i + 1) * tau / j - delta
    v = [
        (r * cos(a), r * sin(a)),
        (rr * cos(a), rr * sin(a)),
        (rr * cos(b), rr * sin(b)),
        (r * cos(b), r * sin(b)),
    ]
    poly(v, z, h, mat0)


cyl(0, 0, 0.007, 3.425, 0.294, "缝隙", 128)
cyl(0, 0, 0.286, 3.271, 0.083, soil, 128)
for i in range(154):
    wedge(i, 154, 3.412, 3.464, 0.02, 0.274, choice(mats8), 0.00091)
for i in range(64):
    wedge(i, 64, 3.274, 3.482, 0.294, 0.064, choice(mats8), 0.00051)
for i in range(165):
    wedge(i, 165, 3.579, 3.704, 0.005, 0.004, "临街 · 褪色边线", 0.0000)
flush("为学楼前 · 圆形树池、竖砌石条和贴边白线", 0.0037)
T = A
for i in range(142):
    a = R(0, tau)
    r = R(0.58, 2.848)
    h = R(0.636, 0.888)
    dup(
        "环岛 · 林下小叶常绿", secTree, ix + r * cos(a), iy + r * sin(a), 0.117, h * 1.14, R(1.066, 1.57)
    )
for j in range(56):
    a = tau * j / 56
    dup(
        "环岛 · 外圈常绿篱",
        baseTree,
        ix + 2.94 * cos(a),
        iy + 2.94 * sin(a),
        0.071,
        R(0.784, 0.951),
        R(0.884, 1.031),
    )
T = A
