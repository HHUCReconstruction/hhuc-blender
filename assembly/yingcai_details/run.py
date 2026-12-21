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
Y = W @ pose(95.85, -9.925)
T = Y
choice = random.choice
R = random.uniform
random.seed(52187)
C = {c.name: c for c in bpy.data.collections}


def touched(o):
    return any(
        c.name[:4] in [str(i) + " |" for i in (40, 41, 42, 43, 44, 45, 46, 53)]
        for c in o.users_collection
    )


def signature():
    return {
        o.name: [
            o.type,
            o.data.name if o.data else "",
            [round(float(q), 5) for row in o.matrix_world for q in row],
            len(o.data.vertices) if o.type == "MESH" else 0,
        ]
        for o in s.objects
        if not touched(o)
    }


before = signature()
(D / "proof/kept.json").write_text(json.dumps(before, ensure_ascii=False), encoding="utf8")
print(
    "Kept",
    len(before),
    [
        (c.name, len(c.objects))
        for c in C.values()
        if c.name[:2].isnumeric() and 40 <= int(c.name[:2]) <= 53
    ],
    flush=True,
)
component("linework")
component("area_lights")
run_part("craft")
trash = [o for o in s.objects if touched(o)]
bpy.data.batch_remove(ids=trash)
for db in [bpy.data.meshes, bpy.data.cameras, bpy.data.lights]:
    for obj in list(db):
        if obj.users == 0 and not obj.use_fake_user:
            db.remove(obj)
for n in ["surfaces", "wings", "west", "spire", "detail", "finishes"]:
    T = Y
    run_part(n)
bpy.context.view_layer.update()
after = signature()
diff = [k for k in set(before) | set(after) if before.get(k) != after.get(k)]
print("Non-target changes", len(diff), diff[:4], flush=True)
assert not diff
