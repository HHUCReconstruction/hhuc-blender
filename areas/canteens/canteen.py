T = SEA
group("93 | 海苑餐厅 · 三层就餐区与售餐窗")
# Individually modelled chairs, benches and tables, with clear central aisle.
for j in range(3):
    z = 0.589 + 4.381 * j
    for u in range(7):
        x = (u - 3) * 4.976
        box(x, 4.01, z, 4.966, 1.036, 0.952, cream0)
        box(x, 3.903, z + 0.894, 4.965, 1.576, 0.114, steel)
        box(x, 5.417, z, 4.957, 0.146, 3.377, slate)
        for i in range(4):
            a = x + 1.065 * (i - 1.5)
            box(a, 4.009, z + 1.007, 1.049, 0.038, 1.392, clear9)
            box(a, 3.992, z + 1.692, 1.085, 0.093, 0.054, metal)
            box(a - 0.524, 3.966, z + 0.985, 0.048, 0.083, 1.568, metal)
            box(a, 4.122, z + 1.003, 1.051, 0.566, 0.034, curb)
            for r in [-0.25, 0.25]:
                box(a + r, 3.601, z + 1.009, 0.445, 0.524, 0.084, alu)
                box(a + r, 3.609, z + 1.092, 0.403, 0.486, 0.009, choice([rwood, ochre, slate, dark]))
            box(a, 4.438, z + 1.984, 0.978, 0.802, 0.491, alu)
            box(a, 4.021, z + 2.407, 0.946, 0.184, 0.406, shadow)
        box(x, 3.764, z + 2.377, 4.84, 0.545, 0.21, metal)
        box(x, 3.826, z + 2.59, 4.879, 0.674, 1.5, cream0)
        if j < 2:
            pic10(
                x,
                3.482,
                z + 2.61,
                4.716,
                0.568,
                "menu" + str(([4, 5, 3, 4, 3, 5, 4] if j == 0 else [2, 0, 1, 0, 2, 1, 0])[u]),
            )
        else:
            box(x, 3.423, z + 2.601, 1.46, 0.117, 0.808, dark)
            box(x, 3.346, z + 2.651, 1.347, 0.035, 0.698, "河苑 · 蓝檐")
        for u1 in [-2.419, 2.419]:
            box(x + u1, 3.794, z, 0.184, 1.67, 4.181, slab)
        if u % 2 == 0:
            for m in [-0.66, 0.66]:
                box(x + m, 3.123, z + 0.765, 0.102, 0.064, 0.546, slate)
                box(x + m, 3.11, z + 1.247, 0.198, 0.098, 0.164, seal)
    for x in [-14.941, -9.97, -4.982, 0, 4.982, 9.97, 14.94]:
        for y in [1.99, -6.912, -11.083]:
            if hypot(x, y - yc) > rr - 0.75:
                continue
            box(x, y, z, 0.595, 0.605, 4.124, cream0)
            box(x, y, z, 0.626, 0.635, 0.242, steel0)
            if y > 1:
                pic10(x, y - 0.309, z + 1.181, 0.433, 0.656, "notice")
            if j == 1 and y > 1:
                box(x, y - 0.408, z + 2.32, 1.353, 0.161, 0.803, dark)
                box(x, y - 0.495, z + 2.382, 1.244, 0.027, 0.68, shadow)
        stop = yc - sqrt(rr**2 - x * x) + 0.618
        box(x, (stop + 4.761) / 2, z + 3.914, 0.991, 4.761 - stop, 0.179, [steel0, inkblue, frost][j])
        if j == 0:
            for r in np.arange(stop + 0.1, 4.62, 0.176):
                box(x, r, z + 3.894, 0.986, 0.018, 0.028, alu)
            for r in range(5):
                box(x + 0.171 * (r - 2), (stop + 4.761) / 2, z + 3.88, 0.019, 4.761 - stop, 0.026, seal)
        for y in np.arange(2.38, stop, -4.678):
            if hypot(x + 2.36, y - yc) > rr - 1.05:
                continue
            a = x + 2.361
            box(a, y, z + 4.011, 0.638, 0.639, 0.092, fr)
            box(a, y, z + 3.995, 0.564, 0.572, 0.018, lamp10)
            for k in range(4):
                box(a + (k - 1.5) * 0.124, y, z + 3.986, 0.016, 0.58, 0.019, alu)
            if j < 2:
                cyl(a, y - 1.847, z + 3.427, 0.025, 0.677, white, 8)
                cyl(a, y - 1.847, z + 3.36, 0.127, 0.146, white, 12)
                for t in np.linspace(0.04, tau + 0.04, 3, endpoint=False):
                    line(
                        (a, y - 1.847),
                        (a + 0.68 * cos(t), y - 1.847 + 0.68 * sin(t)),
                        0.126,
                        z + 3.391,
                        0.032,
                        metal,
                    )
            if j == 1:
                cyl(x, y, z + 3.18, 0.029, 0.761, dark, 9)
                for t in np.linspace(0.11, pi + 0.11, 3, endpoint=False):
                    rod(
                        (x + 0.682 * cos(t), y + 0.682 * sin(t), z + 3.07),
                        (x - 0.682 * cos(t), y - 0.682 * sin(t), z + 3.368),
                        0.014,
                        dark,
                    )
                    for k in [-1, 1]:
                        globe(
                            x + k * 0.682 * cos(t),
                            y + k * 0.682 * sin(t),
                            z + 3.217 - 0.149 * k,
                            0.084,
                            metal,
                        )
            if j == 0 and int(x) % 3 == 0:
                cyl(x, y, z + 3.041, 0.009, 0.929, "旗帜", 6)
                for k in [-1, 1]:
                    for u in [-1, 1]:
                        rod((x + 0.214 * k, y, z + 3.15), (x, y, z + 3.15 + 0.218 * u), 0.027, "旗帜", 6)
                cyl(x, y, z + 2.532, 0.032, 0.391, "旗帜", 8)
    if j == 2:
        for y in [1.075, -3.234, -7.386]:
            for x in np.arange(-15, 15, 0.489):
                if hypot(x, y - yc) > rr - 0.73:
                    continue
                h = z + 3.35 + 0.428 * abs(sin(0.364 * x))
                box(x, y, h, 0.244, 0.008, 0.169, "旗帜")
                box(x - 0.077, y - 0.008, h + 0.108, 0.036, 0.007, 0.037, brass)
                rod(
                    (x, y, h + 0.167),
                    (x + 0.49, y, z + 3.517 + 0.428 * abs(sin(0.364 * (x + 0.49)))),
                    0.007,
                    fr,
                    5,
                )
    for i1, x in enumerate(
        [-14.36, -11.84, -9.26, -6.69, -4.16, -1.711, 1.711, 4.16, 6.69, 9.26, 11.84, 14.36]
    ):
        for i2, y in enumerate([-0.44, -3.321, -6.156, -8.989, -11.82]):
            if hypot(abs(x) + 1.153, y - 1.022 - yc) > rr - 0.25 or (abs(x) < 2.8 and y < -8.5):
                continue
            if any(
                abs(x - a) < 1.104 and abs(y + 6.912) < 1.011
                for a in [-14.94, -9.97, -4.982, 0, 4.982, 9.97, 14.94]
            ):
                continue
            mt = steel0 if j == 0 else alu if j == 1 else wood
            box(x, y, z + 0.746, 1.695, 0.824, 0.056, fl if j < 2 else wood)
            if j == 2:
                box(x, y, z + 0.803, 1.696, 0.828, 0.011, clear9)
            if j < 2:
                box(x + 0.556, y - 0.227, z + 0.803, 0.314, 0.2, 0.002, "河苑 · 蓝檐")
                box(x + 0.557, y - 0.22, z + 0.806, 0.236, 0.122, 0.001, metal)
            for k in [-1, 1]:
                a = x + k * 0.463
                if j == 1:
                    box(a, y, z + 0.024, 0.093, 1.66, 0.076, alu)
                    box(a, y, z, 0.136, 0.176, 0.763, metal)
                for t in [-1, 1]:
                    b = y + 0.726 * t
                    if j != 1:
                        box(a + 0.237 * k, y + 0.286 * t, z, 0.058, 0.062, 0.754, mt)
                    if j == 1:
                        cyl(a, b, z + 0.014, 0.053, 0.436, alu, 8)
                        cyl(a, b, z + 0.412, 0.197, 0.064, nseat, 18)
                    else:
                        for r in [-1, 1]:
                            for k2 in [-1, 1]:
                                rod(
                                    (a + 0.203 * r, b + 0.199 * k2, z),
                                    (a + 0.189 * r, b + 0.18 * k2, z + 0.464),
                                    0.022,
                                    mt,
                                    7,
                                )
                            rod(
                                (a + 0.189 * r, b + 0.194 * t, z + 0.35),
                                (a + 0.19 * r, b + 0.265 * t, z + 0.899),
                                0.019,
                                mt,
                                7,
                            )
                        box(a, b, z + 0.43, 0.451, 0.439, 0.052, seat if j == 0 else rwood)
                        thick(
                            (a, b + 0.223 * t, z + 0.573),
                            (a, b + 0.269 * t, z + 0.901),
                            0.455,
                            0.039,
                            seat if j == 0 else rwood,
                        )
    flush("海苑 · " + str(j + 1) + " 层餐区、档口与吊顶", 0.004)
    for x in [-11, -3.5, 4.1, 11.5]:
        for y in [-0.28, -6.24]:
            area(
                "海苑餐区 · 灯盘",
                (x, y, z + 3.781),
                281 if j != 2 else 276,
                4.22,
                (1, 0.903, 0.798) if j == 2 else (0.91, 0.957, 1),
            )
    for x in [-8.03, 0, 8.03]:
        area("档口照明", (x, 2.714, z + 3.471), 108, 3.38, (1, 0.9, 0.82), (x, 4.016, z + 0.83))
