"""Full campus transfer. Keep the authored render branches of plant scatterers."""
from collections import defaultdict
import json
from hashlib import sha1
from pathlib import Path
import shutil

from mathutils import Matrix, Euler


def scatter_groups(groups, out, xyz, uid):
    # shared/core/plant_mesh.py: Pick Instance + Separate/Reset Children.
    # The false input of IsViewport selects the full-resolution branch.
    libraries = {}
    sets = {}
    for key, refs in list(groups.items()):
        obj = refs[0][0]
        nodes = [m.node_group for m in obj.modifiers if m.type == 'NODES']
        # The fountain animates existing vertices with Set Position. It
        # exports its neutral mesh and has no instance collection.
        if not nodes or obj.get("HHUC_spray"):
            continue
        node_tree, = nodes
        assert all(o.modifiers[-1].node_group == node_tree for o, _, _ in refs)
        inst, = [n for n in node_tree.nodes if n.type == 'INSTANCE_ON_POINTS']
        node = inst.inputs['Instance'].links[0].from_node
        if node.type == 'SWITCH':
            node = node.inputs['False'].links[0].from_node
        assert node.type == 'COLLECTION_INFO' and node.inputs['Reset Children'].default_value
        pool = node.inputs['Collection'].default_value
        if pool.name not in libraries:
            assert not pool.children
            choices = []
            for ob in pool.objects:
                assert ob.type == 'MESH'
                # Transfer every leaf. The tour masks the same cohorts on the GPU.
                if ob.modifiers:
                    mod, = ob.modifiers
                    assert mod.type == 'NODES' and mod.node_group.get('plane_visibility')
                # Keep the former fixed-colour FBX slots out of this reimport.
                suffix = '|plane_visibility' if ob.modifiers else ''
                code = 'SM_P_' + uid(pool.name + '|' + ob.name + suffix)
                groups[code] = [(ob, 'prototype', Matrix.Identity(4))]
                choices.append(code)
            libraries[pool.name] = choices
        choices = libraries[pool.name]
        me = obj.data
        assert not me.polygons
        chunks = defaultdict(list)
        for vertex, index, angle, size in zip(me.vertices, *(me.attributes[n].data for n in
                ('index13','rot13','size13')), strict=True):
            q = Euler(angle.vector, 'XYZ').to_quaternion()
            assert min(size.vector) > 0
            chunks[choices[index.value % len(choices)]].append(xyz((*vertex.co, *q, *size.vector)))
        sets[key] = dict(count=len(me.vertices), chunks=chunks, instances=[
            dict(name=o.name,group=g,matrix=[xyz(row) for row in m],
                 **({'grove':o['HHUC_grove']} if o.get('HHUC_grove') else {})) for o,g,m in refs])
        del groups[key]
    path = out/'scatter.json'
    path.write_text(json.dumps(sets,ensure_ascii=False,separators=(',',':'),allow_nan=False),encoding='utf8')
    return {k:dict(count=v['count'],instances=v['instances'],prototypes=list(v['chunks'])) for k,v in sets.items()}


def geometry_hash(path):
    # Reuse the smaller tour's package only for identical local FBX geometry,
    # including indices, normals, smoothing, UVs and polygon material indices.
    from io_scene_fbx import parse_fbx
    import array
    doc,_ = parse_fbx.parse(str(path))
    objects = next(el for el in doc.elems if el.id==b'Objects')
    geo, = [el for el in objects.elems if el.id==b'Geometry']
    h = sha1()
    def visit(el):
        h.update(el.id)
        for p in el.props:
            h.update(p if isinstance(p,(bytes,array.array)) else repr(p).encode())
        for child in el.elems:
            visit(child)
    for item in geo.elems:
        visit(item)
    return h.digest()


def reuse(out, assets):
    old = out.parent/'Library'/'library.json'
    if not old.exists():
        return
    previous = json.loads(old.read_text(encoding='utf8'))['meshes']
    for key, spec in assets.items():
        other = previous.get(key)
        if not other or any(spec[n]!=other[n] for n in ('triangles','slots','bounds')):
            continue
        a, b = [p/'Meshes'/(key+'.fbx') for p in (old.parent,out)]
        if a.exists() and geometry_hash(a)==geometry_hash(b):
            shutil.copyfile(a,b)
            spec['shared'] = True
    print('HHUC identical library meshes',sum(bool(v.get('shared')) for v in assets.values()),flush=True)
