# All positions are in metres on campus grid W. Each batch is independent of V13.
import mathutils

A = D.parent / "assets"
component("garden_paths")
for o in list(s.objects):
    if not o.users_collection:
        continue
    c0 = o.users_collection[0].name[:3].strip()
    x, y, z = inv @ o.matrix_world.translation
    if o.name.startswith("远景体量 · 住宅") and x > 400 and 115 < y < 178:
        omit14(o)
    elif (
        c0 == "83"
        and o.name.startswith(("东区 · 乔木", "林带 · 补冠"))
        and 315 < x < 427
        and 92 < y < 117
    ):
        omit14(o)
    elif (
        c0 in ("33", "34", "35")
        and o.name.startswith(("为学 · tree", "为学 · jacaranda", "树冠 ", "复冠 ·"))
        and (-114 < x < -94 and 1 < y < 47 or -94 < x < -82 and 21 < y < 49)
    ):
        omit14(o)
    elif (
        c0 == "128"
        and (o.name.startswith("宿舍 · 乔木") or o.name.startswith("组团 · 灌木"))
        and (abs(x - 238.6) < 1.93 and y < 120 or 199 < x < 301 and 70 < y < 113.8)
    ):
        omit14(o)
print("V13 placeholders / overlapping trees", len(changed), flush=True)
component("garden_materials")
gran = material14("水园 · 斧凿灰麻", "76756f", "d6d2c8", 35, 0.72, 0.004)
gran2 = material14("水园 · 风化石缝", "585956", "898781", 9)
red14 = material14("师泽亭 · 朱漆褪色", "6b251e", "b14f3d", 2.66, 0.52, 0.0009)
beam = material14("师泽亭 · 紫褐木构", "271818", "58322a", 6, 0.66, 0.0012)
latt = material14("师泽亭 · 绿漆挂落", "1f4d40", "508677", 6, 0.54, 0.0008)
roof14 = material14("师泽亭 · 红陶筒瓦", "672e25", "b7604a", 3, 0.418, 0.001)
gilt = material14("师泽亭 · 匾额描金", "be8f3e", "ffe999", 13, 0.369, 0.0008, 0.29)
goldp = M[gilt].node_tree.nodes.get("Principled BSDF")
goldp.inputs["Emission Color"].default_value = rgb("f5b957")
goldp.inputs["Emission Strength"].default_value = 0.325
plate = material14("师泽亭 · 赭色木匾", "422024", "783b32", 4, 0.513)
limestone = material14("西园 · 汉白玉旧石像", "b4b6ac", "f1f2ea", 6.8, 0.68, 0.0021)
rocks = [
    material14("水园 · 湖石 %d" % i, a, b, 4.77, 0.859, 0.012)
    for i, (a, b) in enumerate(
        [
            ("383330", "756456"),
            ("595449", "a09380"),
            ("423b32", "806b59"),
            ("413c35", "8d7760"),
            ("4b4840", "81786c"),
        ]
    )
]
verts14 = [
    living("滨水 · 柳叶 %d" % i, lo, hi, hi, 0.279, 0.643, 18)
    for i, (lo, hi) in enumerate(
        [
            ("385521", "819d44"),
            ("4c6721", "9eb847"),
            ("697b2c", "afba51"),
            ("2b4517", "628537"),
            ("4d5d22", "98a42b"),
        ]
    )
]
bark14 = material14("滨水 · 纵裂老树皮", "2d261e", "716456", 5, 0.86, 0.009)
turf14 = "醉花樱 · 草地微地形"
pathbase = "醉花樱 · 灰缝"
bricks = ["醉花樱 · 红砖 %02d" % i for i in range(7)]
greys = [
    material14("林间 · 青灰地砖 %d" % i, lo, hi, 15, 0.81)
    for i, (lo, hi) in enumerate(
        [
            ("505358", "777679"),
            ("525151", "82827e"),
            ("545652", "898781"),
            ("575653", "7c7e7f"),
            ("55565a", "878682"),
        ]
    )
]
sand14 = [
    material14("东门 · 浅石板 %d" % i, lo, hi, 31, 0.82)
    for i, (lo, hi) in enumerate([("938c7a", "cec3ac"), ("887e70", "d3c4af"), ("847f74", "c6bfb2")])
]
component("garden_mesh")
# Lawn, crests, bridge and three planting basins.
basins = [
    [
        (-136.7, 17.8),
        (-134.1, 21.9),
        (-128.3, 23.5),
        (-121.8, 23.7),
        (-116.6, 27.18),
        (-108.3, 30.34),
        (-103, 29.81),
        (-98.3, 27),
        (-97.58, 23.22),
        (-99.15, 18.77),
        (-103.31, 14.72),
        (-108.68, 12.91),
        (-113.12, 12.1),
        (-119.21, 13.03),
        (-124.17, 12.01),
        (-129.93, 12.51),
        (-134.9, 14.21),
    ],
    [
        (217.64, 88.55),
        (222.4, 93.35),
        (229.67, 95.49),
        (238.76, 95.78),
        (245.27, 96.41),
        (252.7, 95.1),
        (260.74, 90.86),
        (266.34, 91.51),
        (273.63, 95.1),
        (281.17, 94.71),
        (284.5, 91.08),
        (279.32, 86.72),
        (272.3, 85.63),
        (263.21, 87.14),
        (257.21, 84.61),
        (250.36, 81.17),
        (242.2, 80.4),
        (234.5, 83.06),
        (228.88, 85.14),
        (223.1, 84.78),
    ],
    [
        (324.21, 91.63),
        (322.66, 99.56),
        (323.67, 111.4),
        (321.86, 122.01),
        (322.72, 135.3),
        (325.91, 141.81),
        (330.44, 142.82),
        (333.67, 138.5),
        (334.65, 132.21),
        (333.76, 122.37),
        (332.19, 115.86),
        (332.4, 110.92),
        (334.84, 104.23),
        (335.43, 96.42),
        (332.47, 89.38),
        (327.92, 88.42),
    ],
]
islands = [isle14(q) for q in basins]
routes = []
pavePoints = []
SZ = W @ pose(-118.22, 3.39, 0, pi - 0.212)
SQ = W @ pose(222.06, 75.32, 0, 0.084)
group("160 | 水园 · 林下地形和园路")
for k, (x1, x2, y1, y2) in enumerate(
    [(-139.9, -70.3, -44.7, 55.4), (197.4, 301.9, 68.95, 118.94), (309.4, 441.3, 74.85, 173.99)]
):
    box((x1 + x2) / 2, (y1 + y2) / 2, -0.072, x2 - x1, y2 - y1, 0.187 + k * 0.001, turf14)
    for i in range(4):
        a, b = [((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x2, y2), (x1, y2)), ((x1, y2), (x1, y1))][
            i
        ]
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        rr = 1.37 / hypot(dx, dy)
        build(
            [
                (*a, 0.115 + k * 0.001),
                (a[0] + dy * rr, a[1] - dx * rr, -0.07),
                (b[0] + dy * rr, b[1] - dx * rr, -0.07),
                (*b, 0.115 + k * 0.001),
            ],
            [(0, 1, 2, 3)],
            turf14,
        )
flush("水园 · 林地草坡与花田地表")
