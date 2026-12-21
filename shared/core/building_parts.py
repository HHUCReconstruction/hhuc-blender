def rt(x0, x1, y0, y1, z, h, m):
    box(0.5 * (x0 + x1), 0.5 * (y0 + y1), z, x1 - x0, y1 - y0, h, m)


def rim(p, z, h, w, m, cap=True):
    for a, b in zip(p, p[1:] + p[:1]):
        line(a, b, w, z, h, m)
        if cap:
            line(a, b, w + 0.068, z + h, 0.054, co)


def rect(a, b, c, d):
    return [(a, c), (b, c), (b, d), (a, d)]


def roof(p, z, m=rf, h=0.56, w=0.209):
    poly(p, z - 0.12, 0.106, "檐底 | 灰泥")
    poly(p, z - 0.014, 0.014, m)
    rim(p, z, h, w, iv)


def at(x=0, y=0, a=0, z=0):
    global T
    T = Y @ pose(x, y, z, a)


def win(x, z, w, h, count=4, bar=False, deep=0.196, y=0, matl=rb, blue=False):
    k = choice([0, 0, 1, 2, 4, 5, 6, 6, 3])
    m = gl + str(k)
    box(x, y + deep + 0.025, z, w + 0.015, 0.049, h, se)
    for j in range(count):
        xx = x - w / 2 + (j + 0.5) * w / count
        box(
            xx,
            y + deep - 0.001,
            z + 0.024,
            w / count - 0.024,
            0.016,
            h - 0.05,
            m if random.random() < 0.68 else gl + str(choice([k, 2, 3, 4, 6, 0])),
        )
        if j:
            box(xx - w / count / 2, y + deep - 0.028, z, 0.043, 0.054, h, matl)
        if j % 4 == 2 and w / count > 0.65:
            box(xx + w / count * 0.43, y + deep - 0.04, z + 0.31, 0.021, 0.042, h - 0.52, matl)
    frame(x, y + deep - 0.03, z, w, h, 0.047, 0.071, matl)
    if h >= 2 or bar:
        box(x, y + deep - 0.054, z + h * 0.707, w, 0.043, 0.049, matl)
    box(x, y + 0.074, z - 0.043, w + 0.074, 0.314, 0.052, co)
    if bar:
        for xx in np.linspace(x - w / 2 + 0.043, x + w / 2 - 0.043, round(w / 0.103)):
            box(xx, y + 0.031, z, 0.014, 0.022, h, "铝窗")
        for t in [0.13, 0.42, 0.79]:
            box(x, y + 0.022, z + h * t, w, 0.039, 0.024, "铝窗")


def gate(x, w, z, h, y=0, count=4):
    box(x, y + 0.26, z, w, 0.035, h, "暗部")
    frame(x, y + 0.014, z, w, h, 0.072, 0.114, "铝窗")
    for j in range(count):
        xx = x - w / 2 + (j + 0.5) * w / count
        box(xx, y + 0.03, z + 0.03, w / count - 0.04, 0.025, h - 0.05, "大厅玻璃")
        box(xx - w / count / 2, y - 0.006, z, 0.054, 0.084, h, steel)
        box(xx, y - 0.027, z + 1.105, w / count, 0.022, 0.095, "防撞条 | 蓝")
        if j in [count // 2 - 1, count // 2]:
            xo = xx + (w / count / 2 - 0.10) * (1 if j == count // 2 - 1 else -1)
            for zz in [0.62, 1.48]:
                rod((xo, y - 0.128, z + zz), (xo, y - 0.028, z + zz), 0.013, steel)
            cyl(xo, y - 0.128, z + 0.539, 0.017, 1.044, steel)
    box(x, y - 0.018, z + h - 0.389, w, 0.084, 0.05, rb)
    box(x, y - 0.02, z, w, 0.088, 0.116, steel)
