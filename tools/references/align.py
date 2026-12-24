"""Fit XY, yaw and pitch with fixed camera height and focal length. No Blender writes."""

import json
import math


def project_points(v, xyz, z, f, size):
    import numpy as np

    width, height = size
    a, b = np.radians(v[2:])
    s, c = np.sin(a), np.cos(a)
    dx, dy, dz = (xyz - [v[0], v[1], z]).T
    flat = s * dx + c * dy
    depth = flat * np.cos(b) + dz * np.sin(b)
    pixels = np.column_stack((c * dx - s * dy, flat * np.sin(b) - dz * np.cos(b)))
    return (
        pixels * f / np.maximum(0.01, depth[:, None]) + [width / 2, height / 2],
        depth,
    )


def _fit(data):
    import numpy as np
    from scipy.optimize import least_squares

    width, height = data["size"]
    f = data["focal_px"]
    x, y, z, yaw, pitch = data["initial"]
    start = np.array([x, y, yaw, pitch], dtype=float)
    if (
        not np.isfinite([width, height, f, x, y, z, yaw, pitch]).all()
        or min(width, height, f) <= 0
        or abs(pitch) >= 75
    ):
        raise ValueError("Invalid camera")
    fit, test = data["fit"], data["holdout"]
    rows = fit + test
    if len(fit) < 6 or len(test) < 4:
        raise ValueError("Need at least 6 fit and 4 holdout landmarks")
    for field in ["id", "xyz", "uv"]:
        if len({json.dumps(p[field]) for p in rows}) != len(rows):
            raise ValueError("Repeated landmark " + field)
    xyz = np.array([r["xyz"] for r in rows], dtype=float)
    uv = np.array([r["uv"] for r in rows], dtype=float)
    if (
        xyz.shape != (len(rows), 3)
        or uv.shape != (len(rows), 2)
        or not np.isfinite(xyz).all()
        or not np.isfinite(uv).all()
        or (uv < 0).any()
        or (uv > [width, height]).any()
    ):
        raise ValueError("Invalid coordinates")
    n = len(fit)
    if len(np.unique(xyz, axis=0)) != len(rows) or len(np.unique(uv, axis=0)) != len(
        rows
    ):
        raise ValueError("Repeated point")
    for points in (uv[:n], uv[n:]):
        if (
            np.ptp(points, axis=0) < np.array([width, height]) * 0.12
        ).any() or np.linalg.matrix_rank(points - points.mean(0)) < 2:
            raise ValueError("Landmarks too concentrated or collinear")
    diag = math.hypot(width, height)

    def project(v):
        return project_points(v, xyz, z, f, data["size"])

    def residual(v):
        return (project(v)[0] - uv)[:n].ravel()

    bounds = np.array([25.0, 25.0, 20.0, 15.0])
    result = least_squares(
        residual,
        start,
        bounds=(start - bounds, start + bounds),
        loss="soft_l1",
        f_scale=0.006 * diag,
        x_scale="jac",
    )
    best = result.x
    coords, depth = project(best)
    initial, initial_depth = project(start)
    errors = np.linalg.norm(coords - uv, axis=1)
    baseline = np.linalg.norm(initial - uv, axis=1)

    def summary(e):
        return {
            "median_px": round(float(np.median(e)), 3),
            "max_px": round(float(max(e)), 3),
        }

    reasons = []
    if not result.success or np.linalg.matrix_rank(result.jac) < 4:
        reasons.append("unstable_solver")
    if np.any(abs(best - start) > 0.99 * bounds):
        reasons.append("search_boundary")
    if min(depth) <= 0:
        reasons.append("behind_camera")
    if np.median(errors[:n]) > 0.015 * diag or max(errors[:n]) > 0.03 * diag:
        reasons.append("fit_error")
    if np.median(errors[n:]) > 0.015 * diag or max(errors[n:]) > 0.03 * diag:
        reasons.append("holdout_error")
    if (
        min(initial_depth) > 0
        and np.median(errors[n:]) > np.median(baseline[n:]) + 0.002 * diag
    ):
        reasons.append("holdout_regression")
    return dict(
        status="review" if reasons else "preview_only",
        reasons=reasons,
        camera=[float(best[0]), float(best[1]), z, float(best[2]), float(best[3])],
        fit=summary(errors[:n]),
        initial_holdout=summary(baseline[n:]) if min(initial_depth[n:]) > 0 else None,
        holdout=summary(errors[n:]),
        points=[
            dict(
                id=r["id"],
                role="fit" if i < n else "holdout",
                observed=r["uv"],
                projected=coords[i].round(2).tolist(),
                error_px=round(float(errors[i]), 2),
            )
            for i, r in enumerate(rows)
        ],
    )


def solve(data):
    result = _fit(data)
    # Sensitivity tests are diagnostics only. Never choose a camera using holdout scores.
    trials = []
    for factor, dz in [(0.9, 0), (1.1, 0), (1, -0.5), (1, 0.5)]:
        initial = list(data["initial"])
        initial[2] += dz
        other = _fit(dict(data, initial=initial, focal_px=data["focal_px"] * factor))
        delta = math.dist(result["camera"][:3], other["camera"][:3])
        trials.append(
            dict(
                focal_ratio=factor,
                height_offset=dz,
                position_shift=round(delta, 3),
                holdout=other["holdout"],
                preview=other["status"] == "preview_only",
            )
        )
    result["sensitivity"] = trials
    result["geometry_verified"] = False
    result["ambiguous"] = any(t["preview"] and t["position_shift"] > 2 for t in trials)
    return result


def example():
    # Camera at the origin looking along +Y with zero pitch.
    rows = []
    for i, (x, y, z) in enumerate(
        [
            (-4, 10, 3),
            (4, 10, 3),
            (-3, 8, -2),
            (2, 6, -1),
            (0, 15, 1),
            (4, 13, -2),
            (-2, 9, -1),
            (3, 14, 3),
            (1, 12, -2),
            (-3, 9, 2),
        ]
    ):
        rows.append(
            dict(id=str(i), xyz=[x, y, z], uv=[450 + 700 * x / y, 300 - 700 * z / y])
        )
    return dict(
        initial=[1, -3, 0, 4, 3],
        size=[900, 600],
        focal_px=700,
        fit=rows[:6],
        holdout=rows[6:],
    )
