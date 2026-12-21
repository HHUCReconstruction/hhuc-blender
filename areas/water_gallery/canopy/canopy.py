group("182 | 水文化长廊 · 双排膜峰和屋面设备")
T = W
T = W @ pose(-17.443, 175.753, 0, pi)
for j in range(10):
    xx = -18.121 + 4.027 * j
    for z in [1.274, 4.776]:
        window17(xx, 0.0, z, 2.587, 1.298, 3, alu, False, 0.742)
T = W
for xx in np.arange(-37.43, 2.6, 4.027):
    box(xx, 175.795, 0.071, 0.257, 0.286, 7.634, off17)
box(-17.398, 175.836, 7.529, 40.725, 0.309, 0.218, off17)
flush("长廊 · 后楼北侧双排高窗与檐下分格", 0.003)
srcC = "用户提供的水塔后侧截图、《HHUC》及《小破河海》航拍、21 号全景"

component("water_gallery/gallery_span")
canvas17 = make17("长廊 · 乳白膜面接缝", "bdb5a0", "f2e9d9", 13, 0.73, 0.0003)


def pt17(xa, xb, ya, yb, u, v):
    # Rectangular edges are supported by existing steel arches. Curved gore seams are continuous to the cap ring.
    r = min(1.414214, sqrt(u * u + v * v))
    w = max(abs(u), abs(v), 0.00001)
    rise = 0.454 * (2 - u * u - v * v) + 3.481 * max(0, 1 - r * 0.889) ** 2.091 * (1 - w**8)
    return (xa + (xb - xa) * (0.5 + 0.5 * u), ya + (yb - ya) * (0.5 + 0.5 * v), 7.584 + rise)


def canopy(x1, x2, y1, y2):
    def p(u, v):
        return pt17(x1, x2, y1, y2, u, v)

    a = (x1 + x2) * 0.5
    b = (y1 + y2) * 0.5
    mm = Mesh13()
    nn = 48
    mm.fill(
        [p(x / nn * 2 - 1, y / nn * 2 - 1) for y in range(nn + 1) for x in range(nn + 1)],
        [
            (j, j + 1, j + 2 + nn, j + 1 + nn)
            for y in range(nn)
            for x in range(nn)
            for j in [x + y * (nn + 1)]
        ],
        cloth,
    )
    o = finish14(mm, "长廊 · 独立张拉膜峰", True, W)
    o["影像依据"] = srcC
    for u, v in [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, 0), (0, 1), (1, 0), (0, -1)]:
        for j in range(24):
            t = j / 24
            h = (j + 1) / 24
            rod(p(u * t, v * t), p(u * h, v * h), 0.013 if u * v else 0.009, canvas17, 6)
        if u * v:
            rod((a, b, 8.269), (p(u, v)[0], p(u, v)[1], 7.289), 0.032, metal, 8)
            rod((a, b, 8.38), p(0.397 * u, 0.397 * v), 0.029, alu, 8)
    cyl(a, b, 8.245, 0.063, 3.764, metal, 14)
    cyl(a, b, 11.819, 0.222, 0.127, canvas17, 24)
    cyl(a, b, 11.946, 0.169, 0.082, gm, 24)
    cyl(a, b, 12.024, 0.079, 0.069, dark17, 12)
    for k in [-1, 1]:
        rod((a + 0.221 * k, b, 11.775), (a + 0.099 * k, b, 11.973), 0.018, gm, 8)


component("water_gallery/gallery_ribs")
meta17("长廊 · 弧桁架、尖顶压盘、八道拼缝与檐下吊灯", srcC, 0.001)
# Take just the previous closed cuboid and blue roof out of the combined rear block.
obc = s.objects["长廊 · 后排高窗与排水管"]
cf = vertex17(obc)
bm = bmesh.new()
bm.from_mesh(obc.data)
discard = set()
for f in bm.faces:
    vs = [cf @ v.co for v in f.verts]
    if min(v.z for v in vs) > 9.8 and all(-32.78 < v.x < -26.84 and 169.03 < v.y < 176 for v in vs):
        discard.update(f.verts)
for v in list(discard):
    for e in v.link_edges:
        discard.add(e.other_vert(v))
assert 14 <= len(discard) <= 32, len(discard)
bmesh.ops.delete(bm, geom=list(discard), context="VERTS")
bm.to_mesh(obc.data)
bm.free()
obc.data.update()
changed.append(obc.name)
T = W @ pose(-29.72, 172.455, 8.131, pi)
for i in range(4):
    box(-1.817 + 1.21 * i, 0, 0.018, 0.263, 4.69, 0.331, cement17)
box(0, 0, 0.342, 4.948, 4.53, 2.814, slate)
for j in range(4):
    T = W @ pose(-29.72, 172.455, 8.131, j * pi / 2) @ pose(0, -(2.271 if j % 2 == 0 else 2.478))
    num = 5 if j % 2 == 0 else 4
    pitch0 = 4.916 / 5 if j % 2 == 0 else 4.453 / 4
    for k in range(num):
        for l in range(3):
            x = (k - (num - 1) * 0.5) * pitch0
            z = 0.399 + l * 0.891
            w = pitch0 - 0.027
            box(x, -0.043, z, w, 0.089, 0.867, gm)
            frame(x, -0.091, z + 0.015, w - 0.018, 0.841, 0.039, 0.039, alu)
            for n in range(18):
                a = n * tau / 18
                b = (n + 1) * tau / 18
                for r1, r2, y1, y2 in [
                    (0.387, 0.344, -0.092, -0.132),
                    (0.344, 0.233, -0.132, -0.186),
                    (0.233, 0.003, -0.186, -0.21),
                ]:
                    build(
                        [
                            (x + r * cos(t), y, z + 0.436 + r * sin(t))
                            for r, y, t in [(r1, y1, a), (r1, y1, b), (r2, y2, b), (r2, y2, a)]
                        ],
                        [(0, 1, 2, 3)],
                        gm,
                    )
T = W @ pose(-29.72, 172.455, 8.131)
for k in [-1, 1]:
    for l in [-1, 1]:
        box(k * 2.716, l * 2.482, 0.014, 0.111, 0.111, 3.68, alu)
    thick((-2.936, k * 2.496, 3.47), (2.936, k * 2.496, 3.47), 0.083, 0.129, steel)
    T = W @ pose(-29.72, 172.455 + 1.423 * k, 11.93) @ Matrix.Rotation(-0.157 * k, 4, "X")
    track17(0, 0, 0, 6.064, 2.904, sheet17)
    T = W @ pose(-29.72, 172.455, 8.131)
for x in [-2.681, -2.28]:
    cyl(x, -2.742, 0.039, 0.044, 3.271, gm)
for zz in np.arange(0.17, 3.25, 0.269):
    rod((-2.681, -2.742, zz), (-2.28, -2.742, zz), 0.025, gm)
for x in [2.763, 3.139]:
    rod((x, -0.228, 0.522), (x, -0.228, 1.698), 0.071, alu)
    rod((x, -0.228, 0.522), (x + 5.211, -0.228, 0.522), 0.071, alu)
meta17("长廊 · 蓝色双坡小棚、不锈钢拼装水箱和爬梯", srcC, 0.002)
T = W
