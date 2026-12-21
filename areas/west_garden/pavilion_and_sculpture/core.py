import mathutils
from mathutils import noise as mn

A = D.parent / "assets"

component("garden_paths")
component("garden_materials")
component("garden_mesh")
gran = "水园 · 斧凿灰麻"
gran2 = "水园 · 风化石缝"
red14 = "师泽亭 · 朱漆褪色"
beam = "师泽亭 · 紫褐木构"
latt = "师泽亭 · 绿漆挂落"
roof14 = "师泽亭 · 红陶筒瓦"
gilt = "师泽亭 · 匾额描金"
plate = "师泽亭 · 赭色木匾"
limestone = "西园 · 汉白玉旧石像"
turf14 = "醉花樱 · 草地微地形"
pathbase = "醉花樱 · 灰缝"
bark14 = "滨水 · 纵裂老树皮"
rocks = ["水园 · 湖石 %d" % i for i in range(5)]
verts14 = ["滨水 · 柳叶 %d" % i for i in range(5)]
greys = ["林间 · 青灰地砖 %d" % i for i in range(5)]
bricks = sand14 = greys


def edit(o):
    if o.name in keep and o.name not in changed:
        changed.append(o.name)


pending = []


def discard(o):
    edit(o)
    pending.append(o)


def cropW(o):
    me = o.data
    xf = inv @ o.matrix_world
    bm = bmesh.new()
    bm.from_mesh(me)
    vs = [v for v in bm.verts if (xf @ v.co).x < 0]
    if vs:
        edit(o)
        bmesh.ops.delete(bm, geom=vs, context="VERTS")
        bm.to_mesh(me)
        me.update()
    bm.free()


def newpoints(prefix, add):
    ob = tree0(prefix)
    edit(ob)
    me = ob.data
    n = len(me.vertices)

    def get(nm=None):
        a = np.empty(n * 3 if nm != "index13" else n, np.float32 if nm != "index13" else np.int32)
        if nm:
            me.attributes[nm].data.foreach_get("vector" if nm != "index13" else "value", a)
        else:
            me.vertices.foreach_get("co", a)
        return a if nm == "index13" else a.reshape(-1, 3)

    xyz = get()
    ok = xyz[:, 0] >= 0
    lis = list(zip(xyz[ok], get("rot13")[ok], get("size13")[ok], get("index13")[ok])) + add
    ob.data = pointset(prefix + " · 东西分区", lis)
    ob["实例数"] = len(lis)
    print(prefix, ok.sum(), len(add), flush=True)


X0, Y0 = -126.2, 37.05
pa = 1.065
SZ = W @ pose(X0, Y0, 0.247, pa)
LA = inv @ SZ
SX, SY = -83.45, 27.54
statbase = W @ pose(SX, SY, 0, 1.51)


def local15(x, y):
    dx = x - X0
    dy = y - Y0
    return dx * cos(pa) + dy * sin(pa), -dx * sin(pa) + dy * cos(pa)


for o in list(s.objects):
    if not o.users_collection:
        continue
    c = o.users_collection[0].name.split(" |")[0]
    x, y, z = inv @ o.matrix_world.translation
    if (
        o.name.startswith(
            (
                "水园 · 曲线步道 09",
                "西园 · 贴边嵌卵石",
                "为学楼西 · 镜水",
                "水缘 · 湿土坡岸 0",
                "水缘 · 错砌天然块石 0",
                "西园 · 池腰石桥",
                "西园 · 师生、外套",
                "师泽亭 · 阶下落叶",
            )
        )
        or c == "162"
    ):
        discard(o)
    elif (
        c in ("165", "168")
        and x < -50
        and o.type == "MESH"
        and o.name.startswith(("水园 · 乔木", "组团 · 灌木", "水园 · 青竹林"))
    ):
        discard(o)
    elif (
        c in ("33", "34", "35", "85")
        and -141 < x < -71
        and 4 < y < 54
        and o.name.startswith(
            ("为学 · jacaranda", "为学 · tree", "树冠 ", "复冠 ·", "东区 · 乔木", "林带 · 补冠")
        )
    ):
        discard(o)
    elif o.name.startswith(("水园 · 亭前和廊下接道", "水园 · 林下石凳和靠背椅", "水园 · 蓝色矮柱灯")):
        cropW(o)
    elif c == "168" and o.type == "LIGHT":
        edit(o)
        o.matrix_world = SZ @ (W @ pose(-118.22, 3.39, 0, pi - 0.212)).inverted() @ o.matrix_world
    elif c == "164":
        edit(o)
        o.matrix_world = (
            W
            @ pose(-85.1, 41.73, 0.015, 1.89)
            @ (W @ pose(-86.64, 38.26, 0, -0.854)).inverted()
            @ o.matrix_world
        )
bpy.data.batch_remove(ids=pending)
print("Replaced", len(changed), flush=True)


def dims15(p):
    return (
        np.array(p.bound_box).ptp(axis=0)
        if hasattr(np.array([]), "ptp")
        else np.ptp(np.array(p.bound_box), axis=0)
    )


def lib15(files, tag):
    col = bpy.data.collections.new(tag + " · 原型")
    obs = []
    for nm, pred in files:
        with bpy.data.libraries.load(str(A / (nm + "_1k.blend"))) as (src, dst):
            dst.objects = sorted(n for n in src.objects if pred(n))
        for ob in dst.objects:
            if not ob or ob.type != "MESH":
                continue
            me = ob.data
            sz = dims15(ob)
            mn0 = np.min(ob.bound_box, axis=0)
            me.transform(
                Matrix.Diagonal((*[1 / max(0.001, a) for a in sz], 1))
                @ pose(*(-mn0 - sz * [0.5, 0.5, 0]))
            )
            ob.matrix_world = Matrix.Identity(4)
            col.objects.link(ob)
            obs.append(ob)
    for im in bpy.data.images:
        if im.source != "FILE" or im.packed_file or not im.users:
            continue
        fi = A / Path(im.filepath).name
        if fi.exists():
            im.filepath = str(fi)
            im.pack()
    print(tag, len(obs), flush=True)
    return col, len(obs)


def field15(name, pool, items):
    if not items:
        return
    ob = scatter(name, pointset(name, items), instance13(name, pool[0]))
    ob["实例数"] = len(items)
    return ob


def spr(items, pool, x, y, z, w, d, h, i=None, tilt=0.0, a=None):
    items.append(
        (
            (x, y, z),
            (R(-tilt, tilt), R(-tilt, tilt), R(0, tau) if a is None else a),
            (w, d, h),
            randint(0, pool[1] - 1) if i == None else i,
        )
    )
