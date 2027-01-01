"""Check the open Blender file against the campus image inventory, including pending prints."""

import csv
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PRINTS = ROOT / "areas/library/rooms/inputs/prints"
# association_emblems and zy_mask read these four masks into geometry, then discard the images.
GEOMETRY_ONLY = {
    ROOT / "areas/yingcai/photo/inputs/refs/yingcai-esta.png",
    ROOT / "areas/yingcai/photo/inputs/refs/yingcai-mechanical.png",
    ROOT / "areas/zhuoyue/photo/inputs/zy_bronze.png",
    ROOT / "areas/zhuoyue/photo/inputs/zy_title.png",
}
RASTERS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff", ".heic", ".avif"}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inventory():
    with (ROOT / "docs/photo-inputs.tsv").open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def views():
    with (ROOT / "docs/photo-views.tsv").open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def retired_views():
    return {
        row[f"retired_{kind}_sha256"]: int(row[f"retired_{kind}_bytes"])
        for row in views() for kind in ("render", "thumb") if row[kind] != "-"
    }


def active(rows):
    return {
        ROOT / (row["renamed_to"] or row["baseline"]): row["current_sha256"]
        for row in rows if row["status"] != "移除"
    }


def pending_prints():
    # A library match identifies an image, not its photographer or permissions.
    manifest = json.loads((ROOT / "areas/library/area.json").read_text(encoding="utf8"))
    return {
        ROOT / "areas/library" / p: value for p, value in manifest["inputs"].items()
        if p.startswith("rooms/inputs/prints/")
    }


def portable(path):
    return path.startswith("//") and path[2:] not in ("", ".", "..") and not any(c in path[2:] for c in "/\\:")


def generated_map(name, content):
    # Names assigned by metric_image, stone_finish and land. This only checks the
    # expected file family and encoding. The generators still need human review.
    return content.startswith(b"\x89PNG\r\n\x1a\n") and (
        name in {"西园 · 砖面压纹高度.png", "RS_turf_G.png"}
        or re.fullmatch(r"(?:(?:B219|DN|ENG|GW|HD|RS|ZY)_[A-Za-z0-9_]+|WestCarving)_[DNR]\.png", name) is not None
    )


def verify_media_paths(data):
    # The video sequencer can read an image sequence directly from disk without
    # creating an Image or MovieClip. Nested strips are included in strips_all.
    assert not data.libraries, "External Blender library"
    assert not data.movieclips, "Check embedded or referenced video footage"
    for scene in data.scenes:
        if scene.sequence_editor:
            for strip in scene.sequence_editor.strips_all:
                assert strip.type not in {"IMAGE", "MOVIE", "MOVIECLIP"}, "Review sequencer footage"
    for screen in data.screens:
        for area in screen.areas:
            for space in area.spaces:
                if space.type == "FILE_BROWSER" and space.params:
                    assert space.params.directory in (b"", b"//", "", "//"), "Local file browser directory"


def verify_packed(data):
    verify_media_paths(data)
    rows = inventory()
    retired = {r["retired_sha256"] for r in rows if r["retired_sha256"]}
    retired.update(retired_views())
    pending = pending_prints()
    if pending:
        note = data.texts.get("00 阅读 | 校园模型")
        message = note.as_string() if note else ""
        for phrase in (f"{len(pending)} 幅摄影展板", "待本人确认", "暂缓分发"):
            assert phrase in message, "Missing pending print notice in the model"
    sources = {p: sha for p, sha in active(rows).items() if p.suffix in RASTERS} | pending
    masks = {sources.pop(p) for p in GEOMETRY_ONLY}
    expected = {p.name: sha for p, sha in sources.items()}
    assert len(expected) == len(sources), "Ambiguous campus image name"
    manifest = json.loads((ROOT / "assembly/inputs.json").read_text(encoding="utf8"))
    assets = {
        sha for path, sha in manifest.items()
        if path.startswith("assets/") and Path(path).suffix.lower() in RASTERS | {".exr", ".hdr"}
    }
    found = set()
    generic = generated = 0
    for image in data.images:
        if image.source in {"GENERATED", "VIEWER"} and not image.packed_file:
            assert not image.filepath_raw or portable(image.filepath_raw), "Local image output path"
            continue
        assert image.packed_file, f"External image: {image.name}"
        assert portable(image.filepath_raw), f"Nonportable image: {image.name}"
        assert image.packed_files, f"Missing embedded file: {image.name}"
        for part in image.packed_files:
            assert portable(part.filepath), f"Nonportable embedded file: {image.name}"
            content = part.packed_file.data
            sha = hashlib.sha256(content).hexdigest()
            assert sha not in retired, f"Retired image: {image.name}"
            assert sha not in masks, f"Unexpected construction mask: {image.name}"
            name = part.filepath[2:]
            if name in expected:
                assert sha == expected[name], f"Unexpected packed data for {name}"
                assert name not in found, f"Duplicate campus image: {name}"
                found.add(name)
            elif sha in assets:
                generic += 1
            else:
                assert generated_map(name, content), f"Review unclassified packed image: {name}"
                generated += 1
    for font in data.fonts:
        if font.filepath not in ("", "<builtin>"):
            assert font.packed_file and portable(font.filepath), f"Nonportable font: {font.name}"
    for block in data.user_map():
        ref = block.library_weak_reference
        if ref and ref.filepath:
            assert portable(ref.filepath), f"Nonportable source library: {block.name}"
    missing = expected.keys() - found
    assert not missing, f"Review missing packed inputs: {sorted(missing)}"
    print(f"Checked {len(found)} campus images ({len(pending)} pending), "
          f"{generic} generic asset references and {generated} generated maps.")


if __name__ == "__main__":
    import bpy

    verify_packed(bpy.data)
