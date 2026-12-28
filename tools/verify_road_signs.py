"""Check the twelve placed signs and their printed compass directions in Blender."""
from pathlib import Path
from math import cos, sin, radians
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD


def verify_road_signs():
    scene = bpy.context.scene
    labels = ("若水路", "书山路", "学海路", "求是路")
    english = ("Ruoshui Road", "Shushan Road", "Xuehai Road", "Qiushi Road")
    types = (0, 0, 0, 0, 0, 1, 1, 1, 2, 3, 3, 3)
    signs = [ob for ob in scene.objects if "路牌编号" in ob]
    assert sorted(ob["路牌编号"] for ob in signs) == list(range(1, 13))
    for old in ("若水路 · 蓝杆、立体底座与原图牌面", "花坛南端 · 蓝杆路牌与实拍牌面"):
        assert old not in scene.objects, old
    ink = bpy.data.materials["校道路名 · 双面丝印"]
    image, = [n.image for n in ink.node_tree.nodes if n.type == "TEX_IMAGE"]
    assert ink["HHUC_print_png"] and image.packed_file and tuple(image.size) == (2048, 4096)
    for ob in signs:
        num = ob["路牌编号"]
        kind = types[num - 1]
        assert ob.name == f"校道路牌 {num:02d} · {labels[kind]}"
        assert ob["路名"] == labels[kind] and ob["英文路名"] == english[kind]
        assert not ob.hide_render and ob.get("影像依据")
        mesh = ob.data
        xf = WORLD.inverted() @ ob.matrix_world
        foot = Vector(ob["杆脚坐标"])
        uv = mesh.uv_layers.active.data
        rows, normals, centres = [], [], []
        for face in mesh.polygons:
            if mesh.materials[face.material_index] != ink:
                continue
            loops = list(face.loop_indices)
            points = [xf @ mesh.vertices[mesh.loops[i].vertex_index].co for i in loops]
            texels = [uv[i].uv for i in loops]
            bands = {int((1 - t.y) * 8) for t in texels}
            band, = bands
            rows.append(band)
            centre = sum(points, Vector()) / len(points)
            centres.append(centre)
            normal = (xf.to_3x3().inverted().transposed() @ face.normal).normalized()
            normals.append(normal)
            # On the observer's right the print U must increase. Check every
            # corner against the physical compass axes, not the metadata strings.
            right = Vector((0, 0, 1)).cross(normal)
            axis = right.x if kind == 0 else right.y
            assert abs(axis) > .82 and band == 2 * kind + (axis < 0), ob.name
            assert abs((centre - foot).dot(normal) - .049) < .0003, ob.name
            for point, t in zip(points, texels):
                horizontal = (point - centre).dot(right)
                assert abs(t.x - (.5 + horizontal / 1.122 * 1584 / 2048)) < .0003, ob.name
                vertical = (point.z - foot.z - 1.868) / .340
                assert abs(1 - t.y - (512 * band + 16 + 480 * (1 - vertical)) / 4096) < .0003, ob.name
        assert sorted(rows) == [2 * kind, 2 * kind + 1], ob.name
        assert normals[0].dot(normals[1]) < -.9999
        assert abs((centres[0] - centres[1]).length - .098) < .0003
        assert ((centres[0] + centres[1]) * .5 - foot - Vector((0, 0, 2.038))).length < .0003
    # The posts must land inside the verge, the planted tree pit and the
    # south end of the sign bed respectively. Check the built contact surfaces.
    at={ob["路牌编号"]:Vector(ob["杆脚坐标"]) for ob in signs}
    for i,ground in ((7,"书山路 · 旗台岔口路缘、双挡车桩和监控横臂"),
                     (10,"灯下 · 树池土面"),(11,"北门内 · 求是路牌砖花池与麦冬")):
        ob=scene.objects[ground]
        xf=ob.matrix_world.inverted()@WORLD
        up=Vector((0,0,1))
        ok,p,*_=ob.ray_cast(xf@(at[i]+up*.035),xf.to_3x3()@(-up),distance=.05)
        assert ok and abs((xf.inverted()@p).z-at[i].z)<.003,(i,ground)
    tree=(WORLD.inverted()@scene.objects["树冠 144 · 东侧校道"].matrix_world).translation
    lamp=(WORLD.inverted()@scene.objects["投光灯 · 四联灯罩、支架和地脚 02"].matrix_world).translation
    assert at[7].x>180.52 and 71.5<at[7].y<74.5
    assert lamp.y<tree.y<at[10].y and .30<(at[10]-tree).xy.length<.62
    assert 57.02<at[11].x<58.0 and 214.4<at[11].y<215.0
    print("ROAD SIGNS VERIFIED: 12 posts, 24 legible orientations, packed print atlas")




