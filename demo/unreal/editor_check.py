"""Read back the saved campus levels. No writes to assets or maps."""
from collections import defaultdict
import json
import unreal as u
import editor_assets as src
import daylight
from editor_materials import EXPOSED
from editor_instances import local
from blossom_lod import sprig_species, slot_key, cast_sprig_shadow

V=u.Vector
AXES=[V(0,0,0),V(100,0,0),V(0,100,0),V(0,0,100)]


def check_frame(xf,rows,label):
    # Test a metre along every local axis as well as the pivot, in cm.
    for i,p in enumerate(AXES):
        sign=(0,src.LOCAL_SIGN,-src.LOCAL_SIGN,1)[i]
        goal=[100*(r[3]+sign*r[i-1]) for r in rows[:3]]
        goal[1]*=-1
        pt=u.MathLibrary.transform_location(xf,p)
        if max(abs(x-y) for x,y in zip((pt.x,pt.y,pt.z),goal))>.08:
            raise ValueError(f'{label}: basis {i}, {pt} != {goal}')


def check_materials(c,key,night):
    mesh=c.get_editor_property('static_mesh')
    assert mesh and mesh.get_name()==key, key
    expected=src.DATA['meshes'][key]['slots']
    for prop in ('material_slot_name','imported_material_slot_name'):
        slots=[str(s.get_editor_property(prop)) for s in mesh.static_materials]
        if sorted(slots)==sorted(expected):
            break
    else:
        raise ValueError(key+' material layout')
    species=sprig_species(src.DATA['meshes'][key])
    for i,name in enumerate(slots):
        spec=src.DATA['materials'][name]
        e=spec.get('emission')
        variant=spec['name'] in EXPOSED or (e and abs(e['day']-e['night'])>.0001 and max(e['rgb'])>0)
        if src.DATA['meshes'][key]['instances'][0]['name']=='为学正门 · 四级折角台阶' and spec['name']=='广场西路 · 补面沥青':
            variant=False
        want='MI_'+slot_key(species,name,spec)[2:]+('_Evening' if night and variant else '')
        m=c.get_material(i)
        assert m and m.get_name()==want,(key,i,m,want)
        if spec.get('pane') or spec.get('shade')=='roller':
            parent=m.get_editor_property('parent')
            assert parent.get_editor_property('blend_mode')==u.BlendMode.BLEND_TRANSLUCENT,(key,i)
            assert parent.get_editor_property('two_sided'),(key,i)
            actual=u.MaterialEditingLibrary.get_material_instance_scalar_parameter_value(m,'BodyOpacity')
            assert abs(actual-spec['opacity'])<.0001,(key,i,actual,spec['opacity'])
            if 'frost_cone' in spec:
                assert parent.get_name()=='M_Library_frosted_Plain',key
                cone=u.MaterialEditingLibrary.get_material_instance_scalar_parameter_value(m,'FrostCone')
                assert abs(cone-spec['frost_cone'])<.0001,(key,i,cone)
    return len(slots)


def check_metering(actors,night):
    volumes=[a for a in actors if isinstance(a,u.PostProcessVolume) and a.actor_has_tag('HHUC_Generated')]
    global_volume,=[a for a in volumes if a.get_editor_property('unbound')]
    zones=[a for a in volumes if a.actor_has_tag('HHUC_InteriorExposure')]
    if night:
        assert not zones
        return 0

    def check_settings(volume,values):
        settings=volume.get_editor_property('settings')
        for key,expected in values.items():
            assert settings.get_editor_property('override_'+key),key
            assert abs(settings.get_editor_property(key)-expected)<.0001,key

    check_settings(global_volume,daylight.OUTDOOR)
    expected=daylight.rooms(src.CAMPUS)
    assert len(expected)==len(zones)
    for zone,(name,box,blend,minimum,angle) in zip(sorted(zones,key=lambda a:a.get_editor_property('priority')),expected):
        assert not zone.get_editor_property('unbound') and zone.get_editor_property('enabled'),name
        assert abs(zone.get_editor_property('blend_radius')-100*blend)<.01,name
        assert abs(zone.get_actor_rotation().yaw+angle)<.01,name
        center,extent=zone.get_actor_bounds(False)
        for i,(a,b) in enumerate(zip(box[::2],box[1::2])):
            assert abs((center.x,-center.y,center.z)[i]-50*(a+b))<.1,name
            if not angle or i==2:
                assert abs((extent.x,extent.y,extent.z)[i]-50*(b-a))<.1,name
        check_settings(zone,daylight.interior(minimum,name))
    return len(zones)


