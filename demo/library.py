"""Render optional library views without saving changes to the campus model."""

import argparse
import sys
from pathlib import Path

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from cameras import WORLD

# Each comparison changes one property, leaving the camera and exposure fixed.
COMPARISONS = {
    "atrium": ("云量", 1.0),
    "street": ("图书馆 · 岁月痕迹", 0.0),
    "gallery": ("图书馆 · 岁月痕迹", 0.0),
    "night": ("图书馆 · 灯带暖色", 1.0),
}

# Eye, target, focal length, local time, wetness, exposure.
VIEWS = {
 "upper":((33.65,98.6,9.49),(34,108.62,9.49),24,21,.47,1.31),
 "inside":((30.41,109.83,8.73),(38.47,108.82,8.71),22,21,.47,1.0),
 "tower":((29.24,102.84,9.22),(21,103,9.16),29,21,.47,1.31),
 "westglass":((2.7,83.3,9.46),(3.22,93.25,8.937),24,21,.47,1.31),
 "eastglass":((59,105.9,5.78),(49,105.725,5.605),24,21,.47,1.31),
 "cover":((54.16,71.96,.33),(52.96,73.33,.056),47,10.2,0,.40),
 "hatch":((57.66,102.19,.53),(57.31,103.69,.143),34,10.2,0,.20),
 "northdrain":((4.96,177.72,.46),(3.671,178.725,.102),43,10.2,0,.28),
 "room":((45.98,103.43,2.21),(51.53,108.93,1.87),20,12,0,0.87),
 "cases":((59.53,101.01,1.69),(55.51,103.25,1.50),31,12,0,0.82),
 "wing":((34.27,53.29,19.95),(11.12,94.38,11.24),40,20.25,0,1.5),
 "atrium":((40.94,101.73,5.16),(29.40,98.26,3.79),17.4,10.86,0,0.82),
 "stair":((34.3,103.52,3.30),(26.2,98.6,3.45),25,10.86,0,1.02),
 "landing":((26.43,97.97,5.02),(34,96.8,3.93),17.8,10.86,0,0.92),
 "entrance":((30.27,103.36,2.41),(38.22,94.54,3.42),19,13.2,0,1.3),
 "ceiling":((39.52,102.87,2.33),(32.04,98.15,5.82),14.5,11,0,0.8),
 "gallery":((62.45,99.36,1.86),(55.4,105.35,1.92),23,9.5,0,0.78),
 "shelves":((-14.43,92.94,2.13),(1.66,93.49,2.18),27,13,0,0.75),
 "roof":((49,85,32),(33,98,6.54),38,11,0,0),
 "night":((60.65,63.79,3.09),(39.15,91.31,7.85),24,21,0.47,1.31),
 "wet":((61.13,102.3,1.78),(55.36,106.75,1.7),25,21,0.91,1.2),
 "evening":((40.94,101.73,5.16),(29.40,98.26,3.79),17.4,21,0,0.74),
 "checkin":((32.17,97.06,2.4),(38.62,95.29,1.94),21,21,0,1.1),
 "street":((55.22,66.43,3.03),(39.15,91.31,3.03),21.4,10.7,0,-0.13),
 "housing":((55.22,66.43,3.03),(68.18,163.62,3.03),70,10.7,0,-0.13),
 "curb":((69.6,72.95,24.4),(52.65,92.04,0.30),45,10.7,0,-0.12),
 "pavement":((62.56,103.1,1.68),(56.21,95.65,1.10),25.2,10.7,0,-0.02),
 "asphalt":((60.32,100.74,1.21),(58.84,98.77,0.047),34,10.7,0,-0.02),
 "junction":((-32.96,87.45,13.25),(-33.53,90.72,0.2),22.8,10.4,0,0.05),
 "island":((-33.15,74.25,34.8),(-31.15,84.65,0),31.0,10.4,0,0.05),
 "mailbox":((61.30,91.1,1.65),(55.54,99.54,1.34),60,10.4,0,0.43),
 "slits":((65.96,92.43,5.5),(55.45,98.82,5.5),20.6,10.1,0,0.14),
 "rear":((-59,135,35),(4,106,15.4),38,15.2,0,0.15),
 "north":((13.6,146.7,27.5),(24.65,116.5,12.8),27,9.1,0,0.42),
 "desks":((5.78,92.39,1.98),(-14.92,92.64,2.32),44,13,0,0.88),
 "aerial":((87,0,78),(11,99,12.7),40.7,9.6,0,-0.13),
 "mast":((41,78,34.6),(17.98,110.19,37.14),41,9.7,0,0.03),
 "west":((-53,34,15),(2,97,15),32,15.6,0,0.10),
 "elevation":((10,0,21.1),(10,99,21.1),40,10.2,0,0.07),
 "window":((-3.72,92.85,2.08),(-9.47,87.7,1.94),27,13.1,0,0.65),
 "court":((13.42,100.98,1.82),(6.68,105.84,5.63),19,12.55,0,0.7),
 "side":((-44.91,77.25,3.36),(-31.32,96.55,6.52),22,10.35,0,0.52),
 "corner":((-27.13,80.72,2.3),(-26.34,94.23,2.3),21,10.4,0,0.29)
}