def verify_guide_tables():
    scene = bpy.context.scene
    sites = {"西门": (-222.18,59.15,.197), "北门": (57.24,223.80,.229), "东门": (415.28,51.59,.172)}
    names = ["校园导览 · "+n for n in ("校名、校训与校区简介","旧校区总平面图","云水纹")]
    for name in names:
        m = bpy.data.materials[name]
        image, = [n.image for n in m.node_tree.nodes if n.type=="TEX_IMAGE"]
        assert image.packed_file and min(image.size)>=1024 and m["HHUC_print_png"]
    assert sum(o.name.startswith("校门导览台 · ") for o in scene.objects)==3
    for key,pt in sites.items():
        ob = scene.objects["校门导览台 · "+key]
        corner = scene.objects["校门铺地 · "+key+"导览台转角"]
        assert not ob.hide_render and not corner.hide_render
        assert (Vector(ob["中心落点"])-Vector(pt)).length<.001
        mesh = ob.data
        xf = WORLD.inverted() @ ob.matrix_world
        UV = mesh.uv_layers.active.data
        ink = [[f for f in mesh.polygons if mesh.materials[f.material_index].name==n] for n in names]
        assert list(map(len,ink))==[1,1,4]
        for f in ink[0]+ink[1]:
            assert [tuple(UV[j].uv) for j in f.loop_indices]==[(0,0),(1,0),(1,1),(0,1)]
            normal = xf.to_3x3() @ f.normal
            assert .49<normal.z<.59 and normal.y>0
            assert (normal.x<0)==(key=="西门")
        assert ink[2][-1].normal.dot(ink[2][-2].normal)<-.999
        for f in ink[2]:
            assert all(0<u<1 for j in f.loop_indices for u in UV[j].uv)
        # The west pedestal bridges the old straight paving and its new return.
        sources = [corner]
        if key=="西门":
            sources.append(scene.objects["两侧路缘 · 入口处留空"])
        for x in (-.68,0,.68):
            for y in (-.206,.206):
                t = radians(ob["面板旋角"])
                world = WORLD @ (Vector(pt)+Vector((x*cos(t)-y*sin(t),x*sin(t)+y*cos(t),0)))
                for support in sources:
                    inv = support.matrix_world.inverted()
                    ok,hit,*_ = support.ray_cast(inv @ (world+Vector((0,0,.05))),
                                               inv.to_3x3() @ Vector((0,0,-1)))
                    if ok and abs((support.matrix_world @ hit).z-world.z)<.012:
                        break
                else:
                    raise AssertionError((key,x,y,tuple(world)))
        # Verify the underside as well as the bearing surface. The cut
        # kerbstones must extend into the local base along the full turn.
        x0,y0,r,side,limit = {
            "西门": (-222.26,58.7355,1.49,-1,.037),
            "北门": (57.178,223.57,1.34,1,.098),
            "东门": (414.58,49.164,3.17,1,-.020),
        }[key]
        local = corner.matrix_world.inverted() @ WORLD

        def surface(x, y, upwards=False):
            origin = local @ Vector((x,y,-.35 if upwards else 1.2))
            ray = local.to_3x3() @ Vector((0,0,1 if upwards else -1))
            hit,loc,*_ = corner.ray_cast(origin,ray)
            assert hit, (key,x,y)
            return (local.inverted() @ loc).z

        for j in range(12):
            angle = radians((j+.5)*7.5)
            dx,dy = side*cos(angle),sin(angle)
            x,y = x0+(r-.06)*dx,y0+(r-.06)*dy
            assert surface(x,y,True)<limit and abs(surface(x,y)-pt[2])<.006
            if key=="东门":
                assert .04<surface(x0+(r+.023)*dx,y0+(r+.023)*dy)<.11
        if key=="东门":
            for x,y in ((417.42,46.1),(416.85,50.13),(414.3,51.85),(413.23,49.46)):
                assert abs(surface(x,y)-pt[2])<.011
            for j in range(3):
                for x,y in ((408.74,49.12-.33*j),(411.01-.33*j,46.48)):
                    assert abs(surface(x,y)-pt[2]-.117*(j+1))<.004
    print("GATE GUIDES VERIFIED: 3 sites, 6 main prints, 12 cloud panels, supported bases")


