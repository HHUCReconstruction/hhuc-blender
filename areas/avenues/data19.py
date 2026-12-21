random.seed(192831)


def cy(x):
    return 63 - (x - 159) * 0.0165


east = {
    -1: [
        184.6,
        190.4,
        196.45,
        202.8,
        208.7,
        214.5,
        220.9,
        227.1,
        233.3,
        239.6,
        245.85,
        252.15,
        258.2,
        264.23,
        270.6,
        276.4,
        282.8,
        288.88,
        295.05,
        311.7,
        318.3,
        324.83,
        331.42,
        337.86,
        344.15,
        371.83,
        378.25,
        384.73,
        391.4,
        398.46,
        405.3,
        411.92,
    ],
    1: [
        184.85,
        190.1,
        195.23,
        201.7,
        209.9,
        215.93,
        226.65,
        232.48,
        238.8,
        245.3,
        251,
        257.75,
        263.76,
        270.12,
        276.35,
        282.6,
        288.93,
        295.38,
        313.45,
        320.3,
        327.42,
        334.05,
        340.59,
        347.75,
        354.28,
        361.04,
        367.6,
        374.4,
        381.2,
        388.0,
        395.37,
        402.37,
        409.9,
    ],
}
west = {
    -1: [
        -220.24,
        -214.13,
        -207.83,
        -201.74,
        -169.2,
        -162.56,
        -155.8,
        -149.33,
        -134.2,
        -128.04,
        -121.28,
        -114.9,
        -108.26,
        -101.88,
        -95.29,
        -88.33,
        -81.75,
        -75.12,
        -63.9,
        -56.22,
        -48.02,
        -40.42,
        -32.3,
    ],
    1: [
        -220.38,
        -213.97,
        -207.79,
        -201.31,
        -190.19,
        -183.62,
        -177.04,
        -170.5,
        -164.16,
        -157.44,
        -151.18,
        -133.07,
        -126.68,
        -120.51,
        -114.09,
        -107.12,
        -100.51,
        -93.95,
        -87.29,
        -80.26,
        -73.65,
        -66.61,
        -60.21,
        -53.62,
        -46.6,
    ],
}
oldtrees = json.loads(rd(D / "proof/survey.json"))
for nm, men, co, x, y, z, *_ in oldtrees:
    clear = False
    if 177.35 < x < 417:
        if abs(y - cy(x)) < 9.74 and nm.startswith(
            (
                "shrub_02",
                "绿篱 · 修剪灌木",
                "tree_small_02",
                "jacaranda_tree",
                "工训 · 林带树冠",
                "工训 · 场边疏枝树",
                "东区 · 乔木",
                "林带 · 补冠",
                "组团 · 灌木",
                "地被 · 鸢尾状叶丛",
                "水园 · 乔木",
                "广场 · 修剪球木",
                "广场 · 球冠",
            )
        ):
            clear = True
    if -225.5 < x < -25:
        if (
            53.7 < y < 57.4
            and -206 < x < -148
            and nm.startswith(("林带 · 补冠", "西门 · 文体馆广场西侧疏冠"))
        ):
            clear = True
        if nm == "为学 · jacaranda.025":
            clear = True
        if 56.9 < y < 77.3 and (
            nm.startswith(
                (
                    "林带 · 补冠",
                    "北区 · 行道树",
                    "西园 · 同株复冠",
                    "西园 · 常绿阔叶",
                    "西园 · 阔叶冠层",
                    "为学 · tree_small",
                    "西门 · 体育场与文体馆树列",
                )
            )
            or "北侧停车路 · 西段" in nm
        ):
            clear = True
        if -140 < x < -43 and 76.4 < y < 79.9 and nm.startswith("图书馆树群 · "):
            clear = True
    if clear:
        remove18(nm)
print("Replaced", len(changed), flush=True)
trees = []
for side, row in east.items():
    for k, x in enumerate(row):
        y = cy(x) + side * (7.48 + R(-0.19, 0.23))
        angle = (pi if side > 0 else 0) + R(-0.24, 0.24)
        if x < 250:
            q = R(1.02, 1.13)
        elif x < 297:
            q = R(0.91, 1.08)
        elif x < 346:
            q = R(0.78, 0.94)
        elif x < 372:
            q = R(0.66, 0.81)
        else:
            q = R(0.74, 0.91)
        typ = (k * 5 + (1 if side == 1 else 3) + k // 8) % 9
        trees.append(
            ("E", side, x, y, 0.174, typ, R(0.85, 1.06) * q, q, R(0.92, 1.08) * (0.85 + q * 0.15), angle)
        )
for side, row in west.items():
    for k, x in enumerate(row):
        y = (58.83 if side < 0 else 75.77) + R(-0.08, 0.08)
        big = -136 < x < -72 and side < 0
        q = R(0.93, 1.08) if big else R(0.74, 0.995)
        typ = 9 + (k * 5 + int(side > 0) + k // 8) % 6
        trees.append(
            (
                "W",
                side,
                x,
                y,
                0.231 if side < 0 else 0.196,
                typ,
                q * R(0.87, 1.07),
                q,
                R(0.95, 1.087) if big else R(0.78, 0.966),
                R(-pi, pi),
            )
        )
(D / "proof/trees.json").write_text(json.dumps(trees, ensure_ascii=False, indent=1), "utf8")
print("Avenue positions", len(trees), flush=True)
