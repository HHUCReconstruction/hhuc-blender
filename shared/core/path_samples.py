def sampled13(points, step=0.209, loop=False):
    pts = [np.array(x, dtype=float) for x in points]
    if loop:
        curve = series([pts[-1]] + pts + [pts[0], pts[1]], 24)[24:-24]
    else:
        curve = series(pts, 20)
    a = np.array(curve)
    length = np.r_[0, np.cumsum(np.linalg.norm(np.diff(a, axis=0), axis=1))]
    n = round(length[-1] / step)
    t = np.linspace(0, length[-1], n + 1)
    return np.c_[np.interp(t, length, a[:, 0]), np.interp(t, length, a[:, 1])]
