# Registration: ten pixels in the enlarged nadir plate correspond to one Blender metre.
T = W
random.seed(441)
group("34 | 为学楼 · 航拍校准树冠")
remove = []
for o in list(s.objects):
    if o.type != "MESH" or not o.name.startswith(
        ("为学 · tree_small", "为学 · jacaranda", "为学 · 香樟", "为学 · 枫叶", "为学 · 乌桕")
    ):
        continue
    x, y, z = W.inverted() @ o.location
    if -91 < x < 72 and -55 < y < 70:
        if (
            -53.82 < x < 50.61
            and -16.78 < y < 14.88
            and (o.scale.z * 4.56 < 4.77 or o.name.startswith(("为学 · 枫叶", "为学 · 乌桕")))
        ):
            continue
        remove.append(o)
bpy.data.batch_remove(ids=remove)
# Old provisional raised trunks are removed along with their crowns. Rebuild the local lamp standards individually.
for ob in list(s.objects):
    if ob.name.startswith("林下树干、路灯、落叶与分类箱"):
        import bmesh

        bm = bmesh.new()
        bm.from_mesh(ob.data)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 4.12], context="VERTS")
        bm.to_mesh(ob.data)
        bm.free()
# Tree centres measured in the vertical source. A crown may overhang a path, its trunk stays clear.
points = json.loads((D / "refs/registered.json").read_text(encoding="utf8"))
for ix, (label, u, v, rr, x, y, r) in enumerate(points):
    r = max(1.35, r)
    ht = max(4, min(r * R(1.84, 2.35), 15.7))
    rot = R(0, tau)
    if label in ["东天井树群", "中庭树群", "西天井树荫"]:
        ht = min(ht, 7.77)
    if label == "东天井树群":
        r *= 0.925
    if label == "西侧灰砖道" and x > -68.5:
        ht = min(ht, 9.15)
    if label == "东侧校道":
        ht = max(ht, 8.12)
        r = min(r, 3.55)
    if label == "入口前单株":
        ht = 12.7
        r = 5.4
    if label == "东南林地":
        ht = max(10.8, ht * 1.21)
        r *= 0.86
    if label == "西侧灰砖道":
        r *= 0.887
    if label == "中庭树群" and u == 854:
        r *= 0.57
    if label == "东天井树群" and u in [1271, 1322, 1376]:
        r *= 0.67
    if label == "东天井树群" and u == 1271:
        x -= 1.72
    if label == "东天井树群" and u == 1322:
        x -= 1.56
    if label in ["西北草地边", "西侧灰砖道", "北侧停车路 · 西段"] and ix % 5 == 2:
        kind = choice(["乌桕", "枫叶"])
    elif label in ["中庭树群", "东天井树群"] and ix % 6 == 0:
        kind = "乌桕"
    else:
        kind = "香樟" if ix % 3 else "tree_small"
    # Use the measured crown radius, independent of trunk height and mesh aspect.
    if ix % 4 == 2 and r > 4.1 and label not in ["西侧灰砖道", "北侧停车路 · 西段"]:
        k = ht / 19.47
        ob = inst(
            "jacaranda", x, y, k, 0.029, r / 10.8 / k, rot, r / 9.34 / k, "树冠 %03d · " % ix + label
        )
    else:
        k = ht / 4.56
        ob = inst(kind, x, y, k, 0.029, r / 1.33 / k, rot, r / 1.87 / k, "树冠 %03d · " % ix + label)
    ob["航拍中心 px"] = [u, v]
    ob["冠幅估计 m"] = rr * 0.2
    ob["树干坐标 m"] = [x, y]
    ob.display_type = "BOUNDS"
    if (
        r > 3.35
        and label not in ["东南林地", "东侧校道", "东天井树群", "中庭树群", "入口前单株"]
        and (label != "西侧灰砖道" or x < -72)
    ):
        # A second, shorter branch system sharing the same planting point fills the thin side of an irregular crown.
        kk = ht * R(0.78, 0.97) / 4.56
        occ = inst(
            "香樟",
            x + 0.102,
            y - 0.085,
            kk,
            0.029,
            r / 1.63 / kk,
            rot + pi,
            r / 2.04 / kk,
            "复冠 · " + label,
        )
        occ.display_type = "BOUNDS"
# The road beneath the north and east tree belts is narrower than in the first layout.
box(-20.19, 61.09, -0.113, 4.1, 1.35, 0.214, "铺地 | 刷面")
box(-20.21, 51.56, -0.089, 5.91, 21.91, 0.142, "路面 | 沥青")
box(57.42, 40.7, -0.073, 9.56, 22, 0.094, "路面 | 沥青")
box(68.9, -0.74, -0.091, 4.5, 107.4, 0.106, "草地 | 冷季草")
box(69.7, -0.74, -0.02, 2.68, 107.4, 0.041, "铺地 | 刷面")
box(-70, 56.33, -0.054, 3.26, 8.35, 0.104, "铺地 | 刷面")
for j in range(17):
    x = -100.63 + j * 2.79
    box(x, 66.62, 0.042, 0.069, 5.19, 0.004, "白漆")
