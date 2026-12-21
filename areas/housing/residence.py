# Measured with the roofs in the top view, corrected by the street grid and facing photographs.
# id : centre, front wall, width, depth, balconies, side wings, roof and primary reference
plans = {
    2: (89.54, 194.58, 43.74, 12.65, "ssssssssssss", (0, 0), beige, "22、24、63 号全景"),
    3: (89.18, 160.91, 43.44, 12.54, "ssssssssssss", (0, 0), beige, "22、63 号全景与航拍"),
    4: (90.47, 129.11, 38.48, 8.54, "aiaaaia", (11.86, 11.77), beige, "8K 航拍西南角、乐水园"),
    6: (
        145.71,
        194.48,
        53.08,
        10.42,
        "iasasasa i".replace(" ", ""),
        (0, 0),
        beige,
        "64 号全景、航拍蓝色补顶",
    ),
    7: (
        145.21,
        160.97,
        52.67,
        10.25,
        "iasasasa i".replace(" ", ""),
        (0, 0),
        storm,
        "64 号全景、航拍深色屋面",
    ),
    8: (144.21, 130.38, 51.52, 8.66, "aaiasaaa", (0, 0), beige, "38、39 号全景与航拍凹口"),
    9: (210.14, 232.46, 47.86, 8.96, "", (0, 0), beige, "40 号全景、北侧平面与航拍"),
    10: (209.68, 194.72, 42.88, 9.24, "aiaaiaa", (0, 0), beige, "8K 航拍与全景 40"),
    11: (
        209.58,
        160.26,
        44.88,
        8.98,
        "aaaaaa",
        (7.51, 7.64),
        beige,
        "女生大院门口、女生宿舍楼内、67 号全景",
    ),
    12: (209.19, 128.81, 45.35, 8.66, "aaaaaa", (13.24, 13.42), storm, "女生大院门口、67 号全景与航拍"),
    14: (273.15, 194.81, 55.12, 8.64, "aiaaaiaaa", (12.47, 12.39), beige, "海苑航拍、40 号全景"),
    15: (
        272.64,
        160.24,
        55.38,
        8.92,
        "aaaiaaiaa",
        (12.97, 12.97),
        beige,
        "女生宿舍楼内、女生大院门口与航拍",
    ),
    16: (272.19, 128.91, 55.08, 8.64, "aaiaaaiaa", (12.93, 12.93), beige, "乐水园、女生大院门口与航拍"),
}


def backwing(k, w, ext, n, h, closed):
    # local origin at end of rear wing. Balconies / ribbon windows wrap around the corner.
    global T
    saveT = T
    box(0, ext / 2, 0.025, w, ext + 0.027, h - 0.026, wall)
    for j in range(n):
        z = 0.305 + j * 3.12
        for idx in range(max(1, round(w / 6.36))):
            count = max(1, round(w / 6.36))
            l = w / count
            a = -w / 2 + l * (idx + 0.5)
            box(a, -0.843, z - 0.164, l + 0.032, 1.828, 0.18, bal)
            for u in [-l * 0.5 + 0.063, l * 0.5 - 0.063]:
                box(a + u, -0.881, z, 0.146, 1.748, 1.02, bal)
            box(a, -1.702, z, l - 0.03, 0.141, 0.212, bal)
            box(a, -1.698, z + 0.364, l - 0.026, 0.149, 0.637, bal)
            for u in [-0.38, 0, 0.38]:
                box(a + u * l, -1.72, z + 0.163, 0.131, 0.221, 0.312, alu)
            if closed or j == 0:
                band(
                    a,
                    -1.621,
                    z + 1.01,
                    l - 0.107,
                    1.96,
                    round(l / 0.868),
                    windowmt,
                    None,
                    0.784,
                    0.08,
                    0.055,
                )
                for v in [-1, 1]:
                    T = saveT @ pose(a + v * l * 0.5, -0.87, 0, v * pi / 2)
                    band(0, 0.07, z + 1.004, 1.542, 1.989, 2, windowmt, glass11(), 0.767)
                    T = saveT
                if not j:
                    grille(a, -1.772, z + 1, l - 0.047, 1.993)
            else:
                for u in [-1, 1]:
                    win(a + u * l * 0.225, 0, z + 0.704, 1.794, 1.612, 2)
                if j % 2 == 1:
                    laundry(a, -1.253, z + 2.573, 1)
        for side in [-1, 1]:
            T = saveT @ pose(side * w * 0.5, ext * 0.5, 0, side * pi / 2)
            win(0, 0, z + 1.046, 0.877, 1.41, 2, windowmt, None, 0)
            box(0, -0.01, z - 0.148, ext, 0.023, 0.023, curb)
            T = saveT
    box(0, -0.84, h - 0.102, w + 0.179, 1.933, 0.19, bal)


