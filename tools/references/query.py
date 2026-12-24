"""Query public outlines or join them with a local reference catalog."""

import json
from pathlib import Path, PureWindowsPath

from .places import indexed, normalize, select
from .spatial import expand

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "references/campus.json"
PUBLIC = MAP.with_name("annotations.json")


def check(path=None):
    return load(
        json.loads(MAP.read_bytes()), json.loads(path.read_bytes()) if path else None
    )


def load(data, src):
    features = indexed(data["features"] + data.get("places", []))
    for f in features.values():
        if any(k not in features for k in f.get("related", [])) or (
            "parent" in f and f["parent"] not in features
        ):
            raise ValueError(f["id"])
    if src is None:
        return data
    if (
        src["schema"] not in ("ruoshui-structure-2", "hhuc-annotations-1")
        or src["frame"]["size"] != data["frame"]["size"]
    ):
        raise ValueError("目录版本或坐标系不匹配")
    data["frame"]["campus_jpg_sha256"] = src["frame"]["campus_jpg_sha256"]
    data["poses"] = [{k: p[k] for k in ("id", "x", "y", "angle")} for p in src["poses"]]
    poses = indexed(data["poses"])
    for p in poses.values():
        if not (
            0 <= p["x"] <= 1
            and 0 <= p["y"] <= 1
            and (p["angle"] is None or 0 <= p["angle"] < 360)
        ):
            raise ValueError(p["id"])
    data["media"] = src["media"]
    paths = set()
    assets = set()
    for m in data["media"]:
        name = m["asset"]["path"]
        if "asset_id" in m:
            if not m["asset_id"] or m["asset_id"] in assets:
                raise ValueError("重复素材 " + name)
            assets.add(m["asset_id"])
        m.setdefault("file", name)
        m.setdefault("note", "")
        if name in paths or (m["pose"] is not None and m["pose"] not in poses):
            raise ValueError(name)
        paths.add(name)
        for key in ("asset", "still_asset"):
            if key in m:
                s = m[key]["path"]
                if (
                    not s
                    or PureWindowsPath(s).anchor
                    or "\\" in s
                    or ".." in Path(s).parts
                ):
                    raise ValueError(s)
        for ref in [m["camera_ref"], *m["subject_refs"], *m.get("candidate_refs", [])]:
            if ref is not None and ref not in features:
                raise ValueError(ref)
    return expand(data)


def search(
    data,
    area=None,
    role=None,
    text="",
    camera=None,
    subject=None,
    facing=None,
    tolerance=22.5,
):
    features = indexed(data["features"] + data.get("places", []))
    ids = select(features, area, related=not role)
    direct = select(features, area, related=False) if area and not role else ids
    cameras = select(features, camera, related=False) if camera else None
    subjects = select(features, subject, related=False) if subject else None
    if not 0 <= tolerance <= 180 or (facing is not None and not 0 <= facing < 360):
        raise ValueError("朝向范围 [0,360)，容差范围 [0,180]")
    if "media" not in data:
        if role or camera or subject or facing is not None:
            raise ValueError("这些筛选仅适用于影像查询")
        return [
            f
            for k, f in features.items()
            if k in ids and text.casefold() in str(f).casefold()
        ]
    poses = indexed(data["poses"])
    results = []
    for m in data["media"]:
        p = poses.get(m["pose"], {})
        if cameras and m["camera_ref"] not in cameras:
            continue
        if subjects and not subjects.intersection(m["subject_refs"]):
            continue
        if facing is not None and (
            p.get("angle") is None
            or abs((p["angle"] - facing + 180) % 360 - 180) > tolerance
        ):
            continue
        refs = {
            "candidate": m.get("candidate_refs", []),
            "inside": p.get("inside", []),
            "subject": m["subject_refs"],
            "camera": [m["camera_ref"]],
            "axis": [
                i["id"]
                for k in ("axis_intersections", "local_intersections")
                for i in p.get(k, [])
            ],
        }
        matches = {
            k: [v for v in vs if v in direct]
            for k, vs in refs.items()
            if (not role or role == k) and direct.intersection(vs)
        }
        context = (ids - direct).intersection(v for vs in refs.values() for v in vs)
        if context:
            matches["context"] = sorted(context)
        if (area or role) and not matches:
            continue
        if normalize(text) not in normalize(
            " ".join([m["file"], m["note"], *m.get("details", [])])
        ):
            continue
        results.append(dict(media=m, matches=matches, pose=p or None))
    if area and not role:
        order = ("subject", "camera", "candidate", "inside", "axis", "context")
        results.sort(
            key=lambda r: next(i for i, k in enumerate(order) if k in r["matches"])
        )
    return results
