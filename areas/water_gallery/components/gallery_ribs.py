edges = set()
for j, (xa, xb) in enumerate(zip(xs, xs[1:])):
    for k in range(2):
        ya = ys[k]
        yb = ys[k + 1]
        if not k and j < 3:
            ya = 153.182
        canopy(xa, xb, ya, yb)
        for edge in [
            ((xa, ya), (xb, ya)),
            ((xa, yb), (xb, yb)),
            ((xa, ya), (xa, yb)),
            ((xb, ya), (xb, yb)),
        ]:
            edges.add(edge)
for a, b in sorted(edges):
    truss((*a, 7.522), (*b, 7.522))
for j, x in enumerate(xs):
    for y in [153.181 if j < 3 else 149.926, 165.311]:
        cyl(x, y, 0.089, 0.119, 7.633, metal)
        cyl(x, y, 0.093, 0.219, 0.222, curb)
        cyl(x, y, 6.997, 0.155, 0.389, alu)
        for k in [-1, 1]:
            rod((x, y, 6.376), (x + k * 0.886, y, 7.431), 0.044, metal)
for x in [xs[0], xs[-1]]:
    cyl(x, ys[1], 0.079, 0.114, 7.547, metal)
