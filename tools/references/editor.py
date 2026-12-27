"""Generate the offline editor and apply a review without mutating its source."""

import hashlib
import json
from pathlib import Path

from .media import Files, digest
from .places import indexed, normalize, select, terms
from .query import PUBLIC, check


def generate(root, output, catalog=None):
    catalog = catalog or PUBLIC
    data = check(catalog)
    features = indexed(data["features"] + data.get("places", []))
    lookup = {}
    ambiguous = set()
    for f in features.values():
        members = select(features, f["id"])
        for word in terms(f):
            token = normalize(word)
            if token in lookup and lookup[token] != sorted(members):
                ambiguous.add(token)
            lookup[token] = sorted(members)
    for token in ambiguous:
        lookup[token] = []
    files = Files(root)
    background = files.find(
        dict(path="campus.jpg", sha256=data["frame"]["campus_jpg_sha256"])
    )
    base = Path(background["path"]) if "path" in background else None
    if base and digest(base) != data["frame"]["campus_jpg_sha256"]:
        print("底图校验未通过，改用结构图")
        base = None
    poses = {p["id"]: p for p in data["poses"]}
    rows = []
    seed = {}
    for m in data["media"]:
        path = m["asset"]["path"]
        match = files.find(m["asset"], m.get("asset_id"))
        if "path" not in match:
            if match["status"] in ("ambiguous", "mismatch"):
                print("重名或内容不符，已跳过", path, match["candidates"])
            continue
        src = Path(match["path"])
        video = src.suffix.lower() in (".mov", ".mp4")
        preview = files.find(m["still_asset"]) if "still_asset" in m else {}
        url = (
            (Path(preview["path"]).as_uri() if "path" in preview else "")
            if video
            else src.as_uri()
        )
        rows.append(
            dict(
                id=path,
                file=src.as_uri(),
                name=src.name,
                group="视频" if video else "照片",
                video=video,
                src=url,
                date=m.get("date", ""),
                date_hint=m.get("precision", ""),
            )
        )
        point = poses.get(m["pose"], {})
        seed[path] = dict(
            x=point.get("x"),
            y=point.get("y"),
            angle=point.get("angle"),
            note=m["note"],
            camera_ref=m["camera_ref"],
            subject_refs=m["subject_refs"],
            candidate_refs=m.get("candidate_refs", []),
            details=m.get("details", []),
        )
    if not rows:
        raise ValueError("未找到已登记的实拍文件，请检查所选根目录和重名提示")
    payload = dict(
        lookup=lookup,
        names={k: f["name"] for k, f in features.items()},
        features=data["features"],
        segments=[f for f in data["places"] if f["kind"] == "segment"],
        rows=rows,
        seed=seed,
        base=base.as_uri() if base else None,
        digest=data["frame"]["campus_jpg_sha256"],
        version=hashlib.sha256(catalog.read_bytes()).hexdigest(),
    )
    template = Path(__file__).with_name("editor.html").read_text(encoding="utf-8")
    inline = json.dumps(payload, ensure_ascii=False).replace("<", r"\u003c")
    output.parent.mkdir(exist_ok=True, parents=True)
    output.write_text(template.replace("/*CATALOG*/null", inline), encoding="utf-8")
    print(
        f"已载入 {len(rows)} / {len(data['media'])} 份实拍。仅显示已下载文件。", output
    )


def merge(path, patch):
    version = hashlib.sha256(path.read_bytes()).hexdigest()
    data = check(path)
    digest = data["frame"]["campus_jpg_sha256"]
    if (
        patch["schema"] != "hhuc-reference-review-1"
        or patch["version"] != version
        or patch["base"]["sha256"] != digest
    ):
        raise ValueError("标注与目录版本或底图不一致")
    media = {m["asset"]["path"]: m for m in data["media"]}
    poses = indexed(data["poses"])
    features = indexed(data["features"] + data.get("places", []))
    keys = ("x", "y", "angle")
    for row in patch["rows"]:
        name = row["path"]
        m = media.pop(name, None)
        if m is None or not isinstance(row["note"], str):
            raise ValueError(name)
        m["note"] = row["note"]
        if "camera_ref" in row:
            camera = row["camera_ref"]
            subjects = row["subject_refs"]
            candidates = row["candidate_refs"]
            details = row["details"]
            if (
                (camera is not None and camera not in features)
                or any(
                    not isinstance(items, list)
                    or any(not isinstance(v, str) or not v.strip() for v in items)
                    or len(items) != len(set(items))
                    for items in (subjects, candidates, details)
                )
                or (set(subjects) | set(candidates)) - features.keys()
                or set(subjects) & set(candidates)
            ):
                raise ValueError("无效或重复的地点/细节 " + name)
            labels = dict(
                camera_ref=camera,
                subject_refs=subjects,
                candidate_refs=candidates,
                details=details,
            )
            if any(m.get(k, []) != v for k, v in labels.items()):
                if (
                    m["subject_refs"] != subjects
                    or m["camera_ref"] != camera
                    or m.get("candidate_refs", []) != candidates
                ):
                    m["precision"] = "tentative" if candidates else "area"
                m.update(labels, basis="user_description")
                for k in ("candidate_refs", "details"):
                    if not m[k]:
                        del m[k]
        xyz = tuple(row[k] for k in keys)
        old = poses.get(m["pose"], {})
        if xyz == tuple(old.get(k) for k in keys):
            continue
        if xyz == (None, None, None):
            m["pose"] = None
            continue
        x, y, a = xyz
        if not (
            all(type(v) in (float, int) for v in (x, y))
            and 0 <= x <= 1
            and 0 <= y <= 1
            and (a is None or (type(a) in (float, int) and 0 <= a < 360))
        ):
            raise ValueError(name)
        # Copy on edit. A shared pose must not move other photos.
        uid = (
            "edit-" + hashlib.sha256(json.dumps([name, *xyz]).encode()).hexdigest()[:24]
        )
        if uid in poses:
            raise ValueError(uid)
        poses[uid] = dict(id=uid, x=x, y=y, angle=a)
        m["pose"] = uid
    used = {m["pose"] for m in data["media"]}
    source = (
        version
        if path.resolve() == PUBLIC.resolve()
        else json.loads(path.read_bytes()).get("source_digest")
    )
    return dict(
        source_digest=source,
        schema="hhuc-annotations-1",
        frame=dict(size=data["frame"]["size"], campus_jpg_sha256=digest),
        poses=[
            {k: p[k] for k in ("id", *keys)} for p in poses.values() if p["id"] in used
        ],
        media=data["media"],
    )


def apply_patch(catalog, patch, output):
    data = merge(catalog, json.loads(patch.read_bytes()))
    with output.open("x", encoding="utf8") as out:
        json.dump(data, out, indent=2, ensure_ascii=False, allow_nan=False)
