"""Blender -> versioned, engine-independent FBX + material / light / placement data."""
from collections import defaultdict
from hashlib import sha1
import json
import os
from pathlib import Path
import sys

import bpy
from mathutils import Vector, Matrix
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(HERE.parent)]
from cameras import WORLD
from surfaces import SurfaceLibrary

OUT = Path(os.getenv("HHUC_EXCHANGE", ROOT / "build/unreal/Library")).resolve()
if OUT.drive.lower() == "c:":
    raise RuntimeError("Choose a non-system volume for the library exchange")
(OUT / "Meshes").mkdir(exist_ok=True, parents=True)
CAMPUS = os.getenv("HHUC_CAMPUS")=="1"
LOCAL = WORLD.inverted()
CORE = set("02 03 13 14 61 62 63 64 65 66 67 68 201 202 203 204 205 206 207 208 209".split())
# Core collections are exported in full. Other campus collections supply a
# context band for shadows, reflections, trees and continuous street surfaces.
SITE = (-64, 116, 49, 250)
CONTEXT = set("04 05 08 09 15 17 18 19 20 26 29 33 34 35 36 37 38 47 69 74 75 76 77 78 94 96 97 100 102 113 114 128 129 130 182 189 194 195 196 197".split())
# The view past the gallery continues along the road to the north gate.
CONTEXT.update("91 112 116 117 118 127 175 178 181 184 185".split())
VIEWS = {
    "Entrance": [[55.22,66.43,3.03],[39.15,91.31,11.35]],
    "Dusk": [[60.65,63.79,3.09],[39.15,91.31,7.85]],
    "Atrium": [[30.27,103.36,2.41],[38.22,94.54,3.42]],
    "Stair": [[32.43,101.09,2.36],[26.22,98.66,2.69]],
    "Gallery": [[62.45,99.36,1.86],[55.4,105.35,1.92]],
    "Reading": [[5.78,92.39,2.30],[-14.92,92.64,2.32]],
    "Landing": [[40.94,101.73,5.22],[29.40,98.26,3.79]],
    "West": [[-44.91,77.25,2.4],[-31.32,96.55,5.0]],
    "Roof": [[49,85,32],[33,98,6.54]],
    "Rear": [[13.6,146.7,27.5],[24.65,116.5,12.8]],
}


def xyz(v):
    return [round(float(e), 7) for e in v]


def uid(s):
    return sha1(s.encode("utf8")).hexdigest()[:14]


def site_scope(ob, group, mat):
    if group in CORE:
        return True
    if group not in CONTEXT or ob.type != 'MESH':
        return False
    b = [mat @ Vector(p) for p in ob.bound_box]
    lo, hi = [list(map(f, zip(*b))) for f in (min, max)]
    if lo[0] > SITE[1] or hi[0] < SITE[0] or lo[1] > SITE[3] or hi[1] < SITE[2]:
        return False
    # Keep the near ground cover and avoid importing distant gardens.
    if hi[2] < 1.7 and max(hi[0]-lo[0], hi[1]-lo[1]) < 5:
        if not (-54 < mat.translation.x < 79 and 57 < mat.translation.y < 146):
            return False
    return True


def cut_context(mesh, mat):
    """Cull complete outlying faces of campus-wide road meshes, never resample foliage."""
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(mesh)
    drop = []
    for f in bm.faces:
        co = [mat @ v.co for v in f.verts]
        if (min(v.x for v in co) > SITE[1]+5 or max(v.x for v in co) < SITE[0]-5 or
                min(v.y for v in co) > SITE[3]+5 or max(v.y for v in co) < SITE[2]-5):
            drop.append(f)
    bmesh.ops.delete(bm, geom=drop, context='FACES')
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def lights_and_exposure(scene, bank):
    control = scene.objects["HHUC · 环境控制"]
    lamps = [o for o in scene.objects if o.type == 'LIGHT' and not o.hide_render
             and (o.data.type == 'AREA' if CAMPUS else o.users_collection[0].name.startswith('207 '))]
    levels = {}
    for title, hour in (("night", 21.0), ("day", 13.0)):
        control["当地时间"] = hour
        control.update_tag()
        bpy.context.view_layer.update()
        levels[title] = {o.name: round(o.data.energy, 5) for o in lamps}
        bank.emissions(title)
    result = []
    for o in lamps:
        m = LOCAL @ o.matrix_world
        result.append(dict(name=o.name, circuit=o.get('灯组',o.users_collection[0].name.split(' | ')[-1]),
                           library=o.users_collection[0].name.startswith('207 '), position=xyz(m.translation),
                           forward=xyz(m.to_3x3() @ Vector((0,0,-1))),
                           width_axis=xyz(m.to_3x3() @ Vector((1,0,0))),
                           size=[o.data.size, o.data.size_y if o.data.shape in ('RECTANGLE','ELLIPSE') else o.data.size], color=xyz(o.data.color),
                           watts={p: v[o.name] for p,v in levels.items()}))
    assert sum(l['library'] for l in result)==135
    assert any(l['watts']['night'] > l['watts']['day'] for l in result if l['library'])
    return result


