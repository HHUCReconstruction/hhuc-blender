T = W
group("26 | 为学楼 · 教学翼、外廊及屋顶")
# The setbacks are read from the enlarged vertical aerial, 10 pixels to a metre.
FH = 3.64
BASE = 0.392


def machine(x, y, z):
    x += 0.12
    for xx in [x - 0.34, x + 0.34]:
        box(xx, y - 0.2, z - 0.053, 0.044, 0.513, 0.055, dark)
        box(xx, y - 0.03, z - 0.223, 0.046, 0.047, 0.298, dark)
        rod((xx, y - 0.029, z - 0.205), (xx, y - 0.43, z - 0.035), 0.017, dark, 5)
    box(x, y - 0.229, z, 0.939, 0.393, 0.608, "旧空调外壳")
    rod((x + 0.073, y - 0.429, z + 0.307), (x + 0.073, y - 0.457, z + 0.307), 0.232, dark, 24)
    for j in range(13):
        t = (j - 6) * 0.0335
        box(x + 0.073, y - 0.46, z + 0.302 + t, 2 * sqrt(0.232**2 - t * t), 0.014, 0.009, "铝窗")
    for j in range(6):
        box(x - 0.369, y - 0.435, z + 0.144 + j * 0.061, 0.118, 0.012, 0.015, gr)
    rod((x + 0.073, y - 0.458, z + 0.307), (x + 0.073, y - 0.475, z + 0.307), 0.05, fr, 12)
    rod((x + 0.472, y - 0.214, z + 0.14), (x + 0.646, y - 0.14, z + 0.077), 0.026, fr, 7)
    rod((x + 0.646, y - 0.14, z + 0.077), (x + 0.718, y - 0.072, z + 0.72), 0.026, fr, 7)


def sash(x, y, z, w, h, grill=False, cond=False, wide=False):
    # The frame stands proud of the facing. The four lights are set back behind their reveal.
    box(x, y - 0.011, z - 0.02, w + 0.071, 0.026, h + 0.055, "暗部")
    frame(x, y - 0.083, z - 0.059, w + 0.166, h + 0.135, 0.075, 0.174, iv)
    box(x, y - 0.135, z - 0.08, w + 0.217, 0.25, 0.059, "暖灰石檐")
    frame(x, y - 0.052, z, w, h, 0.045, 0.059, fr)
    t = choice([0, 1, 2, 3, 4, 5, 6])
    bar = h * (0.71 if not wide else 0.75)
    count = 3 if w > 1.66 else 2
    for i in range(count):
        xx = x + w * ((i + 0.5) / count - 0.5)
        box(
            xx,
            y - 0.043,
            z + 0.044,
            w / count - 0.041,
            0.023,
            bar - 0.066,
            "窗玻璃 | " + str(t if i != 0 or random.random() > 0.27 else choice([3, 4, 5, 7])),
        )
        box(
            xx,
            y - 0.044,
            z + bar + 0.017,
            w / count - 0.039,
            0.02,
            h - bar - 0.053,
            "窗玻璃 | " + str(choice([t, t, 3, 2])),
        )
        if i:
            box(xx - w / count * 0.5, y - 0.083, z, 0.043, 0.058, h, fr)
    box(x, y - 0.074, z + bar - 0.015, w, 0.073, 0.044, fr)
    if random.random() < 0.31:
        box(x - w * 0.14, y - 0.074, z + 0.021, 0.026, 0.036, bar - 0.026, fr)
    if grill:
        for i in range(1, int(w / 0.123) + 1):
            box(x - w / 2 + w * i / (int(w / 0.123) + 1), y - 0.231, z, 0.014, 0.016, h, fr)
        for a in [0.13, 0.66, 0.95]:
            box(x, y - 0.23, z + a * h, w, 0.02, 0.023, fr)
    if cond:
        machine(x + w * 0.19, y, z - 0.661)