def configure(scene, args):
    # Backgrounds, shadows and window reflections require the complete campus.
    # Only the explicitly isolated elevation may change object visibility.
    scene.render.engine = "CYCLES"
    if args.optix:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        prefs.compute_device_type = "OPTIX"
        prefs.get_devices()
        if not any(d.type == "OPTIX" for d in prefs.devices):
            raise RuntimeError("OptiX device unavailable. Remove --optix to use CPU.")
        for device in prefs.devices:
            device.use = device.type == "OPTIX"
        scene.cycles.device = "GPU"
    else:
        scene.cycles.device = "CPU"
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.samples = args.samples
    scene.cycles.max_bounces = 6
    scene.cycles.transparent_max_bounces = 16
    scene.cycles.diffuse_bounces = 4
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.025
    scene.render.resolution_percentage = 100
    scene.render.resolution_x = args.width
    scene.render.resolution_y = round(args.width*5/8)
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 95
    scene.render.use_persistent_data = True
    scene.render.use_compositing = False
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"


def elevation_setup(scene):
    """Temporarily isolate the architecture against a light camera background."""
    omit = []
    for ob in scene.objects:
        if ob.type not in ("MESH","CURVE","FONT") or ob.hide_render:
            continue
        part = ob.users_collection[0].name.partition(" |")[0]
        if part not in {"02","03","13","14","61","62","63","64","68","201","202",
                        "203","204","205","206","207","209"}:
            ob.hide_render = True
            omit.append(ob)
    tree = scene.world.node_tree
    surface = next(n for n in tree.nodes if n.type=="OUTPUT_WORLD" and n.is_active_output).inputs[0]
    previous = surface.links[0].from_socket
    path = tree.nodes.new("ShaderNodeLightPath")
    backdrop = tree.nodes.new("ShaderNodeBackground")
    backdrop.inputs[0].default_value = (0.91,0.9,0.85,1.0)
    backdrop.inputs[1].default_value = 1.85
    mix = tree.nodes.new("ShaderNodeMixShader")
    for j,source in enumerate((path.outputs["Is Camera Ray"],previous,backdrop.outputs[0])):
        tree.links.new(source,mix.inputs[j])
    tree.links.new(mix.outputs[0],surface)

    def restore():
        for ob in omit:
            ob.hide_render = False
        tree.links.new(previous,surface)
        for node in (path,backdrop,mix):
            tree.nodes.remove(node)
    return restore


