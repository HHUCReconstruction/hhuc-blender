"""Planar hints only. No occlusion, lens model or camera height."""

import math


def sub(p, q):
    return [p[0] - q[0], p[1] - q[1]]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def edges(g):
    p = g["xy"]
    return zip(p, p[1:] + ([] if g["kind"] == "road" else p[:1]))


def intersects(p, d, g):
    for u, v in edges(g):
        s = sub(v, u)
        f = cross(d, s)
        if abs(f) < 1e-9:
            continue
        dif = sub(u, p)
        t = cross(dif, s) / f
        h = cross(dif, d) / f
        if t > 1e-6 and 0 <= h < 1:
            yield t


def inside(p, g):
    return sum(1 for _ in intersects(p, [1, 1e-9], g)) % 2 == 1


def dist(p, g):
    def seg(u, v):
        x, y = sub(p, u)
        dx, dy = sub(v, u)
        k = (
            0
            if dx == dy == 0
            else max(0, min(1, (x * dx + y * dy) / (dx * dx + dy * dy)))
        )
        return math.hypot(x - k * dx, y - k * dy)

    return min(seg(*e) for e in edges(g))


def relations(p, d, geom):
    insideIds = []
    near = []
    hits = []
    roads = []
    off = []
    for k, g in geom.items():
        kind = g["kind"]
        if kind == "boundary":
            continue
        if kind == "road":
            roads.append((dist(p, g), k))
            continue
        if inside(p, g):
            insideIds.append(k)
            continue
        if "parent" in g:
            continue
        gap = dist(p, g)
        near.append((gap, k))
        if d is None:
            continue
        t = min(intersects(p, d, g), default=1e6)
        if t < 450:
            hits.append((t, k))
        elif t > 1e5 and gap < 450:
            # Signed heading adjustment to the closest edge of the angular silhouette.
            vs = [sub(q, p) for q in g["xy"]]
            turn = min(
                [
                    math.degrees(math.atan2(cross(d, w), d[0] * w[0] + d[1] * w[1]))
                    for w in vs
                ],
                key=abs,
            )
            if abs(turn) <= 15:
                off.append((abs(turn), k, turn))
    part_hits = []
    for k, g in geom.items():
        if d is not None and g.get("parent") in insideIds and k not in insideIds:
            t = min(intersects(p, d, g), default=1e6)
            if t < 220:
                part_hits.append((t, k))

    def rec(vals, lim):
        return [dict(id=k, distance=round(t, 2)) for t, k in sorted(vals)[:lim]]

    result = dict(
        inside=insideIds,
        nearest_roads=rec(roads, 2),
        nearby=rec(near, 3),
    )
    if d is None:
        return result
    return dict(
        **result,
        axis_intersections=rec(hits, 5),
        local_intersections=rec(part_hits, 6),
        off_axis=[dict(id=k, turn_deg=round(t, 2)) for _, k, t in sorted(off)],
    )


def expand(data):
    """Rebuild spatial hints from normalized observations, never from cached fields."""
    width, height = data["frame"]["size"]
    matrix = data["blender"]["xy_matrix"]
    geom = {f["id"]: f for f in data["features"]}
    result = []
    for pose in data["poses"]:
        p = [round(pose["x"] * width, 6), round(pose["y"] * height, 6)]
        xy = [round(a * p[0] + b * p[1] + c, 5) for a, b, c in matrix]
        if pose["angle"] is None:
            result.append(
                dict(pose, xy=p, blender_xy_est=xy, **relations(p, None, geom))
            )
            continue
        radians = math.radians(pose["angle"])
        direction = [math.sin(radians), -math.cos(radians)]
        forward = [a * direction[0] + b * direction[1] for a, b, _ in matrix]
        norm = math.hypot(*forward)
        result.append(
            dict(
                pose,
                xy=p,
                direction=[round(v, 9) for v in direction],
                blender_xy_est=xy,
                blender_direction_est=[round(v / norm, 5) for v in forward],
                **relations(p, direction, geom),
            )
        )
    return dict(data, poses=result)
