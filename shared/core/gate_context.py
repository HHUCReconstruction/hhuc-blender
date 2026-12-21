from pathlib import Path

D = Path(__file__).resolve().parent
component("open_site")
bpy.context.preferences.filepaths.temporary_directory = str(D / "temp")


def fingerprint(o):
    return [
        o.type,
        o.data.name if o.data else "",
        [float(a) for r in o.matrix_world for a in r],
        len(o.data.vertices) if o.type == "MESH" else 0,
    ]


keep = {o.name: fingerprint(o) for o in s.objects}
changed = []
T = W
component("facade_tools")

component("site_furniture")
component("site_tools")
EE = W @ pose(435.1, 58.526, 0, pi / 2)
WW = W @ pose(-235.236, 65.21, 0, -pi / 2)
component("gate_prism")
gm = "校门 · 外露不锈钢"
burn = "校门 · 深色轮架"
bstr = "校门 · 路缘旧侧石"
paint = "校门 · 白线"
lampblue = "校门 · 蓝漆"
brong = "校门 · 金字包边"
mah = "校门 · 紫红花岗岩"
mah2 = "校门 · 棕红石材侧面"
rojo = "校门 · 红色警示"
wine = "西门 · 酒红刻字石"
fresh = "校门 · 淡黄道线"
wpanel = "西门 · 银灰铝板"
lineg = "校门 · 黑灰分格缝"


def remove18(ob):
    if type(ob) == str:
        ob = s.objects[ob]
    changed.append(ob.name)
    bpy.data.objects.remove(ob, do_unlink=True)


def savepart(n, src, bev=0.003):
    o = flush(n, bev)
    o["影像依据"] = src
    return o


def gr(n, cl1, cl2, f=7, r=0.62, b=0.0013, m=0):
    p = shade(n, cl1, cl2, r, f, b, m)
    return n


def hedge18(n, x, y, z, w, d, h, k, angle=0):
    me = bpy.data.meshes["校门 · 实叶修剪冠 %d" % (k + choice([0, 3]))]
    ob = bpy.data.objects.new(n, me)
    collection.objects.link(ob)
    ob.matrix_world = T @ pose(x, y, z + h * 0.493, angle) @ Matrix.Diagonal((w, d, h, 1))
    return ob


def vprism(x0, x1, pts, mt):
    n = len(pts)
    build(
        [(x, y, z) for x in (x0, x1) for y, z in pts],
        [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
        + [(j, (j + 1) % n, n + (j + 1) % n, n + j) for j in range(n)],
        mt,
    )


component("gate_pads")
