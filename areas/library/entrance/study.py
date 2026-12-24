# 河海大学 · 常州校区新北 / 图书馆、若水广场实景样板
# Blender 5.3 / horizontal dimensions in metres / unpitched survey camera z = 1.65 m
import bpy, os, json, math, random, sys, glob
import numpy as np
from math import *
from mathutils import Vector, Matrix
from pathlib import Path

D = Path(__file__).parent
A = D.parent / "assets"
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.name = "新北 | 图书馆 · 若水广场"
s.unit_settings.system = "METRIC"
s.unit_settings.length_unit = "METERS"
random.seed(531)
R = random.uniform
choice = random.choice
component("materials")
tile("瓷砖 | 象牙白釉", "d5d2c8", "ebe7dc", "777471", 0.049, 0.154, 0.0034)
tile("瓷砖 | 背阴面", "c3bfb8", "e1dcd1", "938e87", 0.072, 0.139, 0.0022)
tile("瓷砖 | 横贴", "e8e2d1", "d1d0c7", "787672", 0.147, 0.071, 0.0031)
tile("灰板 | 切缝", "a69f94", "bcbbb3", "656561", 0.85, 0.48, 0.005)
grain("台阶 | 火烧花岗岩", "938275", "d2c6b0", 0.73, 48, 0.0026)
grain("石材 | 青灰", "777977", "b5b4a9", 0.62, 27)
grain("石材 | 浅灰", "a9a99e", "d6d1c6", 0.65, 66)
grain("勒脚 | 旧水泥", "696961", "9a968d", 0.78, 3)
grain("檐底 | 灰泥", "bdb8ad", "e5e1d3", 0.84, 8)
grain("屋顶 | 卷材", "464946", "76746e", 0.82, 2)
grain("绿地 | 裸土", "413629", "807157", 0.89, 8)
grain("缝隙", "36332f", "5e5247", 0.9, 63)
for q in range(8):
    a = choice(["916059", "925f54", "9a685e", "915e50", "9d6c5b", "8b6057", "995d4c", "845d53"])
    grain("广场砖" + str(q), a, choice(["ce9b87", "bc8876", "ca907d", "c69080"]), 0.73, 36, 0.0023)
for n, c, r, mt in [
    ("铝窗", "6f706b", 0.35, 0.68),
    ("拉丝不锈钢", "a0a4a0", 0.27, 0.8),
    ("深灰包边", "494842", 0.49, 0.47),
    ("黑色密封胶", "181b1c", 0.81, 0),
    ("暗部", "181918", 0.88, 0),
    ("细框", "c6c3b7", 0.37, 0.43),
    ("题字 | 铜", "9e8968", 0.26, 0.81),
    ("金色题词", "ab9069", 0.32, 0.61),
    ("显示屏", "212221", 0.47, 0.19),
    ("画面红", "ae141c", 0.48, 0.15),
    ("土陶", "885a40", 0.78, 0),
    ("旗帜", "c32024", 0.68, 0),
    ("星", "ffcc3b", 0.57, 0.22),
    ("灯罩", "d9ccb0", 0.41, 0),
    ("路灯", "5e6866", 0.46, 0.46),
    ("白漆", "d7d4c9", 0.42, 0.12),
    ("锈铁", "634a39", 0.57, 0.52),
    ("树干", "594636", 0.9, 0),
    ("标线", "d9ccad", 0.87, 0),
]:
    mat(n, c, r, mt)
for i, c in enumerate(["20282c", "343d40", "444742", "283438", "384348", "252927"]):
    p = mat("玻璃" + str(i), c, R(0.095, 0.22), 0.32)
    p.inputs["IOR"].default_value = 1.52
    p.inputs["Coat Weight"].default_value = 0.36
    p.inputs["Coat Roughness"].default_value = 0.09
pbr("路面 | 沥青", "asphalt_06", "5d5b59", 4.63, "b8bcc3", 0.84)
pbr("铺地 | 刷面", "concrete_pavement_02", "a7a09a", 3.2, "f5e6d4", 0.83)
pbr("草地 | 冷季草", "leafy_grass", "73773d", 3.7, "a8d693", 0.85)
# Geometry batches, chisel-scale edge rounding on the foreground.
component("geometry")
P = pose(89.5, -71.3, 0, atan2(0.844, 0.536))
G = pose(0, 13.78, 0, -0.123)


