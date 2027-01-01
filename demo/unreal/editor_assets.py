"""UE 5.9 asset adapter. The scene manifest has no Unreal object paths."""
from pathlib import Path
import hashlib
import os
import json
import unreal as u
from blossom_lod import sprig_species, keep_petal_area

BASE = "/Game/HHUC"
TOOLS = u.AssetToolsHelpers.get_asset_tools()
LIB = u.EditorAssetLibrary
ROOT = Path(os.environ["HHUC_EXCHANGE"])
DATA = json.loads((ROOT/"library.json").read_text(encoding="utf8"))
assert DATA["schema"]==1 and DATA["axes"]=="RH_Z_UP" and DATA["fbx_units"]=="cm"
CAMPUS = DATA.get('campus', False)
assert CAMPUS == (os.environ.get('HHUC_CAMPUS')=='1')
PREFIX = 'Campus/' if CAMPUS else ''
CACHE = ROOT.parent / "imported.json"
RECEIPT = json.loads(CACHE.read_text(encoding='utf8')) if CACHE.exists() else {}


def persist():
    temp=CACHE.with_suffix(".tmp")
    temp.write_text(json.dumps(RECEIPT,indent=1),encoding='utf8')
    temp.replace(CACHE)


def save(asset):
    if not LIB.save_loaded_asset(asset,False):
        raise RuntimeError(f"Could not save {asset.get_path_name()}")


def load_or_import(file, folder, cls, options=None, flags=""):
    name=file.stem
    package=BASE+"/"+folder+"/"+name
    with file.open('rb') as stream:
        fingerprint=hashlib.file_digest(stream,'sha1').hexdigest()+flags
    cached=RECEIPT.get(package)==fingerprint
    # Reimport can retain the old normals-only policy even when the new
    # FBX contains its own basis. Update that saved policy before reimport.
    explicit=(cls==u.StaticMesh and options and
              options.static_mesh_import_data.get_editor_property('normal_import_method')==
              u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS_AND_TANGENTS)
    if (cached or explicit) and LIB.does_asset_exist(package):
        asset=LIB.load_asset(package)
        if isinstance(asset,cls):
            if explicit:
                source=asset.get_editor_property('asset_import_data')
                method=u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS_AND_TANGENTS
                # Atomic reimport reads the persisted build flag first. Avoid
                # a reduced fallback on a mesh now using its exact FBX basis.
                if not options.static_mesh_import_data.get_editor_property('build_nanite') and source.get_editor_property('build_nanite'):
                    source.set_editor_property('build_nanite',False)
                    cached=False
                if source.get_editor_property('normal_import_method')!=method:
                    source.set_editor_property('normal_import_method',method)
                    cached=False
            if cached:
                return asset
    task=u.AssetImportTask()
    task.set_editor_properties(dict(filename=str(file),destination_path=BASE+"/"+folder,
        destination_name=name,automated=True,replace_existing=True,replace_existing_settings=True,save=False))
    if options:
        task.set_editor_property("factory",u.FbxFactory())
        task.set_editor_property("options",options)
    TOOLS.import_asset_tasks([task])
    results=[o for o in task.get_objects() if isinstance(o,cls)]
    if len(results)!=1 or results[0].get_name()!=name:
        raise RuntimeError(f"Unexpected result for {name}: {results}")
    obj=results[0]
    if cls==u.Texture2D:
        ch=name.rsplit('_',1)[1]
        compression={'N':u.TextureCompressionSettings.TC_NORMALMAP,
                     'R':u.TextureCompressionSettings.TC_MASKS,
                     'A':u.TextureCompressionSettings.TC_MASKS,
                     'G':u.TextureCompressionSettings.TC_MASKS,
                     'W':u.TextureCompressionSettings.TC_MASKS}.get(ch,u.TextureCompressionSettings.TC_DEFAULT)
        obj.set_editor_properties(dict(compression_settings=compression,srgb=ch=='D'))
    save(obj)
    RECEIPT[package]=fingerprint
    persist()
    return obj


# Resolve the inscription maps from the manifest, including regenerated artwork.
ENGINEERING_PRINTS = {
    spec["textures"]["D"] for spec in DATA["materials"].values()
    if spec["name"] in {"工训实拍 · "+s for s in
                       ("left12","right12","plan12","intro12","show12","work12","badge12","bin12")}
    and "D" in spec["textures"]
}


