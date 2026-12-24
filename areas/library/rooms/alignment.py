"""Check the assembled geometry in the building's local axes, in metres."""
from mathutils.bvhtree import BVHTree

def check_alignment():
    bpy.context.view_layer.update()
    deck = s.objects["塔楼 · 整块回钩形屋面、圆头压顶和检修管线"]
    base = s.objects["基站塔 · 四墩锚栓及防水座"]
    spine = s.objects["基站塔 · 钢桁架与避雷针"]
    station = [o for o in s.objects if o.name.startswith("基站塔 · ")]
    assert len(station)==5 and all(o.visible_get() and not o.hide_render and
                                  all(not c.hide_render for c in o.users_collection)
                                  for o in station)
    datum = deck["屋面标高"]
    x,y = spine["中心线"]
    roof_mesh = BVHTree.FromPolygons(coords(deck),[list(f.vertices) for f in deck.data.polygons])
    for dx in (-0.344,0.344):
        for dy in (-0.344,0.344):
            hit = roof_mesh.ray_cast(Vector((x+dx,y+dy,datum+0.8)),Vector((0,0,-1)),1)[0]
            assert hit is not None and abs(hit.z-datum)<0.0001, (dx,dy,hit)
    plinth = coords(base)
    mast = coords(spine)
    assert abs(float(plinth[:,2].min())-datum)<0.0001
    assert all(float(coords(o)[:,2].min())>=datum-0.0001 for o in station)
    top = mast[mast[:,2]>mast[:,2].max()-0.0001,:2].mean(0)
    err = float(np.linalg.norm(top-[x,y]))
    assert err<0.0001 and abs(float(mast[:,2].max())-datum-spine["屋面以上估高"])<0.0001
    # Measure XY drift on tall wall edges and Z drift on large floor faces.
    # Sloped PV panels, canopies, lattice diagonals and stair rails are excluded.
    wall_drifts, floor_drifts = [], []
    for obj in s.objects:
        if obj.type!="MESH" or not obj.name.startswith((
                "塔楼 · ","五层阅览室 · ","后翼 · 圆角窗","后院 · 三列","东阅览室 · ",
                "临广场东翼 · ","题词墙 · ","低窗墙 · ","中庭 · 石材方柱",
                "西阅览楼 · ","东翼 · ","中庭 · 双层回廊")):
            continue
        points = coords(obj)
        for face in obj.data.polygons:
            name = obj.data.materials[face.material_index].name.removeprefix("图书馆 · ")
            if name not in wall_names and name not in (plaster,floor):
                continue
            v = points[list(face.vertices)]
            if face.area>1 and face.normal.z>0.9 and name==floor:
                floor_drifts.append(float(np.ptp(v[:,2])))
            if name==floor:
                continue
            d = np.roll(v,1,axis=0)-v
            vertical = d[np.abs(d[:,2])>1.35]
            if len(vertical):
                wall_drifts.append(float(np.linalg.norm(vertical[:,:2],axis=1).max()))
    assert len(wall_drifts)>100 and max(wall_drifts)<0.0002, (len(wall_drifts),max(wall_drifts))
    assert len(floor_drifts)>12 and max(floor_drifts)<0.0002
    return dict(mast_parts=len(station), mast_feet=4, roof_level=datum,
                mast_height=spine["屋面以上估高"], mast_offset_mm=round(err*1000,4),
                wall_faces=len(wall_drifts), floor_faces=len(floor_drifts),
                wall_drift_mm=round(max(wall_drifts)*1000,4),
                floor_drift_mm=round(max(floor_drifts)*1000,4))


alignment = check_alignment()
print("LIBRARY ALIGNMENT",alignment,flush=True)