def verify(name,scatter):
    assert u.EditorLoadingAndSavingUtils.load_map(src.BASE+'/Maps/'+name)
    actors=u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()
    ordinary={}
    linked=defaultdict(list)
    for key,spec in src.DATA['meshes'].items():
        refs=spec['instances']
        if refs[0]['group']=='prototype':
            continue
        for it in refs:
            if len(refs)>=4:
                linked[key,it['group']].append(it)
            else:
                ordinary[key,it['name']]=it
    plants={(key,proto,i) for key,s in scatter.items() for proto in s['chunks'] for i in range(len(s['instances']))}
    lights={e['name']:e for e in src.DATA['lights']}
    night=name!='Campus'
    stats=dict(single=0,linked=0,scatter=0,scatter_samples=0,material_slots=0,lights=0,rect_lights=0)
    stats['metering_zones']=check_metering(actors,night)
    seen=set()
    for a in actors:
        if not a.actor_has_tag('HHUC_Generated'):
            continue
        tags=[str(s) for s in a.get_editor_property('tags')]
        label=a.get_actor_label()
        if isinstance(a,u.RectLight):
            stats['rect_lights']+=1
            if label in lights:
                entry=lights.pop(label)
                p=a.get_actor_location()
                goal=entry['position']
                assert max(abs(v-100*g) for v,g in zip((p.x,-p.y,p.z),goal))<.05,label
                lamp=a.get_component_by_class(u.RectLightComponent)
                if label.startswith('为学后厅 · 格栅灯盘'):
                    assert lamp.get_editor_property('specular_scale')==0.,label
                if label.startswith(('英才室内 · 科协工作室','英才室内 · 大创基地')):
                    # Cover the rearmost desktop even midway between two banks.
                    assert lamp.get_editor_property('attenuation_radius')>100*(entry['size'][1]+1),label
                assert (lamp.get_editor_property('intensity')>0)==(entry['watts']['night' if night else 'day']>0),label
                stats['lights']+=1
            continue
        if len(tags)<3:
            continue
        kind,key=tags[1:3]
        if kind=='HHUC_Single':
            c=a.static_mesh_component
            if label.startswith('若水水花 · '):
                assert c.is_visible() and not a.get_editor_property('hidden'),label
            entry=ordinary.pop((key,label))
            if entry.get('grove'):
                assert tags[3:]==['HHUC_Grove_'+entry['grove']] and a.get_editor_property('hidden'),label
            check_frame(a.get_actor_transform(),entry['matrix'],label)
            stats['single']+=1
        else:
            c=a.get_component_by_class(u.InstancedStaticMeshComponent)
            n=c.get_instance_count()
            if kind=='HHUC_Linked':
                items=linked.pop((key,tags[3][2:]))
                assert n==len(items),label
                for i,it in enumerate(items):
                    check_frame(c.get_instance_transform(i,True),it['matrix'],it['name'])
                stats['linked']+=n
            elif kind=='HHUC_Plants':
                proto,idx=tags[3],int(tags[4][2:])
                plant=src.DATA['meshes'][proto]
                if sprig_species(plant):
                    assert c.get_editor_property('cast_shadow')==cast_sprig_shadow(plant),label
                plants.remove((key,proto,idx))
                group=scatter[key]
                entry=group['instances'][idx]
                avenue=entry['name'].startswith('若水路梧桐 · ')
                assert a.actor_has_tag('HHUC_AvenueCrown') == avenue,label
                if avenue:
                    phases = [src.DATA['materials'][key].get('plane') for key in plant['slots']]
                    assert any(phases) and not all(phases),label
                if entry.get('grove'):
                    assert tags[5:]==['HHUC_Grove_'+entry['grove']] and a.get_editor_property('hidden'),label
                check_frame(a.get_actor_transform(),group['instances'][idx]['matrix'],label)
                rows=group['chunks'][proto]
                assert n==len(rows),label
                for i in {0,n//2,n-1}:
                    got=c.get_instance_transform(i,False)
                    ref=local(rows[i])
                    for axis in AXES:
                        x,y=[u.MathLibrary.transform_location(t,axis) for t in (got,ref)]
                        assert max(abs(x.x-y.x),abs(x.y-y.y),abs(x.z-y.z))<.08,(label,i,x,y)
                    stats['scatter_samples']+=1
                stats['scatter']+=n
                key=proto
            else:
                raise ValueError(tags)
        stats['material_slots']+=check_materials(c,key,night)
        seen.add(key)
    assert not (ordinary or linked or plants or lights),(len(ordinary),len(linked),len(plants),len(lights))
    assert seen==set(src.DATA['meshes']),set(src.DATA['meshes'])-seen
    stats['meshes']=len(seen)
    u.log(f'HHUC verified {name} {stats}')
    return stats


def run():
    assert src.CAMPUS
    scatter=json.loads((src.ROOT/'scatter.json').read_text(encoding='utf8'))
    # Recover the FBX convention from an existing asymmetric source asset.
    for k,s in src.DATA['meshes'].items():
        lo,hi=s['bounds']
        if max(abs(lo[j]+hi[j]) for j in (0,1))<.1:
            continue
        mesh=src.LIB.load_asset(src.BASE+'/Campus/Meshes/'+k) if src.LIB.does_asset_exist(src.BASE+'/Campus/Meshes/'+k) else None
        if mesh:
            box=mesh.get_bounding_box()
            src.LOCAL_SIGN=1 if abs(box.min.x-100*lo[0])+abs(box.min.y+100*hi[1])<abs(box.min.x+100*hi[0])+abs(box.min.y-100*lo[1]) else -1
            break
    assert src.LOCAL_SIGN
    report={k:verify(k,scatter) for k in ('Campus','CampusEvening','CampusNight')}
    (src.ROOT/'verified-levels.json').write_text(json.dumps(report,indent=2),encoding='utf8')
