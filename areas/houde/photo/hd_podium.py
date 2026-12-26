"""Teacher's station from IMG_20230518_114459 and the 2022 classroom tour.

+X is towards the audience. Dimensions and the height of the step are estimates.
"""
hd_powder = "英才内装 · EC暖灰封边"
hd_cream = "英才内装 · 显微镜象牙白烤漆"


def hd_console(width, deep=True):
    """Freestanding two-door metal cabinet, rolled lip and angled monitor hood."""
    global T
    base=T
    half=width/2
    # Recessed plinth, mitred panels and a reveal at the two cupboard doors.
    box(0,0,.001,.568,width-.108,.065,slate)
    box(0,0,.064,.646,width-.024,.804,hd_powder)
    for side in (-1,1):
        box(.003,side*(half-.012),.044,.68,.024,.835,hd_panel)
    box(.326,0,.077,.012,width-.054,.769,slate)
    span=(width-.062)/2
    for side in (-1,1):
        y=side*(span*.5+.0012)
        box(.337,y,.082,.013,span-.001,.759,hd_powder)
        rod((.343,y,.794),(.352,y,.794),.014,steel,16)
        box(.352,y,.787,.002,.003,.012,seal)
        # Two groups of two rows of thin vertical slots. Recessed black
        # surfaces are separate quads to avoid a thick grille at grazing angles.
        count=43 if deep else 29
        for bottom in (.184,.671):
            for row in (0,1):
                for j in range(count):
                    u=y+(j-.5*(count-1))*span*.765/count
                    z=bottom+row*.047
                    build([(.3447,u-.0019,z),(.3447,u+.0019,z),
                           (.3447,u+.0019,z+.038),(.3447,u-.0019,z+.038)],[(0,1,2,3)],seal)
    box(.331,0,.846,.022,width-.05,.031,hd_panel)
    box(.002,0,.878,.704,width+.034,.032,hd_cream)
    rod((.352,-half-.017,.894),(.352,half+.017,.894),.016,hd_cream,12)
    rod((-.348,-half-.017,.894),(-.348,half+.017,.894),.016,hd_cream,12)
    # The lectern has a low steel wedge. The sloping face is on the teacher's side.
    u=.033
    profile=[(-.249,.91),(.223,.91),(.141,1.084),(.09,1.084)]
    pts=[(x,u+y,h) for y in [-.242,.242] for x,h in profile]
    build(pts,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],hd_panel)
    T=base@pose(-.078,u,1.002)@Matrix.Rotation(-.475,4,'Y')
    box(0,0,0,.348,.464,.009,slate)
    box(0,0,.009,.307,.419,.004,"英才内装 · 茶色玻璃台面")
    T=base
    if deep:
        # Small recessed controls, cable gland and the loop behind the hood.
        box(-.037,.398,.911,.24,.153,.005,hd_trim)
        for i in range(3):
            for k in (-1,1):cyl(-.101+i*.059,.398+k*.031,.916,.012,.003,seal,9)
        cyl(.116,.311,.909,.021,.008,seal,12)
        for k in range(10):
            def lead(i):
                t=i/10
                return (.116+.024*sin(t*tau),.311-.061*t,.919+.101*sin(pi*t))
            rod(lead(k),lead(k+1),.0036,seal,6)


def hd_platform(width,length=10,full=True):
    """The tiled teaching area stops short of the side doorway and first row."""
    global T
    base=T
    compact=width<5.1 or length<5.2
    if compact:
        T=base@pose(.904,width*.57,0)@Matrix.Diagonal((.74,.84,.97,1))
        hd_console(1.067,False)
        T=base
        return
    height=.128
    # Actual joints are parallel to the wall, with cut tiles at the ends.
    depth=1.765
    span=min(7.2,width-2.11)
    pitch=.59
    centre=width*.5
    box(depth/2,centre,0,depth,span,height-.012,slate)
    n=ceil(span/pitch/2)
    for j in range(-n,n):
        a=max(-span/2,j*pitch)
        b=min(span/2,(j+1)*pitch)
        if b-a<.005:continue
        for i in range(3):
            box((i+.5)*depth/3,centre+(a+b)/2,height-.012,depth/3-.004,b-a-.004,.012,"陶瓷天线罩")
    box(depth-.004,centre,.006,.011,span,.107,hd_panel)
    box(depth-.008,centre,.114,.023,span,.014,hd_trim)
    for sign in (-1,1):
        box(depth*.5,centre+sign*(span*.5-.002),.006,depth,.007,.104,hd_panel)
    T=base@pose(1.214,centre,height)
    hd_console(1.536 if full else 1.29,full)
    T=base