def facade(L, n, ac=False, large=False, spans=(), gates=(), ends=False):
    global T
    T0 = T
    hei = BASE + n * FH
    if gates:
        xx = gates[0]
        for left, right in [(0, xx - 1.52), (xx + 1.52, L)]:
            box((left + right) / 2, 0.014, 0.035, right - left, 0.05, hei - 0.035, iv)
        for zz in [0, FH]:
            box(xx, 0.012, 0.027 + zz, 3.041, 0.056, 0.365, iv)
            box(xx, 0.012, 3.245 + zz, 3.041, 0.056, 0.424, iv)
        if n > 2:
            box(xx, 0.014, 7.303, 3.041, 0.05, hei - 7.303, iv)
        for k in range(2):
            zz = BASE + k * FH
            box(xx, 1.633, zz - 0.044, 3.045, 3.337, 0.063, rd)
            box(xx, 1.633, zz + 2.838, 3.045, 3.337, 0.108, pl)
            for sg in [-1, 1]:
                box(xx + 1.477 * sg, 1.63, zz, 0.093, 3.343, 2.84, pl)
                box(xx + 1.427 * sg, 1.63, zz, 0.041, 3.343, 0.876, ye)
            box(xx, 3.212, zz, 3.048, 0.093, 2.845, pl)
            box(xx, 3.134, zz, 2.19, 0.073, 2.577, gr)
            for sg in [-1, 1]:
                box(xx + sg * 0.521, 3.087, zz + 0.025, 1.019, 0.062, 2.441, door)
                box(xx + sg * 0.521, 3.043, zz + 1.202, 0.766, 0.04, 0.981, "窗玻璃 | 3")
                box(xx + 0.105 * sg, 3.02, zz + 0.784, 0.024, 0.097, 0.406, steel)
            cyl(xx, 1.642, zz + 2.801, 0.137, 0.042, "顶灯", 20)
            area("联廊门厅", (xx, 1.46, zz + 2.757), 32, 1.58)
    else:
        box(L / 2, 0.014, 0.035, L, 0.05, hei - 0.035, iv)
    box(L / 2, -0.015, 0.041, L, 0.05, 0.29, "勒脚 | 旧水泥")
    for k in range(1, n):
        if not large:
            box(L / 2, -0.025, BASE + FH * k - 0.11, L, 0.043, 0.209, bl)
        box(L / 2, -0.039, BASE + FH * k - 0.256, L, 0.085, 0.049, "暖灰石檐")
    for p in [0, L]:
        box(p, 0.008, 0, 0.134, 0.135, hei + 0.44, iv)
    if not spans:
        spans = [(0, L, "win")]
    for a, b, mode in spans:
        length = b - a
        if mode == "plain":
            continue
        count = max(1, round((length - 0.44) / (4.07 if not large else 4.83)))
        pitch = (length - 0.64) / count
        for k in range(n):
            z = BASE + k * FH
            for j in range(count):
                x = a + 0.32 + pitch * (j + 0.5)
                d = min([abs(x - q) for q in gates] or [100])
                if d < 2.875 and k in [0, 1]:
                    if d < 1.97:
                        frame(gates[0], -0.052, z - 0.025, 3.141, 2.956, 0.079, 0.161, sc)
                    continue
                ww = pitch * (0.646 if not ends else 0.487)
                zh, hh = (0.93, 1.965) if not large else (0.98, 2.18)
                if ends:
                    zh, hh = 1.28, 1.47
                sash(
                    x,
                    0,
                    z + zh,
                    ww,
                    hh,
                    (k == 0 and (not large) and (j % 4 == 1 or ac)),
                    ac and (k > 0 or j % 2 == 1) and ((j + 2 * k) % 5 in [0, 1] or j % 5 == 0),
                    large,
                )
                if large and k == n - 1:
                    box(x, -0.054, z + 3.34, ww, 0.045, 0.382, "窗玻璃 | 1")
                    for m in range(4):
                        box(x + (m - 1.5) * ww / 3, -0.101, z + 3.34, 0.039, 0.05, 0.398, fr)
                    box(x, -0.104, z + 3.279, ww + 0.135, 0.134, 0.064, sc)
            if mode == "walk":
                pass
        for j in range(1, count, 5):
            x = a + 0.3 + pitch * j
            cyl(x, -0.109, 0.18, 0.061, hei - 0.02, "白漆", 10)
            for k in range(n):
                cyl(x, -0.109, 0.939 + k * FH, 0.072, 0.055, fr, 9)
    T = T0


