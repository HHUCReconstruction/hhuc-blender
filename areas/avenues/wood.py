# Scaffold geometry in local metres. +Y is the open road for the plane trees.
random.seed(782266)


def bark19(west):
    name = "校道 · " + ("深色纵裂皮" if west else "梧桐 · 青灰剥落皮")
    p = mat(name, "70665b", 0.846)
    tc = node("TexCoord", -1820, 170).outputs["Object"]

    def scaled(x, y, z):
        q = node("VectorMath", -1550, 240)
        q.operation = "MULTIPLY"
        link(tc, q.inputs[0])
        q.inputs[1].default_value = (x, y, z)
        return q.outputs[0]

    spot = noise(scaled(1.6, 1.6, 0.96), 3.92, -1320, 290, 4)
    v = noise(scaled(4.7, 4.7, 0.84), 10.7, -1310, -138, 4)
    flake = node("ValToRGB", -1060, 371)
    link(spot, flake.inputs[0])
    cr = flake.color_ramp
    cr.elements.remove(cr.elements[1])
    cr.interpolation = "EASE"
    for j, (a, b) in enumerate(
        [
            (0.24, "554b40"),
            (0.391, "71675b"),
            (0.406, "928572"),
            (0.446, "827b63"),
            (0.468, "b7ad93"),
            (0.513, "c1b591"),
            (0.526, "898974"),
            (0.572, "84806b"),
            (0.589, "b3ab93"),
            (0.638, "d9d1b0"),
            (0.661, "867963"),
        ]
    ):
        u = cr.elements.new(a) if j else cr.elements[0]
        u.position = a
        u.color = rgb(b)
    base = flake.outputs[0] if not west else ramp(spot, "45382e", "938a78", -901, 278, 0.27, 0.7)
    veins = ramp(v, "423b31", "fffaf0", -1003, -130, 0.32, 0.62)
    under = mult(base, veins, 0.82 if west else 0.52, -726, 254)
    sep = node("SeparateXYZ", -1235, -502)
    link(tc, sep.inputs[0])
    a = node("Math", -995, -380)
    a.operation = "MULTIPLY_ADD"
    link(spot, a.inputs[0])
    a.inputs[1].default_value = 0.137
    link(sep.outputs["Z"], a.inputs[2])
    mask = node("Math", -709, -376)
    mask.operation = "LESS_THAN"
    link(a.outputs[0], mask.inputs[0])
    mask.inputs[1].default_value = 1.136 if west else 1.208
    shell = mult(ramp(spot, "a69e8b", "f8f7ee", -745, -20, 0.21, 0.51), veins, 0.32, -503, -10)
    mix = node("MixRGB", -240, 183)
    link(mask.outputs[0], mix.inputs[0])
    link(under, mix.inputs[1])
    link(shell, mix.inputs[2])
    link(mix.outputs[0], p.inputs[0])
    if west:
        fiss = noise(scaled(11.2, 11.2, 1.276), 2.05, -1370, -838, 4)
        groove = ramp(fiss, "2f2922", "ffffff", -930, -819, 0.36, 0.478)
        link(mult(mix.outputs[0], groove, 0.865, -141, 381), p.inputs[0])
        bump(p, groove, 0.013, 0.89, bump(p, v, 0.006, 0.65))
    else:
        bump(p, v, 0.0045, 0.77, bump(p, spot, 0.008, 0.44))
    return name


barks = [bark19(False), bark19(True)]
tw19 = gr("校道 · 当年细枝", "3c3827", "807450", 21, 0.76)
saw = gr("校道 · 锯口", "403428", "968169", 36, 0.87)


def along19(p, t):
    u = t * (len(p) - 1)
    j = min(len(p) - 2, int(u))
    return p[j].lerp(p[j + 1], u - j)


