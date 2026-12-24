"""Fail the build on blocked rooms, missing prints, or broken environment channels."""
import json
from mathutils.bvhtree import BVHTree
bpy.context.view_layer.update()
assert len(prints)==24 and len(pendants)>6 and len(letters)==3
assert len([o for o in s.objects if "跨双开玻璃展柜" in o.name])==12
assert len([o for o in s.objects if "三跨双面书架" in o.name])==88+window_report["shelves"]
assert len([o for o in s.objects if "六席长桌" in o.name])==68+window_report["tables"]
assert window_report["opened"]==134 and window_report["tested"]==8
assert not remaining
assert not verts and not faces

# A clear ray from the hall floor reaches the roof glass before hitting anything
# opaque. Only the original massing objects and the new structural parts matter.
sources = ("低窗墙 ·", "入口西返墙 ·", "中庭 · 双层回廊", "采光井 · 斜切", "入口素墙及转角",
           "东翼 · 圆角泛水", "五层阅览室 · 八开间", "临广场东翼 ·", "塔楼 · 两列高窗")
tests = [((32.7,99.2,1.13),(0,0,1),5.85),
         ((20.23,93.54,1.85),(1,0,0),5.89),
         ((42.09,103.5,1.79),(1,0,0),3.22),
         ((32.04,99.56,2.16),(0.581,-0.814,0),8.5)]
for o in s.objects:
    if o.type!="MESH" or not o.name.startswith(sources):
        continue
    mesh = o.data
    bvh = BVHTree.FromPolygons(coords(o),[list(p.vertices) for p in mesh.polygons])
    for start,direction,length in tests:
        loc,_,_,_ = bvh.ray_cast(Vector(start),Vector(direction),length)
        assert loc is None, (o.name, start, loc)

def check_stair():
    # Cast through the actual stair mesh. A closed opening, an extra section
    # of gallery, or a flight mounted the wrong way should fail the build.
    structures = [s.objects[name] for name in (
        "中庭 · 圆弧塔内双跑楼梯", "中庭 · 弧形梯井、开口和半高裙墙",
        "中庭 · 双层回廊、石材腰梁及夹玻栏板", "采光井 · 斜切天花及回廊底板")]
    trees = [BVHTree.FromPolygons(coords(o),[list(p.vertices) for p in o.data.polygons])
             for o in structures]
    paths = [((28.5,98.50,1.80),(-1,0,0),2.10),
             ((28.6,98.50,5.00),(-1,0,0),1.35),
             ((26.83,97.42,4.82),(0,-1,0),1.29)]
    for point,direction,dist in paths:
        for ob,tree in zip(structures,trees):
            hit = tree.ray_cast(Vector(point),Vector(direction),dist)[0]
            assert hit is None, (ob.name,point,hit)
    samples = []
    for i in range(8):
        z = (i+1)*(F1-F0)/16
        samples.extend([(26.265-(i+0.5)*0.245,99.2,F0+z),
                        (24.55+(i+0.5)*0.245,97.55,(F0+F1)/2+z)])
    for x,y,z in samples:
        hit = trees[0].ray_cast(Vector((x,y,z+0.08)),Vector((0,0,-1)),0.16)[0]
        assert hit is not None and abs(hit.z-z)<0.001, (x,y,z,hit)
        for ob,tree in zip(structures,trees):
            obstruction = tree.ray_cast(Vector((x,y,z+0.01)),Vector((0,0,1)),1.87)[0]
            assert obstruction is None, (ob.name,x,y,z,obstruction)
    return dict(steps=len(samples),openings=len(paths))


stair_check = check_stair()


def check_east_return():
    def mesh(o):
        return BVHTree.FromPolygons(coords(o),[list(p.vertices) for p in o.data.polygons])
    masonry,frame = map(mesh,(east_round_wall,slit_frame))
    world_to_slot = slit_plane.inverted()
    direction = slit_plane.to_3x3() @ Vector((0,1,0))
    def depth(tree,z):
        pt = tree.ray_cast(slit_plane @ Vector((0,-0.5,z)),direction,1)[0]
        return None if pt is None else (world_to_slot @ pt).y
    for lo,hi in east_slits:
        for z in (lo+0.21,hi-0.21):
            assert 0.067<depth(frame,z)<0.08 and 0.133<depth(masonry,z)<0.15, z
        for z in (lo-0.15,hi+0.15):
            assert depth(frame,z) is None and abs(depth(masonry,z))<0.01, z
    base = mesh(s.objects["展廊 · 瓷砖台座、井盖与检修口"])
    for x in (55.45,55.61):
        for y in (98.35,98.50):
            pt = base.ray_cast(Vector((x,y,0.33)),Vector((0,0,-1)),0.12)[0]
            assert pt and abs(pt.z-coords(mail_object)[:,2].min())<0.0001
    box_mesh = mesh(mail_object)
    for solid in (east_round_wall,slit_frame,s.objects["东廊 · 第01跨双开玻璃展柜"]):
        assert not box_mesh.overlap(mesh(solid)), solid.name
    return dict(recessed_windows=len(east_slits),post_base_corners=4)


