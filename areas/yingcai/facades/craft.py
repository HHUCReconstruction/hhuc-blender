component("academic_palette")
ht = wt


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
        # Reveal a partial draw or small transom on selected window lights.
        if h > 1.28 and w > 1.45 and not bar and matl == rb:
            pick = random.random()
            if pick < 0.27:
                gw = (w / count - 0.083) * R(0.26, 0.97)
                xx0 = xx - w / count * 0.5 + 0.043 + gw * 0.5
                mm = choice(["英才 | 旧白窗帘", "英才 | 窗帘背光", gl + "5"])
                box(xx0, y + deep - 0.017, z + 0.073, gw, 0.008, h - 0.146, mm)
                for xg in np.arange(xx0 - gw * 0.5 + 0.04, xx0 + gw * 0.5, 0.069):
                    box(
                        xg,
                        y + deep - 0.024,
                        z + 0.078,
                        0.013,
                        0.01,
                        h - 0.155,
                        gl + "6" if pick < 0.14 else gl + "4",
                    )
            if j % 4 == 1:
                box(xx, y + deep - 0.041, z + 0.033, w / count - 0.081, 0.047, 0.033, matl)
                box(xx - w / count * 0.36, y + deep - 0.041, z + 0.099, 0.021, 0.042, h - 0.185, matl)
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


def gate(x, w, z, h, y=0, count=4, through=False):
    if not through:
        box(x, y + 0.26, z, w, 0.035, h, "暗部")
    frame(x, y + 0.014, z, w, h, 0.072, 0.114, "铝窗")
    for j in range(count):
        xx = x - w / 2 + (j + 0.5) * w / count
        if through:
            a, b = xx - w / count / 2 + .022, xx + w / count / 2 - .022
            build([(a,y,z+.03),(b,y,z+.03),(b,y,z+h-.02),(a,y,z+h-.02)], [(0,1,2,3)], "英才 | 门厅净玻")
        else:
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


def floorz(i):
    return 0 if i == 0 else 4.34 + (i - 1) * 3.64


def front(L, n, N, style="long", start=0, off=0):
    # Local X follows the facade. The glazing sits behind masonry reveals.
    lab = style == "lab"
    simple = style in ["plain", "west", "end", "lab"]
    north = style == "north"
    t = wt if (simple or style == "south") else iv
    pitch = L / n
    for i in range(start, N):
        f = floorz(i)
        g = floorz(i + 1)
        u = f + (0.97 if i else 1.052)
        v = g - (0.89 if i else 0.855)
        ext = 1.13 if north and i == N - 1 else 0
        y = off - ext
        th = 0.345 + ext
        box(L / 2, y + th / 2, f, L, th, u - f, t)
        box(L / 2, y + th / 2, v, L, th, g - v, t)
        if ext:
            box(L / 2, y + 0.66, f - 0.107, L, 1.65, 0.112, "檐底 | 灰泥")
        if not simple and i and not ext:
            box(L * 0.5, y - 0.014, f + 0.179, L - 0.28, 0.042, 0.129, pn)
            box(L * 0.5, y - 0.043, f + 0.319, L - 0.11, 0.111, 0.064, co)
        for j in range(n):
            x = (j + 0.5) * pitch
            gap = 0.286 if lab else 0.46 if simple else 0.377
            if style == "end":
                gap = pitch * 0.31
            if ext:
                gap = 0.926
            w = pitch - gap
            for side1 in [-1, 1]:
                box(x + side1 * (pitch / 2 - gap / 4), y + th / 2, u, gap * 0.5, th, v - u, t)
            if style == "small" and i < 2:
                box(x, y + 0.203, u, w, 0.31, v - u, iv)
                if i == 1:
                    for q in [-1, 0, 1]:
                        win(x + q * 1.845, u + 0.085, 1.02, 1.54, 2, False, 0.023, y)
            else:
                count = max(2, round(w / (0.661 if lab or style == "west" else 0.786)))
                win(x, u, w, v - u, count, i == 0, 0.141 if simple else 0.229, y)
                if w >= 5.6 and not simple:
                    box(x, y + 0.131, u, 0.142, 0.154, v - u, "英才 | 遮阳帘")
            if i and simple and not lab and j % 3 == 0:
                box(x + 0.09, y - 0.008, f, pitch * 0.028, 0.018, u - f, co)
        if i == N - 1:
            box(L * 0.5, y + 0.16, g, L, 0.338, 0.525, t)
    for j in range(1, n):
        if not simple and (j % 2 or north):
            xx = j * pitch
            ex = 1.13 if north else 0
            box(xx, off - 0.098, floorz(start), 0.307, 0.248, floorz(N) + 0.36 - floorz(start), t)
            if ex:
                box(xx, off - 0.07 - ex, floorz(N - 1) - 0.21, 0.34, 0.28, 4.389, iv)
        if j % 3 == 1 and not lab and style != "west":
            xx = j * pitch - 0.076
            d = off - 0.272 if not simple else off - 0.09
            hh = floorz(N - 1 if north else N) + 0.07
            cyl(xx, d, 0.32 + floorz(start), 0.056, hh - floorz(start) - 0.32, "细框", 10)
            for k in range(start, N - (1 if north else 0)):
                box(xx, d + 0.046, floorz(k) + 0.56, 0.157, 0.21, 0.032, ir)


def face(n, x, y, ang, L, N, bays, sty="long", start=0):
    at(x, y, ang)
    front(L, bays, N, sty, start)
    flush(n)
    at()


def body(a, b, c, d, N, matl=rf, z0=0):
    z = floorz(N)
    rt(a + 0.393, b - 0.393, c + 0.393, d - 0.393, z0, z - z0 - 0.13, "暗部")
    roof(rect(a + 0.055, b - 0.055, c + 0.055, d - 0.055), z, matl)


def solar(x, y, z, n, rows, l=2.11):
    for r in range(rows):
        yy = y + r * 3.59
        for j in range(n):
            xx = x + j * l
            for h1 in [-0.43, 0.43]:
                a = xx + h1 * l
                rod((a, yy + 0.781, z), (a, yy + 0.781, z + 1.047), 0.028, ir, 6)
                rod((a, yy - 0.77, z + 0.18), (a, yy + 0.781, z + 1.045), 0.029, ir, 6)
            for q in range(9):
                u = xx - 0.5 * l + 0.021 + q * (l - 0.04) / 9
                v = u + (l - 0.04) / 9 - 0.012
                build(
                    [
                        (u, yy - 0.79, z + 0.21),
                        (v, yy - 0.79, z + 0.21),
                        (v, yy + 0.78, z + 1.063),
                        (u, yy + 0.78, z + 1.063),
                    ],
                    [(0, 1, 2, 3)],
                    "英才 | 烟蓝板",
                )
            for dy, zz in [(-0.8, 0.224), (0.79, 1.075)]:
                box(xx, yy + dy, z + zz, l, 0.043, 0.042, ir)
            rod(
                (xx - l * 0.48, yy + 0.837, z + 0.969),
                (xx + l * 0.48, yy + 0.837, z + 0.969),
                0.125,
                steel,
                10,
            )
