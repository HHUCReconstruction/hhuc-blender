group("77 | 若水广场 · 校道、投光灯与铺砖")
T = A
# A single continuous mapping through the junction. Restore the original road shader away from the junction.
anchor = bpy.data.objects.new("校道材质 · 花坛西侧坐标", None)
collection.objects.link(anchor)
anchor.matrix_world = A
anchor.empty_display_size = 0.19
nodes(M[road])
ps = N.get("Principled BSDF")
raw = N.get("Texture Coordinate")
for node0 in N:
    if node0.type == "TEX_COORD":
        node0.object = anchor
coord = next(
    z for z in N if z.type == "TEX_COORD" and z.outputs["Object"].links and z.location.x < -2200
).outputs["Object"]
# Continuously fade into the prior surface using its world coordinates, including its original asphalt grain.
geo = node("NewGeometry", -2344, -984).outputs["Position"]
oldco = scalevec(geo, (1 / 4.63,) * 3, -2060, -964)
origcol = samplemap("asphalt_06", oldco, "diff", -1788, -1006)
oldg = noise(geo, 0.47, -1761, -1508, 5)
origcol = mult(
    mult(origcol, "b8bcc3", 1, -1454, -811),
    ramp(oldg, "79736b", "fffef3", -1306, -1526),
    0.47,
    -911,
    -851,
)
delta = node("VectorMath", -2110, -1994)
delta.operation = "DISTANCE"
link(coord, delta.inputs[0])
delta.inputs[1].default_value = (0, -6, 0)
rr = node("MapRange", -1421, -2023)
rr.inputs["From Min"].default_value = 12.78
rr.inputs["From Max"].default_value = 25.446
link(delta.outputs[1], rr.inputs[0])
mx = node("MixRGB", -163, 913)
link(rr.outputs[0], mx.inputs[0])
link(ps.inputs[0].links[0].from_socket, mx.inputs[1])
link(origcol, mx.inputs[2])
link(mx.outputs[0], ps.inputs[0])
for objn in [
    "校道与楼群外缘",
    "路口 · 停车线、树池与石材侧石",
    "林带 · 路口树池和停车标线",
    "为学正门 · 四级折角台阶",
    "沥青与路缘 · 铸铁检修井",
]:
    ob = s.objects[objn]
    for ms0 in ob.material_slots:
        if ms0.material and ms0.material.name == "路面 | 沥青":
            ms0.link = "OBJECT"
            ms0.material = M[road]
            if ob.name not in changed:
                changed.append(ob.name)
# Fixed four-lamp pole and whitening at the tree base in the panorama.
blue = "路牌 · 湖蓝漆"
shade(blue, "173879", "2d69b6", 0.436, 19, 0.00074, 0.287)
T = A @ pose(7.291, 1.719, 0, -0.565)
cyl(0, 0, 0.0, 0.034, 1.792, blue, 18)
cyl(0, 0, 0.026, 0.056, 0.223, blue, 18)
box(0, -0.014, 1.554, 0.857, 0.052, 0.331, blue)
box(0, -0.044, 1.569, 0.822, 0.011, 0.298, "白漆")
box(0, 0.019, 1.569, 0.822, 0.011, 0.298, "白漆")
sign = "路牌 · 26 号全景实拍局部"
ps0 = mat(sign, "babbb8", 0.61)
tx = node("TexImage", -521, 247)
tx.image = bpy.data.images.load(str(D / "refs/front.jpg"), check_existing=True)
link(tx.outputs[0], ps0.inputs[0])
ps0.inputs["Specular IOR Level"].default_value = 0.257
uv = tuple((x / 1890.0, 1 - y / 778.0) for x, y in [(1252, 283), (1343, 286), (1344, 255), (1253, 251)])
build(
    [
        (-0.405, -0.0503, 1.574),
        (0.405, -0.0503, 1.574),
        (0.405, -0.0503, 1.861),
        (-0.405, -0.0503, 1.861),
    ],
    [(0, 1, 2, 3)],
    sign,
    uv,
)
for x in [-0.327, 0.327]:
    for z in [1.601, 1.837]:
        rod((x, -0.053, z), (x, -0.064, z), 0.007, steel, 8)
flush("花坛南端 · 蓝杆路牌与实拍牌面", 0.004)
T = A
# Refine a local family of roadside trunks and low branches without changing shared campus materials.
for ob in [
    o
    for o in s.objects
    if o.name.startswith(("投光灯旁 · 行道树", "花砖路 · 行道树", "树冠 144 · 东侧校道"))
]:
    for ms0 in ob.material_slots:
        if not ms0.material:
            continue
        srcmat = ms0.material
        mm = srcmat.copy()
        ms0.link = "OBJECT"
        ms0.material = mm
        nodes(mm)
        for b in list(N):
            if b.type != "BSDF_PRINCIPLED" or not b.inputs[0].is_linked:
                continue
            color0 = b.inputs[0].links[0].from_socket
            if "lea" in srcmat.name.lower() or "叶" in srcmat.name:
                link(intensity(color0, (1.12, 1.63, 1.124), -131, 681), b.inputs[0])
                continue
            z = node("SeparateXYZ", -1181, 721)
            link(node("NewGeometry", -1541, 728).outputs["Position"], z.inputs[0])
            a = ramp(z.outputs[2], "ffffff", "000000", -772, 722, 0.958, 0.992)
            m = node("MixRGB", -351, 758)
            link(a, m.inputs[0])
            link(color0, m.inputs[1])
            link(intensity(color0, (4.38, 4.85, 5.17), -761, 1156), m.inputs[2])
            link(m.outputs[0], b.inputs[0])
