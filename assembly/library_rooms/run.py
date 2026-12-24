"""Build the public rooms once the outdoor lighting and all facades are in place."""
from math import *
from pathlib import Path
import os
import random
import bpy
import numpy as np
from mathutils import Matrix, Vector

D = Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(previous_blend))
s = bpy.context.scene
component("survey")
T = W
FR = W @ pose(41.725, 91.65, 0, 0.6197) @ Matrix.Diagonal((1.492, 1.285, 1.185, 1))
rng = random.Random(19962001)
component("environment")
component("asphalt")
install_asphalt(("路面 | 沥青", "广场西路 · 补面沥青"))
run_part("surfaces")
run_part("atrium")
run_part("skylight")
run_part("furniture")
run_part("reading")
run_part("approach")
run_part("exhibition")
run_part("mailbox")
removed, adjusted = [], []
run_part("planters")
run_part("verges")
component("access_covers")
run_part("clearance")
run_part("lighting")
run_part("returns")
run_part("north_loggia")
run_part("window_rooms")
run_part("corner_windows")
run_part("wear")
run_part("alignment")
run_part("contacts")
run_part("audit")
