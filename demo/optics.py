"""Camera-space projection for pan/tilt shots. Coordinates are in the campus-local reference frame."""

import math
from math import sin, cos, radians, tan, atan
import numpy as np


def K(width, fov, shift):
    h = width * 9 / 16
    fl = width / (2 * tan(radians(fov) / 2))
    return np.array([[fl, 0, (width - 1) * 0.5], [0, fl, (h - 1) * 0.5 + width * shift], [0, 0, 1.0]])


def rx(a):
    return np.array([[1.0, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])


def rz(a):
    return np.array([[cos(a), -sin(a), 0], [sin(a), cos(a), 0], [0, 0, 1.0]])


def trajectory(r, t, gain=1.0, width=2560, source=3840):
    # y points up in Blender and down on the film plane. Pixel centers have integer coordinates.
    a = np.array(r["mat"], dtype=np.float64)
    rot = a[:3, :3].copy()
    x, y, z0, z1 = r["motion"]
    u = t - 0.49 * sin(2 * math.pi * t) / (2 * math.pi)
    k = z0 + (z1 - z0) * u
    f = r["fov"]
    sh = r["shift"]
    half = tan(radians(f) / 2)
    focal = math.degrees(2 * atan(half / k))
    amount = (u - 0.5) * 2 * half * gain
    yaw = -amount * x / max(0.68, (1.0 - rot[2, 2] ** 2) ** 0.5)
    pitch = amount * y
    new = rz(yaw) @ rot @ rx(pitch)
    a[:3, :3] = new
    adj = sh * k
    sw = np.diag([1.0, -1.0, -1.0])
    matrix = K(source, f, sh) @ sw @ rot.T @ new @ sw @ np.linalg.inv(K(width, focal, adj))
    return a, focal, adj, r["ev"], matrix / matrix[2, 2]


def quality(r, t, gain=1.0):
    M = trajectory(r, t, gain)[-1]
    x = np.array([[0, 2559, 0, 2559, 1280], [0, 0, 1439, 1439, 720], [1, 1, 1, 1, 1]])
    p = M @ x
    p /= p[2, :]
    margin = min(p[0].min(), 3839 - p[0].max(), p[1].min(), 2159 - p[1].max())
    z = 1e9
    for point in x.T:
        d = M @ point
        J = (M[:2, :2] * d[2] - np.outer(d[:2], M[2, :2])) / d[2] ** 2
        z = min(z, np.linalg.svd(J, compute_uv=False).min())
    return margin, z


def limits(r):
    for i in range(41):
        g = 1 - i * 0.025
        qs = np.array([quality(r, t, g) for t in np.linspace(0, 1, 13)])
        margin, small = qs.min(0)
        if margin > 6 and small >= 1.002:
            return g
    raise RuntimeError((r["name"], margin, small))
