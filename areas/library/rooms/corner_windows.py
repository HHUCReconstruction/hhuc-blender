"""Three recessed lights on the curved return of the inscription wall.

The individual openings are clear in DJI_0005, DJI_0006 and DJI_0036
of the second campus flight. Pano 60 also shows the low transom.
"""
import bmesh

group("209 | 图书馆 · 门洞收口和雨水管")
east_slits = ((0.573,3.055),(3.745,6.287),(6.982,9.541))


def recess_east_wall(wall):
    # Split only the cylindrical masonry. The coping, the camera bracket
    # and the flat face carrying the original relief must not move.
    xf = inv @ wall.matrix_world
    back = xf.inverted()
    bm = bmesh.new()
    bm.from_mesh(wall.data)
    cap, = [f for f in bm.faces if len(f.verts)==64
            and abs((xf @ f.calc_center_median()).z)<0.001]
    center = xf @ cap.calc_center_median()
    ring = [xf @ v.co for v in cap.verts]
    # Two adjacent facets, centred a little south of due east.
    a,b = sorted([p for p in ring if p.x>center.x+0.78 and p.y<center.y-0.04],
                 key=lambda p:p.y)[-3::2]
    chord = b-a
    datum = (a+b)*0.5
    local = pose(datum.x,datum.y,0,atan2(chord.y,chord.x))
    to_slot = local.inverted() @ xf
    assert 0.169<chord.length<0.185
    for lo,hi in east_slits:
        for z in (lo,hi):
            # Split the whole ring to avoid a T-junction on each jamb.
            cap.select_set(True)
            shell = {cap}
            pending = [cap]
            while pending:
                for edge in pending.pop().edges:
                    for face in edge.link_faces:
                        if face not in shell:
                            shell.add(face)
                            pending.append(face)
            edges = {edge for f in shell for edge in f.edges}
            geom = list(shell)+list(edges)+list({v for e in edges for v in e.verts})
            bmesh.ops.bisect_plane(bm,geom=geom,dist=0.00001,
                                   plane_co=back @ Vector((center.x,center.y,z)),
                                   plane_no=Vector((0,0,1)))
        band = []
        for face in bm.faces:
            x,y,z = to_slot @ face.calc_center_median()
            if abs(x)<chord.length*0.5 and abs(y)<0.012 and lo<z<hi:
                band.append(face)
        assert len(band)==2, len(band)
        # Push the two connected wall faces back and form real returns.
        bmesh.ops.inset_region(bm,faces=band,thickness=0,depth=-0.143,
                               use_even_offset=True,use_boundary=True)
    bm.normal_update()
    assert all(e.is_manifold for e in bm.edges)
    bm.to_mesh(wall.data)
    bm.free()
    wall.data.update()
    return local, chord.length


east_round_wall = s.objects["题词墙 · 圆角收边及监控支架"]
slit_plane, slit_width = recess_east_wall(east_round_wall)
T = W @ slit_plane
for lo,hi in east_slits:
    width = slit_width-0.006
    box(0,0.125,lo+0.005,width,0.012,hi-lo-0.01,"暗部")
    frame(0,0.068,lo+0.008,width,hi-lo-0.016,0.016,0.048,"馆 | 黑铝")
    box(0,0.077,lo+0.024,width-0.033,0.009,hi-lo-0.048,tinted)
    box(0,0.054,lo+(hi-lo)*0.49,width-0.024,0.055,0.037,"馆 | 旧铝压边")
    box(0,0.051,lo+0.002,slit_width,0.121,0.016,"石材 | 青灰")
slit_frame = flush("东翼 · 题词墙圆端三层窄窗",0.0016)
slit_frame["校对依据"] = "全景 60、全校第二组 DJI_0005 / 0006 / 0036。窗宽、洞深和层高按影像估算"
T = W
