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


random.seed(59515)
T = W
component("botany")
for f in ["common16", "type16", "site16", "east", "west", "north", "planting", "edge16"]:
    T = W
    run_part(f)
    assert not verts, f

group("光照 | 东门")
ds = bpy.data.lights.new("校门 · 晨光", "SUN")
ds.angle = 0.126
ds.color = (1, 0.912, 0.786)
sunob = bpy.data.objects.new("东门 · 沿街晨光", ds)
collection.objects.link(sunob)
sunob.matrix_world = (
    EE @ pose(0, 0, 89) @ vv(-0.58, 0.82, -1.17).to_track_quat("-Z", "Y").to_matrix().to_4x4()
)
ds.energy = 0

tolerance = 0.00003
component("verify_neighbors")
