"""Check the open Blender file against the campus image inventory, including pending prints."""

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRINTS = ROOT / "areas/library/rooms/inputs/prints"
RASTERS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".tif", ".tiff", ".heic", ".avif"}


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inventory():
    with (ROOT / "docs/photo-inputs.tsv").open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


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


def verify_packed(data):
    rows = inventory()
    retired = {r["retired_sha256"] for r in rows if r["retired_sha256"]}
    pending = pending_prints()
    sources = {p: sha for p, sha in active(rows).items() if p.suffix in RASTERS} | pending
    expected = {p.name: sha for p, sha in sources.items()}
    assert len(expected) == len(sources), "Ambiguous campus image name"
    found = set()
    for image in data.images:
        if image.source != "FILE" and not image.packed_file:
            continue
        assert image.packed_file, f"External image: {image.name}"
        assert portable(image.filepath_raw), f"Nonportable image: {image.name}"
        for part in image.packed_files:
            assert portable(part.filepath), f"Nonportable embedded file: {image.name}"
            sha = hashlib.sha256(part.packed_file.data).hexdigest()
            assert sha not in retired, f"Retired image: {image.name}"
            name = part.filepath[2:]
            if name in expected:
                assert sha == expected[name], f"Unexpected packed data for {name}"
                found.add(name)
    for font in data.fonts:
        if font.filepath not in ("", "<builtin>"):
            assert font.packed_file and portable(font.filepath), f"Nonportable font: {font.name}"
    for block in data.user_map():
        ref = block.library_weak_reference
        if ref and ref.filepath:
            assert portable(ref.filepath), f"Nonportable source library: {block.name}"
    missing = expected.keys() - found
    assert not missing, f"Review missing packed inputs: {sorted(missing)}"
    print(f"Checked {len(found)} packed campus images. Library prints pending review: {len(pending)}.")


if __name__ == "__main__":
    import bpy

    verify_packed(bpy.data)
