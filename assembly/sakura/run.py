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

cx, cy = 272.21, 12.85
G13 = W @ pose(cx, cy)
T = G13


def drop13(ob):
    changed.append(ob.name)
    bpy.data.objects.remove(ob, do_unlink=True)


for o in list(s.objects):
    if not o.users_collection or not o.users_collection[0].name.startswith("147 |"):
        continue
    if o.name.startswith(("工训 · 东侧弯曲园路", "工训 · 校界围墙、步道灯")):
        drop13(o)
        continue
    if not o.name.startswith(("工训 · 林带树冠", "组团 · 灌木", "工训 · 场边疏枝树")):
        continue
    xx, yy, zz = inv @ o.matrix_world.translation
    if 247.25 < xx < 295.6 and -11.24 < yy < 44.15:
        drop13(o)
print("Garden replacements", len(changed), flush=True)
random.seed(1317333)
for f in ["kit13", "flower", "trees", "paths", "garden", "undergrowth", "macro", "stone"]:
    T = G13
    run_part(f)
    assert not verts, f

group("光照 | 醉花樱")
lsun = bpy.data.lights.new("醉花樱 · 午后春光", "SUN")
lsun.color = (1, 0.929, 0.837)
lsun.angle = 0.044
osun = bpy.data.objects.new(lsun.name, lsun)
collection.objects.link(osun)
osun.matrix_world = (
    G13 @ pose(0, 0, 60) @ vv(0.913, -0.63, -1.214).to_track_quat("-Z", "Y").to_matrix().to_4x4()
)
lsun.energy = 0

tolerance = 0.00003
component("verify_neighbors")