# The same atlas serves all 24 faces. Keep the direction characters and
# fine rule available immediately when jumping between distant junctions.
ROAD_PRINTS = {
    spec["textures"]["D"] for spec in DATA["materials"].values()
    if spec["name"] == "校道路名 · 双面丝印" and "D" in spec["textures"]
}


def texture(name):
    tex=load_or_import(ROOT/'Textures'/name,PREFIX+'Textures',u.Texture2D,flags='-dx1')
    # The tightly packed glyphs skew the estimated UV density on the rock.
    # The apron spans 12.41 m per tile. Streaming can leave only a blurred
    # mip visible at the north steps. Keep these small sets resident while
    # retaining normal mip filtering (especially for roof seams at distance).
    resident = name.startswith(('T_RS_rust_', 'T_HD_apron_', 'T_HD_roof_', 'T_ZY_', 'T_DN_')) or name in ENGINEERING_PRINTS or name in ROAD_PRINTS
    if resident and not tex.get_editor_property('never_stream'):
        tex.set_editor_property('never_stream',True)
        save(tex)
        u.log('HHUC resident texture '+name)
    return tex


def textures():
    names={n for s in DATA['materials'].values() for n in s['textures'].values()}
    return {n:texture(n) for n in sorted(names)}


def exact_garden_frames(spec):
    # The reduced fallback merges the two sides of narrow petal tips,
    # bamboo leaves, tooled stone and the lattice. Keep the FBX frames
    # through the initial import before enabling Nanite with a full fallback.
    return spec.get('tangents',False) and spec['instances'][0]['name'].startswith((
        '醉花樱 · ', '早樱 · 花枝', '海棠 · 花枝',
        '若水园路 · 门径球灌','若水广场 · 南北沿街树池与步道接头',
        '乐水园 · 校友题名石','海苑 · 岸芷汀兰','厚德楼 · 草坪题名石与原照金字',
        '南花廊 · 缸栽红花山茶','南花廊 · 叠放陶盆与盘龙花缸','西园 · 竹后与桥堍杜鹃',
        '西园 · 展翼和俯首双鹤','西园 · 步雲橋阴刻题名栏板','为学正门 · 物联之心与悬挂校徽',
        '乐水园 · 梁顶白蔷薇','南花廊 · 粉白蔷薇','南花廊 · 开口铁格与外挑藤架',
        '西园 · 拱桥两岸竹丛','西园 · 池腰石桥与两端踏步','师生 · 凿毛整石座',
        '西园 · 搀扶的师生与臂弯外套','师生 · 展翅长羽与扇尾','师生 · 镜框、镜腿与手杖',
        '西园 · 捧书坐像','西园 · 坐像手中摊开的书页','为学楼西 · 白砖两级台座',
        '西园 · 双湾岛状睡莲','乐水园 · 柳岸睡莲','乐水园 · 花架南侧红花','师泽亭 · 師澤亭原笔描摹'))