east_check = check_east_return()

# Keep the service bundle inside the brick pier between window bays.
pipe_vertices = coords(conduit)
bundle = pipe_vertices[(pipe_vertices[:,2]>18.4) & (pipe_vertices[:,0]<15.57)]
assert len(bundle)>0 and bundle[:,1].min()>101.84 and bundle[:,1].max()<102.86


def check_north_gallery():
    solids = [north_windows,north_core,north_gallery,
              s.objects["东阅览室 · 两层退台、上层天线和沿边检修栏"]]
    trees = [BVHTree.FromPolygons(coords(o),[list(p.vertices) for p in o.data.polygons])
             for o in solids]
    for i in range(1,5):
        for x in (24.64,25.78,27.41):
            ray = Vector((x,118.2,i*north_step+1.68))
            hits = [t.ray_cast(ray,Vector((0,-1,0)),5)[0] for t in trees]
            nearest = max(p.y for p in hits if p is not None)
            assert 114.29<nearest<114.55,(i,x,nearest)
    return 4


north_openings = check_north_gallery()


def check_approach():
    # Use the assembled surfaces, not just the outline used by the generator.
    objects = [s.objects[name] for name in (
        "沥青与路缘 · 铸铁检修井","路口 · 停车线、树池与石材侧石",
        "四级斜切花岗岩台阶","转角圆弧路缘和东侧人行道","两条校道 · 路面与缩缝",
        "展廊 · 瓷砖台座、井盖与检修口",
        "商院门口所见 · 转角四层侧门、玻璃棚和台阶",
        "图书馆 · 球场侧绿带和分段路缘石",
        "活动中心 · 林荫路、门前网格线与长廊下的排水井",
        "河苑 · 入口道路、公告栏、落叶与单车")]
    geometry = [BVHTree.FromPolygons(coords(o),[list(p.vertices) for p in o.data.polygons])
                for o in objects]

    def level(x,y):
        hits = []
        for o,tree in zip(objects,geometry):
            pt,_,idx,_ = tree.ray_cast(Vector((x,y,0.28)),Vector((0,0,-1)),0.32)
            if pt is not None:
                material = o.material_slots[o.data.polygons[idx].material_index].material
                hits.append((pt.z,material.name))
        assert hits,(x,y)
        return max(hits)

    crosses = 0
    for y in np.linspace(83.95,95.42,26):
        for x in np.linspace(54.22,64.22,51):
            height,mt = level(x,y)
            assert "沥青" in mt and 0.052<height<0.071, (x,y,height,mt)
            crosses += 1
    for a in np.linspace(-pi/2,0,13):
        samples = [level(56.82+r*cos(a),97.355+r*sin(a))[0] for r in (1.48,1.65,1.81)]
        assert abs(samples[0]-0.145)<0.002 and abs(samples[1]-0.156)<0.002 and samples[2]<0.08,samples
    for y in np.linspace(97.42,123.38,40):
        walk,kerb,road = [level(x,y)[0] for x in (58.29,58.48,58.78)]
        assert abs(walk-0.145)<0.002 and abs(kerb-0.156)<0.002 and road<0.115,(y,walk,kerb,road)
    # Include the exact footprint of the former 31 mm step in the close-up,
    # then the full approach to the first tread in the door's local axes.
    # The extended first tread now covers the innermost sample by 25 mm.
    h,mt = level(-32.345,91.691)
    assert "石材" in mt and abs(h-0.177)<0.001, (h,mt)
    west = [(-32.345,91.591),(-30.034,89.311),(-33.954,92.573),(-34.15,91.45)]
    angle = atan2(-6.568,13.378)
    for u in np.linspace(2.61,13.02,39):
        for v in np.linspace(-4.2,-2.71,11):
            west.append((-34.485+u*cos(angle)-v*sin(angle),
                         95.686+u*sin(angle)+v*cos(angle)))
    for x,y in west:
        h,mt = level(x,y)
        assert "沥青" in mt and abs(h-0.058)<0.001, (x,y,h,mt)
    junction_samples = 0
    for y in np.linspace(85.65,93.15,16):
        for x in np.linspace(-40.23,-34.62,35):
            h,mt = level(x,y)
            expected = 0.058+0.043*min(1,max(0,(-35.62-x)/2.322))
            assert "沥青" in mt and abs(h-expected)<0.001, (x,y,h,mt)
            junction_samples += 1
    # Check uninterrupted grass at the two former pole positions and
    # across the north end of the island, inside the continuous rim.
    for x,y in [(-33.205,85.06),(-32.42,84.75),(-35.62,84.63),(-36.13,84.4)]:
        h,mt = level(x,y)
        assert "草地" in mt and abs(h-0.152)<0.001, (x,y,h,mt)
    for y in (72.01,84.65):
        h,mt = level(-18.42,y)
        assert "沥青" in mt, (y,h,mt)
    for x,y in [(-17.887,73.926),(-17.787,72.656)]:
        h,mt = level(x,y)
        assert "草地" in mt, (x,y,h,mt)
    # The photo from across the avenue shows a different corner. Reject
    # duplicated posts, luminous inserts and detached lights on this island.
    def over_island(x, y, z):
        return -38.1 < x < -28.2 and 75.1 < y < 85.6
    for name in ("转角 · 双臂灯与监控杆","馆外 · 塔楼、阅览楼、入口及题词墙连续线灯"):
        assert not any(over_island(*v) for v in coords(s.objects[name])), name
    for light in s.objects:
        if light.type=="LIGHT" and "灯组" in light:
            assert not over_island(*(inv @ light.matrix_world.translation)), light.name
    for y in np.linspace(74.55,82.09,18):
        for x in (-41.81,-40,-38.3):
            h,mt = level(x,y)
            assert "沥青" in mt and abs(h-(0.121-0.020*(y-74.5)/7.63))<0.001,(x,y,h,mt)
    for plant in island_tree:
        x,y,z = inv @ plant.matrix_world.translation
        assert "草地" in level(x,y)[1], plant.name
    assert len(north_plants)>=22
    for plant in north_plants:
        x,y,z = inv @ plant.matrix_world.translation
        assert "草地" in level(x,y)[1], (plant.name,x,y,level(x,y))
    for plant in s.objects:
        if nearby(plant):
            x,y,z = inv @ plant.matrix_world.translation
            assert not (0<x<23 and 63<y<70.79 and z<0.15), (plant.name,x,y)
    for x in (-37.1,-33.2,-31.65,-30.05,-28.77):
        top = 0.121-0.060*max(0,x+32)/7
        for y in (74.47,74.53,74.86,75.22):
            h,mt = level(x,y)
            z = top-(top-0.058)*max(0,y-74.50)/0.75
            assert "沥青" in mt and abs(h-z)<0.001,(x,y,h,mt)
    return dict(plaza=crosses,bend=13,east_walk=40,west_apron=len(west),
                court_link=junction_samples)


