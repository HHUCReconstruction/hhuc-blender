# Local W in metres. Camera L05 uses the pixel registration in register.py.
# Fine-grained membrane and coping. Its inside is darker than the white exterior upstand.
roofBlack = "馆 | 沥青防水卷材"
roofWall = "馆 | 泛水"
roofEdge = "馆 | 旧铝压边"
roofBrick = "馆 | 老屋面砖"
roofRust = "馆 | 塔楼粗砾"
grain(roofBlack, "212022", "484647", 0.76, 1.27, 0.004)
grain(roofRust, "413b37", "817367", 0.81, 7.6, 0.009)
grain(roofWall, "201f21", "44423e", 0.76, 5.2, 0.004)
grain(roofEdge, "858783", "bcb9a8", 0.41, 18, 0.0006)
tile(roofBrick, "79736c", "999185", "423e3c", 0.52, 0.52, 0.011)
_rawbuild = build


def build(points, polys, m, uv=None):
    # Align roofing modules to the building's survey axes even if its local frame is rotated.
    if m in (roofBrick, lf) and uv is None:
        for poly0 in polys:
            coord = [inv @ T @ Vector(points[ii]) for ii in poly0]
            tex = (
                [(a.x, a.y) for a in coord]
                if max(a.z for a in coord) - min(a.z for a in coord) < 0.02
                else None
            )
            _rawbuild([points[ii] for ii in poly0], [tuple(range(len(poly0)))], m, tex)
    else:
        _rawbuild(points, polys, m, uv)


def collar(p, z, h=0.44, wd=0.177):
    # Assumes Z is the finished walking surface. Rim is continuous through curved corners.
    if sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1])) < 0:
        p = p[::-1]
    for j, (a, b) in enumerate(zip(p, p[1:] + p[:1])):
        l = dist(a, b)
        dx = -(b[1] - a[1]) / l
        dy = (b[0] - a[0]) / l

        def offset(k):
            return [(a[0] + k * dx, a[1] + k * dy), (b[0] + k * dx, b[1] + k * dy)]

        line(a, b, wd, z - 0.014, h + 0.014, lt)
        line(*offset(wd * 0.5), 0.023, z, h - 0.008, roofWall)
        line(*offset(wd * 0.5 + 0.069), 0.142, z + 0.003, 0.046, roofWall)
        line(a, b, wd + 0.029, z + h, 0.029, roofEdge)
        if l > 0.35:
            line(*offset(wd * 0.5 + 0.041), 0.024, z + h - 0.068, 0.024, ir)


def deck(p, z, m, h=0.42):
    poly(p, z - 0.185, 0.168, lt)
    poly(p, z - 0.017, 0.017, m)
    collar(p, z, h)


def service_hatch(x, y, z, size=0.63):
    box(x, y, z, size + 0.209, size + 0.197, 0.041, roofWall)
    box(x, y, z + 0.041, size, size, 0.183, ze)
    box(x, y, z + 0.224, size + 0.085, size + 0.095, 0.043, roofEdge)
    box(x, y, z + 0.267, size - 0.043, size - 0.03, 0.009, "镀锌扁钢")


def stripes(x0, x1, y0, y1, z, w=1.047):
    for yy in np.arange(y0 + 0.189, y1 - 0.07, w):
        box((x0 + x1) * 0.5, yy, z + 0.001, x1 - x0, 0.025, 0.007, ir)


def curb_pipe(a, b, z):
    rod((*a, z + 0.186), (*b, z + 0.186), 0.046, ir, 9)
    for t in np.linspace(0.01, 0.99, round(dist(a, b) / 2.62) + 1):
        x = a[0] * (1 - t) + b[0] * t
        y = a[1] * (1 - t) + b[1] * t
        box(x, y, z, 0.257, 0.203, 0.121, ze)
        cyl(x, y, z + 0.121, 0.05, 0.062, ir, 7)


def rail(a, b, z):
    for t in np.linspace(0, 1, round(dist(a, b) / 1.63) + 1):
        cyl((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1], z, 0.019, 0.289, ir, 6)
    rod((*a, z + 0.286), (*b, z + 0.286), 0.022, ir, 6)


def curvepts(x, y, r, lo, hi, n=29):
    return [(x + r * cos(q), y + r * sin(q)) for q in np.linspace(lo, hi, n)]


def vents_at(q, z, size=0.63):
    for x, y in q:
        service_hatch(x, y, z, size)


def maintenance(a, b, c, d, z, step=1.1):
    rt(a, b, c, d, z, 0.016, ze)
    for k in np.arange(a + 0.146, b, step):
        box(k, (c + d) / 2, z + 0.016, 0.023, d - c, 0.012, roofWall)
