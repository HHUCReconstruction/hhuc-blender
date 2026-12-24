"""One high quality still, shot from the browser's exact free camera."""
import json
from math import radians, tan
from pathlib import Path
import sys

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from cameras import WORLD
from library import configure
from types import SimpleNamespace

folder = Path(sys.argv[sys.argv.index("--")+1])
p = json.loads((folder/"camera.json").read_text("utf8"))
scene = bpy.context.scene
bpy.context.preferences.filepaths.temporary_directory = str(folder)
opts = SimpleNamespace(optix=True, width=p["width"], samples=48)
try:
    configure(scene, opts)
except (RuntimeError, TypeError):
    opts.optix = False
    configure(scene, opts)
scene.render.resolution_y = p["height"]
scene.render.use_persistent_data = False
cam = bpy.data.objects.new("图书馆自由取景",bpy.data.cameras.new("自由漫游"))
scene.collection.objects.link(cam)
cam.location = WORLD @ Vector(p["eye"])
cam.rotation_euler = (WORLD.to_3x3() @ Vector(p["direction"])).to_track_quat("-Z","Y").to_euler()
cam.data.sensor_fit = "VERTICAL"
cam.data.sensor_height = 24
cam.data.lens = 12 / tan(radians(p["fov"])/2)
cam.data.clip_start,cam.data.clip_end = 0.035, 1500
scene.camera = cam
control = scene.objects["HHUC · 环境控制"]
control["当地时间"] = float(p["time"])
control["云量"] = float(p["clouds"])
control["图书馆 · 灯带暖色"] = float(p["warm"])
control.update_tag()
if not p["trees"]:
    for name in json.loads((folder.parent.parent/"library-web"/"plants.json").read_text("utf8")):
        ob = scene.objects.get(name)
        if ob:
            ob.hide_render = True
bpy.context.view_layer.update()
scene.view_settings.exposure = p["exposure"]
scene.render.filepath = str(folder/"view.jpg")
print("CYCLES CAMERA READY",p["eye"],p["direction"],p["width"],p["height"],flush=True)
bpy.ops.render.render(write_still=True)
print("CYCLES STILL COMPLETE",flush=True)
