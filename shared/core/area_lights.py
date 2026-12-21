def area(n, pt, power, size, col=(1, 0.87, 0.75), dest=None):
    l = bpy.data.lights.new(n, "AREA")
    l.energy = power
    l.shape = "DISK"
    l.size = size
    l.color = col
    b = bpy.data.objects.new(n, l)
    collection.objects.link(b)
    m = pose(*pt)
    if dest:
        m = m @ (Vector(dest) - Vector(pt)).to_track_quat("-Z", "Y").to_matrix().to_4x4()
    b.matrix_world = T @ m
