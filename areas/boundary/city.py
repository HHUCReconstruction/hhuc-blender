"""Off-campus skyline. Everything here is in the same metre frame as the gates."""

import json
import math
import random
from itertools import pairwise

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.geometry import tessellate_polygon


class CityBatch:
    """One mesh per neighbourhood, with metre-scale planar UVs and a local pivot."""

    def __init__(self):
        self.v, self.f, self.mi, self.idx, self.slots = [], [], [], {}, {}

    def face(self, points, material):
        ids = []
        for p in points:
            key = tuple(p)
            if key not in self.idx:
                self.idx[key] = len(self.v)
                self.v.append(key)
            ids.append(self.idx[key])
        if len(set(ids)) < 3:
            return
        self.f.append(ids)
        self.mi.append(self.slots.setdefault(material, len(self.slots)))

    def cap(self, loop, z, material):
        v = [Vector((a, b, z)) for a, b in loop]
        for tri in tessellate_polygon([v]):
            self.face([v[i] for i in tri], material)

    def band(self, loop, bottom, top, material, lid=True):
        for a, b in zip(loop, loop[1:] + loop[:1]):
            self.face([(*a, bottom), (*b, bottom), (*b, top), (*a, top)], material)
        if lid:
            self.cap(loop, top, material)

    def block(self, x, y, z, w, d, h, m):
        a, b, c, e = x - w / 2, y - d / 2, x + w / 2, y + d / 2
        self.band([(a, b), (c, b), (c, e), (a, e)], z, z + h, m)

    def tube(self, a, b, rad, mat, sides=6):
        a, b = Vector(a), Vector(b)
        n = (b - a).normalized()
        t = n.orthogonal().normalized() * rad
        u = n.cross(t)
        ring = [
            t * math.cos(i * math.tau / sides) + u * math.sin(i * math.tau / sides)
            for i in range(sides)
        ]
        for p, q in zip(ring, ring[1:] + ring[:1]):
            self.face([a + p, a + q, b + q, b + p], mat)

    def finish(self, name, collection, source, frame):
        m = bpy.data.meshes.new(name)
        coords = np.asarray(self.v)
        pivot = (coords.max(axis=0) + coords.min(axis=0)) / 2
        for n in self.slots:
            m.materials.append(bpy.data.materials[n])
        m.from_pydata((coords - pivot).tolist(), [], self.f)
        m.polygons.foreach_set("material_index", np.asarray(self.mi, dtype=np.int32))
        m.update()
        uv = m.uv_layers.new(name="UVMap")
        normals = np.empty((len(self.f), 3), np.float32)
        m.polygons.foreach_get("normal", normals.ravel())
        axes = np.array([[1, 2], [0, 2], [0, 1]])[np.abs(normals).argmax(1)]
        indices = np.empty(len(m.loops), np.int32)
        m.loops.foreach_get("vertex_index", indices)
        tex = np.take_along_axis(
            coords[indices], np.repeat(axes, [len(f) for f in self.f], axis=0), axis=1
        )
        uv.data.foreach_set("uv", tex.astype(np.float32).ravel())
        ob = bpy.data.objects.new(name, m)
        collection.objects.link(ob)
        ob.matrix_world = frame @ Matrix.Translation(Vector(pivot))
        ob["map_source"] = source
        return ob.name


def city_circle(x, y, r, n, offset=0):
    return [
        (
            x + r * math.cos(i * math.tau / n + offset),
            y + r * math.sin(i * math.tau / n + offset),
        )
        for i in range(n)
    ]


def city_inset(loop, factor):
    x, y = np.mean(loop, axis=0)
    return [(x + (a - x) * factor, y + (b - y) * factor) for a, b in loop]


