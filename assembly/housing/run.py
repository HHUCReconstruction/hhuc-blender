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


def drop(o):
    changed.append(o.name)
    bpy.data.objects.remove(o, do_unlink=True)


for ob in list(s.objects):
    x, y, z = inv @ ob.matrix_world.translation
    g = ob.users_collection[0].name[:3] if ob.users_collection else ""
    if ob.name == "临广场楼翼 · 北" or (
        g == "102" and ob.name.startswith("远景体量") and 3 < x < 310 and 115 < y < 248
    ):
        drop(ob)
    elif (
        g in ["102", "100", "08 "]
        and ob.name.startswith(("北区 · 行道树", "组团 · 灌木", "tree_small_02", "jacaranda_tree"))
        and ((65 < x < 305 and 115 < y < 250) or (6 < x < 66 and 228 < y < 249))
    ):
        drop(ob)
    elif ob.name == "海苑 · 西侧天光反射":
        ob.data.energy = 2850
        changed.append(ob.name)
    elif ob.name == "河苑 · 雨篷下漫反射":
        ob.data.energy = 0
        ob.hide_render = True
        changed.append(ob.name)
    elif ob.name.startswith("河苑 · 斜入口"):
        matx = (W @ pose(54.63, 183.17)).inverted() @ ob.matrix_world
        resx = matx.inverted()
        ct = 0
        for v in ob.data.vertices:
            q = matx @ v.co
            if (
                3.89 < q.z < 3.943
                and (abs(q.z - 3.894) < 0.001 or abs(q.z - 3.94) < 0.001)
                and q.x > 0.03
            ):
                q.x = 0.022
                v.co = resx @ q
                ct += 1
        assert ct >= 32, ct
        ob.data.update()
        ob["修订"] = "檐下板止于压条内侧"
        changed.append(ob.name)
        print("Corner trimmed", ct)
print("Superseded", len(changed), flush=True)
component("facade_tools")
center_sign = True
keep_fine_strokes = False
sign_source = "花树旁金字原照轮廓"
component("lettering")
component("site_furniture")
component("site_tools")
component("bicycle")
scarlet = "画面红"
random.seed(8116)
for f in ["common", "residence", "north", "landscape", "gates", "roof", "interior"]:
    T = W
    run_part(f)
    assert not verts, f

tolerance = 0.00003
component("verify_neighbors")
