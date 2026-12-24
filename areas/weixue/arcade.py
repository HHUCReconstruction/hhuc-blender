# Surveyed rhythm of openwork bays, depressed spandrels and projecting platforms.
tile("步廊 | 窄条陶砖", "ddddd7", "e8e5df", "77746c", 0.051, 0.179, 0.0039)
tile("步廊 | 灰蓝立柱", "8d98a3", "aab3ba", "656667", 0.054, 0.176, 0.0033)

grain("步廊 | 修补水泥", "77716b", "aaa191", 0.78, 6, 0.006)


def bridge(a, b, start=True, end=True, cross=False):
    global T
    v = Vector(b) - Vector(a)
    length = v.length
    Q = W @ pose(*a, 0, atan2(v.y, v.x))
    T = Q
    z = BASE + FH
    if a[0] == -22.51:
        marks = [0, 5.01, 10.56, 15.88, 21.15, length]
        protrude = [0, 1, 0, 1, 0]
    elif a[0] == 22:
        marks = [0, 4.03, 8.71, 12.99, length]
        protrude = [1, 0, 1, 0]
    elif a[0] == 27.45:
        marks = [0, 3.74, length]
        protrude = [1, 0]
    else:
        n = max(1, round(length / 4.8))
        marks = list(np.linspace(0, length, n + 1))
        protrude = [(j + 1) % 2 for j in range(n)]
    face = "步廊 | 窄条陶砖"
    col = "步廊 | 灰蓝立柱"
    deck = "为学 · 连廊蓝色防滑层"
    box(length / 2, 0, 0.029, length, 3.69, 0.206, rd)
    box(length / 2, 0, z - 0.362, length, 3.294, 0.36, pl)
    box(length / 2, 0, z-.002, length, 3.144, .055, deck)
    # Faded seams run across the deck; the middle of each bay remains continuous.
    for t in marks[1:-1]:
        box(t, 0, z+.053, .052, 2.916, .002, "为学 · 褪色蓝面")
    if a[0] == 22:
        for side in (-1,1):
            box(length/2, side*.64, z+.053, length, .046, .002, "为学 · 褪色蓝面")
    for sg in [-1, 1]:
        box(length / 2, sg * 1.294, z - 0.566, length, 0.266, 0.211, face)
        box(length / 2, sg * 1.148, z - 0.486, length, 0.052, 0.061, gr)
    for j, t in enumerate(marks):
        box(t, 0, z - 0.587, 0.266, 3.29, 0.25, "檐底 | 灰泥")
        if (not j and not start) or (j == len(marks) - 1 and not end):
            continue
        for sg in [-1, 1]:
            yy = sg * 1.327
            box(t, yy, 0.023, 0.419, 0.422, z - 0.567, col)
            box(t, yy, 0.018, 0.439, 0.444, 0.337, gr)
            box(t, yy, z - 0.644, 0.47, 0.468, 0.196, col)
            box(t, yy, z - 0.552, 0.557, 0.542, 0.174, face)
    for j, (lo, hi) in enumerate(zip(marks, marks[1:])):
        mid = (lo + hi) * 0.5
        span = hi - lo
        out = protrude[j]
        for sg in [-1, 1]:
            y = sg * (1.978 if out else 1.563)
            q0 = z - (0.452 if out else 0.137)
            q1 = z + (.664 if out else .704)
            if out:
                box(mid, sg * 1.746, z - 0.413, span, 0.587, 0.414, pl)
                box(mid, sg * 1.744, z, span, .344, .053, deck)
                for t in [lo + 0.063, hi - 0.063]:
                    box(t, sg * 1.771, z - 0.45, 0.137, 0.546, 1.584, face)
            box(mid, y, q0, span - 0.006, 0.175, q1 - q0, face)
            box(mid, y, q1, span, 0.193, 0.024, "暖灰石檐")
            top = z + (1.045 if out else 1.025)
            box(mid, y, top, span - 0.002, 0.208, 0.16 if out else 0.135, face)
            box(mid, y, top - 0.024, span - 0.318, 0.138, 0.024, dark)
            if out:
                for t in [lo + 0.154, hi - 0.154]:
                    box(t, y, q1, 0.306, 0.182, top - q1, face)
                n = round((span - 0.55) / 0.206)
                for k in range(1, n):
                    box(
                        lo + 0.283 + (span - 0.566) * k / n,
                        y,
                        q1 + 0.007,
                        0.022,
                        0.041,
                        top - q1 - 0.017,
                        dark,
                    )
            else:
                for k in np.arange(lo+.166,hi-.112,.196):
                    box(k, y, q1, .024, .036, top-q1, fr)
            rod((mid, y + sg * 0.073, z + 0.171), (mid, y + sg * 0.229, z + 0.118), 0.031, gr, 9)
            rod((mid, y + sg * 0.229, z + 0.118), (mid, y + sg * 0.236, z + 0.089), 0.029, dark, 9)
            # Low masonry planting walls either side of the opening. Keep a full passage at both path crossings.
            passage = (
                (a[0] == 22 and j == 1)
                or (a[0] == -22.51 and j in [2, 4])
                or (a[0] == 27.45 and j == 1)
                or cross
                or a[0] == -7.74
            )
            if not passage:
                box(mid, sg*1.795, .048, span-.125, .185, .608, face)
                box(mid, sg*1.795, .656, span-.048, .242, .048, sc)
                box(mid, sg*1.795, .977, span-.048, .25, .157, face)
                for k in np.arange(lo+.16,hi-.116,.193):
                    box(k, sg*1.795, .704, .024, .036, .273, fr)
                for t in (lo+.13,hi-.13):
                    box(t,sg*1.795,.704,.173,.184,.273,face)
            else:
                box(mid, sg * 1.944, 0.032, span - 0.121, 0.342, 0.109, "勒脚 | 旧水泥")
                box(mid, sg * 1.998, 0.14, span - 0.111, 0.298, 0.038, sc)
        cyl(mid, 0, z - 0.392, 0.127, 0.034, fr)
        cyl(mid, 0, z - 0.398, 0.107, 0.012, "灯罩")
        if a[0] == 22 and j in [1, 2]:
            for u in range(2 if j == 1 else 5):
                for k in range(1 if j == 1 else 2):
                    if (u == 0 or u == 4) and k:
                        continue
                    box(
                        mid + (0.177 * u - 0.83 if j == 2 else 0.16 * u - 1.43),
                        (1.978 if out else 1.563) * (-1) - 0.089,
                        q0 + 0.145 * k + 0.019,
                        0.173,
                        0.009,
                        0.144,
                        "步廊 | 修补水泥",
                    )
    flush(
        "步廊 · "
        + ("西直廊" if a[0] == -22.51 else "东廊折段" if a[0] > 0 else "南侧联廊")
        + " · 挑台、格栅、横梁与柱脚",
        0.004,
    )
    T = W
