side = "瓷砖 | 背阴面"
# Near-field scale, joints and rain-water marking. All measurements in metres.
for wallmat in (wall, side, horizontal, stone, "石材 | 青灰", "石材 | 浅灰", "路面 | 沥青"):
    nodes(M[wallmat])
    p = N.get("Principled BSDF")
    orig = p.inputs[0].links[0].from_socket
    pos = node("NewGeometry", -1690, -1720).outputs["Position"]
    ao = node("AmbientOcclusion", -1100, -1600)
    ao.samples = 3
    ao.inputs["Distance"].default_value = 0.43
    contact = ramp(ao.outputs["AO"], "655f53", "ffffff", -675, -1600, 0.04, 0.95)
    c = mult(orig, contact, 0.55, 95, -732)
    if wallmat in (wall, side, horizontal):
        scales = node("VectorMath", -1428, -1826)
        scales.operation = "MULTIPLY"
        link(pos, scales.inputs[0])
        scales.inputs[1].default_value = (3.6, 3.6, 0.27)
        stains = ramp(
            noise(scales.outputs[0], 1.05, -1184, -1918, 5), "8d8174", "ffffff", -627, -1918, 0.28, 0.61
        )
        c = mult(c, stains, 0.20, 325, -726)
    if wallmat == "路面 | 沥青":
        grit = ramp(noise(pos, 73, -1200, -1932, 2), "272528", "fffcf7", -611, -1928, 0.42, 0.59)
        c = mult(c, grit, 0.42, 343, -923)
    link(c, p.inputs[0])
# Massing behind the western tree line, supports and vertical cable clips along the tower.
T = pose()
group("01 | 图书馆 · 退台楼翼与塔楼")
for k in range(12):
    box(-5.281, 26.804, 6.7 + k * 1.27, 0.196, 0.16, 0.055, steel)
flush("立管固定件与线槽", 0.002)
# Additional layers of foliage at the library steps.
T = G
group("09 | 入口竹丛、盆栽和树下地被")
for j, col in enumerate(["34411d", "46582b", "667235", "434d29", "2e431f", "587340", "787438"]):
    p = mat("竹叶 · %d" % j, col, 0.61)
    p.inputs["Subsurface Weight"].default_value = 0.035
component("sprig")
for j in range(34):
    a = Vector((R(-5.19, -4.08), R(-0.16, 0.63), 0.57))
    v = Vector((R(-0.6, 0.65), R(-0.35, 0.34), R(1.44, 3.96)))
    rod(a, a + v, 0.013, "竹叶 · 1", 7, 0.004)
    for t in range(9):
        z = a + v * R(0.36, 1)
        ang = R(0, tau)
        l = R(0.26, 0.71)
        sprig(z, z + Vector((cos(ang) * l, sin(ang) * l, R(0.035, 0.385))), R(0.73, 1.15))
for j in range(43):
    a = Vector((R(-10.8, 4.9), R(0.37, 0.83), 5.48))
    b = a + Vector((R(-0.13, 0.13), R(-0.29, 0.11), R(0.09, 0.54)))
    sprig(a, b, R(0.28, 0.62))
for x in (5.28, 6.62, 7.17):
    for j in range(8):
        a = Vector((x, 0.57, 0.88))
        b = a + Vector((R(-0.23, 0.23), R(-0.23, 0.23), R(0.13, 0.46)))
        sprig(a, b, R(0.39, 0.83))
flush("竹枝与新叶 · 屋顶野草")
# Light reflected by trees and the paved frontage in the doors
T = G
group("02 | 图书馆 · 悬挑门廊与陶砖墙")
for i in range(4):
    x = -2.325 + 0.891 * i
    for dx in [-0.349, 0.349]:
        rod((x + dx, 2.723, 1.16), (x + dx, 2.723, 1.63), 0.0135, "细框")
        for z in (1.187, 1.6):
            rod((x + dx, 2.727, z), (x + dx, 2.824, z), 0.0125, "铝窗")
    box(x, 2.801, 0.623, 0.87, 0.034, 0.065, "拉丝不锈钢")
for k in range(3):
    box(-2.35 + k * 1.343, 2.817, 2.302, 0.19, 0.067, 0.089, dark)
flush("把手与门夹", 0.004)
T = pose()
# Keep the line of sight along the west wing open. Smaller plants screen the lower horizon.
for o in list(s.objects):
    if (
        o.name.startswith(("tree_small_02", "jacaranda_tree"))
        and o.location.x < -17
        and o.location.x > -35
        and 2 < o.location.y < 28
    ):
        o.scale.z *= 0.73
        o.location.x -= 3
group("08 | 乔木 · 真实枝叶")
for side0 in [-1, 1]:
    for j in range(22):
        trees(side0 * R(31, 38), R(8, 36), R(3.25, 6.31), 0)
