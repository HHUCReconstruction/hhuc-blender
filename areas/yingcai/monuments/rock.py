group("71 | 英才楼 · 心系河海题名石")
T = S
granite = "题名石 · 褐红色花岗岩"
gild = "题名石 · 刻槽贴金"
p = mat(granite, "544442", 0.79)
v = node("TexCoord", -1680, 15).outputs["Object"]
vector = node("VectorMath", -1440, 180)
vector.operation = "MULTIPLY"
vector.inputs[1].default_value = (6.7, 3.3, 0.75)
link(v, vector.inputs[0])
wash = noise(vector.outputs[0], 2.52, -1210, 240, 5)
sand = noise(v, 157, -1270, -33, 4)
stone = noise(v, 4.76, -1260, 591, 5)
pit = noise(v, 62, -1261, -381, 4)
tone = mult(
    ramp(stone, "3a3131", "806a5f", -943, 575, 0.21, 0.764),
    ramp(wash, "534444", "ffede1", -953, 269, 0.35, 0.66),
    0.783,
    -620,
    501,
)
tone = mult(tone, ramp(sand, "513e36", "fff3ea", -914, -99, 0.296, 0.675), 0.84, -422, 271)
light = node("MixRGB", -181, 280)
light.blend_type = "ADD"
light.inputs[0].default_value = 0.48
link(tone, light.inputs[1])
link(ramp(sand, "000000", "bfa896", -672, -198, 0.62, 0.79), light.inputs[2])
link(light.outputs[0], p.inputs[0])
bump(p, sand, 0.0029, 0.59, bump(p, pit, 0.0065, 0.51))
p = shade(gild, "c08127", "ffd574", 0.38, 37, 0.00042, 0.69)
p.inputs["Coat Weight"].default_value = 0.18
data = np.load(D / "proof/relief.npz")
u = data["u"]
t = data["t"]
di = data["dist"]
ed = data["ed"]
# The public face and its irregular shoulders share the actual same vertex loops as the carved letters.
a = 2 * u - 1
v = 2 * t - 1
qa = np.maximum(0, (np.abs(a) - 0.41) / 0.59)
qt = np.maximum(0, (t - 0.524) / 0.476)
# Elliptical shoulder map. Both axes stay monotonic up to the outer rim.
x = (
    1.089 * (a - 0.59 * np.sign(a) * qa * (1 - np.sqrt(1 - 0.465 * qt**2))) * (1 - 0.063 * (1 - t) ** 6)
    + 0.013 * np.sin(t * 6 + 0.8) * abs(a) ** 3
)
z = (
    0.005
    + 1.766 * (t - 0.476 * qt * (1 - np.sqrt(1 - 0.441 * qa**2)))
    - 0.044 * t**2 * a
    - 0.043 * t**5 * a**2
    + 0.009 * np.sin(a * 5 + 0.51) * t**6
)
sv = data["faces"]
dv1 = np.diff(x[sv], axis=1)
dv2 = np.diff(z[sv], axis=1)
jac = dv1[:, 0] * dv2[:, 1] - dv1[:, 1] * dv2[:, 0]
print("Projected face check", len(jac), int(np.sum(jac < 0)), float(np.min(abs(jac))), flush=True)
y = (
    -0.361
    + 0.077 * x * x
    + 0.042 * (z - 0.52) ** 2
    + 0.106 * abs(a) ** 6
    + 0.048 * v**8
    + 0.016 * np.sin(3.27 * x + z * 1.6)
    + 0.009 * np.sin(6.6 * x - z * 1.3)
    + 0.004 * np.cos(15 * x + z * 6.6)
    + 0.0027 * np.sin(35 * x - 12 * z) * np.sin(17 * z + 15 * x)
)
# Millimetre-scale V-cut. The edge of the gilding follows the contours even for the seal-size date.
depth = np.where(di > 0, 0.00052 + 0.0118 * (1 - np.exp(-di * 0.093)), 0)
y += depth
vtx = np.c_[x, y, z]
f = data["faces"].tolist()
cols = data["gold"].astype("i").tolist()
pts = vtx.tolist()
per = len(ed)
last = ed.tolist()
for q, (stretch, sy, sz, dz) in enumerate(
    [
        (1.024, 0.006, 1.04, -0.008),
        (1.038, 0.112, 1.065, -0.011),
        (1.031, 0.235, 1.053, -0.014),
        (0.978, 0.372, 0.988, -0.032),
        (0.878, 0.48, 0.914, -0.041),
        (0.61, 0.607, 0.71, -0.078),
        (0.295, 0.68, 0.44, -0.104),
    ]
):
    xx = x[ed]
    zz = z[ed]
    ripple = (
        np.sin(xx * 12 - zz * 5 + q)
        + 0.43 * np.cos(zz * 14 + xx * 11 + 0.3 * q)
        + 0.31 * np.sin(zz * 25 + xx * 24)
    ) * 0.014
    yy = y[ed] + 0.071 if q == 0 else sy + 0.024 * np.sin(xx * 4 + zz * 6 + q) + ripple
    xp = xx * (stretch + 0.7 * ripple) + 0.025 * q / 6 * np.sin(zz * 3)
    zp = (zz - 0.75) * (sz + ripple) + 0.75 + dz
    row = np.c_[xp, yy, zp].tolist()
    curr = list(range(len(pts), len(pts) + per))
    pts.extend(row)
    for j in range(per):
        k = (j + 1) % per
        f.append((last[j], last[k], curr[k], curr[j]))
        cols.append(0)
    last = curr
pts.append([0.025, 0.725, 0.725])
for j in range(per):
    f.append((last[j], last[(j + 1) % per], len(pts) - 1))
    cols.append(0)
ob = mesh("心系河海 · 原石及阴刻金字", pts, f, [gild if c else granite for c in cols], True)
ob["题名"] = "心系河海"
ob["贺词"] = "贺母校办学二十周年"
ob["赠者"] = "河海大学常州校友  /  常州河海创业促进中心  赠"
ob["落款"] = "二〇〇六年十一月廿六日"
ob["提取自"] = "script.png · 原笔形与各行相对位置，未以字体替换"
ob["最大槽深/mm"] = float(depth.max() * 1000)
ob["石形"] = "根据西北角近照拟合正面和肩部，背厚及埋入量推定"
print("Inscription", len(pts), len(f), sum(cols), max(depth), flush=True)
del pts, cols, f, vtx, data
T = Y
