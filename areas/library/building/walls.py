lt = "馆 | 白色小面砖"
lh = "馆 | 釉面横砖"
lw = "馆 | 灰蓝凹带"
lg = "馆 | 黑铝"
sk = "馆 | 蓝灰采光板"
bmp = "英才 | 斑驳卷材"
lf = "馆 | 浅灰防水砖"
rust = "馆 | 老铁皮"
tile(lt, "dad6cf", "ebe7e1", "938c86", 0.048, 0.106, 0.0028)
tile(lh, "d5d1c9", "e8e3da", "a29b94", 0.172, 0.068, 0.0029)
tile(lf, "79756e", "948e81", "504c46", 0.543, 0.543, 0.009)
mat(lw, "758687", 0.57, 0.19)
mat(lg, "302f2d", 0.27, 0.58)
grain(rust, "47251e", "6d3428", 0.65, 5, 0.002)
for k, c in enumerate(
    ["21272c", "333e46", "3e4143", "484d50", "252c35", "544f4c", "746e64", "3f3832", "544338"]
):
    p = mat("阅览窗" + str(k), c, R(0.126, 0.206), 0.146)
    p.inputs["Coat Weight"].default_value = 0.284
    p.inputs["Coat Roughness"].default_value = 0.119
for k, c in enumerate(["324457", "384857", "2f3c4e", "425265", "2b3846", "415366"]):
    p = mat(sk + str(k), c, 0.223, 0.36)
    p.inputs["Coat Weight"].default_value = 0.42
    p.inputs["Coat Roughness"].default_value = 0.108


def awin(x, y, z, width, h, k=4, bronze=False, base=False, clear=False):
    m = choice([0, 0, 1, 2, 2, 3, 4, 4, 5] if not bronze else [5, 7, 7, 8, 4])
    frame(x, y + 0.083, z, width, h, 0.055, 0.122, lg)
    if not clear:
        box(x, y + 0.188, z, width, 0.03, h, se)
    for i in range(k):
        xx = x + width * ((i + 0.5) / k - 0.5)
        box(
            xx,
            y + 0.136,
            z + 0.028,
            width / k - 0.019,
            0.033,
            h - 0.048,
            "阅览窗" + str(m if R(0, 1) < 0.78 else choice([m, 4, 2, 3])),
        )
        if i > 0:
            box(xx - width / k / 2, y + 0.053, z, 0.034, 0.054, h, lg)
    box(x, y + 0.044, z + h * 0.731, width, 0.077, 0.042, lg)
    if base:
        for u in np.arange(-width * 0.5 + 0.083, width * 0.5, 0.102):
            box(x + u, y - 0.018, z, 0.014, 0.021, h, ir)
    box(x, y + 0.033, z - 0.037, width + 0.087, 0.291, 0.047, co)


def bank(L, H, levels, n, style="flat", first=0):
    h = H / levels
    pitch = L / n
    for i in range(first, levels):
        z = i * h
        dz = 0.332 * h
        wh = h * 0.448
        out = 0
        if style == "steps":
            out = (i + 1) * 0.283
        if style == "east":
            out = 0.0 if i >= 3 else 3.09
            cut = [0, 3.57, 7.13, HL - 0.039, 14.49, H]
            z = cut[i]
            h = cut[i + 1] - z
            dz, wh = (1.05, 1.756) if i == 2 else (0.91, 1.713)
        if style in ("rear", "reading_back"):
            out = 0.182 if i % 3 else 0.03
        for j in range(n):
            x = (j + 0.5) * pitch
            proj = out
            if style == "steps" and j >= 4 + i and i < levels - 1:
                proj += 0.831
            if style == "steps" and j == 0 and i < 4:
                proj -= 0.384
            w = pitch * (
                0.762
                if style not in ["backtower", "rear", "narrow", "reading_back", "showcase"]
                else 0.598
                if style == "backtower"
                else 0.817
            )
            if style == "steps" and i == levels - 1:
                proj = 1.561
            if style == "showcase" and i == levels - 1:
                proj = 0.52
            if style == "side":
                w = pitch * 0.852
            a = -proj
            wallm = lt if style not in ["rear", "backtower", "reading_back"] else lh
            dp = 1.01 + proj
            box(x, a + dp / 2, z, pitch, dp, dz, wallm)
            box(
                x,
                a + dp / 2,
                z + dz + wh,
                pitch,
                dp,
                h - dz - wh - (0.056 if i == levels - 1 else 0),
                wallm,
            )
            for k in [-1, 1]:
                box(x + k * (w + pitch) * 0.25, a + dp / 2, z + dz, (pitch - w) / 2, dp, wh, wallm)
            awin(
                x,
                a,
                z + dz,
                w,
                wh,
                max(2, round(w / 0.913)),
                style == "side",
                i == 0 and style in ["side", "showcase"],
                style in ("steps", "showcase", "reading_back"),
            )
            if style in ["side", "rear", "steps", "east", "showcase", "reading_back"] and i > 0:
                if style != "steps" or (i != levels - 1 and j < 4 + i):
                    box(x, a - 0.011, z + 0.18, w, 0.037, 0.156, lw)
            if style in ["steps", "rear", "reading_back"] and j % 3 == 1 and i > 0:
                box(x - w * 0.456, a - 0.224, z + 0.018, 0.815, 0.369, 0.58, "旧空调外壳")
                box(x - w * 0.456, a - 0.422, z + 0.093, 0.648, 0.047, 0.41, ir)
                for a1 in range(8):
                    box(x - w * 0.456, a - 0.457, z + 0.102 + 0.05 * a1, 0.632, 0.024, 0.017, "细框")
                for sign in [-1, 1]:
                    rod(
                        (x - w * 0.456 + sign * 0.28, a, z - 0.28),
                        (x - w * 0.456 + sign * 0.28, a - 0.346, z),
                        0.017,
                        lg,
                        6,
                    )
        if style == "showcase" and i == levels - 1:
            box(L * 0.5, -0.26, z - 0.105, L, 0.56, 0.11, "檐底 | 灰泥")
        if style == "steps" and i == levels - 1:
            box(L * 0.5, -0.654, z - 0.094, L, 1.89, 0.103, "檐底 | 灰泥")
    if style in ["rear", "steps", "east", "flat", "reading_back"]:
        for j in range(1, n, 3):
            d = -0.304 if style in ("rear", "reading_back") else (-1.692 if style == "steps" else -0.091)
            cyl(j * pitch, d, 0.12, 0.05, H - 0.21, ir, 8)
            for i in range(levels):
                box(j * pitch, d + 0.026, (cut[i] if style == "east" else i * h) + 0.797, 0.144, 0.16, 0.034, ir)


