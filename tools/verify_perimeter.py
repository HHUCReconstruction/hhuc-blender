"""In Blender, sample the actual campus boundary after opening the compiled file.

blender -b build/HHUC.blend --python-exit-code 1 -P tools/verify_perimeter.py
"""
import sys
from pathlib import Path
from math import ceil
from collections import Counter

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "areas/boundary"))
sys.path.insert(0, str(ROOT / "demo"))
from route import campus_route, check_route
from cameras import WORLD


def verify():
    runs = campus_route()
    lengths = check_route(runs)
    scene = bpy.context.scene
    boundary = [o for c in bpy.data.collections if c.name.startswith(("236 |", "237 |", "238 |"))
                for o in c.objects]
    assert len(boundary) == 36 and all(not o.hide_render for o in boundary)
    assert all(o.type == "MESH" and len(o.data.polygons) for o in boundary)
    assert len([o for o in boundary if o.name.startswith("北二门 · 铁艺拱顶")]) == 2
    frontage = [o for o in scene.objects if o.name.startswith((
        "北门西侧 · 屋面格架", "北门 · 两侧临街店铺", "北排 · 树后折线栏板楼",
        "至正楼 · 北门东侧主楼", "北门东侧 · 四列机架", "9 号楼 · 封闭玻璃窗带", "西看台临街 · "))]
    older = [scene.objects[n] for n in ("南区 · 后巷、小路、屋后围墙和分段压顶",
                                      "工训 · 保留北侧校道、南通道、边墙和路灯")]
    walls = [o for o in boundary if o.get("校界分段") or o.name.startswith("北二门 · 深灰方柱")] + older
    graph = bpy.context.evaluated_depsgraph_get()
    def prepare(obs):
        return [(o.evaluated_get(graph), o.matrix_world.inverted() @ WORLD) for o in obs]
    fence = prepare(walls)
    street = prepare(frontage)
    def hit(targets, at, normal, reach):
        origin = at - normal * reach
        return any(ob.ray_cast(mat @ origin, mat.to_3x3() @ normal, distance=2*reach)[0]
                   for ob, mat in targets)
    counts = Counter()
    holes = []
    for run in runs:
        a, b = (Vector((*run[key], .275)) for key in ("a", "b"))
        unit = (b-a).normalized()
        normal = Vector((-unit.y, unit.x, 0))
        if run["kind"] == "gate":
            # The gate segments include wings and jambs. Probe the actual
            # centre of the gate, excluding its own intentional gate leaves.
            center = {"北门": (59.749, 244.1), "西门": (-235.23, 65.21),
                      "东门": (435.1, 58.526), "北二门": (308.39, 244.44)}[run["label"]]
            for dx in range(-20, 21):
                pos = Vector((*center, .275)) + unit * (dx*.1)
                assert not hit(fence, pos, normal, 1.8), (run["label"], dx)
                counts["clear"] += 1
            continue
        n = ceil(run["length"] / .125)
        for i in range(n):
            p = a.lerp(b, (i+.5)/n)
            public = run["kind"] == "front"
            if not hit(street if public else fence, p, normal, 2.8 if public else .47):
                holes.append((run["label"], tuple(round(x, 3) for x in p)))
            counts["shop" if public else "base"] += 1
            if not public and run["kind"] != "old":
                p.z = -.116
                if not hit(fence, p, normal, .47):
                    holes.append((run["label"], tuple(round(x, 3) for x in p)))
                counts["foot"] += 1
    print("PERIMETER PROBES", dict(counts), "MISSING", len(holes), holes[:12], flush=True)
    assert not holes
    print("PERIMETER VERIFIED", round(sum(lengths.values()), 2), lengths, flush=True)


if __name__ == "__main__":
    verify()
