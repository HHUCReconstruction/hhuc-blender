"""文体馆北立面。屋面保留原波形，台阶和两个入口采用同一标高基准。"""
from pathlib import Path
import json
import random

component("survey_detail")
GYM = W @ pose(-183.05, 9.8, 0, pi)
T = GYM
group("84 | 体育馆 · 文体馆主场馆与双层钢屋盖")
GY_SOURCE = "柏的航拍 · 文体馆 562 帧、转场 296 帧、正面 367 帧，全景 55 至 58"
GY_SKIN = "文体馆 · 下檐金字支座、侧面弧窗与圆窗"
GY_FRONT = "文体馆 · 玻璃门、浮雕墙、踏步与不锈钢扶栏"
GY_METAL = "文体馆 · 圆窗金属收边和楼梯石板接缝"
GY_WALL = "文体馆复核 · 暖白石面"
GY_RIB = "文体馆复核 · 浅银肋板"
GY_GREY = "文体馆复核 · 氟碳灰管"
GY_GOLD = "文体馆复核 · 弧面钛金"
GY_SILL = "文体馆复核 · 粉灰踏步"
GY_STONE = "文体馆复核 · 石槽花岗岩"
GY_GLASS = "英才 | 门厅净玻"
GY_DARK = "东区 · 灰黑铝板"
GY_ALU = "现场 · 文体馆 厚德 · 银白金属"
GY_GRID = "东区 · 板缝"
for key, a, b, rough, metallic, scale, depth in (
    (GY_WALL, "c8c5bc", "eeeae2", .65, 0, 1.6, .00041),
    (GY_RIB, "b1b4b4", "d3d4d0", .48, .36, 2.7, .00009),
    (GY_GREY, "767877", "a3a6a5", .46, .44, 3.5, .00006),
    (GY_GOLD, "daa750", "ffe69b", .255, .77, 2.0, .000022),
    (GY_SILL, "86796c", "c9bfb0", .72, 0, .67, .00096),
    (GY_STONE, "64504b", "9a7770", .41, 0, 5.6, .00064),
):
    shader = grain(key, a, b, rough, scale, depth)
    shader.inputs["Metallic"].default_value = metallic
grain("文体馆复核 · 踏步立面", "635c55", "b8aea2", .75, 1.03, .0011)
grain("文体馆复核 · 斑灰角砾", "433f3b", "9e968a", .78, 7.8, .0025)
grain("文体馆复核 · 浅色角砾", "76726b", "c1beb7", .81, 9.7, .0021)
GY_TIES = []


def gym_script():
    # Only the generated artwork was tessellated. Each inner contour has a return.
    profiles = json.loads((Path(__file__).parent / "gym_script.json").read_text("utf8"))
    sizes = ((2.63, 3.22, 15.45), (2.91, 3.65, 15.27), (2.79, 3.67, 15.32))
    for i, (points, triangles, rings) in enumerate(profiles):
        center = (i - 1) * 7.26
        width, height, base = sizes[i]
        pts = np.array(points)
        xy = (pts[:, :2] - pts[:, :2].min(0)) / np.ptp(pts[:, :2], axis=0)
        x = center + (xy[:, 0] - .5) * width
        z = base + xy[:, 1] * height
        n = len(x)
        # 106 mm return and a shallow pressed crown. Keep the back planar.
        front = list(zip(x, -8.16 - pts[:, 2] * .000043, z))
        back = [(a, -8.054, b) for a, b in zip(x, z)]
        sides = [(b, a, a+n, b+n) for ring in rings for a, b in zip(ring, ring[1:]+ring[:1])]
        build(front+back, triangles + [(c+n, b+n, a+n) for a, b, c in triangles] + sides, GY_GOLD)
        label = "文体馆 · 立体字 " + "文体馆"[i]
        ob = survey_batch(label, GY_SOURCE, replace=True)
        for face in ob.data.polygons:
            if face.index < len(triangles):
                face.use_smooth = True
        ob.data.materials.append(M["校门 · 金字包边"])
        for face in list(ob.data.polygons)[2*len(triangles):]:
            face.material_index = 1
        # Snap the support pads to actual stroke interiors, including isolated strokes.
        GY_TIES.append(np.column_stack((x-center, z, pts[:, 2])))
        ob["字面"] = "文體館"[i]
        ob["字稿"] = "实拍参照生成的正视稿，曲面、内孔及侧边均为网格"
        ob["内外轮廓数"] = len(rings)


gym_script()
# Remove the front subassemblies and the solid room behind the old lower entrance.
# Keep the longitudinal upper bays, the curved side glazing and the arena volume.
def gym_old_front(m, x, y, z, w, d, h):
    if w > 31 and y < 8:
        return True
    if y < -.27:
        return True
    if y < .2 and abs(x) < 17.76 and z > 6.2:
        return True
    return z > 13.4 and y < 1.1 and d > 3 and abs(x) <= 20.1