def geometry_detail(mesh,spec,nanite,foliage):
    """Keep thin, long edges exact. Preserve projected leaf area at distance."""
    label=spec['instances'][0]['name']
    # Keep the narrow perimeter bars and gate hinges continuous at distance.
    perimeter=spec['instances'][0]['group'] in ('236','237','238')
    # Preserve balcony bars, slender frames and letter counters in both teaching buildings.
    detailed_interior=spec['instances'][0]['group'] in ('80','81','82','91','92','93','239','240','241','242','243','244','245','246','247','248','249','250')
    residence = ' 号楼 · ' in label or label.startswith(('北排 · 树后折线', '研究生楼 · 分段塔身', '文体馆南 · '))
    surveyed_facade=residence or label.startswith(('文体馆 · ', '北门东侧 · 四列机架', '北门西侧 · 屋面格架', '北门 · 两侧临街店铺'))
    exact=perimeter or detailed_interior or surveyed_facade or any(token in label for token in ('若水旱喷 · 三道','若水旱喷 · 火烧石','停车线、树池','排水井','路面与缩缝','路缘','台阶','低窗墙','题词墙','展廊 · 瓷砖','坡道','楼梯','梯井','采光顶 · 上下弦'))
    # Absolute metre UVs on long road meshes exceed half-float precision.
    # Around a cut-out this collapses adjacent texels and kinks tile seams.
    tiled_floor = any(DATA['materials'][k]['name'] in (
        '为学 | 天然石地坪','馆内 | 磨光水磨石','内厅 | 磨光花岗岩','公寓 · 旧地板',
        '步廊 | 防滑面层','步廊 | 窄条陶砖','泳池 · 防滑池砖','泳池 · 旧蓝面砖',
        '馆 | 灰色踏面','馆 | 广场拼方','门厅 · 亮面','广场 · 烧面石') for k in spec['slots'])
    # Fine carving islands can be a fraction of a texel across. Preserve
    # the imported basis at the silhouette, including on the rounded tile edges.
    carving = label.startswith(('西园 · 搀扶的师生与臂弯外套','师生 · 展翅长羽与扇尾',
        '师生 · 镜框、镜腿与手杖','西园 · 捧书坐像','西园 · 坐像手中摊开的书页',
        '为学楼西 · 白砖两级台座','师生 · 凿毛整石座'))
    # Metre UVs near the west fence are about 200 units from zero.
    # Half-floats would collapse the sub-centimetre aggregate and glaze.
    garden_uv = any(DATA["materials"][k]["textures"].get("D","").startswith("T_GW_")
                    for k in spec["slots"]) or exact_garden_frames(spec)
    if perimeter or residence or detailed_interior or tiled_floor or carving or garden_uv or any(token in label for token in ('林荫路沥青','停车线、树池','排水井','路面与缩缝','转角圆弧路缘',
                                        '红砖园路 ·','卵石园路 ·','若水旱喷 · 火烧石')):
        # Commandlets do not initialise the interactive mesh editor. These
        # two stateless calls only read/write the supplied asset's source LOD.
        subsystem=u.get_default_object(u.StaticMeshEditorSubsystem)
        settings=subsystem.get_lod_build_settings(mesh,0)
        field='use_full_precision_u_vs' if hasattr(settings,'use_full_precision_u_vs') else 'use_full_precision_uvs'
        wanted={field:True}
        if carving:
            wanted.update(use_high_precision_tangent_basis=True,
                          recompute_normals=False,recompute_tangents=False)
        if any(settings.get_editor_property(k)!=v for k,v in wanted.items()):
            settings.set_editor_properties(wanted)
            subsystem.set_lod_build_settings(mesh,0,settings)
            saved=subsystem.get_lod_build_settings(mesh,0)
            assert all(saved.get_editor_property(k)==v for k,v in wanted.items())
            save(mesh)
        u.log(f'HHUC full precision UVs {label}')
    use=nanite and not exact
    mode=u.NaniteShapePreservation
    keep=mode.PRESERVE_AREA if use and foliage else mode.NONE
    opts=mesh.get_editor_property('nanite_settings').copy()
    settings=dict(enabled=use,shape_preservation=keep)
    # Keep the sprays casting shadows narrow. Bound edge collapse so
    # isolated stems do not grow into ribbons in the middle distance.
    if use and sprig_species(spec):
        keep=mode.PRESERVE_AREA if keep_petal_area(spec) else mode.NONE
        settings.update(shape_preservation=keep,max_edge_length_factor=3.)
    if use and (label.startswith('英才EC · ') or exact_garden_frames(spec)):
        # The reduced fallback for the S-shaped desk returns and exposed
        # conduits also merged tangent frames. Keep those assets exact.
        settings.update(explicit_tangents=True,fallback_relative_error=0.,
                        fallback_target=u.NaniteFallbackTarget.PERCENT_TRIANGLES,
                        fallback_percent_triangles=1.)
    if all(opts.get_editor_property(k)==v for k,v in settings.items()):
        return
    opts.set_editor_properties(settings)
    mesh.set_editor_property('nanite_settings',opts)
    save(mesh)
    u.log(f'HHUC geometry detail {label}: Nanite={use}, {keep}')


def nanite_for(spec):
    # Thin ribs on the Zhuoyue bronze and the entrance light cage collapse
    # in the reduced import fallback. Keep their original tangent frames.
    item=spec['instances'][0]
    # The initial reduced mesh can also close the counters in the long
    # college name and merge very short edges of the east gate tracks.
    # Keep dining chair struts, open entries and stair railings at their source widths.
    # This mixed planting bed shares one mesh with its masonry. Foliage
    # area preservation distorts the shallow joints and their shadow edges.
    if item['name'].startswith(('校门导览台 · ', '校门铺地 · ', '北门内 · 求是路牌', '求是路 · 人文河海树干刷白')):
        return False
    if item['group'] in ('91','92','93'):
        return False
    # Avoid merging the raised paint and cast-iron rings into the road surface.
    if item['name']=='活动中心 · 林荫路沥青、黄网格与嵌平检修井':
        return False
    if (item['name'].startswith('卓越 · 北门院牌 · ') or
            item['name']=='东门 · 校门外沥青、铸铁井盖和导轨' or
            (item['group']=='248' and item['name'].startswith('卓越 · 方鼎 · ')) or
            (item['group']=='87' and item['name'].startswith('广场 · 锥笼投光灯'))):
        return False
    budget=90 if spec['instances'][0]['group']=='prototype' else 4500
    return spec['triangles']>=budget and all(DATA['materials'][n]['kind'] not in ('glass','spray','flagCloth')
                                              for n in spec['slots'])