def city_buildings(mesh, loop, h, key, landmark=False, start=-0.28):
    """Extrude the surveyed outline, with a low-cost facade for distant blocks."""
    rng = random.Random(key)
    a, b = np.min(loop, axis=0)
    c, d = np.max(loop, axis=0)
    x, y = (a + c) / 2, (b + d) / 2
    w, l = c - a, d - b
    near = -540 < x < 650 and -310 < y < 476
    teal = "文体馆 · 蓝灰直立锁边板"
    silver = "厚德 · 浅蓝氟碳板"
    trim = "西门 · 银灰铝板"
    dark = "卓越外墙 · 两翼竖向深灰压边"
    wall = rng.choice(
        ["公寓 · 浅驼粉刷", "文体馆内 · 米白吊片", "窗内 · 顶棚", "窗内 · 米色布帘"]
    )
    if landmark:
        wall = silver
    if near and -120 < y < -70:
        wall = "窗内 · 顶棚"
    if -310 < y < -140 and -280 < x < 340:
        wall = rng.choice(["窗内 · 米色布帘", "公寓 · 浅驼粉刷"])
    floors = max(1, round((h - max(start, 0)) / (3.75 if landmark else 3.1)))
    step = (h - start) / floors
    glass = (
        "宿舍门房 · 浅蓝彩钢" if landmark else rng.choice([teal, dark, "东区 · 板缝"])
    )
    residential = -310 < y < -126 and -545 < x < 330 and 48 < h <= 80 and not landmark
    if residential:
        wall = "公寓 · 浅驼粉刷" if x < -260 else "窗内 · 米色布帘"
    mesh.band(loop, start, h, wall)
    if residential:
        # Pale top storeys and paired stair enclosures visible above the
        # south wall in the 2023 flights. Keep the wings on the actual slab.
        pale = "窗内 · 顶棚"
        for t in (0.24, 0.76):
            k = a + w * t
            mesh.block(k, y, h, 5.1, 5.7, 3.55, pale)
            mesh.block(k, y, h + 3.55, 5.46, 6.1, 0.19, trim)
            for sign in (-1, 1):
                mesh.block(k, y + sign * 2.87, h + 0.75, 2.5, 0.12, 1.6, dark)
        mesh.block(x, y, h, 3.7, 3.3, 1.32, trim)
    # Thin facade panels, never a second coplanar wall. Break the long slab
    # elevations with opaque stair bays, sill bands and occasional lit windows.
    for p, q in zip(loop, loop[1:] + loop[:1]):
        dx, dy = q[0] - p[0], q[1] - p[1]
        length = math.hypot(dx, dy)
        if length < 2.05:
            continue
        ux, uy = dx / length, dy / length

        def panel(u, v, z, k, t, mat, p=p, ux=ux, uy=uy):
            x1, y1 = p[0] + ux * u + uy * t, p[1] + uy * u - ux * t
            x2, y2 = p[0] + ux * v + uy * t, p[1] + uy * v - ux * t
            mesh.face([(x1, y1, z), (x2, y2, z), (x2, y2, k), (x1, y1, k)], mat)

        if residential and length > 6:
            panel(0, length, h - 3 * step, h, 0.205, pale)
            panel(0, length, h - 3 * step - 0.22, h - 3 * step, 0.210, trim)
            bays = max(2, round(length / 3.42))
            for i in range(bays):
                u, v = length * i / bays, length * (i + 1) / bays
                for j in range(3):
                    z = h - (j + 1) * step
                    panel(u + 0.42, v - 0.42, z + 0.74, z + step - 0.53, 0.25, glass)
                if i % 4 == 1:
                    panel(u + 0.16, v - 0.16, step, h - 3 * step, 0.24, dark)
                    for j in range(1, floors - 3):
                        z = start + j * step
                        panel(u + 0.10, v - 0.10, z, z + 0.46, 0.32, wall)
                if i % 3 == 0:
                    panel(u + 0.02, u + 0.32, step, h, 0.36, pale if x < -260 else trim)
        if landmark or (near and length > 7.8):
            n = max(1, round(length / (3.2 if landmark else 3.6)))
            for i in range(n):
                u, v = length * i / n, length * (i + 1) / n
                if landmark:
                    panel(
                        u + 0.04,
                        v - 0.04,
                        start + 0.25,
                        h - 0.27,
                        0.07,
                        teal if i % 4 == 0 else glass,
                    )
                    panel(u - 0.05, u + 0.05, start, h, 0.16, silver)
                elif i % 5 != 3 or n < 6:
                    panel(
                        u + 0.34,
                        v - 0.34,
                        start + 0.55,
                        h - 0.42,
                        0.083,
                        glass if i % 3 else dark,
                    )
                    if n >= 5:
                        panel(
                            (u + v) / 2 - 0.05,
                            (u + v) / 2 + 0.05,
                            start + 0.5,
                            h - 0.44,
                            0.128,
                            trim,
                        )
                if n >= 3 and rng.random() < 0.57:
                    k = rng.randrange(floors)
                    panel(
                        u + 0.45,
                        v - 0.45,
                        start + (k + 0.33) * step,
                        start + (k + 0.72) * step,
                        0.121,
                        "图书馆 · 夜间发光边缘 2" if i % 5 != 3 else wall,
                    )
            for f in range(floors + 1):
                v = start + f * step
                panel(
                    0.01,
                    length - 0.01,
                    max(start, v - step * 0.18),
                    min(h, v + step * (0.07 if landmark else 0.32)),
                    0.145,
                    trim if landmark else wall,
                )
                if landmark or (length > 15 and h > 25):
                    panel(
                        0.01,
                        length - 0.01,
                        v - 0.09,
                        v + 0.035,
                        0.163,
                        silver if landmark else trim,
                    )
        else:
            for i in range(floors):
                z = start + i * step
                panel(
                    0.56, length - 0.56, z + step * 0.30, z + step * 0.78, 0.08, glass
                )
            for j in range(1, int(length / 3)):
                panel(j * 3 - 0.35, j * 3 + 0.35, start, h, 0.11, wall)
    # Pitch residential roofs along the actual long axis, even on rotated streets.
    if len(loop) == 4 and h <= 19 and max(w, l) < 97 and not landmark:
        p, q, r, t = loop
        if math.dist(p, q) < math.dist(q, r):
            p, q, r, t = q, r, t, p
        z = h + min(2.45, math.dist(q, r) * 0.18)
        roof = rng.choice(["南附楼 · 红瓦漆", "西园小屋 · 褐红瓦", "西门 · 银灰铝板"])
        s1 = (*np.mean([p, t], axis=0), z)
        s2 = (*np.mean([q, r], axis=0), z)
        mesh.face([(*p, h), (*q, h), s2, s1], roof)
        mesh.face([(*r, h), (*t, h), s1, s2], roof)
        mesh.face([(*q, h), (*r, h), s2], wall)
        mesh.face([(*t, h), (*p, h), s1], wall)
    elif (h > 23 or landmark) and not residential:
        mesh.band(loop, h, h + 0.39, trim, False)
        if len(loop) <= 6 and min(w, l) > 9:
            mesh.block(
                x,
                y,
                h,
                min(12, w * 0.42),
                min(8, l * 0.35),
                2.3 if h > 36 else 1.25,
                trim,
            )
            if h > 36:
                mesh.block(
                    x, y, h + 2.3, min(13, w * 0.43), min(9, l * 0.36), 0.21, silver
                )


