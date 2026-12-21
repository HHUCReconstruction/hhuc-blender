def inst(key, x, y, sz, z=0, xy=1, rot=None, sy=None, name=None):
    b = bpy.data.objects.new(name or instance_prefix + key, choice(plants[key]))
    collection.objects.link(b)
    b.matrix_world = (
        T
        @ pose(x, y, z, R(0, tau) if rot == None else rot)
        @ Matrix.Diagonal((sz * xy, sz * (sy if sy != None else xy), sz, 1))
    )
    if sz > 1.4 and key in ["tree_small", "jacaranda"]:
        b.display_type = tree_display
    return b


def tree(x, y, h, j=0, z=0.015, w=1):
    return inst("jacaranda" if j else "tree_small", x, y, h / (19.47 if j else 4.56), z, w)


def bush(x, y, w, h, z=0.011):
    return inst("绿篱 ·", x, y, h, z, w / h, sy=w / h * R(0.83, 1.12))
