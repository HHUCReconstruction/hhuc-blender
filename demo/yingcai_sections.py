"""Render orthographic cuts through Yingcai 2F without saving scene changes."""

import argparse
from math import pi
from pathlib import Path
import sys

import bpy
from mathutils import Matrix, Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cameras import WORLD
from library import configure


# Centred in the campus survey, in metres. Rotate the two studio views so
# people entering the studio from the foyer face the top of the image.
# name: (eye, span, pixel size, angle, exposure)
CUTS = {
    "court-plan": ((117.50, -25.40, 6.33), 96.00, (2530, 2060), 0, 1.02),
    "north-plan": ((94.90, -.24, 6.30), 36.70, (2120, 1432), 0, 1.02),
    "lab-plan": ((87.30, .57, 6.29), 23.35, (2020, 1910), pi / 2, 1.05),
    "studio-rings": ((83.74, 4.98, 6.48), 12.68, (2020, 1910), pi / 2, 1.05),
    "ec-plan": ((104.80, 6.51, 6.30), 10.63, (1390, 1840), 0, 1.01),
}


def setup(scene):
    # Clip the view from inside the second storey. Limit only distant blocks,
    # retaining the walls, ceiling shadows and courtyard below the cut plane.
    centre = WORLD @ Vector((119, -24, 6))
    for ob in scene.objects:
        if ob.hide_render or ob.type not in {"MESH", "LIGHT", "CURVE", "FONT"}:
            continue
        if ob.type == "LIGHT":
            if ob.data.type != "SUN" and (ob.matrix_world.translation - centre).length > 95:
                ob.hide_render = True
            continue
        local = ob.matrix_world.inverted_safe() @ centre
        nearest = Vector([
            max(min(axis), min(value, max(axis)))
            for axis, value in zip(zip(*ob.bound_box), local)
        ])
        if (ob.matrix_world @ nearest - centre).length > 92:
            ob.hide_render = True

    controller = scene.objects["HHUC · 环境控制"]
    controller["当地时间"] = 10.2
    controller.update_tag()
    # Soft fill lights for reading furniture and partitions in section.
    # They are local to this background Blender process.
    for x, y, watts in (
        (.25, 17.03, 52), (6.51, 13.12, 37), (10.81, 11.18, 16),
        (-1.3, 1.98, 18), (-4.33, 1.78, 20), (2.31, 1.91, 20),
        (2.31, 4.57, 18), (-3.97, 16.22, 29), (3.52, 17.26, 34),
        (-14.66, 18.5, 12), (-16.69, 13.1, 21), (-7.90, 16.4, 24),
    ):
        light = bpy.data.lights.new("剖视补光", "POINT")
        light.energy = watts
        light.shadow_soft_size = .57
        obj = bpy.data.objects.new(light.name, light)
        scene.collection.objects.link(obj)
        obj.location = WORLD @ Vector((95.85 + x, -9.925 + y, 6.95))
    camera = bpy.data.objects.new("英才楼二层剖视", bpy.data.cameras.new("二层剖视"))
    camera.data.type = "ORTHO"
    camera.data.clip_start = .038
    camera.data.clip_end = 250
    scene.collection.objects.link(camera)
    scene.camera = camera
    bpy.context.view_layer.update()
    return camera


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE.parent / "build/yingcai")
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--optix", action="store_true")
    parser.add_argument("--views", nargs="+", choices=CUTS, default=list(CUTS))
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    args.output.mkdir(exist_ok=True, parents=True)
    scene = bpy.context.scene
    args.width = CUTS[args.views[0]][2][0]
    configure(scene, args)
    camera = setup(scene)
    for name in args.views:
        eye, span, size, angle, exposure = CUTS[name]
        camera.matrix_world = WORLD @ Matrix.Rotation(angle, 4, "Z")
        camera.location = WORLD @ Vector(eye)
        camera.data.ortho_scale = span
        scene.render.resolution_x, scene.render.resolution_y = size
        scene.view_settings.exposure = exposure
        scene.render.filepath = str(args.output.resolve() / f"yingcai-{name}.jpg")
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    main()
