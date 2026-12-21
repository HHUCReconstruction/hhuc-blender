import bpy, os, sys, math, random, json, glob
from pathlib import Path
from math import *
import numpy as np
from mathutils import Vector, Matrix

D = Path(__file__).resolve().parent
A = D.parent / "assets"
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
bpy.ops.wm.open_mainfile(filepath=str(previous_blend))
s = bpy.context.scene
s.name = "新北校区 | 英才楼 · 为学楼 · 图书馆 · 若水广场"
component("academic_grid")
Y = W @ pose(95.85, -9.925)
T = Y
inv = Y.inverted()
trash = [s.objects[x] for x in ["临广场楼翼 · 南", "屋面通信架"]]
for o in s.objects:
    if o.type != "MESH" or not o.name.startswith(
        tuple(plants) + ("为学 ·", "边缘草带", "树冠 ", "复冠 ·")
    ):
        continue
    x, y, z = inv @ o.location
    if -28.4 < x < 97 and -61 < y < 34.8:
        trash.append(o)
print("retired", len(trash), flush=True)
bpy.data.batch_remove(ids=trash)
instance_prefix = "英才 · "
tree_display = "TEXTURED"
component("plant_instances")
component("linework")
component("landscape_blob")
component("ground_litter")
component("area_lights")
palm_origin = Y
component("palm")
random.seed(52187)
for n in ["craft", "wings", "west", "spire", "grounds", "metal", "foliage", "detail"]:
    T = Y
    run_part(n)
