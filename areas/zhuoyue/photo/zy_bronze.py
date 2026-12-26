"""The Confucius inscription and the four-legged bronze at the north doors."""
group("248 | 卓越楼 · 首层展览与字母坐凳")
zy_cast="卓越陈设 · 铸铜"
zy_edge="卓越陈设 · 铜脊"
zy_ink="卓越陈设 · 黑漆鼎座"
zy_leaf="卓越陈设 · 淡金题字"
zy_plinth="卓越陈设 · 红木题座"
zy_finish(zy_cast,"bronze",(122,74,53),.431,.69,.321,171)
zy_finish(zy_edge,"burnished",(152,99,70),.339,.77,.233,172)
mat(zy_ink,"201f21",.284,.06)
mat(zy_leaf,"dcb576",.345,.56)
zy_finish(zy_plinth,"plinth",(94,45,35),.343,.025,.92,173)


def zy_mask(name):
    img=bpy.data.images.load(str(Path(__file__).resolve().parent/(name+".png")),check_existing=False)
    img.colorspace_settings.name="Non-Color"
    w,h=img.size
    buf=np.empty(w*h*4,"f")
    img.pixels.foreach_get(buf)
    bpy.data.images.remove(img)
    return buf.reshape(h,w,4)[:,:,0]


def zy_script():
    """Build a shallow gilded inlay from the four-character mask, including counters."""
    field=zy_mask("zy_title")
    y,x=np.nonzero(field>.55)
    field=field[y.min()-3:y.max()+4,x.min()-3:x.max()+4]
    # Directed edges of the generated brush strokes, in glyph space.
    on=field>.5
    links={}
    for dy,dx,a,b in ((1,0,(0,0),(1,0)),(0,-1,(1,0),(1,1)),
                      (-1,0,(1,1),(0,1)),(0,1,(0,1),(0,0))):
        yy,xx=np.nonzero(on & ~np.roll(on,(dy,dx),(0,1)))
        for x,y in zip(xx.tolist(),yy.tolist()):
            links.setdefault((x+a[0],y+a[1]),[]).append((x+b[0],y+b[1]))
    cu=bpy.data.curves.new("先師孔子 · 隶书底稿","CURVE")
    cu.dimensions="2D"
    cu.fill_mode="BOTH"
    cu.extrude=.00095
    cu.resolution_u=1
    while links:
        p=next(iter(links))
        loop=[]
        while True:
            loop.append(p)
            q=links[p].pop()
            if not links[p]:del links[p]
            p=q
            if p==loop[0]:break
        if len(loop)<44:continue
        a=np.array(loop,dtype=float)
        for jump in (1,2,3,4):
            a=(np.roll(a,jump,0)+2*a+np.roll(a,-jump,0))/4
        a=(a[::4]/np.array(field.shape[::-1])-.5)*(.606,.116)
        spline=cu.splines.new("POLY")
        spline.points.add(len(a)-1)
        spline.use_cyclic_u=True
        for v,(x,y) in zip(spline.points,a):
            v.co=(x,y,0,1)
    ob=bpy.data.objects.new(cu.name,cu)
    collection.objects.link(ob)
    bpy.context.view_layer.update()
    ev=ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
    me=ev.to_mesh()
    build([(v.co.x,-.3989-v.co.z,.277+v.co.y) for v in me.vertices],
          [tuple(f.vertices) for f in me.polygons],zy_leaf)
    ev.to_mesh_clear()
    bpy.data.objects.remove(ob,do_unlink=True)
    bpy.data.curves.remove(cu)


def zy_rect_profile(steps,material):
    points=[]
    quads=[]
    for i,(z,w,d) in enumerate(steps):
        points.extend((sx*w/2,sy*d/2,z) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)))
        if i:
            for j in range(4):
                a,b=4*i+j,4*i+(j+1)%4
                quads.append((a-4,b-4,b,a))
    quads.extend([(3,2,1,0),tuple(range(len(points)-4,len(points)))])
    build(points,quads,material)


