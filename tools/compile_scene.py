"""Blender-only entry point. The driver uses a clean process for every pass."""

import json
import os
import sys
from pathlib import Path

import bpy

stage = Path(os.environ["HHUC_STAGE"])
mode = sys.argv[sys.argv.index("--") + 1]
entry = stage / ("run.py" if mode == "save" else "campus20.py")
os.chdir(stage)
bpy.context.preferences.filepaths.save_version = 0
bpy.context.preferences.filepaths.temporary_directory = str(stage / "temp")
workspace = stage.parent
active = []
executed = []


def execute_module(path):
    if path in active:
        raise RuntimeError(f"Circular dependency: {active + [path]}")
    if not path.resolve().is_relative_to(workspace):
        raise ValueError(f"Outside workspace: {path}")
    active.append(path)
    executed.append(path.relative_to(workspace).as_posix())
    try:
        exec(compile(path.read_text("utf8"), str(path), "exec"), scope)
    finally:
        active.pop()


def run_part(name):
    if not name.isidentifier():
        raise ValueError(f"Bad local module {name!r}")
    execute_module(stage / (name + ".py"))


def component(name):
    if not all(piece.isidentifier() for piece in name.split("/")):
        raise ValueError(f"Bad component {name!r}")
    execute_module(workspace / "core" / (name + ".py"))


# One namespace per Blender process. Only the .blend checkpoint crosses into the next pass.
scope = {
    "__name__": "__main__",
    "__file__": str(entry),
    "run_part": run_part,
    "component": component,
    "previous_blend": workspace / os.environ["HHUC_PREVIOUS"] / "checkpoint.blend",
    "use_english_names": os.environ["HHUC_ENGLISH_NAMES"] == "1",
    "official_dir": workspace / "gates/official",
    "road_names_input": workspace / "photo_review/road_names.png",
    "yingcai_inputs": workspace / "yingcai",
}
execute_module(entry)

scene = bpy.context.scene
if mode == "save":
    bpy.context.view_layer.update()
    for image in bpy.data.images:
        if image.source == "FILE" and image.users and not image.packed_file:
            image.pack()
    for font in list(bpy.data.fonts):
        if font.users == 0:
            bpy.data.fonts.remove(font)
        elif font.filepath not in ("", "<builtin>") and not font.packed_file:
            font.pack()
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(stage / "checkpoint.blend"), compress=True)

if bpy.data.cameras or scene.timeline_markers or bpy.data.actions:
    raise RuntimeError("Model must be static and free of presentation data")
summary = {
    "modules": executed,
    "objects": len(scene.objects),
    "file_images": sum(i.source == "FILE" for i in bpy.data.images),
}
if mode == "check":
    import collections
    import hashlib

    summary["types"] = dict(collections.Counter(o.type for o in scene.objects))
    summary["unpacked"] = [
        i.name for i in bpy.data.images if i.source == "FILE" and i.users and not i.packed_file
    ]
    summary["unpacked_fonts"] = [
        f.name
        for f in bpy.data.fonts
        if f.filepath not in ("", "<builtin>") and f.users and not f.packed_file
    ]
    summary["libraries"] = [l.name for l in bpy.data.libraries]
    if summary["unpacked"] or summary["unpacked_fonts"] or summary["libraries"]:
        raise RuntimeError("Output has unresolved dependencies")
    rows = sorted(
        [
            (
                o.name,
                o.type,
                o.data.name if o.data else "",
                len(o.data.vertices) if o.type == "MESH" else 0,
                [round(float(v), 4) for row in o.matrix_basis for v in row],
                o.parent.name if o.parent else "",
            )
            for o in scene.objects
        ]
    )
    summary["layout_digest"] = hashlib.sha256(
        json.dumps(rows, ensure_ascii=False).encode("utf8")
    ).hexdigest()
(stage / "proof" / (mode + "-stats.json")).write_text(
    json.dumps(summary, ensure_ascii=False, indent=2), "utf8"
)
print("HHUC_OK", mode, len(scene.objects), flush=True)