box(-78.4, 69.22, 0.042, 44.58, 0.083, 0.004, "白漆")
cyl(53.3, 54.9, 0.017, 1.98, 0.117, "石材 | 青灰", 48)
cyl(53.3, 54.9, 0.133, 1.832, 0.056, "绿地 | 裸土", 48)
for j in range(25):
    a = j * tau / 25
    inst("麦冬", 53.3 + 1.51 * cos(a), 54.9 + 1.51 * sin(a), 1.32, 0.189)
flush("林带 · 路口树池和停车标线")
# Library sidewalk reterminates at the edge of the new intersection. Preserve the original study intact on disk.
o = next(o for o in s.objects if o.name.startswith("沥青与路缘 ·"))
import bmesh

bm = bmesh.new()
bm.from_mesh(o.data)
bm.verts.ensure_lookup_table()
bm.faces.ensure_lookup_table()
p = F.inverted() @ o.matrix_world
for vi in bm.verts:
    a = p @ vi.co
    if (
        2.74 < a.x < 14.05
        and -18.4 < a.y < -9.91
        and a.z > -0.005
        and vi.index >= min(v.index for v in bm.faces[4092].verts)
    ):
        frac = (14.06 - a.x) / 11.45
        vi.co = p.inverted() @ Vector((a.x + frac * 10.7, a.y - frac * 2.55, a.z))
bm.to_mesh(o.data)
bm.free()
o.data.update()
# West path terminus and plane-tree understory beyond the edge of the vertical plate.
for j in range(26):
    x = -103.96 + j * 2.55
    tree(x, R(-72, -62), R(10.65, 17.44), j % 2, 0.01)
    bush(x, R(-61, -55.48), R(3.05, 5.2), R(1.99, 3.95))
for j in range(39):
    x = R(-88.7, -73.71)
    y = R(-14.2, 13.13)
    bush(x, y, R(2.09, 4.11), R(1.23, 2.99))
for j in range(27):
    x = R(-67, -63.36)
    y = R(15.22, 23.77)
    inst("shrub", x, y, R(1.7, 2.47), 0.033, 1.72)
for j in range(38):
    x = R(-64.7, -26.8)
    y = R(19.1, 33.27)
    if y < 23 or x > -36 or x < -57:
        bush(x, y, R(1.98, 4.62), R(1.14, 2.67))
for j in range(28):
    x = R(73.77, 85.64)
    y = R(-63, -8)
    tree(x, y, R(6.63, 12.37), 0)
# Dark, aged pebbles in the garden and the characteristic detached bare patches at the shaded base of the trees.
for k in [iv, "步廊 | 窄条陶砖", "横纹面砖", pl]:
    nodes(M[k])
    pb = N.get("Principled BSDF")
    base = pb.inputs[0].links[0].from_socket
    pos = node("NewGeometry", -1563, -1311).outputs["Position"]
    ao = node("AmbientOcclusion", -1102, -1664)
    ao.samples = 3
    ao.inputs["Distance"].default_value = 0.32
    q = node("VectorMath", -1312, -1170)
    q.operation = "MULTIPLY"
    q.inputs[1].default_value = (4.3, 4.3, 0.28)
    link(pos, q.inputs[0])
    c1 = mult(base, ramp(ao.outputs["AO"], "5c5852", "ffffff", -821, -1680, 0.1, 0.95), 0.5, 40, -849)
    c2 = mult(
        c1,
        ramp(noise(q.outputs[0], 0.96, -936, -1018, 5), "807567", "fffdf6", -583, -1124, 0.26, 0.7),
        0.193,
        311,
        -899,
    )
    link(c2, pb.inputs[0])
nodes(M["蓝色烤漆楼名"])
N.get("Principled BSDF").inputs["Specular IOR Level"].default_value = 0.21
for o in s.objects:
    if o.type == "LIGHT" and o.name.startswith("入口 · 天空"):
        o.data.specular_factor = 0.04
        o.visible_glossy = False
# Diffuse skylight within the three courts, keeping the sun direction from the library scene.
for x, y, w, power in [
    (-34, -1.5, 22, 2800),
    (0, -0.7, 26, 3300),
    (37, 2, 24, 2950),
    (-68.3, -10.4, 29, 6800),
    (-68.4, 32.81, 27, 5550),
    (46.1, -32, 24, 6240),
]:
    area("天井 · 天光补偿", (x, y, 15.13), power, w, (0.89, 0.938, 1.0))
# Local leaf scatters: photogrammetric canopy locations have their own falloff.
for label, u, v, rr, x, y, r in points:
    if label not in [
        "东南林地",
        "西侧灰砖道",
        "西天井树荫",
        "中庭树群",
        "东天井树群",
        "北侧停车路 · 西段",
    ]:
        continue
    for i in range(184):
        a = R(0, tau)
        rad = R(0.4, r * 1.35)
        xx = x + cos(a) * rad
        yy = y + sin(a) * rad
        litter(xx, yy, 0.034)
flush("按冠幅分布的落叶")
