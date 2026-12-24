from pathlib import Path

D = Path(__file__).resolve().parent
run_part("survey")
s.name = "新北校区 | 图书馆 · 英才楼 · 为学楼 · 若水广场"
Y = W
T = W
random.seed(18016)
choice = random.choice
R = random.uniform
instance_prefix = "图书馆 · "
tree_display = "TEXTURED"
component("plant_instances")
component("linework")
component("landscape_blob")
component("ground_litter")
component("area_lights")
component("plant_catalog")
component("academic_palette")
# The rear return and the north gallery have their own finishes.
# They must survive changes in the materials used on the Weixue bridge.
if "灰蓝隔板" not in M:
    mat("灰蓝隔板", "8393a3", .5, .35)
if "步廊 | 防滑面层" not in M:
    tile("步廊 | 防滑面层", "81919e", "919fa8", "586470", .302, .302, .0029)
component("building_parts")
# Refit the main threshold and the adjoining inscribed return independently to the two surveyed roof edges.
FE = W @ pose(41.725, 91.65, 0, 0.6197)
FR = FE @ Matrix.Diagonal((1.492, 1.285, 1.185, 1))
originalWall = G.inverted() @ pose(3.36, 21.91, 0, atan2(-3.86, 12.05))
WE = W @ pose(43.25, 96.53)
MW = WE @ Matrix.Diagonal((0.918, 1.015, 1.004, 1)) @ originalWall.inverted()


def refit(ob, xf):
    q = xf @ ob.matrix_world.copy()
    # Blender decomposes object transforms into TRS, losing shear on rotated, non-uniformly scaled meshes.
    if ob.type == "MESH" and (
        ob.users_collection[0].name[:2] in ("02", "03", "14")
        or ob.name.startswith(("题词墙 ·", "竹枝与"))
    ):
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        tr = Matrix.Translation(q.translation)
        ob.data.transform(tr.inverted() @ q)
        if ob.name.startswith("题词墙 ·"):
            # Turn the return inward under the semicircular coping, keeping the inscribed plane unchanged.
            u = inv @ tr
            for pt in ob.data.vertices:
                r = u @ pt.co
                if pt.index < 8 and r.y > 100:
                    r.y = 98.266
                    pt.co = u.inverted() @ r
                if 272 <= pt.index < 280:
                    r.x = 53.702 if r.x < 55 else 53.994
                    pt.co = u.inverted() @ r
        ob.data.update()
        ob.matrix_world = tr
    else:
        ob.matrix_world = q


drop = []
moved = 0
for ob in list(s.objects):
    n = ob.name
    cn = ob.users_collection[0].name[:2]
    x, y, z = inv @ ob.location
    if cn == "01" or cn == "12" or n in ["东侧人行步道", "四级斜切花岗岩台阶"]:
        drop.append(ob)
        continue
    if ob.type == "CAMERA":
        continue
    if cn == "14" or n.startswith("题词墙 ·"):
        refit(ob, MW)
        continue
    if cn in ["02", "03", "13"] or (
        cn == "09" and abs(ob.location.x) < 16.38 and -7 < ob.location.y < 8
    ):
        refit(ob, FR)
        moved += 1
        continue
    if ob.type == "MESH" and n.startswith(
        (
            "tree",
            "英才 ·",
            "shrub",
            "fern",
            "麦冬",
            "草甸",
            "草地 ·",
            "grass",
            "边缘草",
            "树冠",
            "复冠",
            "jacaranda",
            "绿篱",
            "为学 ·",
            "林下乔木 · ",
        )
    ):
        if -37 < x < 58 and 71.2 < y < 121.6:
            drop.append(ob)
bpy.data.batch_remove(ids=drop)
print("Previous volumes and vegetation cleared", len(drop), "front elements retained", moved, flush=True)
for n in ["walls", "roofwork", "library", "mast", "rear", "garden", "forecourt", "adjacent", "relief"]:
    T = W
    run_part(n)