def profile_segments(scene):
    """Original un-bevelled LED centre lines, in campus metres, for wall spill."""
    obj=scene.objects['馆外 · 塔楼、阅览楼、入口及题词墙连续线灯']
    xf=LOCAL @ obj.matrix_world
    mesh=obj.data
    slot=mesh.materials.find('馆外 | 檐口蓝白灯带')
    assert slot>=0
    segments=[]
    for k in range(0,len(mesh.polygons),6):
        face=mesh.polygons[k]
        if face.material_index!=slot:
            continue
        v=[xf @ mesh.vertices[i].co for i in range(min(face.vertices),min(face.vertices)+8)]
        mid=sum(v,Vector())/8
        tangent=v[1]-v[0]
        out=tangent.normalized().cross(Vector((0,0,1)))
        axis=max([tangent,v[4]-v[0]],key=lambda t:t.length)
        a,b=mid-axis*.5,mid+axis*.5
        segments.append([xyz(a),xyz(b),xyz(out)])
    assert len(segments)>20
    return segments


def placements(scene):
    groups = defaultdict(list)
    for o in sorted(scene.objects, key=lambda x:x.name):
        # Keep seasonal flowers and jets even when the current Blender
        # preset hides them. The tour selects the same geometry at runtime.
        seasonal = CAMPUS and (o.get('HHUC_spray') or o.get('HHUC_grove'))
        if o.type not in ('CURVE','MESH','FONT') or (o.hide_render and not seasonal) or o.get('HHUC_cycles_volume'):
            continue
        group = o.users_collection[0].name.split(' ')[0]
        # Hidden daytime objects are skipped by Blender's view-layer
        # evaluation. Their world matrix may still be identity after load.
        if seasonal:
            assert not o.parent and not o.constraints
        mat = LOCAL @ (o.matrix_basis if seasonal else o.matrix_world)
        if not CAMPUS and not site_scope(o,group,mat):
            continue
        mats = tuple(s.material.name if s.material else "" for s in o.material_slots)
        # Distinguish actual modifiers and per-object material overrides.
        mods = tuple((m.type, getattr(m,'width',None),getattr(m,'segments',None)) for m in o.modifiers)
        key = repr((o.type,o.data.name,mats,mods))
        groups["SM_"+uid(key)].append((o, group, mat))
    return groups


def court_edge_uv(mesh):
    # Solidify copies the top UVs down onto the vertical returns, leaving
    # zero-area UV triangles. Unfold only those returns in local metres.
    layer = mesh.uv_layers.active
    for face in mesh.polygons:
        if abs(face.normal.z)>.5:
            continue
        tangent = Vector((-face.normal.y, face.normal.x, 0)).normalized()
        origin = mesh.vertices[face.vertices[0]].co
        for idx in face.loop_indices:
            point = mesh.vertices[mesh.loops[idx].vertex_index].co-origin
            layer.data[idx].uv = (point.dot(tangent),point.z)