def branch19(mm, a, b, r, s, n, k, amp, arc, mt):
    vec = b - a
    d = xy(atan2(vec.y, vec.x) + pi / 2, R(-1, 1) * amp * 2.1, arc)
    pts = [a]
    rs = [r]
    for j in range(1, n):
        t = j / n
        pts.append(a + vec * t + d * sin(pi * t) + jitter(amp) * 0.8)
        rs.append((s + (r - s) * (1 - t) ** 0.81) * R(0.92, 1.07))
    pts.append(b)
    rs.append(s)
    mm.tube(pts, rs, mt, k, 0.112 if r > 0.065 else 0.044)
    return pts


def scaffold(idx):
    west = idx >= 9
    name = ("西路阔叶" if west else "若水路梧桐") + " %02d" % idx
    m = Mesh13()
    sites = []
    skin = barks[int(west)]

    def spray(p, dr, sc):
        n = (dr.normalized() + jitter(0.25)).normalized()
        sc *= 0.96 if west else (0.66 if p.z < 5.25 else 0.855)
        sites.append(
            (
                p,
                tuple(orient(n).to_euler()),
                (R(0.89, 1.19) * sc, R(0.94, 1.14) * sc, R(0.89, 1.22) * sc),
                randint(0, 7),
            )
        )

    def knot(a, u, rad):
        l = R(1.01, 1.51) * rad
        v = u.normalized()
        b = a + v * l
        r = rad * R(0.67, 0.85)
        m.tube(
            [a - v * l * 0.31, a + v * l * 0.54, b, b + v * 0.01],
            [rad * 0.96, rad, r, r * 0.84],
            skin,
            12,
            0.105,
        )
        c, d = basis(v)
        m.polygon(
            [
                b + v * 0.009 + (c * cos(t * tau / 12) + d * sin(t * tau / 12)) * r * 0.883
                for t in range(12)
            ],
            saw,
        )

    def grow(a, b, r0, r1, n, k, amt, sag=0):
        return branch19(m, a, b, r0, r1, n, k, amt, sag, skin)

    fork = R(2.27, 2.86) if not west else R(2.17, 3.05)
    r = R(0.246, 0.328) if not west else R(0.218, 0.306)
    lean = xy(R(0, tau), R(0.058, 0.368))
    curve = xy(R(0, tau), R(0.035, 0.127))
    ht = [
        -0.19,
        0.016,
        0.14,
        0.327,
        0.566,
        0.891,
        1.26,
        1.63,
        fork - 0.21,
        fork,
        fork + 0.255,
        fork + 0.47,
    ]
    body = [lean * (z / fork) + curve * sin(pi * z / fork) + up * z + jitter(0.011) for z in ht]
    m.tube(
        body,
        [r * q for q in [1.52, 1.365, 1.21, 1.121, 1.075, 1.035, 1, 0.986, 1.065, 1.136, 1.022, 0.606]],
        skin,
        22,
        0.094,
    )
    for j in range(9):
        az = j * 0.698 + R(-0.14, 0.14)
        mid = xy(az, r * 0.72)
        a = body[2] + mid + up * R(0.105, 0.327)
        m.tube(
            [
                a,
                mid * 1.44 + up * 0.117,
                mid * 2.23 + up * 0.027,
                xy(az + R(-0.35, 0.35), R(0.62, 1.08), -0.068),
            ],
            [0.05, R(0.09, 0.159), R(0.051, 0.095), 0.017],
            skin,
            9,
            0.22,
        )
    for j in range(4):
        n = xy(R(0, tau), 1, R(0.07, 0.57))
        knot(body[choice([7, 8, 9, 10])] + n * r * 0.9, n, R(0.058, 0.113))
    # Old pollarded arms spread almost horizontally, then bear ascending leaders.
    count = randint(4, 5) if not west else randint(3, 5)
    az0 = pi / 2 + R(-0.36, 0.36)
    for j in range(count + 1):
        leader = j == count
        a = az0 + j * tau / count + R(-0.226, 0.226)
        origin = body[10 if leader else choice([8, 9, 9, 10])]
        factor = 0.735 if west else 1
        length = (R(2.65, 3.67) if j else R(3.37, 4.09)) * factor
        dz = R(1.38, 2.61) if not west else R(1.54, 2.48)
        if leader:
            length = R(0.49, 1.385)
            dz = R(3.45, 4.52)
        elbow = origin + xy(a, length * 0.437, dz * R(0.274, 0.571)) + jitter(0.146)
        top = origin + xy(a + R(-0.217, 0.217), length, dz)
        w = r * R(0.55, 0.76)
        lower = grow(origin, elbow, w, w * 0.687, 5, 14, 0.059, R(-0.059, 0.095))
        arm = lower + grow(elbow, top, w * 0.74, w * 0.384, 6, 12, 0.076, -0.159)[1:]
        m.ell(origin + (elbow - origin).normalized() * w, elbow - origin, w * 1.15, w * 1.76, skin, 12)
        if not leader:
            knot(elbow, xy(a + choice([-1, 1]) * R(0.55, 1.73), 0.7, 0.77), w * 0.708)
        nsec = 5 if not west else 4
        for l in range(nsec):
            t = [0.296, 0.495, 0.698, 0.837, 1][l] if not west else [0.377, 0.588, 0.799, 1][l]
            start = along19(arm, t)
            direction = a + (-1) ** l * R(0.381, 1.594) if l != nsec - 1 else a + R(-0.189, 0.179)
            dl = R(1.36, 2.52) * factor
            dz2 = R(1.38, 3.236) * (0.794 if west else 1)
            if l == nsec - 1 and not leader:
                dz2 = R(0.52, 1.794)
                dl = R(1.79, 2.74) * factor
            if l == 0:
                dz2 += 0.446
            top2 = start + xy(direction, dl, dz2)
            pp = grow(start, top2, w * R(0.33, 0.54), 0.028, 7, 8, 0.107, R(-0.24, 0.154))
            for h in range(5):
                start3 = along19(pp, [0.219, 0.426, 0.614, 0.803, 1][h])
                a3 = direction + (-1) ** h * R(0.38, 1.699) if h != 4 else direction + R(-0.465, 0.465)
                dz3 = R(-0.231, 1.692)
                dist = R(0.813, 1.72) * factor
                if start3.z < 4.68:
                    dz3 = max(0.46, dz3)
                if h == 4:
                    dz3 += 0.528
                v = xy(a3, dist, dz3)
                p3 = grow(start3, start3 + v, R(0.025, 0.041), 0.011, 5, 6, 0.064, R(-0.129, 0.13))
                sc = R(0.811, 1.17) * (0.859 if west else 1)
                spray(p3[-1], v + up * R(-0.31, 0.569), sc)
                for h2 in range(2):
                    p4 = along19(p3, 0.408 + h2 * 0.339)
                    side = a3 + (-1) ** h2 * R(0.715, 1.973)
                    spray(
                        p4,
                        xy(side, 1, R(-0.48, 0.99) if p4.z > 4.41 else R(0.19, 1.24)),
                        sc * R(0.647, 0.94),
                    )
            if l % 2 == 0:
                spray(pp[2], xy(direction + R(-2, 2), 1, R(0.11, 1.377)), 0.719)
        for l in range(4):
            pos = along19(arm, R(0.31, 0.831))
            v = xy(a + choice([-1, 1]) * R(0.744, 1.599), R(0.453, 1.191), R(0.78, 1.875))
            pr = grow(pos, pos + v, R(0.031, 0.064), 0.009, 5, 7, 0.06)
            if R(0, 1) > 0.31:
                spray(pr[-1], v, 0.8)
    return m.mesh(name + " · 枝干"), pointset(name + " · 末梢坐标", sites), len(sites)


frames19 = [scaffold(i) for i in range(15)]
print("Scaffolds", [(len(j[0].vertices), j[2]) for j in frames19], flush=True)
