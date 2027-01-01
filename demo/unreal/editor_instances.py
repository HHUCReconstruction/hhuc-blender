"""Batch linked geometry and the render-resolution Geometry Nodes prototypes."""
import json
import unreal as u
import editor_assets as src
from blossom_lod import sprig_species, slot_key, cast_sprig_shadow

SUB=u.get_engine_subsystem(u.SubobjectDataSubsystem)


def component(actor,mesh,materials,transforms):
    handle=SUB.k2_gather_subobject_data_for_instance(actor)[0]
    params=u.AddNewSubobjectParams(parent_handle=handle,new_class=u.InstancedStaticMeshComponent)
    _,reason=SUB.add_new_subobject(params=params)
    c=actor.get_component_by_class(u.InstancedStaticMeshComponent)
    if not c:
        raise RuntimeError(str(reason))
    c.set_static_mesh(mesh)
    c.set_editor_property('override_materials',materials)
    c.set_collision_enabled(u.CollisionEnabled.NO_COLLISION)
    actor.set_actor_enable_collision(False)
    c.add_instances(transforms,False,False,False)
    if c.get_instance_count()!=len(transforms):
        raise RuntimeError(actor.get_actor_label())
    return c


def linked(key,items,mesh,overrides):
    from editor_world import transform,spawn
    from collections import defaultdict
    groups=defaultdict(list)
    for item in items:
        groups[item['group']].append(item)
    for group,refs in groups.items():
        actor=spawn(u.Actor,refs[0]['name']+' × '+str(len(refs)),'共享构件/'+group)
        actor.set_editor_property('tags',['HHUC_Generated','HHUC_Linked',key,'G_'+group])
        batch=[]
        for item in refs:
            pos,rot,scale=transform(item['matrix'])
            batch.append(u.Transform(location=pos,rotation=rot,scale=scale))
        component(actor,mesh,overrides,batch)


def local(row):
    # Rigid parent carries the complete tree's orientation and non-uniform
    # scale. Conjugate each branch in FBX local axes before applying that parent.
    x,y,z,w,qx,qy,qz,sx,sy,sz=row
    sign=src.LOCAL_SIGN
    xf=u.Transform(location=[100*sign*x,-100*sign*y,100*z],scale=[sx,sy,sz])
    xf.rotation=u.Quat(-sign*qx,sign*qy,-qz,w).normalized()
    return xf


def tag_plant(actor, tags, item):
    # Campus opens in summer. The tour can bring the actual flower geometry
    # back when the matching bloom wave is selected.
    if item['name'].startswith('若水路梧桐 · ') and item['name'].endswith(' · 叶冠'):
        tags.append('HHUC_AvenueCrown')
    if item.get('grove'):
        tags.append('HHUC_Grove_'+item['grove'])
        actor.set_actor_hidden_in_game(True)
    actor.set_editor_property('tags',tags)


def plants(mesh_bank,palette):
    from editor_world import transform,spawn
    data=json.loads((src.ROOT/'scatter.json').read_text(encoding='utf8'))
    count=0
    for key,spec in data.items():
        for proto,rows in spec['chunks'].items():
            mesh,slots=mesh_bank[proto]
            species=sprig_species(src.DATA['meshes'][proto])
            overrides=[palette[slot_key(species,n,src.DATA['materials'][n])] for n in slots]
            transforms=[local(row) for row in rows]
            for i,item in enumerate(spec['instances']):
                pos,rot,scale=transform(item['matrix'])
                actor=spawn(u.Actor,item['name']+' · '+src.DATA['meshes'][proto]['instances'][0]['name'],
                            '植被与岸石/'+item['group'],pos,rot)
                tag_plant(actor,['HHUC_Generated','HHUC_Plants',key,proto,'I_'+str(i)],item)
                c=component(actor,mesh,overrides,transforms)
                if species:
                    c.set_cast_shadow(cast_sprig_shadow(src.DATA['meshes'][proto]))
                actor.set_actor_scale3d(scale)
                count+=len(rows)
    assert count==sum(s['count']*len(s['instances']) for s in src.DATA['scatter'].values())
    u.log(f'HHUC scatter placements {count}')
    return count
