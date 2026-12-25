"""UE 5.9 asset adapter. The scene manifest has no Unreal object paths."""
from pathlib import Path
import hashlib
import os
import json
import unreal as u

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
                     'W':u.TextureCompressionSettings.TC_MASKS}.get(ch,u.TextureCompressionSettings.TC_DEFAULT)
        obj.set_editor_properties(dict(compression_settings=compression,srgb=ch=='D'))
    save(obj)
    RECEIPT[package]=fingerprint
    persist()
    return obj


def textures():
    names={n for s in DATA['materials'].values() for n in s['textures'].values()}
    return {n:load_or_import(ROOT/'Textures'/n,PREFIX+'Textures',u.Texture2D,flags='-dx1') for n in sorted(names)}


def geometry_detail(mesh,spec,nanite,foliage):
    """Keep thin, long edges exact. Preserve projected leaf area at distance."""
    label=spec['instances'][0]['name']
    exact=any(token in label for token in ('停车线、树池','排水井','路面与缩缝','路缘','台阶','低窗墙','题词墙','展廊 · 瓷砖','坡道','楼梯','梯井','采光顶 · 上下弦'))
    # Absolute metre UVs on long road meshes exceed half-float precision.
    # Around a cut-out this collapses adjacent texels and kinks tile seams.
    if any(token in label for token in ('停车线、树池','排水井','路面与缩缝','转角圆弧路缘')):
        # Commandlets do not initialise the interactive mesh editor. These
        # two stateless calls only read/write the supplied asset's source LOD.
        subsystem=u.get_default_object(u.StaticMeshEditorSubsystem)
        settings=subsystem.get_lod_build_settings(mesh,0)
        field='use_full_precision_u_vs' if hasattr(settings,'use_full_precision_u_vs') else 'use_full_precision_uvs'
        if not settings.get_editor_property(field):
            settings.set_editor_property(field,True)
            subsystem.set_lod_build_settings(mesh,0,settings)
            assert subsystem.get_lod_build_settings(mesh,0).get_editor_property(field)
            save(mesh)
        u.log(f'HHUC full precision pavement UVs {label}')
    use=nanite and not exact
    mode=u.NaniteShapePreservation
    keep=mode.PRESERVE_AREA if use and foliage else mode.NONE
    opts=mesh.get_editor_property('nanite_settings').copy()
    settings=dict(enabled=use,shape_preservation=keep)
    if use and label.startswith('英才EC · '):
        # The reduced fallback for the S-shaped desk returns and exposed
        # conduits merged tangent frames. Keep these four small assets exact.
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
    budget=90 if spec['instances'][0]['group']=='prototype' else 4500
    return spec['triangles']>=budget and all(DATA['materials'][n]['kind']!='glass' for n in spec['slots'])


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
    opts.set_editor_properties(dict(combine_meshes=True,build_nanite=nanite,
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
