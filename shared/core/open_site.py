import bpy, os, sys, math, random, json, bmesh
from math import *
from pathlib import Path
import numpy as np
from mathutils import Matrix, Vector

D = Path(__file__).resolve().parent
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []


def rd(f):
    return f.read_text(encoding="utf-8-sig")


bpy.ops.wm.open_mainfile(filepath=str(previous_blend))
s = bpy.context.scene
if use_english_names:
    bpy.context.preferences.view.language = "en_US"
    bpy.context.preferences.view.use_translate_new_dataname = False
component("survey")
component("sculpture_mesh")
T = W
C = {c.name: c for c in bpy.data.collections}
