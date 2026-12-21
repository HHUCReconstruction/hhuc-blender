from pathlib import Path

D = Path(__file__).resolve().parent
component("open_site")
bpy.context.preferences.filepaths.temporary_directory = str(D / "temp")


def fingerprint(o):
    return [
        o.type,
        o.data.name if o.data else "",
        [float(a) for r in o.matrix_world for a in r],
        len(o.data.vertices) if o.type == "MESH" else 0,
    ]


keep = {o.name: fingerprint(o) for o in s.objects}
changed = []
for ob in list(C["69 | 图书馆背景 · 球场、网架与蓝顶馆外形"].objects):
    x, y, z = inv @ ob.matrix_world.translation
    if ob.name.startswith("图书馆北侧 · 蓝顶馆") or (
        ob.name.startswith("图书馆树群") and 7.5 < x < 20 and 124 < y < 160
    ):
        changed.append(ob.name)
        bpy.data.objects.remove(ob, do_unlink=True)
    elif ob.name.startswith("球场边缘树列"):
        changed.append(ob.name)
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        mm = inv @ ob.matrix_world
        discard = [v for v in bm.verts if 7 < (mm @ v.co).x < 21 and 124 < (mm @ v.co).y < 160.9]
        bmesh.ops.delete(bm, geom=discard, context="VERTS")
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
    elif ob.name.startswith("篮球场组"):
        changed.append(ob.name)
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        mm = inv @ ob.matrix_world
        # Remove only the pieces of the earlier straight track proxy, keeping the shared court batch.
        discard = [v for v in bm.verts if (mm @ v.co).x < -143]
        bmesh.ops.delete(bm, geom=discard, context="VERTS")
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
print("Replaced", changed, flush=True)
random.seed(52213)
for f in [
    "kit",
    "river",
    "sea",
    "canteen",
    "center",
    "hall",
    "water",
    "field",
    "stand",
    "site",
    "context",
    "finishes",
]:
    T = W
    run_part(f)
    assert not verts, f

tolerance = 0.00003
component("verify_neighbors")
