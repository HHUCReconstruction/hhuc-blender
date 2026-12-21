def tree0(n):
    return next(o for o in s.objects if o.name.startswith(n))


bigtree = [tree0(n) for n in ["英才楼 · 深绿树冠", "tree_small_02.", "树冠 145", "jacaranda_tree."]]
spruce = tree0("为学楼环岛 · 塔状常绿树")
smalls = [o for o in s.objects if o.name.startswith("水畔 · 碧叶灌木")][:15]


def plant(x, y, h, w=None, z=0.015, kind=None, n="东区 · 乔木"):
    base = kind or choice(bigtree)
    w = w or h * 0.91
    o = bpy.data.objects.new(n, base.data)
    collection.objects.link(o)
    q = np.array(base.bound_box)
    sz = q.max(0) - q.min(0)
    o.matrix_world = (
        T
        @ pose(x, y, z, R(0, tau))
        @ Matrix.Diagonal((w / sz[0], w * R(0.85, 1.13) / sz[1], h / sz[2], 1))
        @ pose(0, 0, -q[:, 2].min() - 0.013)
    )
    return o


def bush(x, y, h=1.3, w=1.8, z=0.05):
    return plant(x, y, h, w, z - 0.048, choice(smalls), "组团 · 灌木")


def clipped(x, y, h=2, w=2.2, z=0.07):
    plant(x, y, h, w, z, choice(bigtree[:3]), "广场 · 修剪球木")
    plant(x, y, h * 0.88, w, z + h * 0.136, choice(bigtree[:3]), "广场 · 球冠")
    for a in np.linspace(0, tau, 6, endpoint=False):
        bush(x + w * 0.23 * cos(a), y + w * 0.23 * sin(a), h * 0.68, w * 0.64, z + 0.05)


def grid9(x, y, z, w, d, gap=4, sm=pink, lm=grid, th=0.23):
    box(x, y, z - 0.12, w, d, 0.12, sm)
    for j in np.arange(-floor(w / 2 / gap), floor(w / 2 / gap) + 1):
        box(x + j * gap, y, z - 0.007, th, d, 0.012, lm)
    for j in np.arange(-floor(d / 2 / gap), floor(d / 2 / gap) + 1):
        box(x, y + j * gap, z - 0.006, w, th, 0.012, lm)


def parapet(x, y, w, d, z, h=0.58, m=ice):
    box(x, y, z - 0.23, w, d, 0.23, roof)
    for j in [-1, 1]:
        box(x + j * (w - 0.18) * 0.5, y, z, 0.18, d, h, m)
        box(x, y + j * (d - 0.18) * 0.5, z, w, 0.18, h, m)
        box(x + j * (w - 0.18) * 0.5, y, z + h, 0.214, d, 0.047, alu)
        box(x, y + j * (d - 0.18) * 0.5, z + h, w, 0.213, 0.047, alu)


def services(x, y, n, k, z):
    for j in range(n):
        for l in range(k):
            a = x + j * 1.16
            b = y + l * 1.37
            box(a, b, z, 0.97, 0.86, 1.08, "白漆")
            cyl(a, b, z + 1.08, 0.345, 0.036, dark, 20)
            cyl(a, b, z + 1.116, 0.222, 0.012, seam, 20)
            for jj in range(6):
                box(a, b - 0.436, z + 0.18 + 0.116 * jj, 0.83, 0.024, 0.055, seam)
    box(x + 0.58 * (n - 1), y - 0.68, z + 0.16, n * 1.16, 0.12, 0.135, metal)
