"""Check the saved Weixue courtyard in Blender, without rebuilding or saving it."""
import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def verify():
    bpy.context.view_layer.update()
    objects = bpy.context.scene.objects
    bed = objects["为学中庭 · 花池竖峰与配石"]
    lawn = objects["为学中庭 · 草地峰石与路边双石"]
    # The bed mesh uses the B–C survey frame, in metres.
    local = bed.matrix_world.inverted()

    def points(obj):
        xf = local @ obj.matrix_world
        return [xf @ v.co for v in obj.data.vertices]

    def surface(obj):
        return BVHTree.FromPolygons(points(obj), [tuple(f.vertices) for f in obj.data.polygons])

    paths = [surface(objects["路网 · " + path + edge])
             for path in ("中西天井卵石路", "花池环路") for edge in ("", " · 收边")]
    down = Vector((0, 0, -1))

    def on_path(point):
        ray = Vector((point.x, point.y, 1))
        return any(path.ray_cast(ray, down, 1.2)[0] is not None for path in paths)

    def check_stones(obj, grade, expected):
        coords = points(obj)
        mesh = bmesh.new()
        try:
            mesh.from_mesh(obj.data)
            assert all(e.is_manifold for e in mesh.edges), obj.name
            pending = set(mesh.verts)
            heights = []
            while pending:
                stack = [pending.pop()]
                group = []
                while stack:
                    vertex = stack.pop()
                    group.append(coords[vertex.index])
                    for edge in vertex.link_edges:
                        other = edge.other_vert(vertex)
                        if other in pending:
                            pending.remove(other)
                            stack.append(other)
                low, high = min(p.z for p in group), max(p.z for p in group)
                assert low < grade - .02 and high > grade + .12, (obj.name, low, high)
                heights.append(high - grade)
            assert len(heights) == obj["置石数"] == expected, (obj.name, len(heights))
        finally:
            mesh.free()
        if obj == bed:
            assert all(abs(p.x) < 4.1 and abs(p.y) < 1.83 and p.z > .20 for p in coords)
        else:
            assert all(p.x < -7 and p.y < 0 for p in coords), "Rockery in wrong quadrant"
            assert not any(on_path(p) for p in coords if p.z < .077), obj.name
            stones = surface(obj)
            assert not any(stones.overlap(path) for path in paths), obj.name
        print(obj.name, len(heights), "closed stones, highest", round(max(heights), 2), "m")

    check_stones(lawn, .029, 12)
    check_stones(bed, .376, 8)
    for obj in objects:
        if obj.name.startswith(("为学 · ", "树冠 ")):
            p = local @ obj.matrix_world.translation
            if -21 < p.x < -7.48 and -15.6 < p.y < 0:
                assert not on_path(p), (obj.name, p)
    roots = [p for p in points(objects["为学中庭 · 红枫分枝与草上落叶"]) if p.z < -.01]
    assert roots and not any(on_path(p) for p in roots), "Maple base on path"
    inlay = points(objects["为学中庭 · 卵石路口五瓣拼花"])
    assert inlay and all(on_path(p) for p in inlay), "Pebble inlay outside paving"
    print("Weixue courtyard verified:", len(inlay), "inlay vertices on paving")


if __name__ == "__main__":
    verify()
