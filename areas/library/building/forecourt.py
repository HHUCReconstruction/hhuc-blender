group("68 | 图书馆 · 檐部收口和塔楼细节")
at()
# New outline, read from the same tight aerial crop as the entrance roof. The recessed landing meets the ramp at +0.706.
tile("馆 | 广场拼方", "a79e91", "c6bbab", "726d65", 0.629, 0.629, 0.006)
tile("馆 | 灰色踏面", "898479", "b9b0a3", "75706a", 0.815, 0.517, 0.004)
for k in range(4):
    t = k * 0.379
    p = [
        (30.41, 80.073 + t * 0.66),
        (35.457 + t * 0.283, 79.001 + t),
        (45.865 - 0.306 * t, 78.981 + t),
        (54.175 - t, 85.821 + t * 0.463),
        (54.175 - t, 96.61),
        (45.15, 96.842),
        (34.091, 89.673),
        (29.781, 83.052),
    ]
    z = 0.059 + 0.162 * k
    poly(p, z, 0.162, "馆 | 灰色踏面" if k != 3 else "馆 | 广场拼方")
    for i in range(4):
        a, b = p[i], p[i + 1]
        line(a, b, 0.058, z + 0.152, 0.016, "石材 | 浅灰")
        for f in np.linspace(0, 1, round(dist(a, b) / 0.928) + 1):
            x = a[0] * (1 - f) + b[0] * f
            y = a[1] * (1 - f) + b[1] * f
            rod((x, y, z + 0.001), (x, y, z + 0.151), 0.006, "缝隙", 6)
# Narrow darker stone strips inset into the top landing.
for a, b in [
    ((36.44, 80.35), (45.28, 80.35)),
    ((45.28, 80.35), (52.798, 86.437)),
    ((52.798, 86.437), (52.798, 96.36)),
    ((43.653, 81.152), (37.957, 89.62)),
]:
    line(a, b, 0.086, 0.707, 0.006, ze)
flush("四级斜切花岗岩台阶", 0.003)
# Front annex roof: vent caps and louvered enclosure immediately behind the display.
T = FR
for x, y in [(-15.41, -0.66), (-15.43, 1.568), (-12.531, 0.48)]:
    service_hatch(x, y, 2.927, 0.369)
box(-8.168, -0.516, 2.929, 3.645, 0.805, 0.267, "镀锌扁钢")
for x in np.arange(-9.897, -6.397, 0.098):
    box(x, -0.93, 2.946, 0.031, 0.077, 0.243, dk)
box(-8.167, -0.524, 3.201, 3.717, 0.917, 0.044, "石材 | 浅灰")
# Joints and sill flashing keep the lower and upper roof edges separate.
for xx in np.arange(-15.87, -11.26, 1.06):
    box(xx, 1.082, 2.927, 0.021, 4.025, 0.007, dk)
flush("低窗屋面 · 金属百叶和检修盖板")
at()
# A low wall and paving at the fan-shaped bend leading to the east pavement.
p = (
    [(53.969, 95.56), (56.294, 95.56)]
    + curvepts(56.294, 97.762, 2.202, -pi / 2, 0, 16)[1:]
    + [(58.496, 113.29), (54.108, 113.29)]
)
poly(p, 0.068, 0.037, "人行道 | 灰色联锁砖")
for a, b in zip(p[:-2], p[1:-1]):
    line(a, b, 0.176, 0.082, 0.059, st)
flush("转角圆弧路缘和东侧人行道")