def shared_folder(key,spec):
    if not CAMPUS or not spec.get('shared'):
        return None
    with (ROOT/'Meshes'/(key+'.fbx')).open('rb') as src:
        fingerprint=hashlib.file_digest(src,'sha1').hexdigest()+'-rawcm2'+str(nanite_for(spec))
    for path in reversed(list(RECEIPT)):
        if (path.startswith(BASE+'/Meshes/') and path.endswith('/'+key) and
                RECEIPT[path]==fingerprint and LIB.does_asset_exist(path)):
            return path[len(BASE)+1:].rsplit('/',1)[0]
    return None


def mesh_asset(key,spec):
    ui=u.FbxImportUI()
    ui.set_editor_properties(dict(automated_import_should_detect_type=False,import_as_skeletal=False,
        mesh_type_to_import=u.FBXImportType.FBXIT_STATIC_MESH,import_mesh=True,import_materials=False,
        import_textures=False,import_animations=False,override_full_name=True))
    opts=ui.static_mesh_import_data
    nanite=nanite_for(spec)
    opts.set_editor_properties(dict(combine_meshes=True,build_nanite=nanite and not exact_garden_frames(spec),
        auto_generate_collision=False,generate_lightmap_u_vs=False,convert_scene=False,
        convert_scene_unit=False,transform_vertex_to_absolute=True,remove_degenerates=True,
        normal_import_method=(u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS_AND_TANGENTS
                              if spec.get('tangents') else u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS),
        reorder_material_to_fbx_order=True))
    # On reimport UE may retain unused material slots after a detail moves
    # to a different mesh. Import that layout to a clean package, preserving
    # existing assets and still enforcing exact slot names and counts.
    layout=hashlib.sha1('|'.join(spec['slots']).encode('utf8')).hexdigest()[:12]
    separate='Meshes/Slots_'+layout
    shared=shared_folder(key,spec)
    folders=[PREFIX+'Meshes',PREFIX+separate]
    if shared:
        folders.insert(0,shared)
    for folder in folders:
        mesh=load_or_import(ROOT/'Meshes'/(key+'.fbx'),folder,u.StaticMesh,ui,"-rawcm2"+str(nanite))
        for prop in ('material_slot_name','imported_material_slot_name'):
            slots=[str(s.get_editor_property(prop)) for s in mesh.static_materials]
            if sorted(slots)==sorted(spec['slots']):
                break
        else:
            if folder==PREFIX+separate:
                raise ValueError(f"Material slots mismatch: {key}: {slots} vs {spec['slots']}")
            u.log(f"HHUC refresh material slots {key} in {separate}")
            continue
        break
    # Independent check of Y reflection, centimetres, pivot and scale after import.
    low,high=spec['bounds']
    bbox=mesh.get_bounding_box()
    actual=[getattr(v,a) for v in (bbox.min,bbox.max) for a in ('x','y','z')]
    # Some 5.9 FBX builds retain a half-turn around Z. Use the first
    # asymmetric mesh to establish the local frame, never guess per object.
    frames={1:[low[0],-high[1],low[2], high[0],-low[1],high[2]],
           -1:[-high[0],low[1],low[2], -low[0],high[1],high[2]]}
    errors={k:max(abs(v-e*100) for v,e in zip(actual,b)) for k,b in frames.items()}
    global LOCAL_SIGN
    if LOCAL_SIGN is None and abs(errors[1]-errors[-1])>3:
        LOCAL_SIGN=min(errors,key=errors.get)
        u.log(f"HHUC mesh X basis {LOCAL_SIGN}")
    delta=errors[LOCAL_SIGN] if LOCAL_SIGN else min(errors.values())
    # Nanite's PreserveArea inflates the bounds of simplified leaf clusters.
    # Validate the actual FBX tightly in verify_exchange.py. The render bounds
    # here include the additional silhouette at every LOD.
    foliage=any(DATA['materials'][n]['kind']=='foliage' for n in spec['slots'])
    padded=foliage and mesh.get_editor_property('nanite_settings').get_editor_property('shape_preservation')==u.NaniteShapePreservation.PRESERVE_AREA
    span=max((b-a)*100 for a,b in zip(low,high))
    tolerance=max(1.5,(.20 if padded else .007 if foliage else .001)*span)
    if delta>1.5:
        u.log(f"HHUC bounds delta {key} {delta:.3f} cm ({spec['instances'][0]['name']})")
    # Reopening a saved Nanite asset can report expanded cluster bounds,
    # including on fixtures with explicit tangents. Check a raw import in
    # centimetres and require the saved render bounds to contain all of LOD0.
    if delta>tolerance and mesh.get_editor_property('nanite_settings').get_editor_property('enabled'):
        # Read a fresh transient LOD0 from the same FBX without simplifying
        # its leaves. Never rescale the scene to fit a Nanite culling box.
        check=u.AssetImportTask()
        opts.set_editor_property('build_nanite',False)
        check.set_editor_properties(dict(filename=str(ROOT/'Meshes'/(key+'.fbx')),
            destination_path=BASE+'/Campus/BoundsProbe',destination_name=key,
            automated=True,save=False,replace_existing=False,options=ui,factory=u.FbxFactory()))
        TOOLS.import_asset_tasks([check])
        raw,=[o for o in check.get_objects() if isinstance(o,u.StaticMesh)]
        b=raw.get_bounding_box()
        lod=[getattr(v,a) for v in (b.min,b.max) for a in ('x','y','z')]
        if not all(v<=l+1.5 if i<3 else v>=l-1.5 for i,(v,l) in enumerate(zip(actual,lod))):
            raise ValueError(f'Nanite bounds clip LOD0 {key}: {actual} vs {lod}')
        raw_errors={k:max(abs(v-e*100) for v,e in zip(lod,b)) for k,b in frames.items()}
        delta=raw_errors[LOCAL_SIGN] if LOCAL_SIGN else min(raw_errors.values())
        tolerance=1.5
        u.log(f'HHUC raw LOD0 verified {key} delta={delta:.3f} cm')
    if delta>tolerance:
        raise ValueError(f"Bounds mismatch {key}: expected {frames} m vs {actual} cm")
    if folder!=shared:
        geometry_detail(mesh,spec,nanite,foliage)
    return mesh,slots


