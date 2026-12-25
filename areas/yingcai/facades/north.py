group("41 | 英才楼 · 广场侧六层北翼")
N6 = floorz(6)
N5 = floorz(5)
N3 = floorz(3)
N2 = floorz(2)
bm = "英才 | 斑驳卷材"


# The roof is stepped in plan. Keep the side of the west tower clear of the north wing.
def grid(a, b, c, d, z, nx, ny, wd=0.145):
    for xx in np.linspace(a, b, nx + 1):
        box(xx, (c + d) / 2, z, wd, d - c + wd, 0.045, bm)
    for yy in np.linspace(c, d, ny + 1):
        box((a + b) / 2, yy, z + 0.013, b - a, wd, 0.048, bm)


def curb(a, b, c, d, z):
    for e, f in zip(rect(a, b, c, d), rect(a, b, c, d)[1:] + [(a, c)]):
        line(e, f, 0.172, z, 0.24, bm)


def vent(x, y, z, sz=0.33):
    box(x, y, z, sz * 1.24, sz * 1.13, 0.139, ze)
    cyl(x, y, z + 0.124, sz * 0.262, 0.207, ir)
    box(x, y, z + 0.33, sz, sz, 0.04, co)


def service(a, b, y, z):
    for x in np.arange(a, b, 1.55):
        box(x, y, z, 0.18, 0.35, 0.117, ze)
    for yy in [-0.08, 0.093]:
        rod((a, y + yy, z + 0.148), (b, y + yy, z + 0.148), 0.041, ir, 7)


# Roof board joints are separate from the membrane seams.
# Rooms and stairs in photo/interior.py occupy the full wing behind both facades.
p = [(0.08, 0.06), (52.98, 0.06), (52.98, -1.29), (74.29, -1.29), (74.29, 15.63), (0.08, 15.63)]
roof(p, N6, rf, 0.45, 0.17)
rt(0.14, 26.52, 6.61, 15.54, N6 + 0.006, 0.036, bm)
rt(53.32, 74.19, 6.24, 15.58, N6 + 0.006, 0.044, bm)
rt(53.39, 74.1, -1.18, 6.25, N6 + 0.007, 0.068, rf)
grid(53.56, 74.08, -1.08, 6.25, N6 + 0.075, 6, 2, 0.32)
for xx in np.arange(67.17, 74.23, 0.90):
    box(xx, 10.96, N6 + 0.058, 0.193, 9.22, 0.052, "英才 | 卷材搭边")
for yy in np.arange(6.38, 15.49, 1.018):
    box(60.27, yy, N6 + 0.052, 13.49, 0.03, 0.014, "英才 | 卷材搭边")
for xx in [13.84, 26.64, 46.54, 53.21]:
    box(xx, 11.01, N6 + 0.01, 0.172, 8.98, 0.186, co)
for a, b, c, d in [(13.41, 46.72, 6.52, 15.54), (13.49, 53.1, 0.18, 6.51), (53.32, 74.02, -1.03, 15.44)]:
    curb(a, b, c, d, N6 + 0.029)
for x in np.arange(14.51, 51.5, 1.51):
    box(x, 3.36, N6 + 0.006, 0.021, 6.24, 0.009, ds)
    if 27 < x < 46.51:
        box(x, 10.91, N6 + 0.008, 0.019, 8.72, 0.009, ds)
for y in np.arange(0.75, 15.48, 0.82):
    a, b = (13.45, 53) if y < 6.61 else (26.67, 46.48)
    box((a + b) / 2, y, N6 + 0.005, b - a, 0.018, 0.009, ds)
for xx, yy in [
    (15, 4.9),
    (19, 1.6),
    (21.65, 11.42),
    (25.51, 13.04),
    (28.1, 7.9),
    (36.2, 11.9),
    (39.21, 3.9),
    (44.05, 8.6),
    (57.16, 14.1),
    (71.7, 1.06),
]:
    vent(xx, yy, N6 + 0.07, 0.52)
