"""Run in Blender on the assembled campus. Test finished geometry, not just the plan."""
from math import atan2, pi
import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree


def verify_student_center():
    def pose(x, y, a):
        return Matrix.Translation((x, y, 0)) @ Matrix.Rotation(a, 4, "Z")

    world = pose(0,13.78,-.123).inverted() @ pose(89.5,-71.3,atan2(.844,.536)) @ pose(-63,159,-pi/2)
    hall = world @ pose(9.76,138.61,pi/2)
    wall = world @ pose(-17.08,162.71,0)
    scene = bpy.context.scene
    roof = scene.objects["活动中心 · 蓝色双坡屋面、后台高跨与北侧安全出口"]
    finishes = {"活动中心 · 天蓝彩钢", "活动中心 · 旧红彩钢", "活动中心 · 浅蓝透光板"}
    sheets = [p for p in roof.data.polygons if len(p.vertices) == 4 and p.area > 1.5
              and roof.material_slots[p.material_index].name in finishes]
    normal_matrix = roof.matrix_world.to_3x3().inverted().transposed()
    assert len(sheets) == 2 * (102 + 84), len(sheets)
    assert all((normal_matrix @ p.normal).normalized().z > .9 for p in sheets), "Inverted roof panel"
    deps = bpy.context.evaluated_depsgraph_get()
    surfaces = []
    for obj in scene.objects:
        if obj.type != "MESH" or obj.hide_render or not obj.users_collection:
            continue
        zone = obj.users_collection[0].name.split()[0]
        # The final 57.431 m joint hands the east approach to the paved
        # canteen frontage. Include both meshes in the same clearance test.
        if zone not in {"94", "95", "96", "97", "182"} and not obj.name.startswith(
            ("活动中心 · 林荫路", "河苑 · 入口道路、公告栏、落叶与单车")
        ):
            continue
        assert obj.data.polygons, obj.name
        surfaces.append((obj.name, obj.matrix_world.inverted(), BVHTree.FromObject(obj, deps)))

    def cast(space, a, b):
        results = []
        for name, inv, tree in surfaces:
            start, end = inv @ (space @ Vector(a)), inv @ (space @ Vector(b))
            hit, _, _, distance = tree.ray_cast(start, (end-start).normalized(), (end-start).length)
            if hit is not None:
                results.append((distance, name))
        return sorted(results)

    def clear(space, a, b):
        hits = cast(space, a, b)
        assert not hits, (a, b, hits[:4])

    def floor(space, x, y, elevation):
        hits = cast(space, (x,y,elevation+.3), (x,y,elevation-.12))
        assert hits and abs(hits[0][0]-.3) < .012, (x,y,elevation,hits[:3])

    for i in range(10):
        floor(hall, 0, -5.58+.36*i, .104+(1.63-.104)*(i+1)/10)
    for side in (-1,1):
        for dx in (-.27,0,.27):
            x = (9.49+dx)*side
            for z in (1.71,2.54,3.48):
                clear(hall,(dx,-1.47,z),(dx,4.53,z))
                clear(hall,(dx,4.53,z),(x,4.53,z))
                clear(hall,(x,4.53,z),(x,33.39,z))
                clear(hall,(x,19.35,z),(0,19.35,z))
            for i in range(60):
                floor(hall,x,4.53+i*.483,1.63)
    rows = [o for o in scene.objects if o.name.startswith("礼堂 · 观众席至第 ")]
    assert sum(o["席数"] for o in rows) == 22*(8+12+8)
    # A ray through the black metal-lined cut-outs must pass all the way through the plaster.
    for x in (-3.141, -3.141-.348, -3.141+.348):
        clear(wall,(x,-.28,1.625),(x,.52,1.625))
    assert cast(wall,(-3.33,-.28,1.625),(-3.33,.52,1.625))
    sails = [o for o in scene.objects if o.name.startswith("长廊 · 独立张拉膜峰")]
    assert len(sails) == 10 and all(o.data.uv_layers.active for o in sails)
    assert scene.objects.get("长廊 · 蓝色双坡小棚、不锈钢拼装水箱和爬梯")
    for y in (136.31,138.61,140.94):
        for x in range(24,59):
            floor(world,x,y,.102)
        clear(world,(23.6,y,1.24),(58.46,y,1.24))
    for ob in scene.objects:
        if ob.name.startswith(("图书馆树群 · ","北区 · 行道树","组团 · 灌木","jacaranda_tree")):
            x,y,z = world.inverted() @ ob.matrix_world.translation
            assert not (23.55 < x < 58.55 and 135.6 < y < 141.62 and z < 1.2), (ob.name,x,y)
    for y in (157.35,158.55,159.81):
        clear(world,(-25,y,.37),(2,y,.37))
        clear(world,(-25,y,1.88),(2,y,1.88))
    for ch in "水文化长廊":
        obj = scene.objects[ch+" · 立体字 "+ch]
        zs = [v.co.z for v in obj.data.vertices]
        assert abs(max(zs)-min(zs)-.016) < .0002
    print("STUDENT CENTER VERIFIED",len(surfaces),"meshes, both side aisles, 10 steps, road, through-wall relief and 10 sails")


if __name__ == "__main__":
    verify_student_center()