def entrance_bevel_uv(mesh):
    """Give narrow bevel returns their own planar mapping in the FBX copy.

    A bevel generated from one edge can inherit coincident UVs. The tangent
    frame then collapses in UE. Keep the main tile courses and rain UVs.
    """
    layer=mesh.uv_layers[0]
    bad=set()
    mesh.calc_loop_triangles()
    for tri in mesh.loop_triangles:
        a,b,c=(layer.data[i].uv for i in tri.loops)
        u,v=b-a,c-a
        if abs(u.x*v.y-u.y*v.x)<max(1e-10,tri.area*.005):
            bad.add(tri.polygon_index)
    for index in bad:
        face=mesh.polygons[index]
        u=face.normal.orthogonal().normalized()
        v=face.normal.cross(u)
        origin=mesh.vertices[face.vertices[0]].co
        for i in face.loop_indices:
            q=mesh.vertices[mesh.loops[i].vertex_index].co-origin
            layer.data[i].uv=(q.dot(u),q.dot(v))
    mesh.update()


def passage_triangles(mesh):
    """Resolve tiny label edges and folded frame UVs in the export copy.

    UE otherwise derives a zero tangent on some lettering and bevels. Keep
    one UV frame per triangle, including the sides of the raised floor labels.
    """
    import bmesh
    bm=bmesh.new()
    bm.from_mesh(mesh)
    # A 74 m ceiling with a 14 mm return can round the angle at a corner
    # to zero in single precision. Split both long edges before triangulating.
    for limit,cuts in ((8000,63),(1200,15),(480,3)):
        long=set()
        for face in bm.faces:
            if len(face.edges)!=4:
                continue
            lengths=[edge.calc_length() for edge in face.edges]
            if min(lengths)*limit<max(lengths):
                for i in (0,1):
                    if min(lengths[i],lengths[i+2])>.95*max(lengths):
                        long.update((face.edges[i],face.edges[i+2]))
        if long:
            bmesh.ops.subdivide_edges(bm,edges=list(long),cuts=cuts,use_grid_fill=True)
    bmesh.ops.triangulate(bm,faces=list(bm.faces))
    # Imported letter contours have slivers narrower than a float coordinate
    # at the far end of this 45 m mesh. Their UVs cannot carry a normal map.
    empty=[face for face in bm.faces if face.calc_area()<max(
        1.e-9, .000012*max(edge.calc_length() for edge in face.edges))]
    if empty:
        bmesh.ops.delete(bm,geom=empty,context='FACES')
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    entrance_bevel_uv(mesh)