def walkway(L, n, gates=(), *, north_link=False):
    # Recessed classroom wall, stair landing, utility conduits and a two-layer tiled balustrade
    count = max(1, round(L / 3.97))
    bay = L / count
    # Terminate inside the concrete roof, below insulation and tar seams.
    box(L / 2, 2.187, 0.041, L, 0.224, n * FH + 0.411, pl)
    # The skirting repeats on the open upper floors (78), not just at grade.
    for k in range(n):
        box(L / 2, 2.046, BASE + k * FH, L, .07, 1.038, ye)
    for j in range(3):
        box(L / 2, 1.057 - j * 0.13, 0.049 + (0.113 * j), L, 2.98 - 0.35 * j, 0.122, rd)
    for k in range(n):
        z = BASE + k * FH
        box(L / 2, 1.083, z + FH - 0.252, L, 2.273, 0.252, pl)
        box(L / 2, -0.061, z + FH - 0.282, L, 0.169, 0.28, iv)
        if k + 1 < n:
            opening = k == 0 and north_link
            run = L - 3.103 if opening else L
            landing = z + FH
            box(run / 2, -.079, landing-.04, run, .184, .866, iv)
            box(run / 2, -.079, landing+.826, run, .20, .041, sc)
            box(run / 2, -.079, landing+.996, run, .216, .102, ye)
            m = round(run/.60)
            for j in range(m+1):
                box(.055 + j*(run-.11)/m, -.072, landing+.867, .033, .043, .129, dark)
            # 78 shows the marked green strip on the third floor only.
            if k == 1 and n == 5:
                box(L/2, 1.017, landing, L-.208, 1.982, .013, "为学 · 外廊绿色防滑层")
                for j in range(int((L-.5)/1.72)):
                    box(.91+j*1.72, 1.07, landing+.013, 1.13, .069, .003, "为学 · 隔离虚线")
        # Continuous steel raceway with return lips and hangers, visible from the court.
        box(L/2, 1.842, z+2.971, L-.22, .255, .129, "为学 · 旧线槽")
        for j in range(1, 2*count):
            box(j*bay/2, 1.839, z+2.94, .035, .292, .033, dark)
            box(j*bay/2, 1.725, z+3.095, .022, .022, .302, dark)
        for ww in [1.781, 1.931]:
            rod((0, ww, z + 3.056), (L, ww, z + 3.056), 0.046, dark, 8)
        for j in range(count):
            c = (j + 0.5) * bay
            box(j * bay, 1.071, z + FH - 0.471, 0.164, 2.266, 0.252, pl)
            box(c, 1.874, z + 2.93, 0.042, 0.42, 0.047, dark)
            cyl(c, 0.84, z + FH - 0.291, 0.149, 0.048, fr, 12)
            cyl(c, 0.84, z + FH - 0.298, 0.117, 0.009, "灯罩", 12)
            if min([abs(c - v) for v in gates] or [100]) < 1.97:
                box(c, 1.943, z, bay * 0.86, 0.178, 2.91, pl)
                box(c, 1.83, z, 2.18, 0.055, 2.591, gr)
                for sg in [-1, 1]:
                    box(c + sg * 0.515, 1.766, z + 0.019, 1.012, 0.066, 2.459, door)
                    box(c + sg * 0.515, 1.724, z + 1.23, 0.812, 0.04, 0.991, "窗玻璃 | 3")
                    box(c + sg * 0.095, 1.671, z + 0.81, 0.023, 0.111, 0.402, steel)
                continue
            xx = c + (0.929 if j % 2 == 0 else -0.929)
            xw = 2 * c - xx
            box(xx, 1.981, z, 0.997, 0.119, 2.26, gr)
            box(xx, 1.91, z + 0.016, 0.896, 0.075, 2.192, door)
            box(xx, 1.865, z + 1.884, 0.181, 0.023, 0.069, fr)
            box(xx - 0.345, 1.858, z + 0.928, 0.048, 0.045, 0.214, "老铜")
            box(xx - 0.284, 1.817, z + 1.051, 0.155, 0.065, 0.029, steel)
            box(xx, 1.953, z+2.405, .388, .083, .138, sc)
            box(xx, 1.905, z+2.417, .362, .018, .112, "为学 · 通道门牌")
            box(xx, 1.889, z+2.456, .201, .014, .026, "白漆")
            sash(xw, 2.032, z + 1.04, 1.17, 1.758, k == 0)
            box(xw, 1.936, z+1.085, 1.074, .029, .453, "为学 · 窗下磨砂玻璃")
            box(xw, 1.911, z+1.534, 1.13, .048, .043, fr)
            if j % 5 == 1:
                xx0 = c + .072
                box(xx0, 1.858, z+.012, .47, .302, .586, "为学 · 消防箱漆面")
                box(xx0, 1.703, z+.144, .377, .021, .342, "窗玻璃 | 3")
                box(xx0, 1.686, z+.521, .189, .015, .021, "白漆")
            if j % 5 == 0:
                box(xx + 0.64, 1.853, z + 1.423, 0.174, 0.041, 0.105, sc)
    for x in [0.103, L - 0.103]:
        box(x, 1.015, 0.064, 0.207, 2.31, n * FH + 0.411, iv)


