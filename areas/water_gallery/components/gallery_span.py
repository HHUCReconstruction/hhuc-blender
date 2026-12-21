xs = np.linspace(-37.79, 2.312, 6)
ys = [149.91, 157.639, 165.317]


def truss(a, b):
    n = 8

    def pt(t, l):
        return tuple(Vector(a).lerp(Vector(b), t) + vv(0, 0, 0.461 * sin(pi * t) - l * 0.454))

    for i in range(n):
        for j in [0, 1]:
            rod(pt(i / n, j), pt((i + 1) / n, j), 0.048 if not j else 0.037, metal, 7)
        rod(pt(i / n, i % 2), pt((i + 1) / n, 1 - i % 2), 0.027, metal, 6)
    for u in [0.25, 0.75]:
        x, y, z = pt(u, 1)
        cyl(x, y, z - 0.31, 0.018, 0.308, alu, 8)
        rod((x, y, z - 0.428), (x, y, z - 0.296), 0.174, alu, 12, 0.037)
        cyl(x, y, z - 0.448, 0.11, 0.024, lamp10, 10)
