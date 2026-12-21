T = W
ob17 = s.objects["北区 · 外围校道与北排球场参照"]
xf = vertex17(ob17)
bm = bmesh.new()
bm.from_mesh(ob17.data)
victims = set()
for v0 in bm.verts:
    x, y, z = xf @ v0.co
    if min(abs(z - 1.619), abs(z - 2.39)) > 0.0007:
        continue
    if (
        min(abs(abs(x - u) - 5.472) for u in [-125.871, -112.064, -98.092]) < 0.002
        and min(abs(abs(y - t) - 0.0135) for t in [195.296, 216.361]) < 0.001
    ):
        victims.add(v0)
assert len(victims) == 48, len(victims)
bmesh.ops.delete(bm, geom=list(victims), context="VERTS")
bm.to_mesh(ob17.data)
bm.free()
ob17.data.update()
changed.append(ob17.name)
for x in [-125.871, -112.064, -98.092]:
    for y in [195.296, 216.361]:
        for i in range(110):
            box(x - 5.45 + i * 0.10, y, 1.421, 0.005, 0.006, 0.982, burn)
        for j in range(11):
            box(x, y, 1.421 + j * 0.096, 10.938, 0.006, 0.005, burn)
        box(x, y, 1.412, 10.938, 0.014, 0.039, metal)
        for sg in [-1, 1]:
            for j in range(10):
                cyl(x + sg * 5.051, y, 2.403 + j * 0.079, 0.011, 0.079, white if j % 2 else roof17, 6)
meta17("排球场 · 六面透空球网与标志杆", srcB17, 0.0003)
T = W
