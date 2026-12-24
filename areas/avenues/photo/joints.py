def trim_joint(mesh, xf):
    """Stop the 13 mm longitudinal joint where it meets the eastern cover."""
    import bmesh
    from mathutils import Vector
    bm=bmesh.new()
    bm.from_mesh(mesh)
    face=next((f for f in bm.faces if f.normal.z>.9 and
        mesh.materials[f.material_index].name=='若水路 · 嵌缝沥青' and
        min((xf@v.co).x for v in f.verts)<249<max((xf@v.co).x for v in f.verts) and
        abs((xf@f.calc_center_median()).y-60.73125)<.03),None)
    if face is None:
        bm.free()
        return
    # Use the actual transformed centreline. Leave clearance for half the
    # strip width so neither edge lies over the lip.
    verts=set(face.verts)
    verts.update(v for v0 in face.verts for e in v0.link_edges for v in e.verts)
    assert len(verts)==8
    box=[*verts,*{e for v in verts for e in v.link_edges},*{f for v in verts for f in v.link_faces}]
    clone=bmesh.ops.duplicate(bm,geom=box)['vert_map']
    origin=Vector((249.57,61.4,0))
    axis=Vector((1,-.0165,0)).normalized()
    back=xf.inverted()
    for v in verts:
        world=xf@v.co
        delta=world-origin
        along=axis.dot(delta)
        normal=delta-axis*along
        radius=(.416**2-normal.x**2-normal.y**2)**.5
        if along>0:
            v.co=back@(world-axis*(along+radius))
        else:
            clone[v].co=back@(world-axis*(along-radius))
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()

road = s.objects['两条校道 · 路面与缩缝']
trim_joint(road.data, inv @ road.matrix_world)
road['实拍复核'] = '纵缝止于检修口外侧，不得穿过井框'
