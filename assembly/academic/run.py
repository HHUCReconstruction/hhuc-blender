from pathlib import Path

D = Path(__file__).resolve().parent
component("open_site")
random.seed(475104)


def fingerprint(o):
    return [
        o.type,
        o.data.name if o.data else "",
        [float(a) for r in o.matrix_world for a in r],
        len(o.data.vertices) if o.type == "MESH" else 0,
    ]


keep = {o.name: fingerprint(o) for o in s.objects}
HD = W @ pose(358.5, 30.6, 0, pi)
GY = W @ pose(-183.05, 9.8, 0, pi)
ZY = W @ pose(381.0, -40.5, 0, pi)
for f in [
    "common",
    "houde",
    "lobby",
    "garden",
    "stones",
    "flora",
    "gym",
    "tower",
    "details9",
    "sky",
]:
    run_part(f)

tolerance = 0.000025
component("verify_neighbors")
