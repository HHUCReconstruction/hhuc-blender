"""Inspect the delivered Blender meshes in campus coordinates, without changing the file."""
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD

scene = bpy.context.scene
seq = {
    2: "s"*12, 3: "s"*12, 4: "aiaaaia", 6: "iasasasai", 7: "iasasasai", 8: "aaxaasaa",
    10: "iaiaiaiaia", 11: "aaaiaaa", 12: "aaaiaaa", 14: "ai"*5+"a", 15: "ai"*5+"a", 16: "ai"*5+"a",
}


def hit(obj, pt, ray):
    xf = obj.matrix_world.inverted() @ WORLD
    ok, p, _, i = obj.ray_cast(xf @ Vector(pt), xf.to_3x3() @ Vector(ray), distance=8)
    assert ok, (obj.name, pt)
    return (xf.inverted() @ p), obj.data.materials[obj.data.polygons[i].material_index].name


def mesh(label):
    ob = scene.objects[label]
    assert ob.type == "MESH" and ob.data.users == 1 and ob["影像依据"] and not ob.hide_render
    assert ob.data.uv_layers.active and all(m is not None for m in ob.data.materials)
    return ob


total = 0
for k, order in seq.items():
    prefix = f"{k} 号楼 · "
    ob = mesh(prefix+"楼体、山墙、楼梯窗及屋顶")
    assert ob["正面分组"] == order and ob["影像层数"] == 6
    assert 19.25 < max((ob.matrix_world @ Vector(p)).z for p in ob.bound_box) < 21.1
    assert len([o for o in scene.objects if o.name.startswith(prefix) and "阳台组" in o.name]) == len(order.replace("x", ""))
    span = ob["屋面宽度"]
    x, y = ob["南墙中心"]
    u = x-span/2
    for i, form in enumerate(order, 1):
        if form == "x":
            mesh(prefix+"凹入楼梯间采光窗")
            u += span*.52/7.52
            continue
        bay = mesh(prefix+("弧形" if form=="a" else "平直")+f"阳台组 {i:02d}")
        pitch = bay["柱距"]
        assert bay["阳台形式"] == form and bay["自西向东"] == i
        assert bay["影像层数"] == 6 and len(bay.data.polygons)>500
        for f in range(6):
            dy = 3.54 if k==8 and i==4 else .765 if k in (6, 7) and i in (1, 9) else 0
            p, _ = hit(bay, (u+pitch/2, y+dy-3, .303+f*3.12+.835), (0, 1, 0))
            expected = 2.093 if form=="a" else 1.54 if k in (2, 3) else 1.478
            assert abs(p.y-(y+dy-expected)) < .044, (k, i, f, p)
        u += pitch
        total += 1
    assert abs(u-x-span/2)<.003, (k, u, x, span)
    # Sample a real reveal, including the east gable of the former five-storey block.
    if k not in (2, 3):
        y0 = y+({4:8.54, 6:10.42, 7:10.25, 8:8.66, 10:9.24, 11:8.98, 12:8.66,
                 14:8.64, 15:8.92, 16:8.64}[k])/2
        p, mt = hit(ob, (x+span/2+1, y0+.405, 17.66), (-1, 0, 0))
        assert .07 < x+span/2-p.x < .22 and "窗玻璃" in mt, (k, p, mt)
for label, levels, prop, count in (
    ("9 号楼 · 封闭玻璃窗带及底层服务用房", 7, "封窗列数", 6),
    ("北排 · 树后折线栏板楼（图上未标号）", 6, "折线组数", 4),
    ("研究生楼 · 分段塔身、退台、玻璃挑篷和屋顶阵列", 10, "正面开间数", 15),
    ("文体馆南 · 三层灰墙、横向白线、回翼和门斗", 3, "窗框退入毫米", 127),
):
    ob = mesh(label)
    assert ob["影像层数"] == levels and ob[prop] == count
tower = scene.objects["研究生楼 · 分段塔身、退台、玻璃挑篷和屋顶阵列"]
assert tower["钢门位置"] == "北侧偏西"
for x in (260.57, 261.259, 261.947, 262.635):
    p, mt = hit(tower, (x-tower.get("学海路配准西移米", 0.), 239.5, 1.26), (0, -1, 0))
    assert abs(p.y - 236.79) < .08 and mt == "研究生楼 · 炭灰板", (p, mt)
for z in (1.5, 4.7, 8):
    for x, y, ray in ((-225, -31, (0, -1, 0)), (-151, -65, (0, 1, 0))):
        hit(ob, (x, y, z), ray)
assert "文体馆南 · 两组斜排管架、立罐和屋面管线" in scene.objects
assert len([o for o in scene.objects if o.type == "FONT" and "号楼 · 楼号" in o.name]) == 20
print("RESIDENCES VERIFIED", total, "bays,", total*6, "parapet probes, 15 blocks and south annex", flush=True)