T=ZY@pose(.16,5.885,zf)
zy_rect_profile([(0,1.018,.944),(.085,1.018,.944),(.103,.994,.922),
                 (.124,.938,.862),(.163,.889,.812),(.179,.872,.796),
                 (.384,.872,.796),(.406,.907,.842),(.431,.954,.872),
                 (.514,.954,.872),(.536,.932,.855)],zy_plinth)
for z,w,d,h in ((.083,1.021,.947,.012),(.162,.899,.818,.012),(.398,.91,.849,.013),
                (.432,.967,.881,.009),(.514,.966,.881,.009)):
    box(0,0,z,w,d,h,zy_ink)
zy_script()
zy_batch("先師孔子 · 红木题座和隶书金字",0,"据卓越楼全景大字重制，仅保留先師孔子")
T=ZY@pose(-2.174,5.873,zf)
zy_datum=T
# The lacquered base stands on four short feet with a shadow gap under the rail.
for k in (-1,1):
    for j in (-1,1):
        box(.383*k,.349*j,0,.105,.091,.048,zy_ink)
zy_rect_profile([(.037,.876,.81),(.144,.876,.81),(.163,.835,.766),(.174,.765,.72),
                 (.971,.765,.72),(.998,.8,.75),(1.01,.849,.782),(1.055,.849,.782),
                 (1.077,.781,.709),(1.105,.761,.69),(1.157,.761,.69)],zy_ink)
for z,w,d in ((.144,.883,.813),(.987,.805,.749),(1.044,.855,.79),(1.149,.779,.711)):
    box(0,0,z,w,d,.012,zy_ink)
zy_batch("方鼎 · 黑漆束腰高座",.004)


def zy_seal():
    # Circular gilt border and mirrored scrolls. No speculative inscription.
    global T
    T=zy_datum@pose(0,-.36,.575)@Matrix.Rotation(pi/2,4,"X")
    cyl(0,0,-.001,.268,.004,zy_ink,96)
    for r,radius in ((.257,.005),(.247,.0025),(.210,.003),(.202,.004)):
        ring9(0,0,.004,r,radius,zy_leaf,96)
    def stroke(points,r):
        for a,b in zip(points,points[1:]):
            rod((*a,.005),(*b,.005),r,zy_leaf,7)
    for i in range(36):
        points=[]
        for u,r in ((-.5,.215),(-.5,.242),(.25,.242),(.25,.226),(-.13,.226),(-.13,.234)):
            t=tau*(i+u)/36
            points.append((r*cos(t),r*sin(t)))
        stroke(points,.0027)
    for side in (-1,1):
        for row in (-1,1):
            def scroll(t):
                radius=.047*(1-.91*t)
                return (side*(.105+radius*cos(2.9*pi*t)),row*(.065+radius*sin(2.9*pi*t)))
            stroke([scroll(t) for t in np.linspace(0,1,28)],.006)
            stroke([(side*x,row*y) for x,y in ((.152,.067),(.145,.029),(.117,.012),(.081,.018),
                     (.053,.048),(.042,.092),(.066,.123),(.092,.139),(.08,.159))],.005)
            stroke([(side*x,row*y) for x,y in ((.078,.015),(.055,.014),(.026,.036),(.012,.031))],.004)
    T=zy_datum


zy_seal()
zy_batch("方鼎 · 金色回纹圆饰",0,"依据正面圆饰和对称云纹推定，模糊字样省略")
# Four turned feet. The rings widen towards the belly.
for sx in (-1,1):
    for sy in (-1,1):
        x,y=.249*sx,.202*sy
        for h,r,top,rt in ((1.158,.037,1.177,.045),(1.177,.045,1.192,.044),
                           (1.192,.038,1.333,.053),(1.333,.053,1.373,.072),
                           (1.373,.072,1.447,.078),(1.447,.078,1.482,.066)):
            rod((x,y,h),(x,y,top),r,zy_cast,32,rt)
        for z,r in ((1.177,.043),(1.195,.04),(1.32,.052),(1.337,.054),(1.361,.066),
                    (1.379,.073),(1.425,.077),(1.44,.078)):
            ring9(x,y,z,r,.004,zy_edge,28)
        for j in range(12):
            a=tau*j/12
            rod((x+.042*cos(a),y+.042*sin(a),1.231),(x+.051*cos(a),y+.051*sin(a),1.308),.002,zy_edge,6)
