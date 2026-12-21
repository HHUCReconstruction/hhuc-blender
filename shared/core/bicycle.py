def bicycle(u, v, theta):
    global T
    tmp = T
    T = tmp @ pose(u, v, 0.106, theta)
    for k in [-1, 1]:
        for radius, r, m in [(0.318, 0.021, seal), (0.294, 0.011, alu)]:
            pp = [
                (k * 0.528 + radius * cos(t), 0, 0.324 + radius * sin(t))
                for t in np.linspace(0, tau, 37)
            ]
            for a, b in zip(pp, pp[1:]):
                rod(a, b, r, m, 6)
        for t in np.linspace(0.01, tau, 14, endpoint=False):
            rod(
                (k * 0.528, 0, 0.322),
                (k * 0.528 + 0.292 * cos(t), 0, 0.324 + 0.292 * sin(t)),
                0.0026,
                steel,
                4,
            )
    for a, b in [
        ((-0.529, 0.321), (-0.147, 0.721)),
        ((-0.529, 0.321), (-0.053, 0.354)),
        ((-0.053, 0.354), (-0.192, 0.888)),
        ((-0.053, 0.354), (0.386, 0.721)),
        ((0.529, 0.322), (0.341, 0.926)),
        ((-0.137, 0.728), (0.377, 0.703)),
    ]:
        rod((a[0], 0, a[1]), (b[0], 0, b[1]), 0.021, scarlet, 7)
    box(-0.191, 0, 0.873, 0.243, 0.155, 0.046, seal)
    rod((0.346, -0.31, 0.938), (0.346, 0.31, 0.938), 0.016, dark)
    T = tmp
