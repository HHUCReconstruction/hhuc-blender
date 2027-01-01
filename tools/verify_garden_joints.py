"""Regression samples through the P097 fork, in survey metres."""
from math import atan2, pi
import bpy
from mathutils import Matrix, Vector


def check_brick_surfaces(objects, world):
    """Check both sides of every fork, including uphill runs and loop closures.

    Compare the brick skins in plan, omitting the backing mortar, vertical
    returns and the decorative central granite inset of the roundels.
    """
    from collections import defaultdict
    import numpy as np

    def faces(obj):
        mesh = obj.data
        verts = np.empty((len(mesh.vertices), 3), 'f')
        mesh.vertices.foreach_get('co', verts.ravel())
        xf = world.inverted() @ obj.matrix_world
        verts = verts @ np.array(xf.to_3x3(), dtype=float).T + np.array(xf.translation)
        triangles = mesh.loop_triangles
        indices = np.empty((len(triangles), 3), 'i')
        slots = np.empty(len(triangles), 'i')
        triangles.foreach_get('vertices', indices.ravel())
        triangles.foreach_get('material_index', slots)
        tags = ('烧结砖', '红砖 0', '东门 · 浅石板', '园路水洗石', '条石凿纹')
        materials = np.array([any(t in m.name for t in tags) for m in mesh.materials])
        pts = verts[indices[materials[slots]]]
        if obj.name.startswith('西园'):
            # The hill paths use loose pavers at varying elevations.
            return pts[:, :, :2]
        # The round plazas have a solid base beneath the brick cap.
        return pts[(pts[:, :, 2].min(axis=1) > .14) &
                   (pts[:, :, 2].max(axis=1) < .175), :, :2]

    pts = np.concatenate([faces(o) for o in objects if '嵌卵石' not in o.name])
    assert len(pts) > 95000, len(pts)
    lo, hi = pts.min(axis=1), pts.max(axis=1)
    grid = defaultdict(list)
    for i, (a, b) in enumerate(zip(np.floor(lo*3).astype(int), np.floor(hi*3).astype(int))):
        for x in range(a[0], b[0]+1):
            for y in range(a[1], b[1]+1):
                grid[x, y].append(i)

    # Shared edges are allowed. A separating axis within 1 mm is enough to
    # rule out a visible intersection, even for oblique joints.
    def check(pairs):
        idx = np.array(pairs, dtype=int)
        i, j = idx.T
        overlap = np.minimum(hi[i], hi[j])-np.maximum(lo[i], lo[j])
        idx = idx[np.all(overlap > .001, axis=1)]
        for side in (0, 1):
            for k in range(3):
                if not len(idx):
                    return
                q = pts[idx[:, side]]
                u = q[:, (k+1)%3]-q[:, k]
                axis = np.stack((-u[:, 1], u[:, 0]), axis=1)
                p = np.einsum('nijk,nk->nij', pts[idx], axis)
                span = p.max(axis=2).min(axis=1)-p.min(axis=2).max(axis=1)
                idx = idx[span > .001*np.linalg.norm(axis, axis=1)]
        assert not len(idx), pts[idx[:2]].round(4)

    pairs = []
    for group in grid.values():
        pairs.extend((i, j) for k, i in enumerate(group) for j in group[:k])
        if len(pairs) > 60000:
            check(pairs)
            pairs.clear()
    if pairs:
        check(pairs)
    print("GARDEN PAVERS VERIFIED", len(pts), "triangles", flush=True)


def verify_garden_joints():
    scene = bpy.context.scene
    def pose(x, y, a):
        return Matrix.Translation((x, y, 0)) @ Matrix.Rotation(a, 4, "Z")
    world = (pose(0, 13.78, -.123).inverted() @ pose(89.5, -71.3, atan2(.844, .536))
             @ pose(-63, 159, -pi/2))
    patched = [o for o in scene.objects if o.get("园路接缝")]
    assert len(patched) == 9, [o.name for o in patched]
    check_brick_surfaces(patched, world)
    obj = scene.objects["乐水园 · 树荫红砖路及圆心拼花节点"]
    xf = obj.matrix_world.inverted() @ world
    inv = xf.inverted()
    down = xf.to_3x3() @ Vector((0, 0, -1))
    def cast(x, y, top):
        hit, p, _, i = obj.ray_cast(xf @ Vector((x, y, top)), down, distance=.055)
        if hit:
            return (inv @ p).z, obj.data.materials[obj.data.polygons[i].material_index].name
        return -1., ''
    pavement = 0
    for row in range(21):
        for col in range(30):
            x, y = 278.05+.0497*col, 80.816+.0429*row
            z, mat = cast(x, y, .175)
            assert .144 < z < .155, (x, y, z, mat)
            assert '烧结砖' in mat or '灰缝' in mat, (x, y, mat)
            if '烧结砖' in mat:
                pavement += 1
                below, name = cast(x, y, z-.0003)
                assert '烧结砖' not in name, (x, y, below, name)
    assert pavement > 515, pavement
    # The continuous inner edge must still run along the opposite verge.
    assert any(cast(279, 82.05+j*.007, .175)[0] > .156 for j in range(9))
    print("GARDEN JOINTS VERIFIED", len(patched), pavement, "of 630 samples on brick", flush=True)


if __name__ == '__main__':
    verify_garden_joints()