def block(label, x0, x1, y0, y1, n, walk=None, ac=(), large=False, ends=(), gates={}, blind=()):
    global T
    T = W
    parts = []
    L = x1 - x0
    dy = y1 - y0
    high = BASE + FH * n
    r = 2.187 if walk else 0.012
    a = y0 + (r if walk == "S" else 0)
    b = y1 - (r if walk == "N" else 0)
    c = x0 + (r if walk == "W" else 0)
    d = x1 - (r if walk == "E" else 0)
    if label == "北横廊":
        # Reserve the northern end of the lower bay for the stair seen from the business school.
        box((c + d) / 2, (a + b - 3.68) / 2, 0.024, d - c - 0.015, b - a - 3.69, high - 0.024, iv)
        box(c + 0.588, b - 1.841, 0.039, 1.16, 3.682, high - 0.039, iv)
        box((c + d) / 2, b - 3.575, 3.84, d - c - 0.015, 0.192, high - 3.84, pl)
        box((c + d) / 2, b - 1.841, high - 0.154, d - c - 0.015, 3.682, 0.154, pl)
    elif label in ["东侧报告厅", "北侧教学楼"]:
        cut = json.loads((D / "refs/layout.json").read_text(encoding="utf8"))[
            "cut1" if label == "东侧报告厅" else "cut2"
        ]
        poly(cut, 0.024, 4.584, iv)
        box((c + d) / 2, (a + b) / 2, 4.608, d - c - 0.015, b - a - 0.015, high - 4.608, iv)
    elif gates and (("S" in gates and walk != "S") or ("N" in gates and walk != "N")):
        south = "S" in gates and walk != "S"
        xx = x0 + gates["S"][0] if south else x1 - gates["N"][0]
        for begin, end in [(c, xx - 1.52), (xx + 1.52, d)]:
            box((begin + end) / 2, (a + b) / 2, 0.024, end - begin, b - a - 0.017, high - 0.024, iv)
        box(
            xx,
            ((a + 3.31 + b) if south else (a + b - 3.31)) / 2,
            0.024,
            3.04,
            b - a - 3.329,
            high - 0.024,
            iv,
        )
        if n > 2:
            box(xx, (a + 1.657 if south else b - 1.657), 7.303, 3.04, 3.321, high - 7.303, iv)
    else:
        box((c + d) / 2, (a + b) / 2, 0.024, d - c - 0.015, b - a - 0.015, high - 0.024, iv)
    box((x0 + x1) / 2, (y0 + y1) / 2, high, L + 0.164, dy + 0.16, 0.144, "暖灰石檐")
    box((x0 + x1) / 2, (y0 + y1) / 2, high + 0.144, L - 0.142, dy - 0.138, 0.043, "屋面 | 灰色隔热板")
    # Tar joints and perimeter upstands read as deep dark bands on both oblique passes.
    roof = "为学 · 屋面沥青收口"
    for sign in (-1,1):
        box((x0+x1)/2,(y0+y1)/2+sign*(dy/2-.205),high+.187,L-.28,.179,.027,roof)
        box((x0+x1)/2+sign*(L/2-.205),(y0+y1)/2,high+.187,.179,dy-.61,.027,roof)
    for j in range(1, round(L / 3.75)):
        box(x0 + L * j / round(L / 3.75), (y0 + y1) / 2, high + 0.187, 0.195, dy - 0.235, 0.016, roof)
    for j in range(1, round(dy / 3.35)):
        box((x0 + x1) / 2, y0 + dy * j / round(dy / 3.35), high + 0.187, L - 0.23, 0.18, 0.014, roof)
    for key, x, y, ang, length in [
        ("S", x0, y0, 0, L),
        ("N", x1, y1, pi, L),
        ("E", x1, y0, pi / 2, dy),
        ("W", x0, y1, -pi / 2, dy),
    ]:
        T = W @ pose(x, y, 0, ang)
        box(length / 2, 0.037, high + 0.138, length, 0.167, 0.441, iv)
        box(length / 2, 0.037, high + 0.577, length + 0.071, 0.235, 0.061, sc)
        if key in blind:
            continue
        if label == "北侧教学楼" and key == "S":
            length -= 5.78
        if label == "东南教室" and key == "S":
            facade(length - 4.8, n, True, False)
            T = T @ pose(length - 4.8, 0)
            facade(4.8, n, ends=True)
            box(0, -0.13, 0, 0.503, 0.335, high + 0.48, bl)
        elif key == walk and label == "北横廊":
            walkway(length - 3.68, n, gates.get(key, []))
            box(length - 1.84, 0.018, 4.032, 3.68, 0.117, 3.631, iv)
            box(length - 1.84, 1.081, high - 0.154, 3.68, 2.274, 0.154, pl)
            sash(length - 1.84, 0, 5.151, 2.18, 1.646)
        elif key == walk:
            walkway(length, n, gates.get(key, []), north_link=label=="西北外廊")
        elif key in ("S", "N") and L >= dy or key in ("E", "W") and dy > L or key in ends:
            facade(length, n, key in ac, large, gates=gates.get(key, []), ends=key in ends)
        elif key not in ends:
            for j in range(1, n):
                box(length / 2, -0.015, BASE + j * FH - 0.08, length, 0.044, 0.161, bl)
        parts.append(flush(label + " · " + {"N": "北立面", "E": "东立面", "W": "西立面", "S": "南立面"}[key]))
    parts.append(flush(label + " · 屋面"))
    # Fit the roof planes, keeping bridge entries and the landing at 4.032 m.
    # In the registered GS section, the five-storey roofs rise ~0.25 of their length.
    if label in ROOFS:
        top = ROOFS[label]
        level = BASE + FH
        for ob in filter(None, parts):
            me = ob.data
            co = np.empty((len(me.vertices),3), dtype=np.float32)
            me.vertices.foreach_get("co",co.ravel())
            z = co[:,2] + ob.location.z
            co[:,2] += np.clip((z-level)/(high-level),0,1) * (top-high)
            me.vertices.foreach_set("co",co.ravel())
            me.update()
            ob["屋面结构标高估计 m"] = top
    T = W


