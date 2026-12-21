def walk12(points, width, zz, m, kerb=True):
    pts = series(points, 10)
    L = []
    Q = []
    for i, (x, y) in enumerate(pts):
        d = pts[min(len(pts) - 1, i + 1)] - pts[max(0, i - 1)]
        d = d / np.linalg.norm(d)
        q = np.array([-d[1], d[0]]) * width / 2
        L.append((x + q[0], y + q[1]))
        Q.append((x - q[0], y - q[1]))
    for i in range(len(pts) - 1):
        poly([L[i], Q[i], Q[i + 1], L[i + 1]], zz - 0.079, 0.079, m)
        if kerb:
            for edge in [L, Q]:
                line(edge[i], edge[i + 1], 0.075, zz - 0.024, 0.047, curb)