approach_check = check_approach()
initial = {key:control[key] for key in channels.values()}
def simulate(hour, season, clouds, wetness):
    for key,value in zip("hscw",(hour,season,clouds,wetness)):
        control[channels[key]] = float(value)
    control.update_tag()
    bpy.context.view_layer.update()
    return [sun.data.energy,s.objects["东廊 · 檐下灯"].data.energy,
            M[paving].node_tree.nodes.get("Principled BSDF").inputs["Coat Weight"].default_value]

noon = simulate(12,1,0,0)
rain = simulate(12,1,1,1)
night = simulate(21,3,0,0.2)
assert noon[0]>rain[0]>night[0] and noon[1]<night[1] and rain[2]>0.70
for key,val in initial.items():
    control[key] = val
control.update_tag()
bpy.context.view_layer.update()
owners = [o.data for o in s.objects if o.type=="LIGHT"] + [sun,s.world.node_tree]
owners.extend(m.node_tree for m in bpy.data.materials if m.node_tree and m.users)
invalid = [(o.name, fc.data_path, fc.driver.expression)
           for o in owners if o.animation_data
           for fc in o.animation_data.drivers if not fc.driver.is_valid]
assert not invalid, invalid[:5]
report = dict(noon=noon, rain=rain, night=night, adjusted=adjusted, removed=removed,
              vegetation_conflicts=remaining, clear_rays=len(tests), posters=len(prints),
              alignment=alignment, stairs=stair_check, east_return=east_check,
              north_openings=north_openings, windows=window_report, covers=cover_report, approach=approach_check, **contact_report)
control["核验"] = json.dumps({k:v for k,v in report.items() if k not in ("removed","adjusted")})
print("LIBRARY VERIFIED",control["核验"],flush=True)