# Plane tree canopy, side-lit compound clusters above the floodlights.
pal0 = pal
pal = many(
    "树冠 · 浅绿透光叶", "1a4017 306022 427524 497e22 639237 749d28 618c2d 365c1a 244f1d 346c22", 0.71
)
for nm in pal:
    nodes(M[nm])
    bs = N.get("Principled BSDF")
    tr = node("BsdfTranslucent", 80, 499)
    tr.inputs[0].default_value = M[nm].diffuse_color
    mix = node("MixShader", 447, 467)
    mix.inputs[0].default_value = 0.28
    link(bs.outputs[0], mix.inputs[1])
    link(tr.outputs[0], mix.inputs[2])
    link(mix.outputs[0], N.get("Material Output").inputs[0])
leaves = []
tones = []
limb = s.objects["投光灯旁 · 行道树"]
trunkmesh = limb.data
stems = {int(vi) for face in trunkmesh.polygons if face.material_index in (0, 2) for vi in face.vertices}
cent = np.array([local @ limb.matrix_world @ trunkmesh.vertices[k].co for k in stems])
twigmat = "行道树 · 老枝"
shade(twigmat, "32281e", "706052", 0.871, 19, 0.009)


def rootpt(x, y, z):
    goals = np.array([x, y, z])
    ds = np.sum((cent - goals) ** 2, axis=1)
    return vv(*cent[ds.argmin()])


for u, v, w in [(-7.684, 1.04, 4.316), (-7.489, 1.051, 5.323), (-7.889, 0.696, 6.41)]:
    root = rootpt(u, v, w - 0.923)
    for j in range(24):
        a = R(-pi, pi)
        r = R(0.65, 1.911)
        ht = R(-0.44, 0.69)
        o0 = rootpt(u + 0.61 * r * cos(a), v + 0.61 * r * sin(a), w - 0.83 + ht * 0.318)
        elbow = vv(u + 0.61 * r * cos(a), v + 0.61 * r * sin(a), w - 0.46 + 0.5 * ht)
        end = vv(u + r * cos(a), v + r * sin(a), w + ht)
        rod(o0, elbow, 0.018, twigmat, 8, 0.011)
        rod(elbow, end, 0.011, twigmat, 6, 0.004)
        for j1 in range(11):
            end0 = end + vv(R(-0.522, 0.522), R(-0.475, 0.475), R(-0.433, 0.446))
            rod(end.lerp(elbow, 0.164), end0, 0.005, bark, 4, 0.001)
            n0 = 36
            pt = rng.normal(0, [0.161, 0.153, 0.116], (n0, 3))
            leaves.append(pt + np.array(end0))
            tones.append(
                np.clip(
                    np.round(2.6 + 1.13 * np.sin(a * 6) + pt[:, 2] * 6.62 + rng.normal(0.2, 1.719, n0)),
                    0,
                    9,
                )
            )
flush("花坛北 · 悬枝与分叉")
pts = np.vstack(leaves)
count = len(pts)
leafmesh(
    "投光灯旁 · 低垂分枝新叶",
    pts,
    np.concatenate(tones),
    rng.uniform(0.024, 0.061, count),
    rng.uniform(0, tau, count),
    rng.uniform(-1.24, 0.84, count),
    rng.uniform(-0.672, 0.681, count),
    0.761,
)
area("投光灯旁 · 林冠散射光", (-10.2, -2.638, 6.872), 271, 5.15, (0.941, 0.992, 1), (-7.647, 1.2, 4.592))
pal = pal0
# Natural edge litter across the bed and near the drain grilles.
dry = many("梧桐落叶 · 夏季", "555531 726835 8b6739 624923 af8742 a98742 626b19 8e9846 826534 977e56")
arr = []
for i in range(763):
    x = R(-5.441, 5.441)
    y = R(0.14, 2.278)
    arr.append((x, y, lip(y) - 0.032 + R(0, 0.003)))
for i in range(312):
    x = R(-14.5, 14.5)
    y = -0.25 - random.expovariate(5.84)
    arr.append((x, y, -0.059))
for i in range(998):
    x = R(-12.1, 12.3)
    v = choice([-1, 1])
    y = path_y(x) + v * (path_w(x) * 0.5 + R(-0.172, 0.176))
    arr.append(
        (x, y, (path_z(x, y) if abs(y - path_y(x)) < 0.5 * path_w(x) else terrain_z(x, y)) + 0.009)
    )
pal = dry
n = len(arr)
leafmesh(
    "近景 · 散落的叶片与枯梗",
    np.asarray(arr),
    rng.integers(0, len(pal), n),
    rng.uniform(0.006, 0.029, n),
    rng.uniform(-pi, pi, n),
    rng.uniform(-0.179, 0.21, n),
    rng.uniform(-0.37, 0.386, n),
)
pal = pal0
T = A
