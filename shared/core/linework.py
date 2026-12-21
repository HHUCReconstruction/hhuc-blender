def line(a, b, w, z, h, m):
    global T
    ox = T
    t = Vector(b) - Vector(a)
    T = T @ pose(*a, 0, atan2(t.y, t.x))
    box(t.length / 2, 0, z, t.length, w, h, m)
    T = ox


def arc(x, y, r, a, b, w, z, h, m, parts=42):
    p = [
        (x + rr * cos(t), y + rr * sin(t))
        for rr, aa, bb in [(r + w * 0.5, a, b), (r - w * 0.5, b, a)]
        for t in np.linspace(aa, bb, parts + 1)
    ]
    poly(p, z, h, m)
