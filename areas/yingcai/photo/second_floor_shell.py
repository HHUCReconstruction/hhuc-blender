"""At 2F the low return continues behind the north wing to the real windows."""


class YingcaiNorthRooms:
    """Set out the 2F partitions from the lift return, in building metres.

    The north facade, stairs, lift and entrance doors stay on the surveyed grid.
    Allow three two-person desks between the west aisle and the east pier.
    """
    # Estimated from the paired sofa, flanking stands, tube and two chairs.
    # Side rooms share a clear opening of 3.10 m, plus a 140 mm wall.
    ec_wall=5.13
    side_pitch=3.24
    coffee_wall=ec_wall-side_pitch
    meeting_wall=coffee_wall-side_pitch
    meeting_east=meeting_wall-.07
    meeting_west=meeting_east-5.098
    meeting_mid=(meeting_east+meeting_west)/2
    ec_end=12.555
    desk_pitch=1.80
    studio_wall=meeting_west-.072
    meeting_door=-2.68
    coffee_door=coffee_wall+1.21
    office_door=meeting_wall+1.62
    coffee_mid=(coffee_wall+ec_wall)/2
    side_width=side_pitch-.14
    ec_left=ec_wall+.07
    ec_right=12.7025
    ec_mid=(ec_left+ec_right)/2
    ec_width=ec_right-ec_left


