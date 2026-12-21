# The lattice and all its footings are constructed in the coordinates of the seven-storey roof.
group("12 | 屋顶 · 塔架及天线")
towerSystem = pose(-5.25, 27.65, 0, wingAngle + pi / 2)
roofZ = 19.63 + 0.17 + 0.065
T = towerSystem @ pose(3.79, 1.52, roofZ)
mastBase = T.copy()
mat("镀锌扁钢", "7b8489", 0.42, 0.62)
mat("陶瓷天线罩", "d8d9d3", 0.42, 0.13)
iron = "镀锌扁钢"
# Four independent plinths sit on the waterproof finish. A bolted plate supports each leg.
for a in [-1, 1]:
    for b in [-1, 1]:
        x = a * 0.735
        y = b * 0.735
        box(x, y, 0, 0.48, 0.48, 0.185, "石材 | 青灰")
        box(x, y, 0.185, 0.398, 0.398, 0.027, iron)
        box(x, y, 0.212, 0.235, 0.235, 0.022, dark)
        for i in (-1, 1):
            for j in (-1, 1):
                cyl(x + i * 0.151, y + j * 0.151, 0.212, 0.021, 0.047, steel, 6)
flush("塔架 | 四座混凝土墩及锚板", 0.004)


def corner(a, b, t):
    return (a * (0.735 - 0.087 * t), b * (0.735 - 0.087 * t), 0.234 + t * 0.852)


for a in (-1, 1):
    for b in (-1, 1):
        rod(corner(a, b, 0), corner(a, b, 5), 0.047, iron, 10, 0.029)
for k in range(6):
    for i in (-1, 1):
        for flip in (True, False):

            def jt(ss, t):
                return corner(ss, i, t) if flip else corner(i, ss, t)

            rod(jt(-1, k), jt(1, k), 0.024, iron, 8)
            if k < 5:
                for a in (-1, 1):
                    rod(jt(a, k), jt(-a, k + 1), 0.0175, iron, 8)
for i in (-1, 1):
    rod(corner(i, -1, 5), corner(-i, 1, 5), 0.022, iron)
cyl(0, 0, 4.492, 0.157, 0.071, iron, 12)
cyl(0, 0, 4.563, 0.028, 1.03, steel, 10)
cyl(0, 0, 5.593, 0.013, 0.33, steel, 8)
flush("塔架 | 四面交叉桁架与避雷针")
for a in (-1, 1):
    for j in (0, 1):
        z = 0.55 + j * 1.66
        x = a * (1.049 - 0.126 * j)
        for h in (0.23, 1.10):
            t = (z + h - 0.234) / 0.852
            for b in [-1, 1]:
                rod(corner(a, b, t), (x - a * 0.092, 0.0, z + h), 0.022, iron, 8)
        cyl(x - a * 0.092, 0.0, z + 0.14, 0.037, 1.054, iron, 10)
        box(x, 0, z, 0.158, 0.282, 1.33, "陶瓷天线罩")
        for l in (0.055, 1.256):
            box(x, 0, z + l, 0.168, 0.288, 0.012, steel)
flush("塔架 | 天线罩与抱箍", 0.012)
T = pose()
