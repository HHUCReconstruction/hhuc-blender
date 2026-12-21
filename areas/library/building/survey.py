import bpy, os, sys, math, random, json, glob
from pathlib import Path
from math import *
import numpy as np
from mathutils import Matrix, Vector

D = Path(__file__).resolve().parent
A = D.parent / "assets"
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
bpy.ops.wm.open_mainfile(filepath=str(previous_blend))
s = bpy.context.scene
component("survey")
