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
component("facade_tools")

component("site_furniture")
component("site_tools")
component("landscape_tools")


T = G13 = W
random.seed(2414701)
T = W
component("botany")
for f in ["kit14", "paths", "pond", "pavilions", "figures", "plants", "fields", "finish14"]:
    T = W
    run_part(f)
    assert not verts, f

tolerance = 0.00003
component("verify_neighbors")
