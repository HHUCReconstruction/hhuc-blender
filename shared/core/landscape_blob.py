def blob(x, y, z, rx, ry, rz, m, n=18, k=9, ir=0.054):
    pts = []
    fs = []
    for i in range(k + 1):
        t = (i / k - 0.5) * pi
        for j in range(n):
            a = j * tau / n
            q = 1 + R(-ir, ir)
            pts.append(
                (
                    x + rx * cos(t) * cos(a) * q,
                    y + ry * cos(t) * sin(a) * q,
                    z + rz * sin(t) * (q if 0 < i < k else 1),
                )
            )
    for i in range(k):
        for j in range(n):
            a = i * n + j
            b = i * n + (j + 1) % n
            fs.append((a, b, b + n, a + n))
    build(pts, fs, m)