T = pose()


# Detailed opening: frame, gasket, sash, glass, sill and occasional projecting AC unit.
def window(x, y, z, w, h, count=3, grille=False, ac=False):
    box(x, y - 0.018, z - 0.04, w + 0.071, 0.055, h + 0.058, "暗部")
    frame(x, y - 0.095, z - 0.08, w + 0.134, h + 0.136, 0.054, 0.131, side)
    box(x, y - 0.122, z - 0.092, w + 0.166, 0.167, 0.043, "石材 | 浅灰")
    frame(x, y - 0.092, z, w, h, 0.056, 0.056, "铝窗")
    for j in range(count):
        xx = x + w * ((j + 0.5) / count - 0.5)
        box(
            xx,
            y - 0.07,
            z + 0.047,
            w / count - 0.05,
            0.024,
            h - 0.094,
            "玻璃" + str(choice([0, 0, 1, 2, 3, 5])),
        )
        box(xx, y - 0.119, z + h * 0.72, w / count, 0.04, 0.044, "铝窗")
        if j > 0:
            box(xx - w / count / 2, y - 0.119, z, 0.053, 0.05, h, "铝窗")
    if grille:
        for j in range(round(w / 0.094)):
            rod(
                (x - w / 2 + 0.055 + j * 0.094, y - 0.196, z),
                (x - w / 2 + 0.055 + j * 0.094, y - 0.196, z + h),
                0.0105,
                dark,
                6,
            )
        for j in [0.06, 0.36, 0.66, 0.96]:
            box(x, y - 0.196, z + h * j, w, 0.025, 0.022, dark)
    if ac:
        box(x + 0.16, y - 0.34, z - 0.61, 0.84, 0.41, 0.56, "细框")
        for j in range(9):
            box(x - 0.13, y - 0.554, z - 0.527 + j * 0.047, 0.154, 0.01, 0.014, "铝窗")
        rod((x + 0.27, y - 0.552, z - 0.328), (x + 0.27, y - 0.589, z - 0.328), 0.212, "铝窗", 20)
        for j in range(11):
            box(x + 0.27, y - 0.59, z - 0.517 + j * 0.038, 0.33, 0.017, 0.011, "细框")
        rod((x + 0.58, y - 0.375, z - 0.39), (x + 0.71, y - 0.054, z + 0.53), 0.022, "细框")


def wing(n, x, y, ang, w, d, h, levels, nb, kind="normal"):
    global T
    saved = T
    T = T @ pose(x, y, 0, ang)
    box(w / 2, d / 2, 0, w, d, h, horizontal if kind in ("west", "tower", "right") else wall)
    box(w / 2, d / 2, h, w + 0.14, d + 0.14, 0.17, "石材 | 浅灰")
    box(w / 2, d / 2, h + 0.17, w - 0.26, d - 0.26, 0.065, "屋顶 | 卷材")
    box(w / 2, 0, h - 0.09, w, 0.22, 0.11, "勒脚 | 旧水泥")
    box(w / 2, 0, 0.02, w, 0.15, 0.49, "勒脚 | 旧水泥")
    for yside, L, off, a in [(0, w, 0, 0), (d, w, w, pi), (0, d, w, pi / 2), (d, d, 0, -pi / 2)]:
        if kind == "tower" and a != 0:
            continue
        if kind == "west" and a == pi / 2:
            continue
        if kind == "right" and a == -pi / 2:
            continue
        T = saved @ pose(x, y, 0, ang) @ pose(off, yside, 0, a)
        count = nb if a in [0, pi] else max(1, round(d / 4.5))
        pitch = (L - 1.34) / count
        fh = (h - 0.45) / levels
        for i in range(levels):
            for j in range(count):
                xx = 0.67 + (j + 0.5) * pitch
                window(
                    xx,
                    0,
                    0.92 + i * fh,
                    pitch * (0.74 if kind == "west" else 0.85),
                    fh * 0.46,
                    3 if pitch < 4 else 4,
                    i == 0 and j % 2 == 1,
                    kind == "west" and (i, j) in [(3, 9), (2, 7), (3, 6), (2, 3), (3, 1)] and a == 0,
                )
        if kind in ["east", "right"]:
            for i in range(1, levels):
                box(L / 2, -0.058, i * fh + 0.07, L, 0.19, 0.2, "石材 | 浅灰")
        for j in range(1, count, 4):
            cyl(0.64 + j * pitch, -0.089, 0.35, 0.052, h - 0.44, "铝窗", 10)
    T = saved
    flush(n, 0.012)


