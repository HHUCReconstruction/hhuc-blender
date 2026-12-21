group("76 | 若水广场 · 人文河海水景与卵石路")
T = A
turf = "溪岸 · 修剪草坪"
moss = "溪岸 · 苔与土"
shade(moss, "213412", "657430", 0.86, 17, 0.0046)
p = shade(turf, "294d12", "73981d", 0.79, 2.34, 0.0021)
nodes(M[turf])
tc = node("TexCoord", -1500, -660).outputs["Object"]
f = noise(tc, 111, -1150, -633, 3)
link(
    mult(p.inputs[0].links[0].from_socket, ramp(f, "314814", "ffffad", -676, -633), 0.53, -315, 387),
    p.inputs[0],
)
water = "镜水 · 树荫与微波"
p = mat(water, "0c211e", 0.127, 0.291)
p.inputs["IOR"].default_value = 1.334
p.inputs["Coat Weight"].default_value = 0.38
p.inputs["Coat Roughness"].default_value = 0.087
tc = node("TexCoord", -1640, 80).outputs["Object"]
uv = node("VectorMath", -1400, -60)
uv.operation = "MULTIPLY"
uv.inputs[1].default_value = (1.53, 4.88, 1)
link(tc, uv.inputs[0])
v = uv.outputs[0]
f = noise(v, 2.14, -1170, -90, 5)
vsmall = noise(v, 14, -1107, -382, 3)
bump(p, vsmall, 0.0011, 0.236, bump(p, f, 0.0052, 0.46))
link(ramp(noise(tc, 2.36, -1036, 301, 4), "0a1411", "364027", -697, 264), p.inputs[0])


def pool_edge(t):
    # Front edge curves around the small projection of pale stone at right.
    r = cos(t)
    st = sin(t)
    x = -0.75 + 5.627 * r + 0.158 * cos(7 * t + 0.7) + 0.114 * sin(4 * t)
    y = (
        6.688
        + 1.31 * st
        + 0.37 * sin(x * 1.066 + 0.2)
        + 0.165 * cos(x * 2.45 + 0.73)
        + 0.087 * cos(9 * t)
    )
    return x, y


def falloff(x, y):
    r = ((x + 0.75) / 5.627) ** 2 + (
        (y - 6.688 - 0.37 * sin(x * 1.066 + 0.2) - 0.165 * cos(x * 2.45 + 0.73)) / 1.31
    ) ** 2
    return min(1, max(0, (r - 0.824) * 2.245))


def ground(x, y):
    z0 = lawn(x, y)
    if y < 2.58:
        z0 = min(z0, max(-0.16, 0.015 + (y - 2.41) * 1.06))
    return -0.083 + (z0 + 0.083) * falloff(x, y)


# Cut back at the existing path ends, then meet their levels.
def terrain_z(x, y):
    t = min(1, max(0, (y - 8.33) / 1.92))
    return (1 - t) * ground(x, y) - 0.131 * t


xs = np.linspace(-14.873, 14.18, 294)
ys = np.linspace(2.31, 10.519, 122)
vtx = []
surf = []
ms = []
for j, y in enumerate(ys):
    for i, x in enumerate(xs):
        xx = x + R(-0.024, 0.024) if i and i < len(xs) - 1 else x
        yy = y + R(-0.018, 0.018) if j and j < len(ys) - 1 else y
        vtx.append((xx, yy, terrain_z(xx, yy) + R(-0.003, 0.003)))
        if j * i:
            a = j * len(xs) + i
            surf.append((a - len(xs) - 1, a - len(xs), a, a - 1))
            ms.append(turf if falloff(xx, yy) > 0.77 else moss)
mesh("池畔 · 下凹岸坡及通向广场的草坪", vtx, surf, ms, True, fix=False)
# Water is visible only in the recessed part of the terrain.
box(-0.75, 6.628, -0.071, 12.071, 4.59, 0.047, water)
flush("人文河海 · 一泓浅水")
rocks = []
for i, (c, d) in enumerate(
    [
        ("555753", "bdbbb1"),
        ("565657", "c5c2b4"),
        ("484945", "817e77"),
        ("7c8080", "ddd8cb"),
        ("767572", "c1c1b8"),
        ("44453c", "817e70"),
        ("56514d", "9b9486"),
    ]
):
    n = "皱石 · 石灰岩 %02d" % i
    p = shade(n, c, d, 0.743, 6.44, 0.011)
    rocks.append(n)
    nodes(M[n])
    v = node("TexCoord", -1520, -510).outputs["Object"]
    vec = node("VectorMath", -1230, -612)
    vec.operation = "MULTIPLY"
    vec.inputs[1].default_value = (3.43, 2.21, 0.81)
    link(v, vec.inputs[0])
    ridges = noise(vec.outputs[0], 6.1, -930, -698, 5)
    link(
        mult(
            p.inputs[0].links[0].from_socket,
            ramp(ridges, "423f36", "f5f6f3", -670, -712, 0.326, 0.589),
            0.55,
            -209,
            327,
        ),
        p.inputs[0],
    )
    bump(p, ridges, 0.024, 0.59, p.inputs["Normal"].links[0].from_socket)