def facade(label, a, b, H, l, n, sty="flat", first=0):
    at(*a, atan2(b[1] - a[1], b[0] - a[0]))
    bank(dist(a, b), H, l, n, sty, first)
    flush(label)
    at()


def lid(p, z, m, up=0.494, vents=0):
    poly(p, z - 0.161, 0.15, lt)
    poly(p, z - 0.011, 0.011, m)
    rim(p, z, up, 0.186, lt)
    x0, y0 = np.min(p, 0)
    x1, y1 = np.max(p, 0)
    for i in range(vents):
        x = x0 + (x1 - x0) * (0.223 + 0.55 * (i % 3) / 2)
        y = y0 + (y1 - y0) * (0.234 + 0.53 * (i // 3))
        box(x, y, z, 0.58, 0.581, 0.201, ze)
        box(x, y, z + 0.199, 0.695, 0.695, 0.081, ir)


def slab(a, b, c, d, H, roofmat=lf, vents=5):
    rt(a + 0.955, b - 0.96, c + 0.952, d - 0.953, 0.01, H - 0.176, "暗部")
    lid(rect(a + 0.018, b - 0.018, c + 0.018, d - 0.018), H, roofmat, 0.493, vents)


def barrel(x, y, r, H, angle, window=False, levels=6, cap=True):
    at(x, y, angle)
    if not window:
        cyl(0, 0, 0.014, r, H - 0.014, lt, 64)
        box(0, -r - 0.011, 0.199, 0.141, 0.081, H - 0.435, lg)
        for z in np.arange(0.85, H, 1.286):
            box(0, -r - 0.053, z, 0.173, 0.061, 0.043, ir)
    else:
        for i in range(levels):
            h = H / levels
            cyl(0, 0, h * i, r, h * 0.239, lt, 64)
            cyl(0, 0, h * i + h * 0.239, r - 0.047, h * 0.578, "阅览窗7", 64)
            cyl(0, 0, h * (i + 0.817), r, h * 0.183, lt, 64)
            for th in np.linspace(0, tau, 24, endpoint=False):
                cyl(
                    (r - 0.035) * cos(th),
                    (r - 0.035) * sin(th),
                    h * (i + 0.239),
                    0.023,
                    h * 0.578,
                    lg,
                    6,
                )
    if cap:
        cyl(0, 0, H, r, 0.144, co, 64)
        cyl(0, 0, H + 0.144, r - 0.146, 0.012, bmp, 64)
    at()


def platebank(x, y, z, w, n, dep=2.747, pitch=0.48):
    global T
    for j in range(n):
        xx = x + (j + 0.5) * w / n
        for sg in [-1, 1]:
            a = xx + sg * (w / n * 0.38)
            rod((a, y, z + 0.03), (a, y, z + 0.375), 0.033, ir, 6)
            rod(
                (a, y + dep * cos(pitch), z + 0.03),
                (a, y + dep * cos(pitch), z + 0.381 + dep * sin(pitch)),
                0.031,
                ir,
                6,
            )
            rod((a, y, z + 0.327), (a, y + dep * cos(pitch), z + 0.369 + dep * sin(pitch)), 0.032, ir, 6)
            box(a, y, z, 0.206, 0.206, 0.099, co)
            box(a, y + dep * cos(pitch), z, 0.206, 0.206, 0.099, co)
        T = W @ pose(xx, y, z + 0.39) @ Matrix.Rotation(pitch, 4, "X")
        box(0, dep * 0.5, 0, w / n - 0.023, dep, 0.062, ir)
        for sg in [-1, 1]:
            box(
                0,
                dep * (0.5 + 0.249 * sg),
                0.062,
                w / n - 0.047,
                dep * 0.5 - 0.028,
                0.022,
                "英才 | 烟蓝板",
            )
            for k in range(4):
                box(
                    (k - 1.5) * w / n * 0.242,
                    dep * (0.5 + 0.249 * sg),
                    0.085,
                    0.008,
                    dep * 0.484,
                    0.002,
                    "灰蓝隔板",
                )
            for xx in [-0.5, 0.5]:
                box(xx * w / n, dep * 0.5, 0.085, 0.043, dep, 0.018, rb)
            for yy in [0.017, dep * 0.5, dep - 0.017]:
                box(0, yy, 0.085, w / n - 0.004, 0.034, 0.019, rb)
        at()