group("01 | 图书馆 · 退台楼翼与塔楼")
wingAngle = -0.123 - radians(36)
wing(
    "西翼 | 五层阅览室",
    -16.86 - 36.8 * cos(wingAngle),
    28.06 - 36.8 * sin(wingAngle),
    wingAngle,
    36.8,
    13.2,
    16.48,
    5,
    10,
    "west",
)
wing("塔楼 | 主体", -5.25, 27.65, wingAngle + pi / 2, 6.76, 10.6, 19.63, 7, 2, "tower")
wing("东翼 | 四层阅览室", -0.633, 32.59, wingAngle, 12.27, 12.15, 13.39, 4, 3, "right")
wing("附楼 | 东侧", 11.55, 23.03, wingAngle + pi / 2, 11.8, 9.5, 10.21, 3, 3, "east")
poly(
    [(-7.73, 26.5), (-6.41, 26.38), (-5.24, 27.4), (-9.32, 37.08), (-15.61, 38.3), (-16.41, 36.9)],
    0,
    22.42,
    horizontal,
)
cyl(-6.47, 27.6, 0, 1.345, 22.47, horizontal, 64)
cyl(-6.47, 27.6, 22.47, 1.391, 0.129, "石材 | 浅灰", 64)
box(-5.214, 26.98, 6.4, 0.137, 0.126, 15.41, "暗部")
for x in [-5.28, -5.38]:
    cyl(x, 26.815, 6.4, 0.05, 15.45, "暗部")
flush("弧面交通核 · 竖向收边", 0.009)
run_part("roof")

# Front elevation in local coordinates derived from the horizontal rectification of panorama 25.
group("02 | 图书馆 · 悬挑门廊与陶砖墙")
G = pose(0, 13.78, 0, -0.123)
T = G
group("02 | 图书馆 · 悬挑门廊与陶砖墙")
# Preserve the measured face and the lettering datum. The atrium starts behind the eave.
box(-2.85, 0.13, 2.59, 16.71, 0.26, 2.88, wall)
box(-2.85, 0.001, 5.462, 16.78, 0.179, 0.057, "石材 | 青灰")
box(-2.85, 0.14, 5.47, 16.7, 0.21, 0.052, "屋顶 | 卷材")
for x in [-11.195, 5.494]:
    box(x, -0.014, 2.59, 0.043, 0.041, 2.93, "勒脚 | 旧水泥")
box(-2.87, 1.94, 2.577, 16.64, 3.84, 0.024, "檐底 | 灰泥")
box(-8.35, 1.96, 0, 5.65, 2.22, 2.64, side)
box(-5.08, 3.10, 0, 1.07, 0.25, 2.64, side)
box(-8.09, -0.193, 3.24, 3.67, 0.37, 1.69, "细框")
box(-8.09, -0.392, 3.292, 3.57, 0.04, 1.584, "显示屏")
for x in [-10.21, -5.98]:
    box(x, -0.059, 3.71, 0.21, 0.139, 0.53, "暗部")
for i in range(7):
    box(-8.09, -0.417, 3.38 + i * 0.219, 3.53, 0.007, 0.004, "深灰包边")
# return wall and original grilles
box(-10.696, -0.09, 0.015, 10.87, 2.16, 2.89, horizontal)
box(-10.696, -1.19, 0.08, 10.87, 0.07, 0.265, "勒脚 | 旧水泥")
for j in range(4):
    window(-13.97 + 2.278 * j, -1.18, 0.923, 1.13, 1.12, 2, True)