# Hollow vessel with a flared lip and visible internal cavity.
zy_rect_profile([(1.436,.608,.482),(1.463,.657,.532),(1.494,.706,.58),(1.512,.71,.59)],zy_cast)
for sign in (-1,1):
    box(0,.281*sign,1.507,.71,.028,.328,zy_cast)
    box(.341*sign,0,1.507,.028,.534,.328,zy_cast)
    for z,w,d,l,m in ((1.482,.72,.606,.021,zy_edge),(1.799,.73,.613,.019,zy_edge),
                      (1.826,.782,.646,.045,zy_cast),(1.866,.774,.642,.01,zy_edge)):
        box(0,sign*(d/2-.023),z,w,.046,l,m)
        box(sign*(w/2-.023),0,z,.046,d-.092,l,m)
    for sy in (-1,1):
        for j in range(6):
            box(.358*sign,.30*sy,1.497+j*.052,.061,.062,.034,zy_edge)
        box(.354*sign,.298*sy,1.478,.032,.036,.344,zy_cast)
    # Squared loop ears bow out as they rise, leaving the aperture open.
    for sy in (-1,1):
        for x1,z1,x2,z2 in ((.297,1.874,.299,1.955),(.299,1.955,.324,2.009),(.324,2.009,.356,2.044)):
            dx,dz=x2-x1,z2-z1
            T=zy_datum@pose(sign*(x1+x2)/2,.099*sy,(z1+z2)/2)@Matrix.Rotation(sign*atan2(dx,dz),4,"Y")
            box(0,0,-hypot(dx,dz)/2-.004,.061,.049,hypot(dx,dz)+.008,zy_cast)
        T=zy_datum
        box(sign*.295,.099*sy,1.868,.083,.072,.017,zy_edge)
    box(.353*sign,0,2.024,.08,.256,.054,zy_cast)
    box(.353*sign,0,2.075,.073,.25,.009,zy_edge)
zy_batch("方鼎 · 四足双耳与折沿器身",.0026,"双耳、四足、分节足环和口沿参考大厅全景，纹饰细节近似")


def zy_cast_panels():
    global T
    sample=zy_mask("zy_bronze")
    nx,ny=187,91
    intensity=sample[np.linspace(0,len(sample)-1,ny).round().astype(int)[:,None],
                     np.linspace(0,sample.shape[1]-1,nx).round().astype(int)]
    height=np.clip((intensity-.18)*1.58,0,1)
    for i in range(4):
        w,d=(.648,.295) if i%2==0 else (.529,.355)
        T=zy_datum@pose(0,0,0,i*pi/2)
        start=len(verts)
        for j in range(ny):
            for k in range(nx):
                x,z=w*(k/(nx-1)-.5),.288*j/(ny-1)+1.507
                point=T@Vector((x,-d-.0007-.011*height[j,k],z))
                verts.append(tuple(point))
                if k*j==0:continue
                a=start+nx*j+k
                faces.append((a-nx-1,a-nx,a,a-1))
                ids.append(zy_edge if height[j,k]>.625 else zy_cast)
                uvs.extend(((x-w/(nx-1),z-.288/(ny-1)),(x,z-.288/(ny-1)),(x,z),(x-w/(nx-1),z)))
    ob=zy_batch("方鼎 · 四面铸纹浮雕",0,"依据实拍中矩形铸纹近似生成，浮雕并非原物拓本")
    ob.data.polygons.foreach_set("use_smooth",np.ones(len(ob.data.polygons),dtype=bool))
    T=ZY


zy_cast_panels()
