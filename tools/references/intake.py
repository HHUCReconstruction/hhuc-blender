"""Scan shared files, stage annotation batches and publish only public fields."""

import hashlib
import json
from pathlib import Path

from .editor import apply_patch, generate
from .media import Files, asset_id, digest, key
from .query import PUBLIC, check


def scan(root, source):
    raw = source.read_bytes()
    data = json.loads(raw)
    by_id = {m["asset_id"]: m for m in data["media"]}
    by_name = {key(m["asset"]["path"]): m for m in data["media"]}
    skip = {"campus.jpg"} | {
        key(m["still_asset"]["path"]) for m in data["media"] if "still_asset" in m
    }
    report = []
    fresh = []
    for name, paths in sorted(Files(root).names.items()):
        if (
            name in skip
            or name.startswith(".")
            or Path(name).suffix
            not in {".jpg", ".jpeg", ".png", ".webp", ".mov", ".mp4"}
        ):
            continue
        ids = {}
        for path in paths:
            if path.stat().st_size == 0:
                raise ValueError(f"空文件 {path}")
            uid = asset_id(digest(path))
            if uid in ids:
                report.append(("duplicate", str(path)))
            ids.setdefault(uid, path)
        if len(ids) > 1 or (name in by_name and by_name[name]["asset_id"] not in ids):
            report.append(("conflict", name))
            continue
        uid, path = next(iter(ids.items()))
        if uid in by_id:
            report.append(("known" if name in by_name else "duplicate", str(path)))
            continue
        row = dict(
            asset_id=uid,
            asset=dict(path=path.name),
            pose=None,
            camera_ref=None,
            subject_refs=[],
            basis="unreviewed",
        )
        fresh.append(row)
        by_id[uid] = row
        report.append(("new", str(path)))
    data["media"] = fresh + data["media"]
    data["source_digest"] = hashlib.sha256(raw).hexdigest()
    return data, report


def public(data):
    media = []
    seen = set()
    for m in data["media"]:
        if not (
            m["pose"]
            or m["camera_ref"]
            or m["subject_refs"]
            or m.get("candidate_refs")
            or m.get("details")
            or m.get("basis") != "unreviewed"
        ):
            continue
        row = {
            k: m[k]
            for k in [
                "pose",
                "camera_ref",
                "subject_refs",
                "basis",
                "precision",
                "candidate_refs",
                "details",
            ]
            if k in m
        }
        for field in ("asset", "still_asset"):
            if field in m:
                row[field] = {"path": Path(m[field]["path"]).name}
        if m.get("asset_id"):
            row["asset_id"] = m["asset_id"]
        elif m["asset"].get("sha256") and len(m["asset"]["sha256"]) == 64:
            row["asset_id"] = asset_id(m["asset"]["sha256"])
        name = key(row["asset"]["path"])
        if name in seen:
            raise ValueError(name)
        seen.add(name)
        # Retain existing key order so one new image does not rewrite the catalog.
        media.append({k: row[k] for k in m if k in row} | row)
    used = {m["pose"] for m in media}
    poses = [
        {k: p[k] for k in ("id", "x", "y", "angle")}
        for p in data["poses"]
        if p["id"] in used
    ]
    return dict(
        schema="hhuc-annotations-1",
        frame={k: data["frame"][k] for k in ("size", "campus_jpg_sha256")},
        poses=sorted(poses, key=lambda p: p["id"]),
        media=sorted(media, key=lambda m: key(m["asset"]["path"])),
    )


def update(catalog, result):
    body = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf8")
    if json.loads(catalog.read_bytes()).get("source_digest") != digest(PUBLIC):
        raise ValueError("底稿过期或未知，请对照最新索引重新合并")
    if any(not m.get("asset_id") for m in result["media"]):
        raise ValueError("缺少素材 ID")
    temp = PUBLIC.with_suffix(".json.tmp")
    with temp.open("xb") as f:
        f.write(body)
    temp.replace(PUBLIC)


def finish(out, patch):
    candidate = out / "next.json"
    apply_patch(out / "incoming.json", patch, candidate)
    update(candidate, public(check(candidate)))


def begin(root, out):
    data, report = scan(root, PUBLIC)
    for status, name in report:
        if status != "known":
            print(status, name)
    print(
        "新增",
        sum(s == "new" for s, _ in report),
        "重名冲突",
        sum(s == "conflict" for s, _ in report),
    )
    if not any(s == "new" for s, _ in report):
        print("没有新增文件。已有素材请用 python -m tools.references annotate 标注。")
        return
    out.mkdir(exist_ok=True, parents=True)
    catalog = out / "incoming.json"
    with catalog.open("x", encoding="utf8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
    check(catalog)
    generate(root.resolve(), out / "index.html", catalog)
