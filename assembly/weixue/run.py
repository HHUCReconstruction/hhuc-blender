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
s.name = "新北校区 | 为学楼 · 图书馆 · 若水广场"
component("academic_grid")
trash = []
for o in s.objects:
    if not o.name.startswith(tuple(plants)):
        continue
    x, y, z = W.inverted() @ o.location
    if -78 < x < 68 and -58 < y < 53:
        trash.append(o)
bpy.data.batch_remove(ids=trash)
print("vegs moved", len(trash))
instance_prefix = "为学 · "
tree_display = "BOUNDS"
component("plant_instances")
component("linework")

data = json.loads((D / "refs/layout.json").read_text(encoding="utf8"))
component("landscape_blob")
component("ground_litter")
for n in [
    "materials",
    "entry",
    "wings",
    "garden",
    "trees",
    "canopy",
    "touchup",
    "topiary",
    "school",
    "display",
]:
    run_part(n)