def visible_geometry(scene):
    return {obj.name for obj in scene.objects
            if obj.type in {"MESH", "CURVE", "FONT"} and not obj.hide_render}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=HERE.parent / "build/HHUC.blend")
    parser.add_argument("--output", type=Path, default=HERE.parent / "build/library")
    parser.add_argument("--width", type=int, default=1920)
    parser.add_argument("--samples", type=int, default=36)
    parser.add_argument("--wear",type=float,help="Override library weathering (0 to 1.5)")
    parser.add_argument("--clouds",type=float,help="Override cloud cover (0 to 1)")
    parser.add_argument("--comparisons", action="store_true",
                        help="Also show overcast atrium, unweathered street and gallery, and warm facade lights")
    parser.add_argument("--local", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--optix", action="store_true")
    parser.add_argument("--views", nargs="+", choices=VIEWS, default=list(VIEWS))
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if args.local:
        print("Legacy --local ignored. All perspective views retain the complete campus.")
    args.output.mkdir(parents=True,exist_ok=True)
    pairs = args.output.resolve() / "library-comparison"
    if args.comparisons:
        pairs.mkdir(exist_ok=True)
    bpy.context.preferences.filepaths.temporary_directory = str(args.output.resolve())
    bpy.ops.wm.open_mainfile(filepath=str(args.model.resolve()),load_ui=False)
    scene = bpy.context.scene
    control = scene.objects["HHUC · 环境控制"]
    if args.clouds is not None and not 0 <= args.clouds <= 1:
        parser.error("--clouds must be between 0 and 1")
    default_cloud = control["云量"]
    if args.wear is not None:
        if not 0 <= args.wear <= 1.5:
            parser.error("--wear must be between 0 and 1.5")
        control["图书馆 · 岁月痕迹"] = args.wear
    cam = bpy.data.objects.new("图书馆 · 校对", bpy.data.cameras.new("校对"))
    scene.collection.objects.link(cam)
    scene.camera = cam
    cam.data.clip_start, cam.data.clip_end = 0.035, 1300
    campus = visible_geometry(scene)
    configure(scene,args)
    for key in args.views:
        eye,target,lens,hour,wetness,exposure = VIEWS[key]
        cam.location = WORLD @ Vector(eye)
        cam.rotation_euler = (WORLD @ Vector(target)-cam.location).to_track_quat("-Z","Y").to_euler()
        cam.data.lens = lens
        # Level architectural cameras. Lens shift preserves vertical lines.
        cam.data.type = "ORTHO" if key=="elevation" else "PERSP"
        cam.data.clip_start = 66.0 if key=="elevation" else 0.035
        cam.data.ortho_scale = 104
        cam.data.shift_y = {"street":0.191, "housing":0.10, "corner":0.132, "west":0.079}.get(key,0.0)
        control["当地时间"] = float(hour)
        cloud = 0.18 if key in {"atrium","stair","landing","ceiling","entrance"} else default_cloud
        control["云量"] = cloud if args.clouds is None else args.clouds
        control["地表湿度"] = float(wetness)
        control.update_tag()
        bpy.context.view_layer.update()
        scene.view_settings.exposure = exposure
        scene.render.filepath = str(args.output.resolve() / f"library-{key}.jpg")
        print("VIEW", key, hour, flush=True)
        # A previous elevation, or an old preview option, must never leave
        # a partial building down the street in the next perspective view.
        changed = campus ^ visible_geometry(scene)
        if changed:
            raise RuntimeError(f"Campus visibility changed before {key}: {sorted(changed)[:5]}")
        restore = elevation_setup(scene) if key=="elevation" else None
        try:
            bpy.ops.render.render(write_still=True)
            if args.comparisons and key in COMPARISONS:
                prop, alternate = COMPARISONS[key]
                previous = control[prop]
                try:
                    control[prop] = alternate
                    control.update_tag()
                    bpy.context.view_layer.update()
                    scene.render.filepath = str(pairs / f"library-{key}.jpg")
                    bpy.ops.render.render(write_still=True)
                finally:
                    control[prop] = previous
                    control.update_tag()
                    bpy.context.view_layer.update()
        finally:
            if restore:
                restore()


if __name__ == "__main__":
    main()