survey_remove(GY_SKIN, GYM, gym_old_front)
# A ventilated two-tone spandrel. The upper roof edge is 3.7 m behind the fascia.
box(0, 4.246, 13.3, 35.85, 8.41, 3.21, GY_RIB)
box(0, .246, 16.51, 35.95, .411, 3.835, "现场 · 文体馆 厚德 · 浅蓝氟碳板")
for row in range(5):
    z = 13.36 + row * .815
    box(0, -.012, z, 35.97, .128, .786, GY_WALL)
    box(0, -.088, z-.018, 35.96, .036, .049, GY_GREY)
for x in (-17.59, -10.46, -4.34, 4.34, 10.46, 17.59):
    box(x, -.127, 13.22, .51, .415, 4.315, GY_GREY)
    box(x, -.347, 13.26, .465, .036, 4.21, GY_RIB)
for x in (-11.22, 11.22):
    for a in (-1, 1):
        box(x+.248*a, -3.62, 14.766, .095, .165, 5.28, GY_GREY)
        box(x+.248*a, -3.62, 14.77, .188, .305, .168, steel)
    for i in range(6):
        z = 14.9+i*.924
        box(x, -3.62, z, .83, .42, .086, GY_ALU)
        for a in (-1, 1):
            cyl(x+.337*a, -3.737, z+.085, .031, .035, steel, 8)

# Upper and lower open triangulated space frames, including the return faces.
def gym_canopy(width, y, z, n, rows, drop, reach):
    span = width/n
    for j in range(rows):
        v = y+j*reach/rows
        t = y+(j+1)*reach/rows
        rod((-width/2, v, z), (width/2, v, z), .051, GY_GREY)
        rod((-width/2+span/2, v+.21, z-drop), (width/2-span/2, v+.21, z-drop), .047, GY_GREY)
        for i in range(n):
            x = -width/2+i*span
            b = (x+span/2, v+.21, z-drop)
            for dx in (0, span):
                rod((x+dx, v, z), b, .041, GY_GREY)
                rod((x+dx, t, z), b, .03, GY_GREY, 8)
            rod(b, (b[0], t+.21, z-drop), .039, GY_GREY, 8)
            rod((x, v, z), (x, t, z), .041, GY_GREY, 8)
            cyl(b[0], b[1], b[2]-.06, .082, .118, GY_ALU, 10)


def gym_wave(v):
    return 20.546 - 1.812*sin((v+1)*tau/60.8) + .37*cos((v-8)*tau/31.7)


gym_canopy(45.18, -4.52, gym_wave(-4.6)-.026, 15, 2, 2.95, 4.33)
gym_canopy(39.94, -8.04, 14.444, 18, 4, 1.394, 7.74)
box(0, -4.055, 14.453, 40.576, 8.448, .313, "现场 · 文体馆 文体馆 · 蓝灰直立锁边板")
box(0, -8.276, 14.296, 40.61, .135, .604, GY_GREY)
for i in range(62):
    x = (i-30.5)*.655
    box(x, -8.357, 14.306, .645, .047, .581, GY_RIB)
for j in range(115):
    x = (j-57)*.352
    box(x, -4.02, 14.763, .032, 8.347, .047, sky)
    box(x, -4.04, 14.423, .019, 8.238, .03, GY_GREY)
for x in (-8.9, -4.45, 0, 4.45, 8.9):
    cyl(x, -7.835, 12.9, .066, .185, GY_GREY)
    rod((x, -7.835, 12.685), (x, -7.835, 12.938), .199, GY_GREY, 20, .076)
    cyl(x, -7.835, 12.675, .168, .017, "灯罩", 24)
# Locate fixings on strokes, including the separate dot of 館.
for stroke, x, ties in zip(GY_TIES, (-7.26, 0, 7.26), (
    ((-.8, 16.04), (.39, 16.35), (-.36, 17.24)),
    ((-.83, 16.4), (.35, 17.17), (1.05, 17.89)),
    ((-.82, 16.88), (.37, 16.06), (.59, 18.51)))):
    for dx, z in ties:
        inside = stroke[stroke[:, 2] > 486]
        dx, z = inside[np.argmin(np.sum((inside[:, :2]-(dx, z))**2, axis=1)), :2]
        u = x+dx
        box(u, -7.944, 14.766, .053, .074, z-14.73, GY_GREY)
        box(u, -8.005, z-.03, .153, .14, .059, GY_GREY)
        rod((u, -7.933, z), (u, -6.27, 14.8), .028, GY_GREY)
        for v in (-7.94, -6.27):
            box(u, v, 14.767, .242, .326, .045, GY_GREY)
            for a in (-1, 1):
                cyl(u+.089*a, v, 14.81, .017, .021, steel, 8)
    for dx in (-.629, .629):
        box(x+dx, -8.22, 14.872, .403, .219, .06, GY_DARK)
        box(x+dx, -8.22, 14.928, .371, .177, .012, "灯罩")
        box(x+dx, -8.21, 14.757, .058, .053, .134, GY_GREY)
for i in range(9):
    rod((1.1, -.485, 14.88+i*.307), (1.75, -.485, 14.88+i*.307), .021, GY_GREY)
for x in (1.1, 1.75):
    cyl(x, -.485, 14.772, .029, 2.785, GY_GREY)
survey_batch("文体馆 · 双檐空间桁架、灯架与字脚", GY_SOURCE, .003)