def passage_tangents(mesh):
    import bmesh
    # Check the actual centimetre coordinates written to FBX. Scaling the
    # float32 positions can collapse a tangent that was valid in metres.
    mesh.update()
    mesh.calc_tangents(uvmap=mesh.uv_layers.active.name)
    vectors=np.empty((len(mesh.loops),3),np.float32)
    mesh.loops.foreach_get('tangent',vectors.ravel())
    invalid=np.flatnonzero(~np.isfinite(vectors).all(axis=1)|(np.linalg.norm(vectors,axis=1)<=.96))
    if len(invalid):
        # Rebase only affected UV islands onto a local triangle frame.
        # This also avoids cancellation in metre-scale survey UVs.
        mesh.free_tangents()
        uv=mesh.uv_layers.active.data
        for index in sorted(set(int(i)//3 for i in invalid)):
            tri=mesh.polygons[index]
            a,b,c=(mesh.vertices[i].co.copy() for i in tri.vertices)
            u=(b-a).normalized()
            v=tri.normal.cross(u).normalized()
            for i,p in zip(tri.loop_indices,(a,b,c)):
                uv[i].uv=((p-a).dot(u)*.01,(p-a).dot(v)*.01)
        mesh.update()
        mesh.calc_tangents(uvmap=mesh.uv_layers.active.name)
        mesh.loops.foreach_get('tangent',vectors.ravel())
    # A few evaluated exterior bevels round to zero at one corner in MikkTSpace.
    # Cull only sub-millimetre slivers on the disposable FBX copy.
    for _ in range(3):
        bad=np.flatnonzero(~np.isfinite(vectors).all(axis=1)|(np.linalg.norm(vectors,axis=1)<=.96))
        if not len(bad):
            break
        idx=np.unique(bad//3)
        assert sum(mesh.polygons[int(i)].area for i in idx)<100.,(mesh.name,len(idx))
        mesh.free_tangents()
        bm=bmesh.new()
        bm.from_mesh(mesh)
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm,geom=[bm.faces[int(i)] for i in idx],context='FACES')
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()
        mesh.calc_tangents(uvmap=mesh.uv_layers.active.name)
        vectors=np.empty((len(mesh.loops),3),np.float32)
        mesh.loops.foreach_get('tangent',vectors.ravel())
    assert np.isfinite(vectors).all() and np.linalg.norm(vectors,axis=1).min()>.96,mesh.name
    mesh.free_tangents()


def export_uv(mesh):
    """Scanned fir needles read a corner vector named UVMap in Blender.
    FBX only exports UV layers. Work on the evaluated copy, leaving the linked
    source tree and the lower branch meshes untouched.
    """
    if mesh.uv_layers:
        return
    attr = mesh.attributes.get('UVMap')
    if not attr or attr.domain != 'CORNER' or attr.data_type != 'FLOAT_VECTOR':
        return
    uvw = np.empty((len(mesh.loops), 3), np.float32)
    attr.data.foreach_get('vector', uvw.ravel())
    xy = np.ascontiguousarray(uvw[:, :2])
    assert np.isfinite(xy).all() and np.ptp(xy, axis=0).min() > .001, mesh.name
    layer = mesh.uv_layers.new(name='HHUC_Foliage', do_init=False)
    layer.data.foreach_set('uv', xy.ravel())
    layer.active_render = True
    mesh.update()


def snapshot(mesh):
    pos = np.empty((len(mesh.vertices),3),np.float32)
    mesh.vertices.foreach_get('co',pos.ravel())
    assert np.isfinite(pos).all()
    return [xyz(pos.min(0)),xyz(pos.max(0))]


def main():
    scene = bpy.context.scene
    bank = SurfaceLibrary(ROOT,OUT)
    lights = lights_and_exposure(scene,bank)
    if os.environ.get('HHUC_SURFACES_ONLY')=='1':
        target=OUT/'library.json'
        previous=json.loads(target.read_text(encoding='utf8'))
        for key,material in previous['materials'].items():
            assert key==bank.add(bpy.data.materials.get(material['name']))
        bank.write()
        previous.update(materials=bank.specs,lights=lights,viewpoints=VIEWS,profiles=profile_segments(scene))
        temp=target.with_suffix('.tmp')
        temp.write_text(json.dumps(previous,ensure_ascii=False,indent=1,allow_nan=False),encoding='utf8')
        temp.replace(target)
        print('HHUC surfaces updated',len(bank.specs))
        return
    groups = placements(scene)
    scatter = {}
    if CAMPUS:
        from campus_export import scatter_groups, reuse
        scatter = scatter_groups(groups, OUT, xyz, uid)
    graph = bpy.context.evaluated_depsgraph_get()
    assets, proxies = {}, {}
    # Keep the large campus out of the exporter dependency graph.
    scratch = bpy.data.scenes.new("HHUC_FBX")
    scratch.unit_settings.system = 'METRIC'
    scratch.unit_settings.scale_length = 0.01
    window = bpy.context.window
    window.scene = scratch
    view = window.view_layer
    print('LIBRARY EXPORT',len(groups),'unique candidates',flush=True)
    for i,(key,refs) in enumerate(sorted(groups.items())):
        o,g,mat = refs[0]
        # The 1 mm bevel on the thin coffer returns collapses under FBX
        # centimetre rounding. Preserve the unmodified strips and their UVs.
        if g=='prototype' or o.get('HHUC_grove') or o.get('HHUC_spray') or o.get('HHUC_cloth') or o.name=='英才大厅 · 石柱拼花地坪与藻井灯格':
            mesh=o.data.copy()
        else:
            evaluated = o.evaluated_get(graph)
            mesh = bpy.data.meshes.new_from_object(evaluated, depsgraph=graph, preserve_all_data_layers=True)
        if not CAMPUS and g not in CORE and len(refs)==1 and max(o.dimensions)>95 and len(mesh.polygons)<180000:
            cut_context(mesh,mat)
        if not len(mesh.polygons):
            if CAMPUS:
                raise ValueError("Empty geometry "+o.name)
            bpy.data.meshes.remove(mesh)
            continue
        slots = []
        ids = np.empty(len(mesh.polygons),np.int32)
        mesh.polygons.foreach_get("material_index",ids)
        unique = np.unique(ids)
        remap = np.zeros(int(unique[-1])+1, np.int32)
        for j in unique:
            material = o.material_slots[j].material if j < len(o.material_slots) else None
            name = bank.add(material)
            if name not in slots:
                slots.append(name)
            remap[j] = slots.index(name)
        mesh.materials.clear()
        for name in slots:
            if name not in proxies:
                proxies[name]=bpy.data.materials.new(name)
            mesh.materials.append(proxies[name])
        mesh.polygons.foreach_set("material_index",remap[ids])
        # FBX contains local centimetres, with identity model transform. The
        # assembly manifest stays in right-handed Z-up metres for other engines.
        export_uv(mesh)
        if o.name.startswith(('路网 · 中西天井卵石路','路网 · 花池环路','若水旱喷 · 椭圆砂浆基层',
                              '椭圆广场 · 周圈','红砖园路 ·','卵石园路 ·')):
            court_edge_uv(mesh)
        if o.name in ('正厅 · 落地玻璃与不锈钢拉手','为学正门 · 面砖女儿墙与外挑雨篷',
                      '英才西门 · 固定侧窗、半开玻璃门与防撞条','英才西门 · 四级灰麻石踏步与红地毡',
                      '英才北门 · 退入门斗与三块标牌'):
            entrance_bevel_uv(mesh)
        # Water beads have very narrow faces. Export the tangent frame
        # explicitly so UE need not recover it from their short UV edges.
        explicit_tangents=(o.name.startswith(('若水水花 · ','若水旱喷 · 三道箅板','英才北翼 · ','英才内廊 · ','英才西梯 · ','英才北梯 · ',
                                              '英才电梯厅 · ','英才EC · ','英才科协 · ','英才大厅 · ','绞刀座 · 研究中心',
                                              '英才环廊 · ','心系河海 · 石根麦冬')) or
                           o.name in ('广场北门 · 独立挑窗与凹入门洞','西门 · 内退式门厅与东西向板列、钢架及管墩'))
        # The narrow tile returns and chair bevels cannot reliably derive
        # their tangent basis from the metre-scale UVs after the FBX import.
        # Supply a stable frame even on submillimetre blossom stems.
        sprig=g=='prototype' and o.name.startswith(('早樱 · 花枝','海棠 · 花枝'))
        architectural_frames=(sprig or o.get('醉花樱树位') or g in ('81','82','91','92','93','239','240','241','243','244','246','247','248','249','250') or
                (g=='86' and o.name.startswith('卓越楼 · 九排标准层')) or
                (g=='87' and o.name.startswith('广场 · 锥笼投光灯')) or o.name.startswith((
                '校门导览台 · ', '校门铺地 · ',
                '若水园路 · 门径球灌', '若水广场 · 南北沿街树池与步道接头',
                '校道路牌 ', '学海路口 · ', '为学楼东 · 路牌旁', '北门内 · 求是路牌', '书山路 · 宿舍岔口',
                '书山路 · 旗台岔口', '求是路 · 人文河海',
                '活动中心 · 北侧小附房、内嵌高窗和对开门',
                '活动中心 · 十级踏步、玻璃雨篷、竖向百叶及东门',
                '活动中心 · 林荫路、门前网格线与长廊下的排水井',
                '活动中心 · 林荫路沥青、黄网格与嵌平检修井',
                '活动中心 · 点支夹胶雨篷、拉杆与檐槽',
                '长廊 · 后楼内退高窗、窗台和内侧遮墙',
                '乐水园 · 校友题名石','海苑 · 岸芷汀兰','厚德楼 · 草坪题名石与原照金字',
                '乐水园 · 梁顶白蔷薇','乐水园 · 柳岸睡莲','乐水园 · 花架南侧红花',
                '西园 · 双湾岛状睡莲','师泽亭 · 師澤亭原笔描摹',
                '南沿矮房 · 西端灰屋面',
                '南花廊 · 开口铁格与外挑藤架',
                '南花廊 · 粉白蔷薇',
                '师泽亭 · 两段台阶、六根朱柱和四围石凳',
                '西园 · 搀扶的师生与臂弯外套','师生 · 展翅长羽与扇尾',
                '西园 · 捧书坐像','西园 · 坐像手中摊开的书页','为学楼西 · 白砖两级台座',
                '师生 · 凿毛整石座',
                '师生 · 镜框、镜腿与手杖',
                '西园 · 步雲橋','西园 · 展翼和俯首双鹤','西园 · 竹后与桥堍杜鹃',
                '南花廊 · 白尖桩','南花廊 · 叠放陶盆','南花廊 · 缸栽红花山茶','为学正门 · 物联之心',
                '西园 · 拱桥两岸竹丛',
                '西园 · 池腰石桥与两端踏步','两侧路缘 · 入口处留空',
                '西园 · 草坪南侧蓝顶小屋与邻屋',
                '北翼 · 首层内凹平台','厚德 · 北翼双向梯','厚德 · 北翼梯前石坪','厚德 · 南入口与校园道路接缝',
                '东门 · 校门外沥青、铸铁井盖和导轨','厚德 · 二楼校园剪影','厚德 · 二楼三幅校园照','厚德 · 四层井边护栏')) or (
                g=='242' and o.name.startswith(('厚德 · 椭圆厅','厚德 · M112','厚德 · 二层报告厅'))))
        if explicit_tangents:
            passage_triangles(mesh)
        if architectural_frames and not mesh.uv_layers:
            # The wire glasses and cane are untextured. Supply a local
            # projection on the disposable FBX copy for their tangent basis.
            uv = mesh.uv_layers.new(name="Fitting")
            for face in mesh.polygons:
                axis = max(range(3), key=lambda i: abs(face.normal[i]))
                for loop, vert in zip(face.loop_indices,face.vertices):
                    point = mesh.vertices[vert].co
                    uv.data[loop].uv = (point[(axis+1)%3],point[(axis+2)%3])
        bounds = snapshot(mesh)
        mesh.transform(Matrix.Scale(100,4))
        if explicit_tangents:
            passage_tangents(mesh)
        obj = bpy.data.objects.new(key, mesh)
        if mesh.shape_keys:
            # Keep exactly one mesh per FBX. Vertex motion is reconstructed
            # from time in UE, not imported as separate morph geometries.
            assert mesh != o.data and mesh.shape_keys != o.data.shape_keys
            obj.shape_key_clear()
        scratch.collection.objects.link(obj)
        view.update()
        obj.select_set(True,view_layer=view)
        view.objects.active = obj
        target = OUT/'Meshes'/(key+'.fbx')
        tri = len(mesh.loops)-2*len(mesh.polygons)
        status = bpy.ops.export_scene.fbx(
            filepath=str(target), use_selection=True, object_types={'MESH'},
            use_mesh_modifiers=False, bake_anim=False, axis_forward='-Y', axis_up='Z',
            apply_unit_scale=True, global_scale=1, mesh_smooth_type='FACE',
            use_triangles=True, use_tspace=explicit_tangents, add_leaf_bones=False, use_custom_props=False,
            path_mode='STRIP', use_metadata=False)
        assert 'FINISHED' in status and target.stat().st_size>1000, key
        assets[key]=dict(slots=slots, bounds=bounds,triangles=tri,
                         instances=[dict(name=ob.name,group=group,matrix=[xyz(row) for row in xf],
                                         **({'grove':ob['HHUC_grove']} if ob.get('HHUC_grove') else {}))
                                    for ob,group,xf in refs])
        if architectural_frames:
            from houde_frames import supply_frames
            supply_frames(target)
        if explicit_tangents or architectural_frames:
            assets[key]['tangents']=True
        bpy.data.objects.remove(obj,do_unlink=True)
        bpy.data.meshes.remove(mesh)
        if i%15==0:
            print("HHUC", i+1, len(groups),o.name,tri,len(refs),flush=True)
    window.scene = scene
    if CAMPUS:
        reuse(OUT, assets)
    bank.write()
    result=dict(schema=1, campus=CAMPUS, scatter=scatter, units='m', axes='RH_Z_UP', fbx_units='cm', source=Path(bpy.data.filepath).name,
                meshes=assets,lights=lights,materials=bank.specs, viewpoints=VIEWS,profiles=profile_segments(scene))
    path=OUT/'library.json'
    temp=path.with_suffix('.tmp')
    temp.write_text(json.dumps(result,ensure_ascii=False,indent=1,allow_nan=False),encoding='utf8')
    temp.replace(path)
    print('HHUC COMPLETE',len(assets),sum(len(v['instances']) for v in assets.values()),len(bank.specs),flush=True)


if __name__ == '__main__':
    main()
