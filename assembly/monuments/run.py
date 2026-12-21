import bpy, os, sys, math, random, json, glob, bmesh
import numpy as np
from pathlib import Path
from math import *
from mathutils import Matrix, Vector

D = Path(__file__).resolve().parent
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []


def rd(f):
    return f.read_text(encoding="utf-8-sig")


bpy.ops.wm.open_mainfile(filepath=str(previous_blend))
s = bpy.context.scene
component("survey")
Y = W @ pose(95.85, -9.925)
T = Y
C = {c.name: c for c in bpy.data.collections}

g49 = C["49 | 英才楼 · 天井不锈钢雕塑"]
g50 = C["50 | 英才楼 · 东院转轮小品"]


def outside(o):
    return all(
        c != g49 and c != g50 and not c.name.startswith(("70 |", "71 |", "72 |", "73 |", "74 |"))
        for c in o.users_collection
    )


def fingerprint():
    return {
        o.name: [
            o.type,
            o.data.name if o.data else "",
            [float(a) for r in o.matrix_world for a in r],
            len(o.data.vertices) if o.type == "MESH" else 0,
        ]
        for o in s.objects
        if outside(o)
    }


keep = fingerprint()
component("sculpture_mesh")


def setbase(x, y, z, a):
    return Y @ pose(x, y, z, a)


# Local plan axes of the three installations
H = setbase(62.453, -12.431, 0.054, pi - 0.025)
U = setbase(13.115, -9.551, 0, -pi / 2 - 0.17)
S = setbase(-23.35, 26.14, 0, -3 * pi / 4 + 0.035)
if "before" not in args:
    bpy.data.batch_remove(ids=list(g49.objects) + list(g50.objects))
    g50.name = "50 | 英才楼 · 东院绞刀头"
    for n in ["head", "silver", "rock", "plant", "garden", "tree"]:
        run_part(n)

run_part("verify")
