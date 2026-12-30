"""Blue stair sign and split landings in the supplied B-wing panorama."""
def b2_emblem(x,y,z,size):
    # Use the same official outlines as the original first-floor lettering.
    paths = [p for entry in json.loads((official_dir/"crest.json").read_text("utf8")) for p in entry]
    outer = np.asarray(max(paths,key=lambda q:np.ptp(np.asarray(q)[:,0])))
    xy = (outer.max(0)+outer.min(0))*.5
    cu = bpy.data.curves.new("为学二层校徽","CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = .0007
    for ring in paths:
        q = cu.splines.new("POLY")
        q.points.add(len(ring)-1)
        for v,pt in zip(q.points,(np.asarray(ring)-xy)*size/np.ptp(outer,axis=0)):
            v.co = (pt[0],-pt[1],0,1)
        q.use_cyclic_u = True
    ob = bpy.data.objects.new("为学二层校徽",cu)
    collection.objects.link(ob)
    bpy.context.view_layer.update()
    obj = ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me = obj.to_mesh()
    build([(x+v.co.x,y-v.co.z,z+v.co.y) for v in me.vertices],
          [tuple(p.vertices) for p in me.polygons],B2_WHITE)
    obj.to_mesh_clear()
    bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.curves.remove(cu)



# Dimensions in metres from the inside face of the gallery, measured west.
# On the return to level 1, both flights use ten risers between finished floors.
B2_STAIR = W @ pose(B2_AXIS, -13.82, B2_FLOOR, pi/2)
B2_RISE = 3.64 / 20
B2_GO = .264
B2_START_STEP = .16
B2_ROOM_Z = 1.44
B2_STONE = "工训 · 水磨石"
B2_NOSE = "英才内装 · 米灰水磨石"
B2_BAND = "为学导视 · 院名深蓝"
# The enamel on the raised landing is greener than the blue corridor doors.
B2_LANDING_ENAMEL = "球架绿漆"
B2_REF_STAIR = ("物联直廊实拍，校友确认左梯止于绿门，右边封闭小房间的院牌贴墙。"
                "踏步数、绿门后的进深、下层折返和采光窗尺寸按层高及照片估算。")


def b2_reveal():
    # The old window on the half landing looked straight at an opaque spandrel.
    # Split the lower-course backing and preserve the two adjacent classroom bays.
    for shell, name in enumerate(("西天井敞廊 · 西立面", "为学围护 · 西天井敞廊")):
        ob=s.objects[name]
        mesh=ob.data
        assert mesh.users==1 and mesh.uv_layers.get("HHUC_Drips")
        xf=B2_STAIR.inverted() @ ob.matrix_world
        bm=bmesh.new()
        bm.from_mesh(mesh)
        parts=[]
        for v in bm.verts:
            if v.tag:
                continue
            q, part=[v], []
            while q:
                u=q.pop()
                if u.tag:
                    continue
                u.tag=True
                part.append(u)
                q.extend(e.other_vert(u) for e in u.link_edges)
            lo,hi=(op([xf @ u.co for u in part],axis=0) for op in (np.min,np.max))
            if lo[1]<4.19:
                continue
            # x,z intervals for the existing pier, the row above the old
            # windows, and the neighbouring sash which now stops at the jamb.
            spans=[]
            if shell:
                if abs(lo[0]-.7059)<.01 and abs(lo[2]+2.666)<.01:
                    spans=[(.7059,1.462,-2.666,-.781),(1.462,2.882,-2.666,-1.101),
                           (2.882,3.516,-2.666,-.781)]
                elif lo[0]<0 and hi[0]>20 and abs(lo[2]+.781)<.01:
                    spans=[(lo[0],1.462,-.781,.974),(1.462,2.882,-.328,.974),
                           (2.882,hi[0],-.781,.974)]
            elif 2.1<lo[0]<5.15 and hi[0]<5.15 and lo[2]>-2.85 and hi[2]<-.64:
                def jamb(x):
                    return x+1.2531*max(0,min(1,(4.994-x)/(4.994-2.2629)))
                spans=[(jamb(lo[0]),jamb(hi[0]),lo[2],hi[2])]
            if spans:
                parts.append((part,lo,hi,spans))
        assert (len(parts)==4 if shell else len(parts)>=16), (name,len(parts))
        for part,lo,hi,spans in parts:
            for i,(a,b,z,t) in reversed(list(enumerate(spans))):
                points=part
                if i:
                    geom=part+list({e for u in part for e in u.link_edges})+list({f for u in part for f in u.link_faces})
                    points=[u for u in bmesh.ops.duplicate(bm,geom=geom)['geom'] if isinstance(u,bmesh.types.BMVert)]
                for u in points:
                    p=xf @ u.co
                    x=a+(b-a)*(p.x-lo[0])/max(.00001,hi[0]-lo[0])
                    h=z+(t-z)*(p.z-lo[2])/max(.00001,hi[2]-lo[2])
                    shift=Vector((x-p.x,0,h-p.z))
                    u.co+=xf.inverted().to_3x3() @ shift
                    if shell:
                        for loop in u.link_loops:
                            normal=xf.to_3x3() @ loop.face.normal
                            if abs(normal.y)>.95:
                                uv=loop[bm.loops.layers.uv[0]].uv
                                uv.x-=shift.x*normal.y
                                uv.y+=shift.z
        bm.normal_update()
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()
        ob["半平台窗"]=B2_REF_STAIR
        SR_EDITS.add(name)


def b2_prism(x1,x2,y1,y2,z1,z2,h,m):
    # Sloped soffit or continuous band, not a stack of free standing treads.
    points=[(x,y,z+k) for x in (x1,x2)
            for y,z,k in ((y1,z1,0),(y2,z2,0),(y2,z2,h),(y1,z1,h))]
    build(points,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)


def b2_run(a,b,z0,z1,n,go):
    dy=B2_START_STEP
    rise=(z1-z0)/n
    top=z0+rise
    end=dy+(n-1)*go
    bottom=min(z0,top)-.202
    b2_prism(a,b,dy,end,bottom,bottom+(n-1)*rise,.179,B2_WALL)
    for i in range(n-1):
        y=dy+i*go
        level=top+i*rise
        lip=y+.014 if rise>0 else y+go-.014
        box((a+b)/2,y+go/2,level-.205,b-a,go,.181,B2_STONE)
        box((a+b)/2,y+go/2,level-.024,b-a,go,.024,B2_NOSE)
        for off in (-.005,.005):
            box((a+b)/2,lip+off,level,b-a-.024,.006,.0018,B2_BAND)
    return end


def b2_post(x,y,z,h,large=False):
    r=.026 if large else .013
    cyl(x,y,z,r,h,B2_STEEL,16)
    cyl(x,y,z,.039 if large else .024,.024,B2_STEEL,16)
    for bank in (.21,.68):
        for j in range(3):
            cyl(x,y,z+h*bank+j*.014,r+.003,.006,B2_STEEL,12)


def b2_rail(points):
    # Continuous round tube, including the bent centre return.
    for a,b in zip(points,points[1:]):
        rod(a,b,.033,B2_STEEL,20)
    for x,y,z in points[1:-1]:
        # Small spherical elbows keep the reverse side closed at a sharp bend.
        verts=[(x+.033*cos(i*pi/6)*cos(j*pi/8),y+.033*cos(i*pi/6)*sin(j*pi/8),z+.033*sin(i*pi/6))
               for i in range(-2,3) for j in range(16)]
        faces=[(i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j) for i in range(4) for j in range(16)]
        verts.extend([(x,y,z-.033),(x,y,z+.033)])
        faces.extend((80,(j+1)%16,j) for j in range(16))
        faces.extend((81,64+j,64+(j+1)%16) for j in range(16))
        build(verts,faces,B2_STEEL)


def b2_turn(x1,x2,y,z):
    r=(x2-x1)/2
    return [((x1+x2)/2-r*cos(i*pi/10),y-r*sin(i*pi/10),z) for i in range(11)]


def b2_glazing(x,y,z,w,h,glass):
    frame(x,y,z,w,h,.038,.087,B2_AL)
    box(x,y-.051,z-.035,w+.061,.185,.036,"为学 | 灰白石材")
    for j in range(2):
        xx=x+(j-.5)*(w-.072)*.5
        yy=y+.029*j-.014
        frame(xx,yy,z+.038,w*.5-.034,h-.076,.021,.031,B2_AL)
        box(xx,yy,z+.058,w*.5-.074,.006,h-.116,glass)

def b2_landing():
    global T,collection
    base=B2_STAIR
    ref=B2_REF_STAIR
    art="为学室内 · 西天井 1F-02 · 办公室"
    collection=s.objects[art].users_collection[0]
    b2_reveal()
    T=base
    # The landing at the corridor is flush. The right flight starts at
    # the same nosing line as the short flight to the left of the rail.
    box(1.70,.064,-.184,3.42,.192,.184,B2_STONE)
    for x in (0,3.4):
        box(x,2.101,-3.64,.11,4.2025,7.134,B2_WALL)
    left=(.055,1.627)
    right=(1.773,3.345)
    far=b2_run(*right,0,-1.82,10,B2_GO)
    b2_run(*left,-3.64,-1.82,10,B2_GO)
    box(1.70,(far+4.2025)/2,-2.02,3.29,4.2025-far,.2,B2_STONE)
    stop=b2_run(*left,0,B2_ROOM_Z,8,.272)
    box(.875,(stop+4.2025)/2,1.237,1.64,4.2025-stop,.203,B2_STONE)
    box(.84,stop+.016,1.44,1.526,.021,.002,B2_BAND)
    box(.84,far+.015,-1.82,1.526,.021,.002,B2_BAND)
    box(2.56,.146,0,1.532,.02,.002,B2_BAND)

    # Front edge of the room over the descending steps projects forward
    # of the green door. Window and sign both sit in this vertical face.
    face=2.105
    box(2.516,(face+4.2025)/2,1.104,1.658,4.2025-face,.336,B2_WALL)
    for a,b,z,t in ((1.687,1.92,1.44,3.494),(2.989,3.345,1.44,3.494),
                    (1.92,2.989,1.44,2.38),(1.92,2.989,3.125,3.494)):
        box((a+b)/2,face+.058,z,b-a,.116,t-z,B2_WALL)
    b2_glazing(2.4545,face+.054,2.38,1.069,.745,"为学 · 窗下磨砂玻璃")
    box(1.702,2.685,1.44,.105,1.16,2.054,B2_WALL)
    # Real opening, jambs and lintel at the landing. The room continues
    # sideways behind this wall. No invented room number on the brass oval.
    for a,b in ((.055,.375),(1.33,1.70)):
        box((a+b)/2,3.205,1.44,b-a,.119,2.054,B2_WALL)
    box(.8525,3.205,3.374,.955,.119,.12,B2_WALL)
    for x in (.393,1.312):
        box(x,3.207,1.44,.036,.125,1.938,B2_LANDING_ENAMEL)
    box(.8525,3.207,3.339,.955,.125,.039,B2_LANDING_ENAMEL)
    box(.8525,3.197,1.452,.878,.044,1.883,B2_LANDING_ENAMEL)
    b2_oval(.8525,3.175,2.997,.167,.081,B2_GOLD)
    box(1.205,3.168,2.24,.047,.014,.196,B2_GOLD)
    rod((1.206,3.172,2.373),(1.206,3.115,2.373),.013,B2_GOLD)
    rod((1.206,3.117,2.373),(1.061,3.117,2.373),.013,B2_GOLD)

    # The sign's backing is flush with the masonry below the little window.
    box(2.526,2.092,1.116,1.603,.026,1.228,B2_AL)
    box(2.526,2.077,1.125,1.585,.004,1.21,B2_BLUE)
    b2_emblem(2.526,2.073,1.944,.345)
    survey_caption("河海大学物联网工程学院",base@pose(2.526,2.072,1.641),1.226,.081,B2_WHITE,.002)
    survey_caption("COLLEGE OF INTERNET OF THINGS ENGINEERING",base@pose(2.526,2.072,1.538),1.383,.035,B2_WHITE,.002)

    # The rail wraps the centre at level two. Its vertical rods land on
    # real tread surfaces. A second U joins the flights at the lower turn.
    x1,x2=1.569,1.831
    cross=b2_turn(x1,x2,.222,1.013)
    b2_rail([(x1,2.13,2.365)]+cross+[(x2,2.45,-.766)])
    b2_rail([(x1,.176,-2.549),(x1,2.45,-.766)]+
            [(x,4.90-y,z) for x,y,z in b2_turn(x1,x2,2.45,-.766)][1:])
    for x in (x1,x2):
        b2_post(x,.153,0,1.012,True)
    for j in range(7):
        for shift in (.26,.74):
            y=.16+(j+shift)*.272
            z=.18*(j+1)
            b2_post(x1,y,z,1.013+(y-.222)*1.352/1.908-z)
    for j in range(9):
        for shift in (.27,.73):
            y=.16+(j+shift)*B2_GO
            for x,z,end in ((x1,-3.64+(j+1)*B2_RISE,-2.549+(y-.176)*1.783/2.274),
                            (x2,-(j+1)*B2_RISE,1.013-(y-.222)*1.779/2.228)):
                b2_post(x,y,z,end-z)
    # Guard the open 146 mm stair eye at the upper transition.
    box(1.656,2.091,1.247,.072,.054,1.112,B2_STEEL)
    rod((x1,2.13,2.365),(1.692,2.13,2.365),.033,B2_STEEL)
    # Only the solid wall carries the tiled skirting and thin blue line.
    for x,level,end,limit in ((.069,1.44,stop,3.1455),(3.331,-1.82,far,4.202)):
        for y1,y2,a,b in ((0,.16,0,0),(.16,end,0,level),(end,limit,level,level)):
            b2_prism(x-.014,x+.014,y1,y2,a-.177,b-.177,1.163,B2_TILE)
            b2_prism(x-.017,x+.017,y1,y2,a+.982,b+.982,.067,B2_BLUE)
    # Lower landing has its own clear window. The main gallery's rear slab
    # ends before this opening and the light travels out to the courtyard.
    b2_glazing(2.172,4.29,-1.101,1.42,.773,"门厅 · 无色夹胶")
    box(1.70,4.187,-1.82,3.29,.031,.663,B2_TILE)
    for a,b in ((.055,1.438),(2.906,3.345)):
        box((a+b)/2,4.187,-1.157,b-a,.031,.32,B2_TILE)
        box((a+b)/2,4.184,-.837,b-a,.034,.066,B2_BLUE)
    box(2.172,4.168,-1.157,1.468,.033,.054,B2_BLUE)
    for a,b,lo,hi in ((.075,1.459,-1.82,.07),(2.885,3.34,-1.82,.07),
                      (1.459,2.885,-1.82,-1.101),(1.459,2.885,-.328,.07)):
        box((a+b)/2,4.214,lo,b-a,.022,hi-lo,B2_WALL)
    # Keep daylight coming through the two wall openings only. Screen off
    # the old classroom glass below the upper room's new floor.
    box(1.70,4.184,.073,3.29,.038,1.367,B2_WALL)
    sign=survey_batch("为学楼梯 · 二层半平台门窗及物联院牌",ref,floor_space=base)
    SR_EDITS.add(sign.name)
    sign["梯段级数"]=[8,10,10]
    sign["上行终点"]="绿门前平台"
    sign["院牌安装"]="右侧封闭小房间，窗下实墙贴挂"
    T=base

    # Keep the adjoining ground-floor bay, its opening and existing light.
    for a,b in ((-2.995,-2.49),(-1.45,-.045)):
        box((a+b)/2,0,-3.64,b-a,.157,3.455,B2_WALL)
        box((a+b)/2,-.083,-3.63,b-a,.021,1.018,B2_TILE)
    box(-1.97,0,-1.44,1.04,.157,1.255,B2_WALL)
    box(-2.985,2.09,-3.64,.086,4.18,3.455,B2_WALL)
    frame(-1.97,0,-3.64,1.044,2.20,.034,.15,B2_DOOR)
    box(-2.457,.507,-3.633,.042,.988,2.15,B2_DOOR)
    # Anniversary motif lies on the visible wall, ahead of the projecting room.
    red="为学导视 · 团委红"
    T=base @ pose(3.344,1.037,1.96,-pi/2)
    for j in range(48):
        a,b=(j/48-.5)*1.88,((j+1)/48-.5)*1.88
        def wave(t):
            return -.13+.067*sin(t*5+.41)+.035*cos(t*7)
        def width(t):
            return .031+.079*(.5+.5*sin(t*6+.9))
        build([(a,-.008,wave(a)),(b,-.008,wave(b)),(b,-.008,wave(b)+width(b)),(a,-.008,wave(a)+width(a))],[(0,1,2,3)],red)
    survey_caption("100周年",T@pose(-.539,-.014,.092),.679,.177,red,.004)
    survey_caption("追梦人",T@pose(.233,-.014,.304)@Matrix.Rotation(-.19,4,"Y"),.805,.267,"黑色密封胶",.005)
    T=base
    # The only bin in the photograph is at the landing, clear of B218.
    box(-.276,-.224,.014,.391,.372,.755,"海苑 · 宝蓝凳")
    box(-.276,-.224,.765,.417,.396,.061,"海苑 · 宝蓝凳")
    box(-.276,-.224,.825,.369,.343,.012,"黑色密封胶")
    box(-.276,-.039,.823,.41,.029,.202,"海苑 · 宝蓝凳")
    T=W
    box(-58.32,-15.35,3.763,1.21,.27,.073,"为学 · 哑光灯盘")
    for offset in (-.075,.075):
        rod((-58.89,-15.35+offset,3.755),(-57.75,-15.35+offset,3.755),
            .012,"为学 · 乳白荧光灯管 · 日用",12)
    sr_finish(art,"为学楼梯 · 下行平台与百年主题侧墙",ref)

    # Diffuse daylight from the open gallery, with no visible fixture.
    light="为学室内 · B区楼梯口漫射"
    survey_light(light,base @ pose(1.65,-.545,2.96) @ Matrix.Rotation(.914,4,"X"),
                 (0,0,0),1100,32,2.23,(.978,.985,1.))
    s.objects[light]["灯组"]="为学楼 · 西天井反射光"
    # The room-side slab alone is cut. The full blue gallery remains level.
    T = W
    for k,level in enumerate((.392,4.032)):
        spans=[(-60.62,-53.91,-25.52,9.43)] if k==0 else [
            (-60.62,-53.91,-25.52,-13.849),(-60.62,-53.91,-10.391,9.43),
            (-60.62,-60.298,-13.849,-10.391),(-56.20,-53.91,-13.849,-10.391)]
        for a,b,c,d in spans:
            box((a+b)*.5,(c+d)*.5,level-.185,b-a,d-c,.17,B2_WALL)
            box((a+b)*.5,(c+d)*.5,level-.015,b-a,d-c,.015,"为学 | 天然石地坪")
    box(-57.265,-8.045,7.526,6.71,34.95,.143,B2_WALL)
    length=26.47
    box(-53.87,-3.805,3.967,.178,length,.895,"现场 · 为学 为学 | 白釉条砖")
    box(-53.87,-3.805,4.862,.2,length,.039,"为学 | 灰白石材")
    box(-53.87,-3.805,5.029,.207,length,.094,B2_TILE)
    for j in range(40):
        box(-53.87,-17.003+j*(length-.074)/39,4.901,.044,.036,.128,"深灰包边")
    label="为学楼板 · 西天井敞廊"
    slab = sr_finish(label,label,ref)
    bpy.context.view_layer.update()
    weixue_wear(s,[slab])


b2_landing()
