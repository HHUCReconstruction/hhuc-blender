"""Clear the stair and glazed oval without changing or duplicating linked meshes."""
hd_roots={}
def hd_relocate_plants():
    # Original roots in local metres and displacement away from the envelope.
    shifts=[(-55.527,27.276,1.96,-.08),(-53.946,25.073,.40,0),
            (-54.456,28.979,.91,.09),(-54.766,27.030,1.34,-.12),
            (-57.230,26.786,-1.36,0),(23.822,-18.594,1.32,-1.27),
            (9.528,-7.121,-.74,-.94),(9.289,-7.367,-.42,-.46),
            (10.176,-6.746,-.95,-1.55),(10.047,-7.128,-.88,-1.31),
            (9.571,-7.037,-.81,-1.12)]
    local=[c for c in bpy.data.collections if c.name.split(' ')[0] in ('83','199')]
    for ob in (o for c in local for o in c.objects):
        if ob.type!='MESH' or ob.parent:continue
        p=HD.inverted()@ob.matrix_world.translation
        for x,y,dx,dy in shifts:
            if hypot(p.x-x,p.y-y)>.025:continue
            hd_roots[ob.name]=(358.5-p.x,30.6-p.y,-dx,-dy)
            ob.location+=HD.to_3x3()@Vector((dx,dy,0))
            break
    assert len(hd_roots)==len(shifts),hd_roots
    bpy.context.view_layer.update()
hd_relocate_plants()