def hd_class_devices(width, mirrored):
    """Analogue clock, camera bracket, vertical conduit and distribution panel."""
    global T
    base=T
    sign=-1 if mirrored else 1
    y=width/2+sign*2.896
    z=2.786
    box(.022,y,z-.149,.042,.299,.298,metal)
    box(.045,y,z-.143,.013,.286,.286,hd_cream)
    # Minute marks, long/short hands and printed Arabic numerals.
    for i in range(60):
        a=tau*i/60
        r=.133
        rod((.054,y+sign*r*sin(a),z+r*cos(a)),
            (.054,y+sign*(r-(.011 if i%5==0 else .005))*sin(a),z+(r-(.011 if i%5==0 else .005))*cos(a)),
            .00115 if i%5==0 else .00055,dark,5)
    for r,a in [(.111,-pi/2),(.077,-pi/24)]:
        rod((.06,y,z),(.06,y+sign*r*sin(a),z+r*cos(a)),.0042,seal,8)
    rod((.052,y,z),(.063,y,z),.0067,steel,12)
    for hour in range(1,13):
        a=tau*hour/12
        yy=y+sign*.104*sin(a)
        zz=z+.104*cos(a)
        # Mesh digits use a single cached outline per number.
        for pts,loops in hd_clock_numbers(hour):
            build([(.054,yy+sign*u,zz+v) for u,v in pts],
                  [f[::-1] if mirrored else f for f in loops],seal)
    y=width/2+sign*3.709
    box(.012,y,2.41,.024,.081,.197,hd_cream)
    box(.009,y,2.607,.018,.019,.906,hd_panel)
    rod((.022,y,2.512),(.313,y,2.664),.026,hd_cream,10)
    cyl(.313,y,2.568,.033,.1,hd_cream,14)
    for a,b,r,s9 in [(2.631,2.565,.047,.105),(2.565,2.491,.105,.109),
                      (2.49,2.474,.108,.106),(2.473,2.401,.091,.088),(2.401,2.351,.088,.041)]:
        rod((.313,y,a),(.313,y,b),r,hd_cream if a!=2.49 else slate,20,s9)
    rod((.377,y,2.413),(.408,y,2.398),.032,slate,18)
    rod((.401,y,2.4),(.412,y,2.395),.022,seal,16)
    # Slightly inset enclosure on the wall by the door.
    y=width/2+sign*3.885
    box(.012,y,1.307,.024,.312,.254,hd_powder)
    box(.026,y,1.395,.006,.263,.087,slate)
    for i in range(8):
        yy=y-.11+.0315*i
        box(.031,yy,1.402,.008,.03,.067,hd_cream)
        box(.037,yy,1.423,.008,.018,.015,seal)
    T=base


def hd_clock_numbers(hour, cache={}):
    if hour not in cache:
        cu=bpy.data.curves.new("厚德教室钟面数字","FONT")
        cu.body=str(hour)
        cu.resolution_u=3
        ob=bpy.data.objects.new(cu.name,cu)
        collection.objects.link(ob)
        bpy.context.view_layer.update()
        dg=bpy.context.evaluated_depsgraph_get()
        mesh=bpy.data.meshes.new_from_object(ob.evaluated_get(dg),depsgraph=dg)
        xy=np.array([v.co[:2] for v in mesh.vertices])
        xy=(xy-(xy.min(0)+xy.max(0))*.5)*.032/np.ptp(xy[:,1])
        cache[hour]=[(xy.tolist(),[tuple(f.vertices) for f in mesh.polygons])]
        bpy.data.objects.remove(ob,do_unlink=True)
        bpy.data.curves.remove(cu)
        bpy.data.meshes.remove(mesh)
    return cache[hour]