flush("低窗墙 · 铁栅四组及信息屏", 0.009)
# recessed door wall, partial glass reflections and stainless pulls
box(-0.05, 3.18, 2.556, 9.4, 0.16, 0.07, "铝窗")
for j in range(9):
    x = -3.97 + 1.015 * j
    box(x, 3.125, 0.608, 0.991, 0.068, 1.952, "玻璃" + str([0, 2, 5, 3, 0, 1, 2, 0, 5][j]))
    frame(x, 3.065, 0.596, 1.018, 2.015, 0.044, 0.073, "铝窗")
    box(x, 3.019, 2.224, 1.017, 0.052, 0.047, "细框")
    box(x, 3.017, 0.606, 1.014, 0.069, 0.202, "拉丝不锈钢")
    if j in [2, 3, 4, 5]:
        for l in [1.1, 1.66]:
            rod((x + 0.404, 3.011, l), (x + 0.404, 2.928, l), 0.012, steel)
        rod((x + 0.404, 2.924, 1.05), (x + 0.404, 2.924, 1.706), 0.017, steel)
for x in [-4.51, 4.32]:
    box(x, 2.06, 0.35, 0.53, 2.32, 2.31, side)

for j in range(12):
    box(-4.16 + j * 0.728, 1.576, 2.551, 0.02, 3.11, 0.023, "勒脚 | 旧水泥")
for x in [-3.92, -2, 0, 2, 3.92]:
    cyl(x, 1.058, 2.51, 0.11, 0.049, "灯罩")
# Main portal, stainless trim, narrow horizontal safety markings, building number plates
mat("蓝色防撞条", "156399", 0.42, 0.1)
for x in [-2.83, 0.82]:
    box(x, 2.826, 0.596, 0.192, 0.344, 2.012, steel)
box(-1.001, 2.827, 2.36, 3.81, 0.342, 0.217, steel)
for i in range(4):
    x = -2.325 + 0.891 * i
    box(x, 2.897, 0.61, 0.882, 0.071, 1.786, "玻璃5")
    frame(x, 2.834, 0.613, 0.886, 1.772, 0.035, 0.065, "铝窗")
    box(x, 2.788, 1.375, 0.871, 0.016, 0.091, "蓝色防撞条")
    for j in range(6):
        box(x - 0.348 + j * 0.122, 2.776, 1.403, 0.036, 0.009, 0.018, "细框")
    # Door pulls are built with the clamps in surface.py.
flush("下沉式入口 · 玻璃门与金属拉手", 0.006)
T = pose()
# rounded end wall and the university motto
pa = (3.36, 21.91)
pb = (15.41, 18.05)
angle = atan2(pb[1] - pa[1], pb[0] - pa[0])
lenw = dist(pa, pb)
H = 10.61
T = pose(*pa, 0, angle)
box(lenw / 2, 2.45, 0, lenw, 4.9, H, wall)
box(lenw / 2, 0.022, H, lenw, 0.19, 0.084, "石材 | 青灰")
cyl(lenw, 0.9, 0, 0.9, H, wall, 64)
cyl(lenw, 0.9, H, 0.934, 0.088, "石材 | 青灰", 64)
box(lenw + 0.418, 2.9, 0, 0.958, 4.1, H, wall)
WALL = T.copy()
rod((lenw + 0.1, 0.63, H), (lenw + 0.69, 0.12, H + 0.43), 0.034, steel)
box(lenw + 0.722, 0.078, H + 0.37, 0.17, 0.26, 0.126, "白漆")
flush("题词墙 · 圆角收边及监控支架", 0.01)
# connect the recessed doorway to the return
T = G
poly([(4.53, 1.86), (6, 1.76), (6, 3.25), (4.53, 3.25)], 0, 4.01, wall)

flush("入口素墙及转角", 0.01)
group("03 | 门前广场 · 花岗岩台阶")
# Terrace; treads made of actual slabs with staggered joints
for j in range(4):
    dy = 0.334 * j
    z = j * 0.15
    p = [
        (-9.71 + dy, 1.76),
        (-9.21 + dy, -1.44 + dy),
        (-5.36 + dy, -3.58 + dy),
        (5.92 - dy, -3.58 + dy),
        (8.37 - dy, -0.81 + dy),
        (8.57 - dy, 2.35),
        (7.73, 4.04),
        (-9.72, 4.04),
    ]
    poly(p, z, 0.145, stone)
    for l in range(5):
        a = p[l]
        bb = p[l + 1]
        length = dist(a, bb)
        nr = round(length / 1.084)
        for k in range(nr):
            t = k / nr
            u = (k + 1) / nr
            xx = a[0] * (1 - t) + bb[0] * t
            yy = a[1] * (1 - t) + bb[1] * t
            rod((xx, yy, z + 0.008), (xx, yy, z + 0.145), 0.005, "缝隙", 5)
            rod(
                (xx, yy, z + 0.136),
                (a[0] * (1 - u) + bb[0] * u, a[1] * (1 - u) + bb[1] * u, z + 0.136),
                0.008,
                "石材 | 浅灰",
                6,
            )
