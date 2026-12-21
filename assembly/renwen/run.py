from pathlib import Path

D = Path(__file__).resolve().parent
component("open_site")
random.seed(23804)
rng = np.random.default_rng(25063)
A = W @ pose(66.884, 65.723, 0.154, -pi / 2)
T = A
local = A.inverted()
K = json.loads(rd(D / "proof/fit.json"))
length = 11.2
depth = 2.418
zlip = 0.1575
pitch = 0.27848 / depth


def lip(y):
    return zlip + pitch * y


def lawn(x, y):
    return (
        0.019
        + 0.026 * sin(0.613 * x + 0.47 * y)
        + 0.015 * sin(1.188 * y - 0.822 * x)
        + 0.167 * exp(-(((y - 7.8) / 1.88) ** 2)) * (0.81 + 0.19 * sin(x))
        + 0.036 * exp(-(((x - 6) / 3) ** 2))
    )


def fingerprint(o):
    return [
        o.type,
        o.data.name if o.data else "",
        [float(a) for r in o.matrix_world for a in r],
        len(o.data.vertices) if o.type == "MESH" else 0,
    ]


keep = {o.name: fingerprint(o) for o in s.objects}
changed = []


def replace_border():
    rem = []
    for ob in s.objects:
        if ob.type != "MESH":
            continue
        x, y, z = local @ ob.matrix_world.translation
        if (
            ob.name.startswith(("jacaranda_tree.", "tree_small_02.", "绿篱 · 修剪灌木"))
            and -14.05 < x < 13.04
            and 1.55 < y < 6.64
        ):
            rem.append(ob)
        elif ob.name in [
            "jacaranda_tree.014",
            "jacaranda_tree.013",
            "jacaranda_tree.012",
            "tree_small_02.005",
        ]:
            rem.append(ob)
        elif ob.name.startswith("树冠 144 · 东侧校道"):
            changed.append(ob.name)
            ob.location = A @ vv(8.197, 0.902, -0.029)
            ob.scale.x *= 0.712
            ob.scale.y *= 0.673
            ob["树干坐标 m"] = list((inv @ ob.location)[:2])
    for o in rem:
        changed.append(o.name)
    print("Border replacements", len(rem), flush=True)
    bpy.data.batch_remove(ids=rem)


if "before" not in args:
    replace_border()
    for n in ("scans", "bed", "leaves", "bank", "land", "fixture", "finish8", "junction", "island"):
        run_part(n)

tolerance = 0.000025
component("verify_neighbors")
