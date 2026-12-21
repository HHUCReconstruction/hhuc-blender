# All 21 reliefs are real curve objects, with holes, a rounded metal edge, and individual origins.
def metalGlyph(label, contours, world, scale, zcenter, xcenter, dist, thickness, bev, material, source):
    pts = np.concatenate(contours)
    u, v = (pts.min(axis=0) + pts.max(axis=0)) * 0.5
    cu = bpy.data.curves.new(label, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.resolution_u = 2
    cu.extrude = thickness
    cu.bevel_resolution = 3
    cu.bevel_depth = bev
    for path in contours:
        if len(path) < 3:
            continue
        sp = cu.splines.new("POLY")
        sp.points.add(len(path) - 1)
        sp.use_cyclic_u = True
        for i, (x, y) in enumerate(path):
            sp.points[i].co = ((x - u) * scale, (v - y) * scale, 0, 1)
    cu.materials.append(M[material])
    b = bpy.data.objects.new(label, cu)
    collection.objects.link(b)
    b.matrix_world = (
        world @ pose(xcenter + u * scale, -dist, zcenter - v * scale) @ Matrix.Rotation(pi / 2, 4, "X")
    )
    b["字形来源"] = source
    return b


def bronze(label, c1, c2, met):
    p = mat(label, c1, 0.257, met)
    v = node("TexCoord", -1270, -140).outputs["Object"]
    var = noise(v, 6.5, -1020, 177, 3)
    link(ramp(var, c1, c2, -618, 240, 0.27, 0.73), p.inputs[0])
    p.inputs["Coat Weight"].default_value = 0.18
    p.inputs["Coat Roughness"].default_value = 0.23
    fine = noise(v, 108, -908, -234, 3)
    bump(p, fine, 0.00026, 0.23)


bronze("原迹 | 金色铜字", "a5722a", "e7bb63", 0.79)
bronze("原迹 | 古铜馆名", "785022", "c09550", 0.78)
group("13 | 馆名 · 近照描摹")
titleChars = json.loads((D / "refs" / "title.json").read_text(encoding="utf8"))
letterScale = 0.00545
titleOrigin = (0.46 - 505.5 * letterScale, 4.037 + 204 * letterScale)
for ix, (key, paths) in enumerate(titleChars.items()):
    metalGlyph(
        "馆名 %02d · " % (ix + 1) + key,
        paths,
        G,
        letterScale,
        titleOrigin[1],
        titleOrigin[0],
        0.029,
        0.014,
        0.0038,
        "原迹 | 古铜馆名",
        "馆名近照 · 透视校正后逐笔描摹",
    )
mottoScale = 0.00647
mottoOrigin = (7.69 - 196 * mottoScale, 8.989 + 100 * mottoScale)
mottoChars = json.loads((D / "refs" / "inscribed.json").read_text(encoding="utf8"))
group("14 | 校训 · 墨稿原迹与落款")
for ix, (key, paths) in enumerate(mottoChars.items()):
    label = (
        "校训 %02d · " % (ix + 1) + key[0]
        if ix < 16
        else ("落款 01 · 严" if ix == 16 else "落款 02 · 恺")
    )
    metalGlyph(
        label,
        paths,
        WALL,
        mottoScale,
        mottoOrigin[1],
        mottoOrigin[0],
        0.022,
        0.011,
        0.00215 if ix < 16 else 0.0013,
        "原迹 | 金色铜字",
        "用户提供的横版墨稿 · 原字轮廓，位置按实拍墙面校准",
    )
T = pose()