def city_media(collection, plan, finish):
    """Fluted curtain wall, stepped crown, tubular spire and the low-rise complex."""
    sites = plan["media"]
    x, y = np.mean(sites["563529050"], axis=0)
    silver = "厚德 · 浅蓝氟碳板"
    steel = "西门 · 银灰铝板"
    shadow = "卓越外墙 · 两翼竖向深灰压边"
    blue = "文体馆 · 蓝灰直立锁边板"
    ice = "宿舍门房 · 浅蓝彩钢"
    gold = "英才内装 · 奖杯镀金"
    warm = "图书馆 · 夜间发光边缘 2"
    cool = "馆外 | 檐口蓝白灯带"
    plaza = CityBatch()
    for key, height in [
        (563529055, 16.8),
        (563529051, 28.2),
        (563529053, 21),
        (563529054, 21),
        (983748671, 81),
        (983748672, 81),
    ]:
        city_buildings(
            plaza,
            sites[str(key)],
            height,
            key,
            True,
            20.95 if key > 900000000 else -0.15,
        )
    hall = sites["563529052"]
    plaza.band(hall, -0.16, 5.2, shadow)
    for i in range(12):
        z = 5.2 + i * 1.65
        r = city_inset(hall, 1 + 0.045 * math.sin(i * 0.26))
        plaza.band(r, z, z + 1.65, gold, False)
        plaza.band(city_inset(r, 1.005), z + 1.49, z + 1.65, steel, False)
    plaza.band(hall, 25, 25.6, gold)
    plaza.band(city_inset(hall, 0.87), 25.6, 26.25, steel)
    for key in ["983748671", "983748672"]:
        poly = sites[key]
        plaza.band(city_inset(poly, 0.91), 81.01, 83.3, blue)
        plaza.band(city_inset(poly, 0.94), 83.3, 83.65, silver)
    # Paved grounds terminate inside the road reserve.
    plaza.block(-539, -450, -0.36, 153, 223, 0.388, "西园 · 砂面石凳")
    finish(plaza, "传媒中心 · 金色大厅、裙房和双办公楼")
    tower = CityBatch()

    def disk(r, z, k, m, n=64):
        tower.band(city_circle(x, y, r, n), z, k, m)

    disk(25.84, -0.24, 9.15, shadow)
    disk(26.42, 8.86, 9.47, silver)
    disk(25.94, 9.47, 10.28, steel)
    for i in range(44):
        u = math.tau * i / 44
        tower.tube(
            (x + 25.9 * math.cos(u), y + 25.9 * math.sin(u), 0.04),
            (x + 25.9 * math.cos(u), y + 25.9 * math.sin(u), 8.88),
            0.205,
            silver,
        )
    # Each rank has its own dark reveal. Outer tubes end at several levels.
    # The arcs are clipped at the backbone to avoid drawing buried wall area.
    for rank, (count, radius, r, base, back, low, tops) in enumerate(
        [
            (16, 21.96, 4.04, 10.28, 22.8, 205, (208, 215, 226, 215)),
            (14, 17.52, 3.72, 204.9, 18.4, 224, (225, 234, 239, 230, 237, 233, 229)),
            (12, 13.20, 3.38, 223.9, 14.5, 236, (237, 244.8, 249, 244.8)),
            (10, 9.52, 2.92, 235.9, 10.4, 248, (249.4, 255.2)),
            (8, 6.16, 2.30, 247.9, 7.0, 259, (259.5, 263.0)),
        ]
    ):
        disk(back, base, low, shadow, 64)
        for i in range(count):
            angle = math.tau * (i + rank * 0.37) / count
            top = tops[i % len(tops)]

            def point(j, z, offset=0, angle=angle, radius=radius, r=r):
                u = angle + (j / 10 - 0.5) * math.pi
                return (
                    x + radius * math.cos(angle) + (r + offset) * math.cos(u),
                    y + radius * math.sin(angle) + (r + offset) * math.sin(u),
                    z,
                )

            def strip(j, z, k, m, e=0):
                tower.face(
                    [
                        point(j, z, e),
                        point(j + 1, z, e),
                        point(j + 1, k, e),
                        point(j, k, e),
                    ],
                    m,
                )

            levels = math.ceil((top - base) / 4.16)
            for j in range(10):
                mat = silver if j in (4, 5) else ice if 1 < j < 8 else blue
                strip(j, base, top, mat)
                # Glass laid in front of the opaque internal spandrel.
                strip(j, base + 0.08, top - 0.12, "窗玻璃 | 2", 0.048)
                for f in range(1, levels):
                    z = base + f * 4.16
                    if z > top - 0.46:
                        break
                    strip(j, z - 0.31, z + 0.04, steel if f % 4 else shadow, 0.079)
                    strip(j, z + 0.04, z + 0.113, silver, 0.084)
                    if (f * 19 + j * 3 + i * 31) % 97 == 0:
                        strip(j, z - 0.87, z - 0.32, warm, 0.08)
                strip(j, top - 0.34, top, silver, 0.14)
                strip(j, top - 0.44, top - 0.35, cool, 0.12)
                if j % 2 == 0:
                    tower.tube(
                        point(j, base, 0.12), point(j, top, 0.12), 0.051, silver, 5
                    )
            tower.face([point(j, top, 0.14) for j in range(11)], steel)
            tower.face(
                [point(10, base), point(0, base), point(0, top), point(10, top)], shadow
            )
            if rank == 0:
                a = angle + math.pi / count
                post = (x + 23.37 * math.cos(a), y + 23.37 * math.sin(a))
                tower.tube((*post, base), (*post, low), 0.14, steel)
    finish(tower, "传媒中心 · 主塔弧面玻璃与分级塔冠")
    tower = CityBatch()
    disk(5.77, 257.9, 269.8, blue, 32)
    disk(4.61, 269.8, 277.7, ice, 32)
    for z, r in [
        (261, 6.05),
        (264.7, 5.94),
        (269.5, 5.97),
        (273.7, 4.88),
        (277.5, 4.97),
    ]:
        disk(r, z, z + 0.55, steel, 32)
        disk(r + 0.04, z + 0.55, z + 0.72, silver, 32)
    for i in range(20):
        a = math.tau * i / 20
        pt = (x + 5.77 * math.cos(a), y + 5.77 * math.sin(a))
        tower.tube((*pt, 259), (*pt, 269.67), 0.07, silver)
    # The mast is an open braced structure below the narrow antenna tip.
    for level in range(12):
        z = 278.22 + level * 3.0
        r = 1.98 - 0.096 * level
        foot = city_circle(x, y, r, 4, 0.34)
        neck = city_circle(x, y, r - 0.096, 4, 0.34)
        for j in range(4):
            tower.tube((*foot[j], z), (*neck[j], z + 3), 0.139, steel)
            tower.tube((*foot[j - 1], z), (*foot[j], z), 0.081, silver)
            tower.tube((*foot[j - 1], z), (*neck[j], z + 3), 0.067, steel)
            tower.tube((*foot[j], z), (*neck[j - 1], z + 3), 0.067, steel)
    for j in range(6):
        disk(
            0.86 - j * 0.079,
            314.22 + 2.52 * j,
            314.22 + 2.52 * (j + 1),
            "南附楼 · 红瓦漆" if j % 2 == 0 else silver,
            12,
        )
    disk(0.178, 329.34, 332.73, steel, 10)
    disk(0.232, 332.73, 333, warm, 10)
    finish(tower, "传媒中心 · 桅杆、交叉支撑与天线")