def yingcai_join_return(a):
    global T
    T=a.origin
    f,t=a.floors[1:3]

    def trim(name,kind):
        ob=s.objects[name]
        xf=T.inverted() @ ob.matrix_world
        bm=bmesh.new()
        bm.from_mesh(ob.data)
        # Work in building axes. Preserve the outside planes and glazing.
        coords={v:xf@v.co for v in bm.verts}
        remove=[]
        if kind=='mass':
            # Four opaque massing boxes overlap the photographed rooms.
            # Match all corners in local coordinates. Restore their unopened
            # portions below, retaining the original 1F shell and exterior.
            boxes=((-18.32,12.77,15.42,20.758,.03,7.813),(-16.38,-5.73,4.34,20.77,.01,7.87),
                   (-5.73,-.25,4.34,20.77,3.4,7.87),(-16.43,-.32,-10.612,4.39,3.371,7.938))
            for x0,x1,y0,y1,z0,z1 in boxes:
                group=[face for face in bm.faces if
                       ob.data.materials[face.material_index].name in {'暗部','檐底 | 灰泥'} and
                       all(min(abs(p.x-x0),abs(p.x-x1))<.002 and
                           min(abs(p.y-y0),abs(p.y-y1))<.002 and min(abs(p.z-z0),abs(p.z-z1))<.002
                           for p in (coords[v] for v in face.verts))]
                assert len(group)==6,(name,len(group),x0,y0)
                remove.extend(group)
        elif kind=='row':
            # This is an internal seam at 2F, not an exterior ribbon window.
            # The new 2F rooms
            # and the EC return use the window line at the north facade.
            candidates=[face for face in bm.faces if all(14.9<coords[v].y<16.34 for v in face.verts)
                        and min(coords[v].x for v in face.verts)<12.81
                        and max(coords[v].z for v in face.verts)>f-.01
                        and min(coords[v].z for v in face.verts)<t]
            for axis,value in ((2,f-.001),(2,t-.183),(0,-.65),(0,12.769)):
                n=Vector((0.,0.,0.))
                n[axis]=1
                origin=xf.inverted() @ (n*value)
                normal=xf.to_3x3().transposed() @ n
                geom=set(candidates)
                for face in candidates:
                    geom.update(face.edges)
                    geom.update(face.verts)
                split=bmesh.ops.bisect_plane(bm,geom=list(geom),dist=.00002,plane_co=origin,plane_no=normal)
                candidates=[g for g in split['geom'] if isinstance(g,bmesh.types.BMFace) and g.is_valid]
            for face in candidates:
                p=xf@face.calc_center_median()
                if -.65<p.x<12.769 and f-.001<p.z<t-.183 and 14.9<p.y<16.34:
                    remove.append(face)
            assert len(remove)>12,(name,len(remove))
        else:
            # The early facade pass furnishes shallow rooms behind unopened
            # bays. Remove only their backing, leaving structural glass intact.
            for face in bm.faces:
                if not ob.data.materials[face.material_index].name.startswith('窗内 · '):
                    continue
                p=xf@face.calc_center_median()
                if f<p.z<t and (kind=='walk' or (kind=='west' and p.y>7) or (kind=='back' and p.x<13.2 and p.y>15.48)):
                    remove.append(face)
        if kind=='west':
            # The two solid belts behind the old west ribbon were over 2.3 m
            # deep. Step their inner faces back only north of the 215 divider.
            # Both cuts are concealed inside its 112 mm thickness.
            for back,z0,z1 in ((-16.525,3.25,5.356),(-16.6595,6.89,8.472)):
                coords={v:xf@v.co for v in bm.verts}
                selected=[face for face in bm.faces if
                    all(min(abs(coords[v].z-z0),abs(coords[v].z-z1))<.002
                        and min(abs(coords[v].y-4.58),abs(coords[v].y-21.15))<.002
                        and -19.04<coords[v].x<back+.002 for v in face.verts)
                    and any(abs(coords[v].x-back)<.002 for v in face.verts)]
                assert len(selected)==5,(name,back,len(selected))
                geom=set(selected)
                for face in selected:
                    geom.update(face.edges)
                    geom.update(face.verts)
                for y in (9.039,9.115):
                    plane=xf.inverted() @ Vector((0.,y,0.))
                    normal=xf.to_3x3().transposed() @ Vector((0.,1.,0.))
                    result=bmesh.ops.bisect_plane(bm,geom=list(geom),dist=.00002,
                                                   plane_co=plane,plane_no=normal)
                    geom={g for g in result['geom'] if g.is_valid}
                changed=0
                for v in geom:
                    if not isinstance(v,bmesh.types.BMVert): continue
                    point=xf@v.co
                    if point.y>9.10 and abs(point.x-back)<.002:
                        point.x=-17.775
                        v.co=xf.inverted()@point
                        changed+=1
                assert changed==4,(name,back,changed)
            bm.normal_update()
        if remove or kind=='west':
            bmesh.ops.delete(bm,geom=remove,context='FACES')
            bm.to_mesh(ob.data)
            ob.data.update()
        bm.free()

    trim('西门 · 内退式门厅与东西向板列、钢架及管墩','mass')
    trim('广场北门 · 独立挑窗与凹入门洞','row')
    trim('天井西端 · 两开间门厅及花岗岩踏步','walk')
    trim('西入口 · 北立面','back')
    trim('西入口 · 北端面','back')
    trim('西门两翼 · 通窗、深色勒脚和底层退廊','west')
    # Keep the lower lobby and its soffit intact. Both workrooms extend
    # through previously solid placeholders to the original western elevation.
    for l,r,b,d,z in ((-18.32,12.77,15.42,20.758,.03),
                      (-16.38,-5.73,4.34,20.77,.01),(-5.73,-.25,4.34,20.77,3.4)):
        a.rect(l,r,b,d,z,f-.19-z,'暗部')
    a.rect(-16.43,-.32,-10.612,4.39,3.371,f-.19-3.371,'檐底 | 灰泥')
    # Above the entrance the window corridor runs south along the court.
    a.rect(-16.43,-2.28,-10.612,.28,f-.19,7.938-(f-.19),'檐底 | 灰泥')
    for l,r,b,d in ((-16.44,.22,.28,15.266),(-16.44,12.803,15.266,20.815)):
        a.rect(l,r,b,d,f-.184,.184,a.tile)
        a.rect(l,r,b,d,t-.211,.023,a.plaster)
    # Join the studio slab to the real western return, leaving 215 alone.
    a.rect(-17.69,-16.44,9.076,20.815,f-.184,.184,a.tile)
    a.rect(-17.69,-16.44,9.076,20.815,t-.211,.023,a.plaster)
    a.rect(-2.28,-.32,-10.60,.28,f-.184,.184,a.tile)
    a.rect(-2.28,-.32,-10.60,.28,t-.21,.022,a.plaster)
    # Shared division between the workrooms and the wall behind the court.
    for y in (9.076,.338):
        end=-2.28 if y<1 else YCEntry.studio_wall
        a.rect(-16.44,end,y-.056,y+.056,f,t-f-.19,a.plaster)
        a.rect(-16.44,end,y-.067,y+.067,f,.123,a.trim)
    west=YingcaiNorthRooms.meeting_west
    a.rect(west-.144,west,11.85,20.754,f,t-f-.203,a.plaster)
    a.rect(west-.152,west+.008,11.85,20.754,f,.124,a.trim)
    a.rect(-17.69,12.772,20.728,20.808,f,.966,a.plaster)
    a.rect(-17.69,12.772,20.728,20.808,f+2.751,t-f-2.923,a.plaster)
    # Only the actual opening has a projecting sill inside the lab.
    for left,right in ((-17.69,YingcaiNorthRooms.ec_wall-.07),(8.052,10.14)):
        a.rect(left,right,20.594,20.784,f+.91,.058,a.paint)
    # Line the deep western reveals, following the gold sign bay and the
    # continuous upper ribbon. The returns meet the real exterior panes.
    for start,end,face,sill,head,inside in ((.39,4.356,-19.57,.42,2.389,-16.31),
            (7.654,9.076,-18.682,1.037,2.521,-16.31),
            (9.076,17.65,-18.682,1.037,2.521,-17.60)):
        a.rect(face,inside,start,end,f,sill,a.plaster)
        a.rect(face,inside+.033,start,end,f+sill,.036,a.paint)
        a.rect(face,inside,start,end,f+head,t-f-.205-head,a.plaster)
        for u in (start-.052,end+.052):
            if abs(u-9.076)<.1: continue
            a.rect(face,inside,u-.052,u+.052,f,t-f-.206,a.plaster)
    a.rect(-16.461,-16.31,4.46,7.55,f,t-f-.191,a.plaster)
    a.rect(-17.738,-17.60,17.754,20.787,f,t-f-.191,a.plaster)
    a.rect(-18.645,-16.416,9.02,9.132,f,t-f-.197,a.plaster)
    a.rect(-19.57,-16.416,.281,.39,f,t-f-.197,a.plaster)
    ob=flush('英才科协 · 二层北窗与西翼转角楼板')
    ob['说明']='两室共用分隔墙。进深按西翼外立面推定，保留首层门厅和西立面原窗。'
