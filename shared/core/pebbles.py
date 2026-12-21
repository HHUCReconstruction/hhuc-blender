def stonesmesh(name, coords, radii, angles, mt, rr=6, sz=3, bumpiness=0.115):
    cnt = len(coords)
    geo = []
    ff = []
    for j, el in enumerate(np.linspace(-1.18, 1.18, sz)):
        for i in range(rr):
            az = (i + 0.21 * (j % 2)) * tau / rr
            geo.append((cos(az) * cos(el), sin(az) * cos(el), sin(el)))
            if j + 1 < sz:
                off = j * rr
                a = off + i
                b = off + (i + 1) % rr
                ff.append([a, b, b + rr, a + rr])
    ff.extend([list(range(rr))[::-1], list(range(rr * (sz - 1), rr * sz))])
    matind = np.repeat(np.array(mt, dtype=np.int32), len(ff))
    co = np.array(coords)
    rads = np.array(radii)
    ss = np.sin(angles)[:, None]
    cc = np.cos(angles)[:, None]
    pts = (
        rads[:, None, :]
        * np.array(geo)[None, :, :]
        * rng.uniform(1 - bumpiness, 1 + bumpiness, (cnt, len(geo), 1))
    )
    px = pts[:, :, 0].copy()
    py = pts[:, :, 1].copy()
    pts[:, :, 0] = px * cc - py * ss
    pts[:, :, 1] = px * ss + py * cc
    pts += co[:, None, :]
    me = bpy.data.meshes.new(name)
    me.vertices.add(pts.shape[0] * pts.shape[1])
    me.vertices.foreach_set("co", pts.astype("f").ravel())
    loops = (
        (np.array([i for f0 in ff for i in f0])[None, :] + len(geo) * np.arange(cnt)[:, None])
        .astype("i")
        .ravel()
    )
    me.loops.add(len(loops))
    me.loops.foreach_set("vertex_index", loops)
    num = np.tile([len(f0) for f0 in ff], cnt)
    me.polygons.add(len(num))
    me.polygons.foreach_set("loop_start", (np.cumsum(num) - num).astype("i"))
    for m in pebble_materials:
        me.materials.append(M[m])
    me.polygons.foreach_set("material_index", matind)
    me.polygons.foreach_set("use_smooth", np.ones(len(num), dtype=bool))
    me.update(calc_edges=True)
    ob = bpy.data.objects.new(name, me)
    collection.objects.link(ob)
    ob.matrix_world = T
    ob["石子数量"] = cnt