def verify_shushan():
    """Check the walking surfaces and the low trunk/branch envelope, in metres."""
    import numpy as np
    from mathutils.kdtree import KDTree

    scene = bpy.context.scene
    lane,walk,trees,avenue,dorm,entry,corner,kerb,bank = [scene.objects[k] for k in (
        "书山路 · 旗台至宿舍南口混凝土路与低路缘",
        "乐水园 · 书山路两处收口与林间砖径",
        "书山路 · 两列树干刷白与园路灯",
        "两条校道 · 路面与缩缝", "公寓区 · 楼间横道、草坪晾晒架、路沿和铺装",
        "乐水园 · 树荫红砖路及圆心拼花节点",
        "书山路 · 旗台岔口路缘、双挡车桩和监控横臂", "两侧路缘 · 入口处留空",
        "水园 · 林地草坡与花田地表")]
    xf = {o:o.matrix_world.inverted() @ WORLD for o in (lane,walk,trees,avenue,dorm,entry,corner,kerb,bank)}
    def level(o,x,y):
        m = xf[o]
        ok,v,*_ = o.ray_cast(m @ Vector((x,y,.39)),m.to_3x3() @ Vector((0,0,-1)))
        return (m.inverted() @ v).z if ok else -100.

    # Sample the grade across the avenue return, the former 2.4 m gap and
    # the dorm junction. Double paving used to extend past the two posts.
    samples = 0
    for x in (175.66,176.28,177.54,178.34,179.71,180.26):
        last = None
        for y in np.arange(69.01,117.,.127):
            z = max(level(o,x,y) for o in (lane,avenue,dorm))
            assert .026<z<.157 and (last is None or abs(last-z)<.023), (x,y,z,last)
            last = z
            samples += 1
    for x in (177.06,178.94):
        assert .037<level(lane,x,73.87)<.049 and level(corner,x,73.87)>.05
    assert len(trees["沿路树列"])==15
    for y in np.arange(68.86,72.48,.05):
        for off in (-.46,0,.46):
            x = 197.62+.045*(y-69)+max(0.,y-70.5)**2*.155+off
            z = max(level(o,x,y) for o in (walk,entry,avenue))
            assert .137<z<.165 and level(kerb,x,y)<z,(x,y,z)
            samples += 1
    paths = []
    for k,anchor in enumerate(((180.52,74.22),(180.395,114.50))):
        line = np.asarray(walk["路径"+str(k)]).reshape(-1,2)
        assert np.linalg.norm(line[0]-anchor)<.02
        assert np.linalg.norm(line[-1]-(212.83,99.59))<1.7
        assert np.diff(line[:,0]).min()>0 and np.linalg.norm(np.diff(line,axis=0),axis=1).max()<.25
        paths.append(line)
        t = np.gradient(line,axis=0)
        n = np.stack((-t[:,1],t[:,0]),axis=1)
        n /= np.linalg.norm(n,axis=1)[:,None]
        n[0] = (0.,1.)
        for off in (-.54,0,.54):
            last = None
            for x,y in line+off*n:
                z = max(level(o,x,y) for o in (lane,walk,entry))
                assert level(bank,x,y)<z-.004,("grass over paving",k,x,y,z)
                assert .026<z<.198 and (last is None or abs(z-last)<.023),(k,x,y,z,last)
                last = z
                samples += 1
    # Keep the two inner kerbs apart until they pass under the round
    # inlay. Previously both edging strips crossed on the visible bricks.
    inner = []
    for line,side in zip(paths,(.756,-.696)):
        t = np.gradient(line,axis=0)
        n = np.stack((-t[:,1],t[:,0]),axis=1)
        edge = line+side*n/np.linalg.norm(n,axis=1)[:,None]
        fine = np.vstack([edge[:-1]+f*np.diff(edge,axis=0) for f in np.arange(0,1,.1)])
        inner.append(fine[(np.linalg.norm(fine-(212.82,99.60),axis=1)>1.966)&(fine[:,0]>207)])
    assert min(np.linalg.norm(inner[1]-point,axis=1).min() for point in inner[0])>.07
    # Check the actual transformed low geometry, including leaning trees.
    line = np.vstack(paths)
    kd = KDTree(len(line))
    for i,(x,y) in enumerate(line):
        kd.insert((x,y,0.),i)
    kd.balance()
    for label in ("水园 · 蓝色矮柱灯、监控和折臂庭院灯","水园 · 林下石凳和靠背椅",
                  "书山路 · 两列树干刷白与园路灯"):
        element = scene.objects[label]
        local = WORLD.inverted() @ element.matrix_world
        for v in element.data.vertices:
            p = local @ v.co
            if .17<p.z<2.25 and 179<p.x<213.5 and 70<p.y<116.:
                assert kd.find((p.x,p.y,0.))[2]>.74,(label,tuple(p))
    data = {}
    for o in scene.objects:
        if o.type!="MESH" or o.hide_render or not o.name.startswith((
                "宿舍 · 乔木.","tree_small_02.","jacaranda_tree.","水园 · 乔木.",
                "shrub_02.","绿篱 · 修剪灌木.","组团 · 灌木.")):
            continue
        local = WORLD.inverted() @ o.matrix_world
        x,y,z = local.translation
        if not (164<x<224 and 61<y<127):
            continue
        if o.data not in data:
            a = np.empty(len(o.data.vertices)*3,"f")
            o.data.vertices.foreach_get("co",a)
            data[o.data] = a.reshape(-1,3)
        a = data[o.data]
        rot = np.asarray(local.to_3x3(),dtype="f")
        h = a[:,2]*rot[2,2]+z if np.max(np.abs(rot[2,:2]))<.00001 else (a*rot[2]).sum(axis=1)+z
        low = a[(h>.19)&(h<2.25)] @ rot.T+np.array(local.translation)
        if not len(low):
            continue
        xs,ys,_ = low.T
        f = np.clip((ys-94)/22.397,0.,1.)
        assert not np.any((xs>175.55-.61*f)&(xs<180.47-.135*f)&(ys>69.)&(ys<117.)),o.name
        radius = np.hypot(np.max(abs(xs-x)),np.max(abs(ys-y)))
        if kd.find((x,y,0.))[2]<radius+1.:
            assert all(kd.find((i,j,0.))[2]>.73 for i,j,_ in low),o.name
    print("SHUSHAN VERIFIED",samples,"paving samples, clear lanes, lights, both garden entries and 15 tree bases",flush=True)


if __name__ == "__main__":
    verify_road_signs()
    verify_guide_tables()
    verify_shushan()
