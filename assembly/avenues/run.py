component("gate_context")
component("botany")


def put(n, me, x, y, z, scale=(1, 1, 1), a=0):
    return assign13(n, me, W @ pose(x, y, z, a) @ Matrix.Diagonal((*scale, 1)))


for name in ("data19", "wood", "crowns", "land", "verge", "street", "architecture"):
    T = W
    run_part(name)
    assert not verts, name

group("光照 | 梧桐道")
day = bpy.data.lights.new("若水路 · 夏日穿林光", "SUN")
day.color = (1, 0.948, 0.858)
day.angle = 0.011
sun19 = bpy.data.objects.new(day.name, day)
collection.objects.link(sun19)
sun19.matrix_world = (
    W @ pose(0, 0, 60) @ vv(-0.485, 0.229, -1.62).to_track_quat("-Z", "Y").to_matrix().to_4x4()
)
day.energy = 3.71

tolerance = 0.00003
component("verify_neighbors")