service(14.1, 46.8, 6.61, N6 + 0.102)
service(1.2, 46.44, 15.26, N6 + 0.16)
box(53.06, 7.31, N6-.125, .16, 17.06, .645, bm)
flush("北翼 · 三级隔热板、卷材、方格分缝与明管")
face("内院北侧 · 西段六层开窗与防护栅", 0, 0, 0, 52.98, 6, 7)
face("内院北侧 · 东段错层屋面", 52.98, -1.35, 0, 21.37, 6, 3)
rt(52.9, 53.14, -1.35, 0.21, 0, N6 + 0.36, wt)
face("北翼 · 东山墙", 74.35, -1.35, pi / 2, 17.01, 6, 4, "end")
rt(-0.032, 0.426, 0.18, 15.54, N2, N6 - N2 + 0.5, iv)
at(0, 15.51, -pi / 2)
for k in range(2, 6):
    for x in [5.29, 9.85, 13.41]:
        win(x, floorz(k) + 0.96, 1.94, 1.79, 3, False, 0.05, -0.117)
flush("北翼 · 塔后封端与窗间墙")
at()


def nfront(a, b, n, door=False):
    global T
    at(b, 15.51, pi)
    L = b - a
    w = L / n
    # The upper windows sit behind the front edge of individually projecting concrete hoods.
    for j in range(n):
        x = (j + 0.5) * w
        for k in range(5):
            f = floorz(k)
            g = floorz(k + 1)
            u = f + (0.95 if k else 1.02)
            v = g - (0.827 if k < 4 else 1.02)
            if door and j == 0 and k == 0:
                for sig in [-1, 1]:
                    box(x + sig * (w + 3.75) / 4, 0.257, 0.008, (w - 3.75) / 2, 0.55, 4.33, iv)
                box(x, 0.19, 3.174, 3.79, 0.669, 1.166, iv)
                gate(x, 3.75, 0.529, 2.67, 0.345, through=True)
                for t in range(3):
                    box(x, -0.72 + t * 0.174, 0.072 + 0.152 * t, 4.75, 1.511 - 0.348 * t, 0.152, st)
                continue
            box(x, 0.167, f, w, 0.341, u - f, iv)
            box(x, 0.167, v, w, 0.341, g - v, iv)
            if door and j == 0 and k == 1:
                box(x, 0.194, u, w, 0.24, v - u, wt)
                for delta in [-2.31, -0.63, 0.92, 2.54]:
                    win(x + delta, u + 0.051, 1.03, 1.61, 2, False, 0.048, -0.044)
            else:
                for side0 in [-1, 1]:
                    box(x + side0 * (w * 0.5 - 0.113), 0.162, u, 0.228, 0.355, v - u, iv)
                win(x, u, w - 0.45, v - u, 9, k == 0, 0.271, 0)
            if k and not (door and j == 0 and k == 1):
                box(x, -0.016, f + 0.138, w - 0.31, 0.044, 0.124, pn)
                box(x, -0.031, f + 0.263, w - 0.26, 0.093, 0.036, co)
        for side0 in [-1, 1]:
            box(x + side0 * (w / 2 - 0.088), -0.039, 0.31, 0.172, 0.236, 17.81, iv)
        if j % 2:
            cyl(x - w * 0.5 + 0.012, -0.164, 0.28, 0.061, 17.781, rb, 10)
            for k in range(5):
                box(x - w * 0.5, -0.151, floorz(k) + 0.59, 0.171, 0.163, 0.046, ir)
        lo = 17.34
        u = 19.375
        v = 21.143
        hi = 23.25
        box(x, -0.411, lo, w - 0.09, 1.747, u - lo, iv)
        box(x, -0.411, v, w - 0.09, 1.747, hi - v, iv)
        box(x, -0.384, lo - 0.057, w - 0.11, 1.694, 0.066, "檐底 | 灰泥")
        box(x, -0.051, 17.295, w - 0.18, 0.364, 0.069, ds)
        for side0 in [-1, 1]:
            box(x + side0 * (w / 2 - 0.234), -0.416, u, 0.381, 1.735, v - u, iv)
            box(x + side0 * (w / 2 - 0.068), -0.413, hi, 0.118, 1.72, 0.077, co)
        win(x, u, w - 0.847, v - u, 8, False, 0.305, -0.005)
        for sgn in [-1, 1]:
            box(x + sgn * (w / 2 - 0.237), 0.176, u, 0.395, 0.39, v - u, iv)
        box(x, -0.514, u - 0.048, w - 0.851, 1.567, 0.061, co)
        box(x, -0.478, hi, w - 0.076, 1.688, 0.061, co)
        if j:
            box(x - w / 2, -0.372, lo, 0.109, 1.817, hi - lo, bm)
        box(x, -0.216, hi + 0.06, w - 0.078, 0.641, 0.014, bm)
    flush("广场北门 · 独立挑窗与凹入门洞" if door else "广场东段 · 三组独立挑窗与竖缝", 0.004)
    at()


