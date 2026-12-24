"""Advisory multi-view fit with soft model anchors. Never writes camera or geometry."""

import math
from .align import example, project_points, solve


def sample():
    a = example()
    b = example()
    b["initial"][0] += 1
    for row in b["fit"] + b["holdout"]:
        row["uv"][0] -= 700 / row["xyz"][1]
    return {"views": [dict(a, source="synthetic-A"), dict(b, source="synthetic-B")]}


def joint(data):
    import numpy as np
    from scipy.optimize import least_squares

    views = data["views"]
    if (
        len(views) < 2
        or any(
            not isinstance(v["source"], str) or not v["source"].strip() for v in views
        )
        or len({v["source"] for v in views}) != len(views)
    ):
        raise ValueError("Need at least two distinct sources")
    singles = [solve(v) for v in views]
    report = dict(
        advisory_only=True,
        geometry_verified=False,
        status="review",
        warnings=[],
        guidance="仅用于比较候选机位。核对原图、遮挡、同名点与独立测量，自行判断。禁止自动改标或修模。",
        assumptions="固定各图焦距和高度，零滚转。共享点偏移尺度 0.25 模型单位，像素残差尺度为对角线的 0.4%。",
        views=[dict(source=v["source"], independent=s) for v, s in zip(views, singles)],
    )
    warnings = report["warnings"]
    registry = {}
    reverse = {}
    for v in views:
        for role in ("fit", "holdout"):
            for r in v[role]:
                k = r["id"]
                xyz = tuple(r["xyz"])
                if (
                    not isinstance(k, str)
                    or not k.strip()
                    or registry.setdefault(k, (role, xyz)) != (role, xyz)
                    or reverse.setdefault(xyz, k) != k
                ):
                    raise ValueError(
                        "Conflicting landmark identity, coordinates or holdout leakage"
                    )
    common = set.intersection(*[{r["id"] for r in v["fit"]} for v in views])
    keys = sorted(common)
    report["shared_fit"] = keys
    if len(keys) < 6:
        warnings.append("insufficient_shared_points")
        return report
    anchors = np.array([registry[k][1] for k in keys], float)
    if np.linalg.matrix_rank(anchors - anchors.mean(0)) < 3:
        warnings.append("coplanar_anchors")
        return report
    poses = []
    packets = []
    for v, s in zip(views, singles):
        x, y, z, h, p = s["camera"]
        poses.extend([x, y, h, p])
        rows = v["fit"] + v["holdout"]
        packets.append(
            (
                np.array([r["xyz"] for r in rows], float),
                np.array([r["uv"] for r in rows]),
                [keys.index(r["id"]) if r["id"] in common else -1 for r in rows],
                len(v["fit"]),
                math.hypot(*v["size"]),
            )
        )
    m = len(poses)
    start = np.array(poses + [0.0] * (3 * len(keys)))
    center = np.concatenate(
        [np.array(v["initial"])[[0, 1, 3, 4]] for v in views]
        + [np.zeros(start.size - m)]
    )
    span = np.array([25, 25, 20, 15] * len(views) + [1.0] * (start.size - m))

    def evaluate(a, i):
        xyz, uv, idx, n, diag = packets[i]
        v = views[i]
        delta = np.vstack((a[m:].reshape(-1, 3), np.zeros(3)))
        pix, depth = project_points(
            a[4 * i : 4 * i + 4],
            xyz + delta[idx],
            v["initial"][2],
            v["focal_px"],
            v["size"],
        )
        return pix - uv, depth

    def residual(a):
        return np.concatenate(
            [
                evaluate(a, i)[0][:n].ravel() / (diag * 0.004)
                for i, (_, _, _, n, diag) in enumerate(packets)
            ]
            + [a[m:] / 0.25]
        )

    fit = least_squares(
        residual,
        start,
        bounds=(center - span, center + span),
        loss="soft_l1",
        x_scale="jac",
    )
    if not fit.success or np.linalg.matrix_rank(fit.jac) < start.size:
        warnings.append("unstable_solver")
    if np.any(abs(fit.x - center) > 0.99 * span):
        warnings.append("search_boundary")
    report["anchor_shift_model_units"] = {
        k: round(float(np.linalg.norm(d)), 4)
        for k, d in zip(keys, fit.x[m:].reshape(-1, 3))
    }
    if max(report["anchor_shift_model_units"].values()) > 0.5:
        warnings.append("large_anchor_shift")
    rays = []
    for i, (v, out) in enumerate(zip(views, report["views"])):
        x, y, h, p = fit.x[i * 4 : i * 4 + 4].tolist()
        out["candidate"] = [x, y, v["initial"][2], h, p]
        _, uv, _, n, diag = packets[i]
        delta, depth = evaluate(fit.x, i)
        errors = np.linalg.norm(delta, axis=1)
        if min(depth) <= 0:
            warnings.append(v["source"] + ":behind_camera")
        for name, e in (("fit", errors[:n]), ("holdout", errors[n:])):
            out[name] = dict(
                median_px=round(float(np.median(e)), 3),
                max_px=round(float(max(e)), 3),
                residual_xy_px={
                    r["id"]: d
                    for r, d in zip(
                        v[name],
                        (delta[:n] if name == "fit" else delta[n:]).round(2).tolist(),
                    )
                },
            )
            if np.median(e) > 0.015 * diag or max(e) > 0.03 * diag:
                warnings.append(v["source"] + ":" + name + "_error")
        s = out["independent"]
        out["holdout_delta_px"] = {
            k: round(out["holdout"][k] - s["holdout"][k], 3)
            for k in ("median_px", "max_px")
        }
        out["worst_holdout_id"] = v["holdout"][int(np.argmax(errors[n:]))]["id"]
        if s["ambiguous"] or s["reasons"]:
            warnings.append(v["source"] + ":check_independent_fit")
        if out["holdout"]["median_px"] > s["holdout"]["median_px"] + 0.002 * diag:
            warnings.append(v["source"] + ":holdout_regression")
        ray = anchors - out["candidate"][:3]
        rays.append(ray / np.maximum(1e-9, np.linalg.norm(ray, axis=1, keepdims=True)))
    angles = [
        float(np.median(np.degrees(np.arccos(np.clip(abs((a * b).sum(1)), 0, 1)))))
        for i, a in enumerate(rays)
        for b in rays[:i]
    ]
    report["min_pair_median_angle_deg"] = round(min(angles), 2)
    if min(angles) < 3:
        warnings.append("weak_parallax")
    if not warnings:
        report["status"] = "preview_only"
    return report
