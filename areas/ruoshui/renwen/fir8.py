# Lower whorls of the broad evergreen seen in panorama 70. Derive branches from the scanned conifer twig mesh.
tree.data.update()
vs = np.zeros((len(tree.data.vertices), 3), dtype="f")
tree.data.vertices.foreach_get("co", vs.ravel())
print("fir bounds", pt0.min(0).tolist(), pt0.max(0).tolist())
for j in range(14):
    subset = vs[(vs[:, 2] > j) & (vs[:, 2] <= j + 1)]
    if len(subset):
        print(
            "fir slice",
            j,
            len(subset),
            np.round(np.median(subset, axis=0), 2),
            np.percentile(np.linalg.norm(subset[:, :2], axis=1), 92),
        )
# Bring two additional skirts to the trunk, splayed downwards towards the drip line.
for j, (a, z, h, d) in enumerate([(2.337, 1.57, 5.63, 1.824), (-1.527, 3.13, 6.34, 1.581)]):
    me = tree.data.copy()
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < 3.96], context="VERTS")
    for v in bm.verts:
        x, y, zz = v.co
        v.co.z = (zz - 3.96) * h / 10.11 + 0.179 - 0.152 * hypot(x, y)
        v.co.x = x * d
        v.co.y = y * d
    bm.to_mesh(me)
    bm.free()
    me.update()
    extra = bpy.data.objects.new("环岛常绿树 · 下层平展枝", me)
    collection.objects.link(extra)
    extra.matrix_world = A @ pose(ix, iy, z, a)