def dorm(k):
    global T, collection, patch11
    patch11 = k
    x, y, L, depth, seq, (wl, wr), rt, refname = plans[k]
    A = L / 2
    hh = 3.12
    nf = 5 if k == 8 else 6
    H = 0.303 + nf * hh
    primary = W @ pose(x, y)
    T = primary
    nm = str(k) + " 号楼"
    group(
        "%03d | %s · " % (110 + k, nm)
        + ("直阳台" if k in (2, 3) else "弧形阳台与翼楼" if wl else "学生宿舍")
    )
    print(nm, flush=True)
    if k == 9:
        return
    # Each part of the front is offset independently, notably the retained notch on no.8.
    weights = [0.52 if c == "i" else 1 for c in seq]
    scale = L / sum(weights)
    slots = []
    left = -A
    for j, (letter, ww) in enumerate(zip(seq, weights)):
        width = ww * scale
        cx = left + width * 0.5
        left += width
        off = (
            (4.85 if j == 2 else 3.54 if j == 3 else 0)
            if k == 8
            else (0.765 if k in [6, 7] and j in [0, 8] else 0)
        )
        slots.append((cx, width, letter, off))
        box(cx, (off + depth) / 2, 0.032, width, depth - off, H - 0.032, wall)
        box(cx, (off + depth) / 2, 0.018, width + 0.003, depth - off + 0.025, 0.412, moss)
        if k == 8 and j in [2, 3]:
            box(cx, off - 0.111, 0.011, width + 0.02, 0.182, H, bal)
    for n in range(nf):
        z = 0.305 + n * hh
        for side in [-1, 1]:
            T = primary @ pose(side * A, depth * 0.5, 0, side * pi / 2)
            box(0, -0.009, z - 0.102, depth + 0.05, 0.021, 0.022, curb)
            if k == 8 and side == 1:
                for u in [-2.73, 0.28, 2.65]:
                    if n > 0 or abs(u) > 1.1:
                        win(u, 0, z + 0.851, 1.284, 1.594, 2, alu, glass11(), 0.779, not n)
                if n in [1, 3]:
                    ac(-1.812, -0.209, z + 0.402)
            elif k not in [2, 3]:
                win(0.19, 0, z + 1.174, 0.815, 1.26, 2, alu, glass11(), False, not n)
            elif side == 1:
                for u in [-0.26, 0.11, 0.32]:
                    win(depth * u, 0, z + 1.017, 1.238, 1.374, 2, alu, glass11(), 0.76, n < 1)
            if n == 0 and side == (1 if k not in [2, 3, 6, 7] else -1):
                box(0, -0.144, 0.13, 1.68, 0.326, 2.412, slate)
                band(0, -0.318, 0.167, 1.493, 2.285, 2, alu, glass11(True), 0.798)
                box(0, -0.693, 2.674, 2.196, 1.489, 0.172, bal)
                stairs(0, -0.966, 0.08, 1.941, 2, 0.32, 0.068)
            if n == 0 and (side == 1 or k in [2, 3, 6, 7, 14, 15, 16]):
                badge(
                    k, -1.206 if k == 8 else (-depth * 0.5 + 1.853) * side, 0, 5.704 if k != 2 else 6.476
                )
            T = primary
    if k in [2, 3]:
        for kx in [-1, 1]:
            for j in range(1, nf + 1):
                z = 0.303 + j * hh
                box(-A - 0.61, depth * 0.75, z - 0.126, 1.397, 2.599, 0.14, bal)
                if j == nf:
                    continue
                box(-A - 1.243, depth * 0.75, z, 0.111, 2.57, 0.251, bal)
                box(-A - 1.243, depth * 0.75, z + 0.371, 0.111, 2.57, 0.621, bal)
                box(-A - 0.66, depth * 0.75 + kx * 1.255, z, 1.29, 0.12, 0.994, bal)
                if k == 3:
                    T = primary @ pose(-A - 1.243, depth * 0.75, 0, -pi / 2)
                    if kx == 1:
                        band(0, 0, z + 0.98, 2.48, 2.013, 3, metal, None, 0.76)
                    T = primary @ pose(-A - 0.655, depth * 0.75 + kx * 1.255, 0, pi if kx > 0 else 0)
                    band(0, 0, z + 0.98, 1.265, 2.013, 2, metal, None, 0.764)
                    T = primary
    sideproj = 1.86 if k in [2, 3] else 0.944
    # North wall and stairs. Recesses on the roof follow the L / U outlines.
    if wl:
        ext = 5.624 if k == 4 else 6.514 if k == 14 else 7.23
        for side, w0 in [(-1, wl), (1, wr)]:
            xx = side * (A - w0 / 2)
            T = primary @ pose(xx, depth + ext, 0, pi)
            backwing(k, w0, ext, nf, H, (k in [11, 16] or (k == 4 and side == 1)))
            T = primary
            tilecap(xx, depth + ext / 2, w0, ext, H + 0.002, beige if k in [12] else rt, strip, 1)
        umin = -A + wl + 0.133
        umax = A - wr - 0.142
    else:
        umin = -A + 0.151
        umax = A - 0.151
        for a in [-0.242, 0.242] if k in [2, 3] else [-0.365, -0.084, 0.26]:
            sw = 9.46 if k in (2, 3) else 4.24
            box(a * L, depth + sideproj / 2 - 0.046, 0.08, sw, sideproj + 0.11, H - 0.096, wall)
            tilecap(a * L, depth + sideproj * 0.5, sw, sideproj, H, rt)
            T = primary @ pose(a * L, depth + sideproj + 0.014, 0, pi)
            for jj in range(nf):
                win(
                    0,
                    0,
                    0.901 + jj * hh,
                    min(4.97, sw * 0.65),
                    1.755,
                    3,
                    windowmt,
                    glass11(),
                    0.751,
                    jj == 0,
                )
            T = primary
    cnt = round((umax - umin) / 3.47)
    for ix in range(cnt):
        u = umin + (umax - umin) * (ix + 0.5) / cnt
        if not wl and any(
            abs(u - L * pt) < (5.66 if k in [2, 3] else 3.038)
            for pt in ([-0.242, 0.242] if k in [2, 3] else [-0.365, -0.084, 0.26])
        ):
            continue
        T = primary @ pose(u, depth, 0, pi)
        for jj in range(nf):
            z = jj * hh + 0.298
            win(0, 0, z + 0.895, 1.823, 1.662, 2, windowmt, None, 0.757, not jj)
            if ix % 3 == 1 and jj % 2 == 0:
                ac(1.139, -0.238, z + 0.267)
        if ix % 3 == 0:
            drip(-1.37, -0.069, 0.068, H)
    T = primary
    if k != 8:
        tilecap(0, depth * 0.5, L, depth, H, rt, strip, 4)
    else:
        for sls in [slots[:2], slots[2:3], slots[3:4], slots[4:]]:
            a = sls[0][0] - sls[0][1] / 2
            c = sls[-1][0] + sls[-1][1] / 2
            f = sls[0][3]
            tilecap((a + c) / 2, (f + depth) / 2, c - a, depth - f, H, beige, strip, 1)
    for j, (cx, width, letter, off) in enumerate(slots):
        # Roof seams and weathered repair patches visible in the oblique photograph.
        if k == 6 and j in [0, 5]:
            ww = 3.945 if not j else 4.67
            box(cx, 2.836, H + 0.405, ww, 5.93, 0.086, tin)
            for v in np.arange(-ww / 2, ww / 2, 0.32):
                box(cx + v, 2.835, H + 0.489, 0.032, 5.935, 0.036, tin)
            for yy in [0.183, 5.35]:
                box(cx, yy, H + 0.031, ww - 0.036, 0.084, 0.379, slate)
        if k in [4, 7, 10, 12, 16] and (
            j == 1 and k in [4, 12] or j == len(slots) - 2 and k in [7, 10, 12]
        ):
            box(cx, depth * 0.5, H + 0.05, width - 0.17, depth - 0.34, 0.029, storm if k != 7 else moss)
    if k == 12:
        box(0, depth * 0.55, H + 0.092, 24.77, 5.77, 0.073, moss)
        for u in np.arange(-12.28, 12.34, 0.465):
            box(u, depth * 0.55, H + 0.166, 0.047, 5.758, 0.032, alu)
    if k == 2 or k == 3:
        box(0, -1.482, H - 0.041, L + 0.086, 0.314, 0.711, bal)
        for j in range(13):
            box(-A + j * L / 12, -0.816, 0.103, 0.194, 1.781, H + 0.384, wall)
    T = primary
    body = flush(nm + " · 楼体、山墙、楼梯窗及屋顶")
    body["资料"] = refname
    body["楼号"] = k
    body["地上层数（影像估算）"] = nf
    body["南墙中心"] = [x, y]
    body["屋面宽度"] = L
    for j, (cx, width, letter, off) in enumerate(slots):
        if k == 8 and j == 2:
            T = primary @ pose(cx, off - 0.223)
            for jj in range(nf):
                win(0, 0, jj * hh + 1.024, 1.997, 1.863, 3)
            flush("8 号楼 · 凹入楼梯间采光窗")
            T = primary
            continue
        shape = "arc" if letter == "a" else "square"
        idx = (round(width, 4), shape, nf, (j + int(k)) % 3)
        linkunit(
            nm + " · " + ("弧形" if letter == "a" else "平直") + "阳台组 %02d" % (j + 1),
            idx,
            primary @ pose(cx, off),
            lambda: balcony(width, shape, nf, True),
        )
    T = primary


for k in plans:
    dorm(k)