nfront(0.04, 46.66, 6, True)
nfront(52.99, 74.35, 3)
# L in plan, with a rounded north end suspended over the entrance.
p = [(46.59, 5.11), (54.0, 5.11), (54.0, 10.34), (50.6, 10.34), (50.6, 14.13)] + [
    (48.595 + 2.005 * cos(t), 14.13 + 2.005 * sin(t)) for t in np.linspace(0, pi, 49)[1:]
]
poly(p, N6-.135, 26.181-N6+.135, wt)
# The rounded projection is hollow above the first landing.
for a,b in zip(p[5:-1],p[6:]):
    if abs((a[0]+b[0])/2-48.595) > .59:
        line(a,b,.181,2.27,N6-2.27,wt)
for a,b in [(2.27,4.12)]+[(6.27+3.89*k,min(N6,8.01+3.89*k)) for k in range(5)]:
    box(48.595,16.08,a,1.23,.207,b-a,wt)
for x in (46.59,50.6):
    box(x,12.195,2.27,.183,3.87,N6-2.27,wt)
box(48.595,14.08,.02,4.11,.151,2.25,wt)
roof(p, 26.24, rf, 0.304, 0.153)
for a, b in zip(p, p[1:] + p[:1]):
    line(a, b, 0.157, 26.34, 0.234, bm)
rt(50.57, 53.02, 10.32, 15.75, 0.018, 22.997, dk)
at(52.99, 15.85, pi)
for k in range(6):
    u = 1.19 + k * 3.386
    win(1.197, u, 2.304, 1.887, 3, k == 0, 0.028, -0.105, dk)
    box(1.205, 0.049, u + 1.898, 2.403, 0.224, 1.472, "英才 | 窗下积灰")
for x in [0.011, 2.403]:
    box(x, 0.042, 0.012, 0.208, 0.54, 23.38, iv)
box(1.219, 0.157, 22.79, 2.493, 0.75, 3.31, wt)
win(1.17, 23.97, 1.379, 1.363, 2, False, 0.026, -0.274)
for k in range(5):
    z = 4.12 + k * 3.89
    win(4.424, z, 1.116, 2.15, 2, False, 0.041, -0.351, dk)
    for side0 in [-1, 1]:
        box(4.424 + side0 * 0.589, -0.164, z, 0.078, 0.379, 2.15, wt)
    for z0 in [z - 0.071, z + 2.133]:
        box(4.424, -0.15, z0, 1.258, 0.426, 0.083, wt)
at()
rt(50.68, 52.98, 10.24, 15.51, 22.89, 0.42, co)
rt(50.67, 52.97, 10.25, 15.77, 23.31, 0.025, bm)
flush("北侧梯间 · L形屋面、悬空圆头与内退方窗")
