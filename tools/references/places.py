"""Resolve one canonical place before expanding a search to related features."""

import math
import unicodedata


def normalize(value):
    return "".join(unicodedata.normalize("NFKC", value).casefold().split()).replace(
        "·", ""
    )


def terms(f):
    return [f["id"], f["name"], *f.get("aliases", [])]


def resolve(features, term):
    q = normalize(term)
    for fields in (
        lambda f: [f["id"]],
        lambda f: [f["name"]],
        lambda f: f.get("aliases", []),
    ):
        hits = [f for f in features.values() if q in map(normalize, fields(f))]
        if len(hits) > 1:
            raise ValueError(
                f"{term} 有多个地点，请选 " + " / ".join(f["name"] for f in hits)
            )
        if hits:
            return hits[0]
    return None


def select(features, term, *, related=True):
    if not term:
        return set(features)
    f = resolve(features, term)
    if f:
        ids = {f["id"]}
        if f["kind"] == "group":
            ids.update(k for k, v in features.items() if v["area"] == f["area"])
    else:
        area = normalize(term).removeprefix("area:")
        ids = {k for k, v in features.items() if normalize(v["area"]) == area}
    if not ids:
        raise ValueError(f"未知地点或建模区域 {term}")
    if related:
        ids.update({r for k in ids for r in features[k].get("related", [])})
    while True:
        children = {k for k, v in features.items() if v.get("parent") in ids}
        if children <= ids:
            return ids
        ids.update(children)


def locate(data, term):
    features = {f["id"]: f for f in data["features"] + data.get("places", [])}
    f = resolve(features, term)
    if not f:
        raise ValueError(f"找不到唯一地点 {term}")
    points = f.get("xy")
    if f["kind"] == "group":
        points = [
            p for v in data["features"] if v["area"] == f["area"] for p in v["xy"]
        ]
    if f["kind"] == "segment":
        i, j = f["vertices"]
        line = features[f["parent"]]["xy"]
        if not 0 <= i < j < len(line):
            raise ValueError(f["id"])
        points = line[i : j + 1]
    x, y = zip(*points)
    bounds = [min(x), min(y), max(x), max(y)]
    cx, cy = (min(x) + max(x)) / 2, (min(y) + max(y)) / 2
    return dict(
        f,
        bounds=bounds,
        center=[cx, cy],
        blender_center_est=[
            round(a * cx + b * cy + c, 3) for a, b, c in data["blender"]["xy_matrix"]
        ],
        folder=f"areas/{f['area']}/",
        children=[k for k, v in features.items() if v.get("parent") == f["id"]],
    )


def indexed(rows):
    result = {}
    for row in rows:
        key = row["id"]
        if not key or key in result:
            raise ValueError(f"重复或空 ID {key}")
        result[key] = row
    return result


def validate(data, old=None):
    features = indexed(data["features"] + data.get("places", []))
    old_nodes = indexed(old["features"] + old.get("places", [])) if old else {}
    lost = old_nodes.keys() - features.keys()
    if lost:
        raise ValueError(
            "旧地点 ID 消失，请保留父级或迁移引用 " + ", ".join(sorted(lost))
        )
    for k, f in features.items():
        if (
            not normalize(f["name"])
            or locate(data, f["name"])["id"] != k
            or resolve(features, k)["id"] != k
        ):
            raise ValueError("名称或 ID 冲突 " + k)
        if k in old_nodes and old_nodes[k]["name"] != f["name"]:
            alias = resolve(features, old_nodes[k]["name"])
            if not alias or alias["id"] != k:
                raise ValueError("请把原名称保留为别名 " + k)
        for word in old_nodes.get(k, {}).get("aliases", []):
            if normalize(word) not in {
                normalize(w) for w in [f["name"], *f.get("aliases", [])]
            }:
                raise ValueError(f"历史别名丢失 {k} / {word}")
            try:
                prior = resolve(old_nodes, word)
            except ValueError:
                continue  # Existing shared aliases such as 南翼 must remain on both nodes.
            if prior and prior["id"] == k and resolve(features, word)["id"] != k:
                raise ValueError(f"历史别名指向改变 {word}")
        seen = set()
        parent = k
        while parent:
            if parent in seen:
                raise ValueError("父级循环 " + k)
            seen.add(parent)
            parent = features[parent].get("parent")
        if "xy" in f:
            if len(f["xy"]) < (2 if f["kind"] == "road" else 3) or any(
                len(pt) != 2 or not all(math.isfinite(v) for v in pt) for pt in f["xy"]
            ):
                raise ValueError("无效轮廓 " + k)
    return dict(
        ok=True,
        places=len(features),
        media=len(data["media"]),
        poses=len(data["poses"]),
        added=sorted(features.keys() - old_nodes.keys()) if old else [],
    )
