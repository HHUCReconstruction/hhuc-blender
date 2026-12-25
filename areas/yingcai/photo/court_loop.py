"""Second-floor circuit around Yingcai's west court.

DJI_0273 and DJI_0347 locate the low western link and the central bridge.
Court panoramas 1–5 fix the window faces. Interior partitions beyond the
photographed approach are inferred. Dimensions below use the facade frame.
"""


def open_court_links(a):
    """Cut the crossing planes only on 2F, leaving the road below the bridge."""
    f,t=a.floors[1:3]

    def adapt(name, openings=(), core=False, backing=True, deck=False):
        ob=s.objects[name]
        xf=a.origin.inverted() @ ob.matrix_world
        inv=xf.inverted()
        mesh=ob.data
        bm=bmesh.new()
        bm.from_mesh(mesh)
        labels=[m.name for m in mesh.materials]

        def remove(parts):
            if parts:
                bmesh.ops.delete(bm,geom=parts,context='FACES')

        def cut(bounds,material=None):
            # Clip only candidates crossing a jamb, sill or lintel. Retain
            # UVs and the original geometry outside the cut on both sides.
            candidates=[q for q in bm.faces if material is None or labels[q.material_index]==material]
            for axis,lo,hi in bounds:
                n=Vector((0,0,0))
                n[axis]=1
                for value,side in ((lo,1),(hi,-1)):
                    within=[]
                    crossing=[]
                    for q in candidates:
                        ds=[side*((xf@v.co)[axis]-value) for v in q.verts]
                        if max(ds)<.00002:
                            continue
                        (within if min(ds)>=-.00002 else crossing).append(q)
                    if crossing:
                        geom=set(crossing)
                        for face in crossing:
                            geom.update(face.edges)
                            geom.update(face.verts)
                        res=bmesh.ops.bisect_plane(bm,geom=list(geom),dist=.00001,
                                                  plane_co=inv@(n*value),
                                                  plane_no=xf.to_3x3().transposed()@n)
                        within.extend(q for q in res['geom'] if isinstance(q,bmesh.types.BMFace)
                                      and q.is_valid and side*((xf@q.calc_center_median())[axis]-value)>0)
                    candidates=within
            assert candidates,(name,bounds)
            remove(candidates)

        if backing:
            remove([q for q in bm.faces if labels[q.material_index].startswith('窗内 · ')
                    and f-.02<(xf@q.calc_center_median()).z<t-.16])
        if deck:
            # The old soffit rose 36 mm through the finished floor.
            for v in bm.verts:
                pt=xf@v.co
                if abs(pt.z-(f+.036))<.001 and any(labels[q.material_index]=='檐底 | 灰泥' for q in v.link_faces):
                    pt.z=f-.044
                    v.co=inv@pt
        if core:
            cut([(2,f-.12,t-.17)],'暗部')
        for axis,lo,hi in openings:
            cut([(axis,lo,hi),(2,f-.035,f+2.81)])
        bm.normal_update()
        bm.to_mesh(mesh)
        bm.free()
        mesh.update()

    adapt('西门 · 内退式门厅与东西向板列、钢架及管墩',core=True,backing=False)
    adapt('天井门厅 · 东面右侧两层')
    adapt('西入口 · 南端面',[(0,-2.31,-.267)])
    adapt('南翼天井面 · 五层横向赭石带',[(0,-2.31,-.267)])
    adapt('南翼 · 西南退台与四排斜装集热管',core=True,backing=False)
    adapt('南翼 · 西侧转角')
    adapt('南翼 · 东山墙',[(1,-41.02,-38.40)])
    adapt('南端梯间',[(1,-41.02,-38.40)],core=True)
    adapt('南连桥 · 架空通道',core=True,deck=True)
    adapt('连廊中段',core=True)
    adapt('北连桥 · 底层架空车道、双层封闭走廊',core=True,deck=True)
    adapt('内院北侧 · 西段六层开窗与防护栅',[(0,46.21,48.74)],backing=False)


