component("academic_palette")
for n, c, d, g, w, h in [
    (iv, "dfdbcf", "ede8de", "91897b", 0.049, 0.098),
    (wt, "e4e2db", "efeee9", "878882", 0.05, 0.10),
    (ht, "dbd9d2", "eeeae3", "948d86", 0.149, 0.062),
    (rf, "938673", "bfb4a2", "53504b", 0.55, 0.55),
    (sw, "a59582", "d7c4b4", "76695c", 0.62, 0.62),
]:
    tile(n, c, d, g, w, h, 0.0025 if n != rf else 0.006)
for n, c, d, r, f, v in [
    (pn, "674932", "a37d59", 0.58, 16, 0.002),
    (ds, "635b51", "a79e86", 0.82, 7, 0.002),
    (co, "8d847a", "d3cfc2", 0.68, 53, 0.001),
    ("英才 | 暗红石座", "3b1e18", "8e5449", 0.29, 28, 0.001),
    ("英才 | 斑驳卷材", "262626", "4a4845", 0.9, 2, 0.003),
    ("英才 | 露骨料", "646058", "b5aa95", 0.79, 28, 0.003),
]:
    grain(n, c, d, r, f, v)
for n, c, r, k in [
    (rb, "b8b9b4", 0.37, 0.57),
    (dk, "363431", 0.33, 0.55),
    (bc, "315e94", 0.39, 0.26),
    (gold, "ffcb62", 0.186, 0.975),
    ("英才 | 翼面银", "c5c7c7", 0.27, 0.78),
    ("英才 | 翼面背光", "8a9198", 0.35, 0.65),
    ("英才 | 枣红", "682a20", 0.51, 0.35),
    ("英才 | 旧黄漆", "c68d37", 0.52, 0.28),
    ("英才 | 烟蓝板", "2c3e51", 0.4, 0.38),
    ("英才 | 顶棚", "344455", 0.4, 0.38),
    ("英才 | 栏下深绿", "0b3425", 0.28, 0.11),
    ("英才 | 遮阳帘", "998c7a", 0.76, 0.07),
]:
    p = mat(n, c, r, k)
    if n == gold:
        p.inputs["Coat Weight"].default_value = 0.26
        p.inputs["Coat Roughness"].default_value = 0.118
        if "Anisotropic" in p.inputs:
            p.inputs["Anisotropic"].default_value = 0.24
        q = noise(node("TexCoord", -1420, -160).outputs["Object"], 59, -970, -516, 2)
        r = node("MapRange", -415, -202)
        r.inputs[3].default_value = 0.123
        r.inputs[4].default_value = 0.246
        link(q, r.inputs[0])
        link(r.outputs[0], p.inputs["Roughness"])
for i, c in enumerate(
    [
        "464b4c",
        "5e686e",
        "737877",
        "2c3236",
        "858582",
        "5e6260",
        "53595e",
        "2c2c30",
        "352f2d",
        "25252a",
        "134838",
        "0b3327",
        "1b5243",
        "25443e",
    ]
):
    p = mat(gl + str(i), c, R(0.097, 0.19), 0.22 if i < 7 else 0.36)
    p.inputs["Coat Weight"].default_value = 0.41
    p.inputs["Coat Roughness"].default_value = 0.098
if "画面红" not in M:
    mat("画面红", "b52621", 0.47, 0.18)
if "标线" not in M:
    mat("标线", "e6dbc1", 0.81, 0)
component("building_parts")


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
            gap = 0.369 if lab else 0.46 if simple else 0.377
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
                count = max(2, round(w / 0.794))
                win(x, u, w, v - u, count, i == 0, 0.141 if simple else 0.229, y)
                if w >= 5.6 and not simple:
                    box(x, y + 0.131, u, 0.214, 0.154, v - u, "英才 | 遮阳帘")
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
