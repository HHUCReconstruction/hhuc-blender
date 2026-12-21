changed = []
group("88 | 景石 · 若水广场与心系河海")


def remove9(o):
    changed.append(o.name)
    bpy.data.objects.remove(o, do_unlink=True)


SX = tree0("心系河海 · 原石")
ST = SX.matrix_world.copy()
me = SX.data
xyzw = np.empty((len(me.vertices), 3), "f")
me.vertices.foreach_get("co", xyzw.ravel())
sx, sy, sz = xyzw.T.copy()
ax = sx / 1.095
az = (sz - 0.778) / 0.985
front = np.clip((0.162 - sy) / 0.348, 0, 1)
rear = np.clip((sy + 0.045) / 0.79, 0, 1)
# Preserve all V7 engraved contours. Increase the curvature even through the carved field.
delta = (
    0.198 * ax**2
    + 0.094 * az**2
    + 0.093 * az
    + 0.041 * ax * az
    + 0.039 * np.sin(3.63 * sx + 1.26 * sz)
    + 0.018 * np.sin(7.6 * sz - 3.1 * sx)
    + 0.008 * np.cos(13.6 * sx + 5 * sz) * np.sin(11.6 * sz)
)
xyzw[:, 1] = (
    sy * 1.34
    - 0.042
    + delta * (0.89 - 0.48 * rear)
    + 0.29 * rear
    + 0.055 * np.sin(4.68 * sz + sx * 2) * rear
)
xyzw[:, 0] = (
    sx * (1.003 + 0.047 * rear + 0.048 * np.maximum(0, -az))
    + 0.092 * rear
    - 0.054 * az * az
    + 0.009 * np.sin(sz * 18.3 + sx * 9)
)
xyzw[:, 2] = (
    sz
    - 0.031
    + 0.076 * rear
    + 0.049 * np.sin(3.932 * sx + 0.36) * np.maximum(0, az) ** 2
    + 0.031 * ax
    - 0.027 * ax**2
    + 0.013 * np.cos(7.23 * sx + 2.44 * sz)
)
me.vertices.foreach_set("co", xyzw.ravel())
me.update()
changed.append(SX.name)
SX["石形"] = "V9 按正侧照片增大前拱与后背，石肩高低不等。保留原稿槽线。"
SX["外包尺寸 m"] = (xyzw.max(0) - xyzw.min(0)).tolist()
print("Heart", list(SX["外包尺寸 m"]), flush=True)
og = tree0("若水广场 · 不规则赭色主石")
BR = P @ pose(6.4, 46.5, -0.054, radians(-3)) @ Matrix.Rotation(-0.103, 4, "X")
print("Check Ruoshui frame", list(BR.inverted() @ og.matrix_world.translation), flush=True)
assert (BR.inverted() @ og.matrix_world.translation).length < 2
for ob in list(s.objects):
    if ob.name.startswith(("石刻 · ", "若水广场 · 不规则赭色主石", "题名石 · 左右两块配石")):
        remove9(ob)
T = BR
rr = np.load(D / "proof/ruoshui.npz")
q = rr["pos"]
ed = rr["ed"]
r = rr["rho"]
d = rr["dist"]
x = (q[:, 0] - 290) * 0.00538
z = (353 - q[:, 1]) * 0.00538
z += (
    0.042 * np.sin(4.65 * x - 1.11 * z) * r**2
    + 0.022 * np.cos(9 * x + 3 * z) * r**4
    - 0.048 * (1 - np.minimum(1, z * 4))
)
x += 0.023 * np.sin(7 * z + 1.8 * x) * r**2
y = (
    -0.328
    + 0.827 * (1 - np.sqrt(np.maximum(0, 1 - r**2.47)))
    + 0.132 * (z - 0.67)
    + 0.068 * x
    + 0.046 * np.sin(4 * x - 2 * z + 0.68)
    + 0.022 * np.sin(9 * z - 3 * x)
    + 0.016 * np.sin(13 * x + 4 * z) * np.cos(7 * z)
    + 0.0072 * np.cos(27 * x - 20 * z) * np.cos(9 * x + 26 * z)
)
y += 0.0096 * (1 - np.exp(-np.maximum(0, d) / 1.238))
v = np.c_[x, y, z].tolist()
ff = rr["f"].tolist()
mm = np.where(rr["gold"], "碑文 | 描金", "花岗岩 | 赭色题名石").tolist()
last = ed.tolist()
m = len(last)
for j, (w, zs, depth) in enumerate(
    [
        (0.996, 1.01, 0.076),
        (0.965, 0.997, 0.196),
        (0.918, 0.923, 0.37),
        (0.812, 0.856, 0.525),
        (0.708, 0.737, 0.644),
        (0.536, 0.615, 0.775),
        (0.32, 0.372, 0.858),
        (0.106, 0.107, 0.919),
    ]
):
    a = x[ed]
    b = z[ed]
    noise9 = 0.024 * np.sin(7 * a + 4 * b + j * 0.61) + 0.023 * np.cos(4.63 * a - 5.5 * b + 0.283 * j)
    u = a * (w + noise9 * 0.514) + 0.079 * (1 - w)
    h = (b - 0.714) * (zs + noise9 * 0.4) + 0.714 - 0.09 * (1 - zs)
    p = 0.499 + depth + (y[ed] - 0.499) * w + noise9 * 0.52
    idx = list(range(len(v), len(v) + m))
    v.extend(np.c_[u, p, h].tolist())
    for k in range(m):
        t = (k + 1) % m
        ff.append((last[k], last[t], idx[t], idx[k]))
        mm.append("花岗岩 | 赭色题名石")
    last = idx
v.append([0.073, 1.427, 0.619])
for j in range(m):
    ff.append((last[j], last[(j + 1) % m], len(v) - 1))
    mm.append("花岗岩 | 赭色题名石")
ob = mesh("若水广场 · 原笔阴刻与圆拱石背", v, ff, mm, True)
ob["题字来源"] = "V2 近照原笔轮廓，保留署名与题记，重算曲面刻槽"
ob["刻金面数"] = int(rr["gold"].sum())
ob["外包尺寸 m"] = np.ptp(np.array(v), axis=0).tolist()
print("Ruoshui", ob["刻金面数"], list(ob["外包尺寸 m"]), flush=True)
for idx, (u, v, w, d, h) in enumerate(
    [
        (-2.075, 0.369, 1.23, 1.05, 0.935),
        (1.673, 0.301, 1.47, 1.187, 1.157),
        (-1.568, 0.072, 0.406, 0.364, 0.292),
    ]
):
    boulder(
        "若水广场 · 入土配石",
        BR @ pose(u, v, -h * 0.339, 0.43 - idx * 0.508),
        round9(),
        w,
        d,
        h,
        "花岗岩 | 园石",
        power=0.72,
    )
T = BR
for i in range(25):
    x = R(-2.63, 2.508)
    plant(
        x, R(-0.586, -0.33), R(0.097, 0.188), R(0.235, 0.445), 0.039, tree0("麦冬 · 林缘"), "石根 · 麦冬"
    )
T = HD