def yingcai_court_loop(a):
    global T
    T=a.origin
    open_court_links(a)
    f,t=a.floors[1:3]
    h=t-f-.19
    tile='英才 | 冷白竖条面砖 · V6'
    flashing='英才 | 斑驳卷材 · V6'
    # Complete a missing piece of the low wing. The real roof extends
    # continuously from the entrance solar panels to the south parapet.
    left,right=-6.63,-.002
    south,north=-34.104,-20.698
    a.rect(left,right,south,north,t-.158,.153,flashing)
    a.rect(left,right,south,north,.054,.409,a.trim)
    a.rect(left,-.335,south,north,.463,3.683,'暗部')
    a.rect(left,left+.214,south,north,.04,8.371,tile)
    a.rect(-.235,right,south,north,t-.015,.446,tile)
    a.rect(-.265,.027,south,north,t+.43,.048,a.dado)
    for y in (-23.21,-26.81,-30.57):
        box(-1.21,y,t,.66,.54,.27,a.dado)
        box(-1.21,y,t+.268,.72,.603,.044,a.metal)
    for z,base,head in ((.04,1.049,3.477),(f,f+.97,f+2.75)):
        top=f if z<1 else t
        a.rect(-.344,0,south,north,z,base-z,tile)
        a.rect(-.344,0,south,north,head,top-head,tile)
        for i in range(5):
            pitch=(north-south)/5
            y=south+pitch*(i+.5)
            width=pitch-.419
            for side in (-1,1):
                box(-.172,y+side*(pitch-.2095)/2,base,.344,.2095,head-base,tile)
            box(-.125,y,base-.042,.363,width+.039,.05,a.dado)
            box(-.26,y,base-.024,.32,width+.02,.045,a.paint)
            for j in range(5):
                box(-.139,y+width*(j/4-.5),base,.085,.046,head-base,a.dark)
            for zz in (base,head-.044,head-.435):
                box(-.139,y,zz,.078,width,.044,a.dark)
            for j in range(4):
                lo=y-width/2+width*j/4+.018
                hi=lo+width/4-.036
                build([(-.139,u,v) for u,v in ((lo,base+.02),(hi,base+.02),(hi,head-.024),(lo,head-.024))],
                      [(0,1,2,3)],a.clear)
            if z<1:
                for u in np.arange(y-width/2+.052,y+width/2,.103):
                    box(.029,u,base,.026,.014,head-base,a.metal)
                for v in (base+.14,base+.73,head-.18):
                    box(.031,y,v,.027,width,.022,a.metal)
    ob=flush('英才环廊 · 天井西侧两层窗带与平屋面')
    ob['依据']='DJI_0273、0347 及天井 3、5，续接西门低屋面。窗扇分格为推定。'

    def slab(x0,x1,y0,y1):
        a.rect(x0,x1,y0,y1,f-.181,.181,a.tile)
        a.rect(x0,x1,y0,y1,t-.19,.028,a.plaster)

    def pier(x,y,w,d):
        box(x,y,f,w,d,h,a.plaster)
        box(x,y,f,w+.019,d+.019,.123,a.trim)

    def window_lining(x,y0,y1,side):
        mid=(y0+y1)/2
        box(x,mid,f,.078,y1-y0,.95,a.plaster)
        box(x,mid,f+.944,.196,y1-y0,.033,a.paint)
        box(x,mid,f+2.753,.081,y1-y0,h-2.753,a.plaster)
        box(x+.04*side,mid,f,.023,y1-y0,.127,a.trim)

    def panel_run(x,y0,y1,width):
        mid=(y0+y1)/2
        z=f+2.869
        box(x,mid,z,width,y1-y0,.053,a.paint)
        for y in np.arange(y0+.139,y1,.62):
            box(x,y,z-.012,width,.014,.012,a.metal)
        for u in np.arange(x+.31,x+width/2,.62):
            for xx in (u,2*x-u):
                box(xx,mid,z-.014,.015,y1-y0,.014,a.metal)
        for y in np.arange(y0+1.069,y1-.3,2.48):
            box(x,y,z-.024,.603,.603,.024,a.metal)
            box(x,y,z-.031,.562,.562,.009,a.lid)

    # Existing 2F soffit stops at -10.60. Continue through both old gables.
    slab(-16.37,-.32,-20.697,-10.60)
    slab(-6.58,-.32,-34.10,-20.697)
    slab(-2.28,-.32,-34.52,-34.10)
    a.rect(-2.235,-.353,-38.47,-10.201,f+.0035,.0023,YCEntry.floor)
    window_lining(-.362,-34.09,-10.577,-1)
    # West passage, court windows on the left looking south.
    pier(-2.301,-24.386,.13,28.172)
    pier(-.277,-36.282,.147,4.36)
    for y in (-20.7,-34.1):
        for x in (-2.215,-.378):
            box(x,y,f,.088,.672,2.82,a.plaster)
            box(x,y,f,.102,.682,.132,a.trim)
        box(-1.30,y,f+2.721,1.919,.67,.131,a.plaster)
    for y in (-11.85,-16.92,-22.26,-27.42,-32.75,-36.88):
        box(-2.22,y,f,.055,1.111,2.407,YCEntry.raised)
        box(-2.187,y,f+.009,.034,.998,2.123,YCEntry.door)
        box(-2.187,y,f+2.166,.033,1.007,.189,a.dado)
        box(-2.162,y+.343,f+.879,.018,.058,.212,a.metal)
        rod((-2.158,y+.334,f+.957),(-2.078,y+.334,f+.957),.018,a.metal)
        rod((-2.078,y+.334,f+.957),(-2.078,y+.183,f+.957),.017,a.metal)
    panel_run(-1.296,-38.47,-10.305,1.934)
    for y in np.arange(-37.98,-10.21,.904):
        box(-1.296,y,f+.006,1.863,.004,.0007,a.dado)
    for y in (-1.57,-8.19,-14.76,-21.35,-27.9,-34.92):
        a.light('西窗廊',-1.295,y,f+2.785,.58,5.37,29,68)
    ob=flush('英才环廊 · 机电题字至南楼窗廊')
    ob['依据']='窗带及吊顶见 215 门口和天井照片。门数和南侧转角位置为推定。'

    # The west and east stair projections constrain the transverse corridor.
    # Keep the inside corner open, with generic doors on the two long walls.
    slab(-5.41,-2.28,-42.51,-34.411)
    slab(-2.28,-.32,-42.51,-34.52)
    slab(-.32,45.90,-42.51,-34.411)
    slab(.035,45.90,-49.54,-42.51)
    for y,side in ((-38.47,1),(-40.94,-1)):
        start=-.273 if side==1 else -2.30
        for i in range(6):
            end=(i+1)*7.60
            x=end-(1.58 if side==1 else 4.46)
            a.wall(start,x-.529,y,f,h)
            a.doorway(x,y,f,h,side,1.058,False)
            a.wall(x+.529,end,y,f,h)
            if i<5:
                y1,y2=(-38.40,-34.43) if side==1 else (-49.51,-41.01)
                pier(end,(y1+y2)/2,.14,y2-y1)
            start=end
        a.wall(start,45.91,y,f,h)
    pier(-2.301,-39.706,.13,2.47)
    # A short return protects the southwest corner, with the west wing
    # feeding directly into the transverse corridor, no closed end leaf.
    for x in np.arange(-1.3,45.61,.884):
        box(x,-39.705,f+.002,.005,2.27,.001,a.dado)
    for y in (-38.665,-40.745):
        box(22.263,y,f+.001,44.91,.048,.003,a.trim)
    for x in np.arange(.80,45.1,3.8):
        a.fixture(x,-39.705,t-.193)
        box(x+1.32,-39.705,t-.453,.223,2.362,.265,a.plaster)
    for x in (1.2,8.8,16.4,24.,31.6,39.2,45.49):
        a.light('南楼内廊',x,-39.71,t-.564,6.6,.55,79,104)
    for y in (-38.607,-38.679):
        rod((-.135,y,f+2.883),(45.591,y,f+2.883),.015,a.paint,10)
    for x in np.arange(.68,45.4,2.76):
        box(x,-38.632,f+2.853,.038,.224,.024,a.metal)
    ob=flush('英才环廊 · 南楼二层横廊与两侧分间')
    ob['推定']='横廊避开西南楼梯和东侧连桥尽端，房间位置与开间未测绘。'

    # North–south glazed link. The original bridge has two airborne spans;
    # through traffic at grade must remain clear under both spans.
    slab(45.90,49.065,-41.24,.28)
    for x,side in ((45.957,1),(48.991,-1)):
        window_lining(x,-38.40 if side==1 else -41.23,.014,side)
    pier(47.477,-41.168,3.159,.144)
    for side in (-1,1):
        x=47.475+side*1.334
        pier(x,3.384,.147,6.215)
        box(x,-19.191,f+.0014,.048,38.27,.003,a.trim)
    for y in (-40.96,-38.46):
        box(46.032,y,f,.987,.111,2.81,a.plaster)
        box(46.032,y,f,.987,.123,.126,a.trim)
    box(46.032,-39.71,f+2.728,.987,2.611,.126,a.plaster)
    for y in (-34.17,-25.63,-8.18,.143,6.49):
        box(47.475,y,f+2.76,3.04,.321,.467,a.plaster)
        for side in (-1,1):
            pier(47.475+side*1.43,y,.187,.297)
    for y in np.arange(-40.28,6.34,.877):
        box(47.475,y,f+.002,.005+2.44,.005,.001,a.dado)
    for y in np.arange(-39.61,6.31,3.92):
        a.fixture(47.475,y,t-.198)
    for y in (-38.11,-30.44,-22.65,-14.74,-6.95,2.81):
        a.light('连桥顶灯',47.475,y,t-.605,.66,6.76,39,88)
    ob=flush('英才环廊 · 二层南北连桥与北梯对面接入口')
    ob['依据']='DJI_0347、天井全景 1、2、5。沿原有桥体贯通，开口尺寸为推定。'
    T=a.origin
