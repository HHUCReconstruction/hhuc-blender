def hex14(r):
    return [(r * cos(pi * i / 3), r * sin(pi * i / 3)) for i in range(6)]


poly(hex14(2.302), 0.071, 1.083, gran2)
poly(hex14(2.334), 1.14, 0.104, gran)