def city_trees(mesh, points, seed):
    # Small silhouettes along arterials only. No instancing or changes to the
    # campus vegetation library. Root exclusions are baked into the plan.
    rng = random.Random(seed)
    for x, y in points:
        h = rng.uniform(6.0, 9.1)
        mesh.tube((x, y, -0.18), (x, y, h * 0.57), 0.145, "滨水 · 纵裂老树皮", 6)
        foliage = rng.choice(["细梢 07", "细梢 03", "棕榈叶4", "棕榈叶1"])
        rot = rng.random() * 6.28
        for k in range(6 if -350 < x < 530 and -185 < y < 350 else 1):
            a = rot + k * 2.41
            cx = x + (1.25 * math.cos(a) if k else 0)
            cy = y + (1.25 * math.sin(a) if k else 0)
            r = h * rng.uniform(0.25, 0.36) * (1 if not k else 0.65)
            z = h * (rng.uniform(0.59, 0.84) if k else 0.77)
            rings = []
            for j, (rad, dz) in enumerate(
                [(0.57, -0.84), (1, -0.14), (0.77, 0.58), (0.25, 0.88)]
            ):
                loop = city_circle(cx, cy, r * rad, 7, rot + j * 0.39)
                rings.append(
                    [
                        (
                            p + rng.uniform(-0.16, 0.16),
                            q + rng.uniform(-0.16, 0.16),
                            z + r * dz + rng.uniform(-0.17, 0.17),
                        )
                        for p, q in loop
                    ]
                )
            for u, v in pairwise(rings):
                for j in range(7):
                    mesh.face([u[j - 1], u[j], v[j], v[j - 1]], foliage)
            mesh.face(rings[-1], foliage)
            mesh.face(rings[0][::-1], foliage)


