assets8 = D.parent / "assets"


def getmesh(key, fil):
    with bpy.data.libraries.load(str(assets8 / (key + "_1k.blend")), link=False) as (src0, dst0):
        dst0.objects = [n for n in src0.objects if fil(n)]
    meshes = []
    for ob in dst0.objects:
        me = ob.data
        coords = np.empty((len(me.vertices), 3), "f")
        me.vertices.foreach_get("co", coords.ravel())
        p0, p1 = coords.min(0), coords.max(0)
        rel = (coords - (p0 + p1) * 0.5) / (p1 - p0)
        me.vertices.foreach_set("co", rel.ravel())
        me.update()
        meshes.append(me)
        bpy.data.objects.remove(ob, do_unlink=True)
    for im in bpy.data.images:
        if im.source == "FILE" and not im.packed_file:
            f = assets8 / Path(im.filepath).name
            if f.is_file():
                im.filepath = str(f)
                im.reload()
    return meshes


def putmesh(label, me, x, y, z, w, d, h, a, rx=0, ry=0):
    ob = bpy.data.objects.new(label, me)
    collection.objects.link(ob)
    ob.matrix_world = (
        A
        @ pose(x, y, z, a)
        @ Matrix.Rotation(rx, 4, "X")
        @ Matrix.Rotation(ry, 4, "Y")
        @ Matrix.Diagonal((w, d, h, 1))
    )
    return ob


def scalevec(v, xyz, locx=-1400, locy=0):
    op = node("VectorMath", locx, locy)
    op.operation = "MULTIPLY"
    op.inputs[1].default_value = xyz
    link(v, op.inputs[0])
    return op.outputs[0]


def intensity(v, f, x=-335, y=340):
    return scalevec(v, (f, f, f) if isinstance(f, (float, int)) else f, x, y)


def samplemap(key, coord, typ="diff", x=-950, y=230):
    file = next(assets8.glob(key + "_" + typ + "_1k.*"))
    im = next(
        (i for i in bpy.data.images if Path(i.filepath).name == file.name and i.source == "FILE"), None
    )
    if im is None:
        im = bpy.data.images.load(str(file), check_existing=True)
    if typ != "diff":
        im.colorspace_settings.name = "Non-Color"
    q = node("TexImage", x, y)
    q.image = im
    link(coord, q.inputs[0])
    return q.outputs[0]


def scanned(n, key, size, gain, power=0.003, level=0.61):
    nodes(M[n])
    ps = N.get("Principled BSDF")
    tc = node("TexCoord", -2420, 280).outputs["Object"]
    co = scalevec(tc, [1 / size] * 3, -2180, 300)
    col = samplemap(key, co, "diff", -1850, 550)
    col = intensity(col, gain, -1520, 590)
    link(col, ps.inputs[0])
    rough = samplemap(key, co, "rough", -1820, -147)
    link(rough, ps.inputs["Roughness"])
    z = samplemap(key, co, "disp", -1810, 200)
    bump(ps, z, power, level)
    return ps, tc, col


# Deliberately keep this weather change on the new part of the timeline only.
def weather():
    nodes(s.world)
    oldsky = N.get("Environment Texture")
    sky = node("TexEnvironment", -921, -700)
    sky.image = bpy.data.images.load(str(assets8 / "kloofendal_overcast_puresky_2k.hdr"))
    sky.label = "若水广场 · 阴天"
    if oldsky.inputs[0].links:
        link(oldsky.inputs[0].links[0].from_socket, sky.inputs[0])
    dest = [q.to_socket for q in oldsky.outputs[0].links]
    mx = node("MixRGB", -428, -552)
    mx.label = "花坛与林下漫射光"
    link(oldsky.outputs[0], mx.inputs[1])
    link(intensity(sky.outputs[0], 1.52, -632, -734), mx.inputs[2])
    for q in dest:
        link(mx.outputs[0], q)
    mx.inputs[0].default_value = 0.954


weather()