def ico(level):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=level, radius=1)
    bm.verts.ensure_lookup_table()
    bm.verts.index_update()
    v = np.array([p.co[:] for p in bm.verts])
    f = np.array([[v.index for v in face.verts] for face in bm.faces])
    bm.free()
    return v, f


stoneforms = [ico(2), ico(3), ico(4)]


def stonebatch(info, name):
    vs = []
    fs = []
    cols = []
    for x, y, z, w, d, h, angle, j, level in info:
        v, f = stoneforms[level]
        vx, vy, vz = v.T
        r = R(0, tau)
        perturb = (
            1
            + 0.126 * np.sin(vx * 4.71 + r) * np.cos(vz * 3.85 + vy * 2.31)
            + 0.082 * np.cos(vy * 8.32 - r + vx * 2.27) * np.sin(vz * 6.19 - r)
            + 0.068 * np.sin(vx * 9.2 + vy * 9.62 + r)
            + rng.normal(0, 0.041, len(v))
        )
        vx1 = (vx * perturb + vz * R(-0.28, 0.24)) * w
        vy1 = (vy * perturb + vz * R(-0.23, 0.28)) * d
        v1 = np.c_[
            x + vx1 * cos(angle) - vy1 * sin(angle),
            y + vx1 * sin(angle) + vy1 * cos(angle),
            z + vz * perturb * h,
        ]
        fs.extend((f + len(vs)).tolist())
        vs.extend(v1.tolist())
        cols.extend([rocks[j]] * len(f))
    return mesh(name, vs, fs, cols, False, fix=False)


run_part("stones8")


# Embedded aggregate path, shallow curves running behind the elevated bed.
def path_y(x):
    return (
        3.021
        + 0.523 * exp(-(((x + 0.27) / 3.14) ** 2))
        + 0.082 * sin(0.976 * x + 0.043)
        + 0.043 * sin(x * 2.13 + 0.458)
        + 0.117 * exp(-(((x + 5.212) / 2.71) ** 2))
        - 0.084 * max(0, abs(x) - 6)
    )


def path_w(x):
    return 1.179 + 0.066 * sin(1.353 * x) + 0.258 * exp(-(((x + 0.22) / 3.819) ** 2))


def path_z(x, y):
    return max(0.012, lawn(x, y) + 0.008)


wash = "卵石路 · 米色水洗石"
p = shade(wash, "806246", "dac19e", 0.78, 5, 0.004)
vp = []
ff = []
for i, x in enumerate(np.linspace(-12.412, 11.673, 308)):
    for j in range(6):
        y = path_y(x) + (j / 5 - 0.5) * path_w(x)
        vp.append((x, y, path_z(x, y)))
        if i and j:
            k = i * 6 + j
            ff.append((k - 7, k - 1, k, k - 6))
ob = mesh("沿溪卵石路 · 水洗石垫层", vp, ff, wash, True, fix=False)
sol = ob.modifiers.new("砂浆", "SOLIDIFY")
sol.thickness = 0.066
peb = []
for i, (a, b) in enumerate(
    [
        ("635444", "ac8555"),
        ("a58c6e", "e6d0aa"),
        ("836f56", "cab296"),
        ("887f6d", "c2997e"),
        ("796658", "a48768"),
        ("b4a189", "f5e5cd"),
        ("83745e", "b29a80"),
    ]
):
    n = "溪边细砾 · %02d" % i
    peb.append(n)
    shade(n, a, b, 0.733, 42, 0.0018)
pebble_materials = peb
component("pebbles")
pos = []
sizes = []
angles = []
mi = []
for i, x in enumerate(np.arange(-12.33, 11.656, 0.048)):
    for dy in np.arange(-path_w(x) * 0.5 + 0.016, path_w(x) * 0.5 - 0.016, 0.038):
        u = x + R(-0.006, 0.006)
        v = path_y(x) + dy + R(-0.009, 0.009) + 0.017 * (i % 2)
        pos.append([u, v, path_z(u, v) - 0.005])
        sizes.append([R(0.017, 0.03), R(0.012, 0.021), R(0.007, 0.014)])
        angles.append(R(-1.46, 1.461))
        mi.append(random.randrange(len(peb)))
stonesmesh("细砾 · 林下浅色卵石小路", pos, sizes, angles, mi)
T = A