def build_city(path, frame):
    plan = json.loads(path.read_text("utf8"))
    collection = bpy.data.collections.new("215 | 校外街区与常州现代传媒中心")
    bpy.context.scene.collection.children.link(collection)
    labels = []

    def finish(mesh, label):
        labels.append(mesh.finish("校外 · " + label, collection, plan["source"], frame))

    streets = CityBatch()
    for key, z, mat in [
        ("road", 0.060, "路面 | 沥青"),
        ("sidewalk", 0.093, "人行道 | 灰色联锁砖"),
        ("water", 0.014, "西园 · 旧青绿石"),
        ("yards", 0.004, "西园 · 砂面石凳"),
    ]:
        for p in plan[key]:
            streets.face([(*v, z) for v in p], mat)
    streets.face(
        [
            (-9600, -9600, -0.148),
            (9600, -9600, -0.148),
            (9600, 9600, -0.148),
            (-9600, 9600, -0.148),
        ],
        "草地 | 冷季草",
    )
    for x, y, u, v in plan["markings"]:
        dx, dy = (u - x) * 0.021, (v - y) * 0.021
        streets.face(
            [
                (x + dy, y - dx, 0.074),
                (u + dy, v - dx, 0.074),
                (u - dy, v + dx, 0.074),
                (x - dy, y + dx, 0.074),
            ],
            "标线",
        )
    finish(streets, "主次道路、沿街铺装与河道")
    zones = [
        ("西北片区", -1100, 0, 279, 777),
        ("东北片区", 0, 1100, 279, 777),
        ("惠山路以西", -1100, -255, -120, 279),
        ("晋陵北路以东", 452, 1100, -120, 279),
        ("南墙外住宅", -255, 452, -120, 279),
        ("太湖路北侧西段", -1100, 0, -316, -120),
        ("太湖路北侧东段", 0, 1100, -316, -120),
        ("太湖路以南西段", -1100, 0, -850, -316),
        ("太湖路以南东段", 0, 1100, -850, -316),
    ]
    count = 0
    for title, a, b, c, d in zones:
        mesh = CityBatch()
        for key, h, loop in plan["buildings"]:
            x, y = np.mean(loop, axis=0)
            if a <= x < b and c <= y < d:
                city_buildings(mesh, loop, h, key)
                count += 1
        assert mesh.f, title
        finish(mesh, title)
    assert count == len(plan["buildings"])
    for i in range(4):
        trees = CityBatch()
        points = [
            (x, y) for x, y in plan["trees"] if int(x >= 0) + 2 * int(y >= 0) == i
        ]
        city_trees(trees, points, 2030 + i)
        finish(trees, ("西南", "东南", "西北", "东北")[i] + "街道树列")
    city_media(collection, plan, finish)
    print("CITY", len(labels), "meshes", count, "neighbourhood outlines", flush=True)
    return labels