LOCAL_SIGN=None

def prime():
    # Cold imports retain FBX scratch data until the commandlet exits.
    # Bound each process by both triangle count and number of packages.
    for spec in DATA['materials'].values():
        if spec['name']=='若水题石 · 赭红粗粒岩':
            for name in spec['textures'].values():
                texture(name)
    pending=[]
    for key,spec in DATA['meshes'].items():
        if shared_folder(key,spec):
            continue
        package=BASE+'/'+PREFIX+'Meshes/'+key
        if package in RECEIPT and LIB.does_asset_exist(package):
            with (ROOT/'Meshes'/(key+'.fbx')).open('rb') as src:
                if RECEIPT[package]==hashlib.file_digest(src,'sha1').hexdigest()+'-rawcm2'+str(nanite_for(spec)):
                    continue
        pending.append((key,spec))
    pending.sort(key=lambda p:-p[1]['triangles'])
    total=0
    for i,(key,spec) in enumerate(pending,1):
        mesh_asset(key,spec)
        total+=spec['triangles']
        if i==1 or i%10==0:
            u.log(f'HHUC prime {i}/{len(pending)} ({total} triangles)')
        if total>=8500000 or i>=740:
            break
    done=not pending or i==len(pending)
    (ROOT/'batch.txt').write_text('ready' if done else 'more',encoding='ascii')
    u.log(f'HHUC batch complete {total} triangles, ready={done}')


def meshes():
    items=sorted(DATA['meshes'].items(),key=lambda item:item[1]['triangles'])
    result={}
    for i,(key,spec) in enumerate(items,1):
        result[key]=mesh_asset(key,spec)
        if i%10==0 or i==1:
            u.log(f"HHUC meshes {i}/{len(items)}")
    assert LOCAL_SIGN in (-1,1)
    return result
