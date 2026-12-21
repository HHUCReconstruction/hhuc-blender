"""Run inside Blender. The source .blend is read-only, and the tour is saved separately."""

import argparse
import sys
from pathlib import Path

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cameras import create, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=HERE.parent / "build/HHUC.blend")
    parser.add_argument("--output", type=Path, default=HERE.parent / "build/demo/HHUC-Tour.blend")
    parser.add_argument(
        "--test-motion", action="store_true", help="Test the original tour in an empty scene"
    )
    parser.add_argument(
        "--verify", action="store_true", help="Compare saved cameras with the original tour"
    )
    parser.add_argument("--replace", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    if args.test_motion:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        create(bpy.context.scene)
        verify(bpy.context.scene)
        return
    model, target = args.model.resolve(), args.output.resolve()
    if model == target or target.suffix.lower() != ".blend":
        parser.error("The tour must be a separate .blend file")
    if not model.is_file():
        parser.error(f"Build the campus first or pass --model: {model}")
    if target.exists() and not args.replace:
        parser.error(f"{target} exists. Choose a different --output or use --replace.")
    target.parent.mkdir(parents=True, exist_ok=True)
    bpy.context.preferences.filepaths.temporary_directory = str(target.parent)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.open_mainfile(filepath=str(model), load_ui=True)
    scene = bpy.context.scene
    create(scene)
    if any(i.source == "FILE" and i.users and not i.packed_file for i in bpy.data.images):
        raise RuntimeError("The input scene has unpacked textures")
    bpy.ops.wm.save_as_mainfile(filepath=str(target), compress=True)
    if args.verify:
        bpy.ops.wm.open_mainfile(filepath=str(target), load_ui=False)
        verify(bpy.context.scene)
    print(f"Saved {target}", flush=True)


if __name__ == "__main__":
    main()
