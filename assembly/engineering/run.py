from pathlib import Path

D = Path(__file__).resolve().parent
component("open_site")
bpy.context.preferences.filepaths.temporary_directory = str(D / "temp")
s.cycles.transparent_max_bounces = 16


def fingerprint(o):
    return [
        o.type,
        o.data.name if o.data else "",
        [float(a) for r in o.matrix_world for a in r],
        len(o.data.vertices) if o.type == "MESH" else 0,
    ]


keep = {o.name: fingerprint(o) for o in s.objects}
changed = []


def drop(ob):
    changed.append(ob.name)
    bpy.data.objects.remove(ob, do_unlink=True)


for ob in list(s.objects):
    if ob.type != "MESH" or not ob.name.startswith(
        (
            "英才楼 · 深绿树冠",
            "英才楼 · 复冠",
            "shrub_02",
            "tree_small_02",
            "jacaranda_tree",
            "英才 · 雪松",
            "绿篱 · 修剪灌木",
            "草甸 · 修剪草",
        )
    ):
        continue
    pp = inv @ ob.matrix_world
    a, b, c = pp @ (sum((Vector(v) for v in ob.bound_box), Vector((0, 0, 0))) / 8)
    if ob.name.startswith(("英才楼 · 深绿树冠", "英才楼 · 复冠")) and 173 < a < 185 and -15 < b < 43:
        drop(ob)
        continue
    if (
        (178 < a < 236 and -37 < b < 44.4)
        or (173.0 < a < 181 and 12.1 < b < 31.2)
        or (171.8 < a < 177 and -15 < b < 40)
    ):
        drop(ob)
print("encroaching plants", len(changed), flush=True)
component("facade_tools")
center_sign = True
keep_fine_strokes = True
sign_source = "按实拍核读，使用新生成的完整黑体字稿制作烤漆立体字"
component("lettering")
component("site_furniture")
component("site_tools")
random.seed(120711)
HT = W @ pose(180.7, 21.05, 0, -pi / 2)
for f in ["kit12", "main", "foyer", "works", "lot", "cars", "site", "finish12"]:
    T = W
    run_part(f)
    assert not verts, f

tolerance = 0.00003
component("verify_neighbors")
