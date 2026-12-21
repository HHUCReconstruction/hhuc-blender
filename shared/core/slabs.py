def slab12(a, b, c, d, z, material, h=0.102):
    rect10(a, b, c, d, z - h, h, material)


def light12(n, pos, en, sz, col=(1, 0.971, 0.926), dest=None):
    area(n, pos, en, sz, col, dest)
    l = collection.objects[-1]
    l.visible_glossy = False