ROOFS = {
    "西北外廊": 17.18, "北楼教室": 17.31, "南楼教室": 17.14, "东南教室": 17.26,
    "西南教室": 7.22, "西南阶梯教室": 8.47,
    "南院西楼": 7.34, "南院西厅": 8.43, "南院主楼": 8.75, "南院东厅": 8.43, "南院东楼": 7.31,
    "东侧报告厅": 8.62, "北侧教学楼": 8.64,
}
block("西北外廊", -60.6, -21.07, 9.43, 17.57, 5, "S", ("N",), gates={"S": [38.1]}, blind=("E",))
block("北楼教室", -21.07, 7.9, 9.43, 17.57, 5, ac=("S", "N"), ends=("E",), blind=("W",))
block("东北阶梯教室", 7.91, 29.99, 15.11, 22.88, 2, large=True, gates={"S": [19.6]})
block("东侧报告厅", 30, 51.09, 15.11, 26.04, 2, large=True, blind=("N", "E", "W"))
block("东天井敞廊", 51.09, 57.65, -12.16, 26.05, 2, "W", gates={"W": [3.14]}, blind=("N", "S"))
block("西天井敞廊", -60.62, -53.91, -25.52, 9.425, 2, "E", gates={"E": [12.68]}, blind=("N", "S"))
block("西南阶梯教室", -53.905, -32.7, -28.05, -17.03, 2, large=True, blind=("W","E"))
block("西南教室", -32.7, -10.78, -25.44, -17.03, 2, ac=("S",), gates={"N": [11.73]}, blind=("W","E"))
block(
    "南楼教室",
    -10.78,
    28.81,
    -20.69,
    -12.13,
    5,
    ac=("S", "N"),
    walk="S", gates={"N": [6.81], "S": [3.04, 32.78]},
    ends=("W",),
    blind=("E",),
)
block("东南教室", 28.81, 57.64, -20.69, -12.13, 5, ac=("S",), ends=("E",), blind=("W",))
block("北侧联络楼", -14.97, -2.94, 32.07, 39.88, 2, "S", blind=("E",))
block("北侧教学楼", -2.94, 33.84, 31.79, 42.75, 2, ac=("N",), blind=("W", "E"))
block("北横廊", -27.41, -21.65, 17.6, 32.064, 2, "E", blind=("N", "S"))
block("南横廊", 19.04, 24.97, -35.27, -20.7, 2, "W", blind=("N", "S"))
block("西横廊", -61.68, -55.22, -43.4, -25.526, 2, "E", blind=("N", "S"))
block("南院西楼", -61.68, -43.51, -45.04, -36.33, 2, ac=("S",), ends=("W",), blind=("E",))
block("南院西厅", -43.51, -29.28, -47.11, -35.75, 2, large=True, blind=("W","E"))
block("南院主楼", -29.28, -10.38, -47.11, -34.6, 2, large=True, blind=("W","E"))
block("南院东厅", -10.38, .4, -46.42, -34.6, 2, large=True, blind=("W","E"))
block("南院东楼", .4, 22.85, -42.43, -35.29, 2, ac=("S",), ends=("E",), blind=("W",))
T = W
# The two side returns follow the adjacent blocks, leaving the central lobby open.
T = F
group("27 | 为学楼 · 门厅侧廊")
for sg in [-1, 1]:
    x = sg * 6.418
    box(x, 8.906, 0.48, 2.478, 4.15, 0.174, "内厅 | 磨光花岗岩")
    box(x, 8.965, 3.801, 2.451, 4.06, 0.44, pl)
    for j in [-1, 1]:
        box(x + j * 1.176, 9.02, 0.654, 0.126, 4.026, 3.31, pl)
        box(x + j * 1.16, 9.02, 0.654, 0.156, 4.026, 0.171, gr)
    box(x, 10.91, 0.653, 2.396, 0.167, 3.25, pl)
    box(x, 10.796, 0.654, 1.47, 0.076, 2.393, door)
    for z in [7.88, 9.95]:
        cyl(x, z, 3.768, 0.12, 0.043, "顶灯")
    area("内廊灯", (x, 8.78, 3.616), 44, 1.23)
    box(9.813 * sg, 4.801, 0.651, 1.87, 4.29, 3.91, pl)
box(0, 7.862, 0.061, 10.61, 0.69, 4.59, iv)
flush("两翼 · 门洞及走廊")
T = W
# stepped edge to the east, unbroken white wall at the west of the entrance
poly(
    [(50.84, 25.8), (57.68, 25.81), (57.68, 31.04), (51.56, 31.04), (50.84, 30.386)],
    0.02,
    5.72,
    "横纹面砖",
)
box(54.68, 31.08, 5.679, 6.077, 0.143, 0.115, sc)
T = W @ pose(57.68, 31.078, 0, pi)
sash(2.96, 0, 1.36, 3.189, 1.83, True)
T = W
poly([(33.57, 42.743), (34.16, 42.743), (34.16, 40.746), (33.57, 40.502)], 0, 8.349, iv)
flush("门厅侧翼 · 转角窗和横砖")