for i in range(8):
    box(-0.11, -2.475 + i * 0.664, 0.595, 9.7, 0.004, 0.0015, "勒脚 | 旧水泥")
for i in range(-4, 5):
    box(i * 1.112, -0.28, 0.596, 0.003, 4.5, 0.001, "勒脚 | 旧水泥")
flush("四级斜切花岗岩台阶", 0.007)


def slope(a, b, w, t, m):
    x, y, z = a
    u, v, h = b
    length = hypot(u - x, v - y)
    dx = (v - y) / length * w / 2
    dy = -(u - x) / length * w / 2
    pts = [(x + dx, y + dy, z), (u + dx, v + dy, h), (u - dx, v - dy, h), (x - dx, y - dy, z)]
    build(
        [(xx, yy, zz - k) for k in (t, 0) for xx, yy, zz in pts],
        [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)],
        m,
    )


for k in range(36):
    box(
        -14 + (k + 0.5) * 5.55 / 36,
        -1.95,
        0,
        5.55 / 36 + 0.002,
        1.398,
        0.026 + (k + 0.5) * 0.561 / 36,
        "勒脚 | 旧水泥",
    )
slope((-14, -1.95, 0.035), (-8.45, -1.95, 0.596), 1.42, 0.055, stone)
for i in range(6):
    x = -14 + i * 1.11
    z = 0.035 + i * 0.1122
    rod((x, -2.61, z), (x, -2.61, z + 0.737), 0.024, steel, 12)
for h in [0.26, 0.53, 0.735]:
    rod((-14.02, -2.61, 0.035 + h), (-8.37, -2.61, 0.604 + h), 0.026, steel, 10)
for x in [5.28, 6.62, 7.17]:
    rod((x, 0.57, 0.59), (x, 0.57, 0.87), 0.102, "土陶", 20, 0.184)
    cyl(x, 0.57, 0.865, 0.19, 0.025, "土陶")
    cyl(x, 0.57, 0.89, 0.176, 0.007, "绿地 | 裸土")
flush("无障碍坡道 · 不锈钢栏杆", 0.004)
T = pose()
# setting out the street
group("04 | 校园路面 · 路缘与井盖")
box(0, 1.7, -0.156, 150, 98, 0.149, "路面 | 沥青")
for x, y in [(3.72, 5.31), (-8.52, 2.17), (13.61, 11.34)]:
    cyl(x, y, -0.006, 0.401, 0.011, "勒脚 | 旧水泥", 64)
    cyl(x, y, 0.005, 0.362, 0.006, "锈铁", 64)
    for rad in [0.23, 0.316, 0.344]:
        for j in range(48):
            a = j * tau / 48
            bb = (j + 1) * tau / 48
            rod(
                (x + rad * cos(a), y + rad * sin(a), 0.012),
                (x + rad * cos(bb), y + rad * sin(bb), 0.012),
                0.0045,
                dark,
                5,
            )
    for i in range(-3, 4):
        for j in range(-3, 4):
            if i * i + j * j < 12:
                box(x + i * 0.055, y + j * 0.055, 0.011, 0.028, 0.011, 0.006, dark)
for x, y, ang in [(-20, 3, 0.24), (21, 5, -0.55)]:
    T = pose(x, y, 0, ang)
    box(0, 0, 0.002, 3.3, 54, 0.092, "铺地 | 刷面")
    for i in range(-25, 25):
        box((-1.75 if x > 0 else 1.75), i, 0.001, 0.228, 0.984, 0.143, "石材 | 青灰")
T = pose()
flush("沥青与路缘 · 铸铁检修井", 0.003)
