from math import sin, pi
from mathutils import Vector, Matrix


def mix(a, b, u):
    return Vector(a).lerp(Vector(b), u)


def ease(t):
    return t - 0.32 * sin(2 * pi * t) / (2 * pi)


def look(p, t):
    p = Vector(p)
    return Matrix.Translation(p) @ (Vector(t) - p).to_track_quat("-Z", "Y").to_matrix().to_4x4()


def travel(r, u):
    u = ease(u)
    c = r["code"]
    if c == "01":
        p = mix((463.1, 41.7, 1.79), (457.6, 48.45, 2.48), u)
        at = mix((435.26, 53.3, 3.44), (435.75, 53.55, 3.61), u)
        return look(p, at), 61.3, 0.041, 0.23
    if c == "06":
        p = mix((257, 61.35, 1.82), (237.2, 61.48, 2.03), u)
        return look(p, (155, 62.76, 2.04)), 66, 0.065, 1.4
    if c == "28":
        p = mix((161, -192, 341), (87, -276, 526), u)
        at = mix((91, 69, 0), (89, 53, 0), u)
        return look(p, at), 67.8, 0, 0.17
    if c == "14":
        p = mix((-254.4, 69.6, 2.23), (-248.55, 64.13, 2.62), u)
        return look(p, mix((-235.4, 60.14, 2.43), (-235.56, 58.32, 2.45), u)), 73, 0.039, 0.33
    if c == "21":
        p = mix((58.68, 283.17, 2.21), (60.93, 277.8, 3.43), u)
        return look(p, (59.71, 242.38, 3.45)), 80.8, 0.158, 0.56
    if c == "16":
        p = mix((-185.45, 53.1, 2.15), (-180.9, 46.7, 2.87), u)
        return look(p, (-183.1, 13.88, 8.31)), 79, 0.012, 0.59
    return r["mat"], r["fov"], r["shift"], r["ev"]
