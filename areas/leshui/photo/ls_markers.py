"""Three measured elevations. Only the letter shapes and mineral samples in
inscribed.npz are generated art. Depth, rear profiles and planting are estimates.
Coordinates of the visible outline are in the 1080 x 720 article plates.
"""
component("survey_detail")
component("garden_flora")
component("metric_image")
from pathlib import Path


def marker_surface(tag, label, scan, cut, tint, size, seed):
    # Lower half is the carved face. Upper half contains bare stone for the
    # underside, the back and the low companion boulders. No projected photos.
    h,w = cut.shape
    rng = np.random.default_rng(seed)
    def sample(a):
        y,x = np.ogrid[:h,:w]
        return stone_lookup(a, x*(a.shape[1]-1)/w, y*(a.shape[0]-1)/h)
    def field(n):
        return sample(rng.normal(size=(n,2*n))).astype("f")
    scan = np.stack([sample(a) for a in scan.transpose(2,0,1)],axis=-1).astype("f")
    mineral = scan.mean(2)
    fleck = field(457)
    grain = rng.normal(size=(h,w)).astype("f")
    wash = field(6)
    v = np.arange(h,dtype="f")[:,None]/h
    toe = stone_fade((.238-v+.024*wash+.012*field(29))/.205)
    mean = np.array(dict(garden=(188,186,181),bank=(191,190,184),gold=(149,124,97))[tag],"f")
    base = (scan-scan.mean((0,1)))*dict(garden=1.08,bank=.88,gold=.84)[tag]+mean
    pits = stone_fade((-fleck-.46*grain-1.03)*1.7)
    base += (3.7*wash+4.7*grain+4.2*fleck-17*pits)[:,:,None]
    base -= toe[:,:,None]*np.array((38,34,39),'f')
    height = .000111*grain+.00020*fleck+.000008*(mineral-mineral.mean())-.00022*pits
    bare_rough = .728+.028*grain+.033*wash+.06*pits+.044*toe
    pigment = stone_fade((cut+1.2)/2.4)
    tool = stone_fade((cut+2.6)/6.7)
    # Width of the bevel and its occlusion are tied to the distance from
    # each brush edge. The broad relief itself belongs to the mesh.
    paint = np.array(tint,"f")*(.78+.22*tool+.037*fleck+.021*grain+.031*wash)[:,:,None]
    filled = base+(paint-base)*pigment[:,:,None]
    rough = bare_rough*(1-pigment)+pigment*((.405 if tag=="gold" else .57)+.04*fleck)
    def normal(z):
        dy,dx = np.gradient(z,size[1]/h,size[0]/w)
        a = np.stack((-dx,-dy,np.ones_like(dx)),axis=-1)
        return .5+.5*a/np.linalg.norm(a,axis=-1,keepdims=True)
    relief = height*(1-.67*pigment)-.0027*tool
    name = "题石 · "+label
    p = mat(name,bytes(mean.astype('uint8')).hex(),.71)
    p.inputs["Specular IOR Level"].default_value = .31
    m = M[name]
    m["HHUC_metric_span"] = 1.
    m["材质工艺"] = "随形阴刻，背部保留素石"
    coords = node("TexCoord",-1330,140).outputs["UV"]
    for ch,values,y in (("D",np.vstack((filled,base))/255,540),
                        ("R",np.vstack((rough,bare_rough)),145),
                        ("N",np.vstack((normal(relief),normal(height))),-240)):
        tex = node("TexImage",-983,y)
        tex.label = "HHUC_"+ch
        tex.image = metric_image('GW','tablet_'+tag,ch,values)
        link(coords,tex.inputs[0])
        if ch=="N":
            n = node("NormalMap",-505,-226)
            link(tex.outputs[0],n.inputs["Color"])
            link(n.outputs[0],p.inputs["Normal"])
        else:
            link(tex.outputs[0],p.inputs["Base Color" if ch=="D" else "Roughness"])
    return m


def marker_shell(name, frame, material, keys, bounds, size, cut, depth, seed, ref, title):
    left,top,right,bottom = bounds
    width,height,thick = size
    # Closed horizontal rings, with more samples across the brush strokes.
    # The edge of each ring is shared by both hemispheres.
    n,b = 436,76
    t = np.r_[np.linspace(-.103,.202,56,endpoint=False),
              np.linspace(.202,.717,184,endpoint=False),np.linspace(.717,1,54)]
    x0,x1 = stone_curve(keys,t).T
    angle = np.r_[np.linspace(-pi/2,pi/2,n,endpoint=False),
                  np.linspace(pi/2,1.5*pi,b,endpoint=False)][None,:]
    across = np.sin(angle)
    x = x0[:,None]+(x1-x0)[:,None]*(.5+.5*across)
    f = np.cos(angle)
    v = np.broadcast_to(t[:,None],x.shape)
    y = -np.sign(f)*np.maximum(0,1-np.abs(across)**3.25)**.377
    y = y*stone_fade((v+.121)/.25)**.27*np.maximum(.00001,1-np.maximum(v,0)**3.62)**.427
    u = (x-left)/(right-left)
    x = (u-.5)*width
    z = v*height
    y = thick*(y*.483+.038*np.sin(6*u+2*v)+.083*(v-.38)+.059*(v-.31)**2)
    def grit(period,channel):
        return stone_noise(x,y,z,period,seed+channel)
    edge = (.026*grit(.245,1)+.012*grit(.107,2)+.004*grit(.043,3)+.0018*grit(.014,4))
    # Vary the shoulder silhouettes, preserving a continuous, non-flat face.
    x = x+edge*(.19+.69*abs(across)**3)
    # A dressed face retains the large undulations without deep craters.
    dress = .31+.69*stone_fade((abs(across)-.56)/.37)
    y = y+edge*dress+(.013*grit(.41,7)+.0021*grit(.075,6))*(1-abs(across)**2)
    z = z+.013*grit(.196,8)+.0041*grit(.049,9)
    front = f>1e-6
    dist = stone_lookup(cut,u*cut.shape[1]-.5,v*cut.shape[0]-.5)
    bevel = stone_fade((dist+2.6)/7.)
    y += depth*bevel*front*np.where((v<.24)&(title=="乐水园"),.42,1)
    xyz = np.stack((x,y,z),axis=-1).reshape(-1,3)
    rings = np.arange(x.size).reshape(x.shape)
    a = rings[:-1]
    j = np.roll(a,-1,axis=1)
    quads = np.stack((a,j,j+n+b,a+n+b),axis=2).reshape(-1,4)
    polys = quads.tolist()+[rings[0,::-1].tolist(),rings[-1].tolist()]
    me = bpy.data.meshes.new(name)
    me.from_pydata(xyz.tolist(),[],polys)
    me.materials.append(material)
    me.polygons.foreach_set("use_smooth",np.ones(len(polys),dtype=bool))
    lay = me.uv_layers.new(name="Carved elevation")
    uv = np.column_stack((np.clip(u.ravel(),.004,.996),np.clip(v.ravel(),.006,.994)*.5))
    faces_uv = uv[quads]
    rear = (a.ravel()%(n+b))>=n
    faces_uv[rear,:,1] += .5
    # Use the uninscribed band on steep flanks. Project by depth here to
    # avoid horizontal texture streaks at the tangent of the silhouette.
    side = (abs(across[0,a.ravel()%(n+b)])>.942)
    yy = xyz[quads[side],1]/thick
    faces_uv[side,:,0] = .5+.65*yy
    faces_uv[side,:,1] = .5+uv[quads[side],1]
    caps = np.vstack((uv[rings[0,::-1]],uv[rings[-1]]))
    caps[:,1] += .5
    lay.data.foreach_set("uv",np.vstack((faces_uv.reshape(-1,2),caps)).astype('f').ravel())
    me.update()
    old = s.objects.get(name)
    if old:
        before = old.data
        assert before.users==1
        old.data = me
        bpy.data.meshes.remove(before)
        me.name = name
        obj = old
    else:
        obj = bpy.data.objects.new(name,me)
        collection.objects.link(obj)
    obj.matrix_world = frame
    obj["题字"],obj["刻深 mm"],obj["影像依据"] = title,round(1000*depth),ref
    obj["题面采样"] = int(np.count_nonzero(front & (bevel>.51)))
    assert obj["题面采样"]>1450
    return obj


def marker_companions(name,frame,m,stones,ref):
    # Rounded, low bedding stones. Each has independent bedding and tilt.
    global T
    T = frame
    for k,(x,y,z,w,d,h,angle) in enumerate(stones):
        a = np.linspace(0,tau,50,endpoint=False)
        v = np.linspace(-1.54,1.54,23)[:,None]
        r = np.cos(v)**.87*(1+.047*np.sin(3*a+k+v)+.023*np.cos(7*a-2*v+k))
        xx,yy = .5*w*r*np.cos(a),.5*d*r*np.sin(a)
        zz = z+.5*h*(np.sin(v)+.146*np.cos(a)*np.cos(v)+.049*np.sin(5*a+k)*np.cos(v))
        ids0 = np.arange(xx.size).reshape(xx.shape)
        i = ids0[:-1].ravel()
        j = np.roll(ids0[:-1],-1,axis=1).ravel()
        fs = np.stack((i,j,j+50,i+50),axis=1).tolist()+[ids0[0,::-1].tolist(),ids0[-1].tolist()]
        pts = np.stack((x+xx*cos(angle)-yy*sin(angle),y+yy*cos(angle)+xx*sin(angle),zz),axis=-1)
        coords = np.column_stack((.5+xx.ravel()*.59,.754+.29*(zz.ravel()-z)+.096*yy.ravel()))
        garden_patch([Vector(p) for p in pts.reshape(-1,3)],fs,coords,m.name)
    return garden_batch(name,ref)


# The annotated northbound view puts the stone opposite road sign 09.
# The red brick path further west is a separate opening.
garden_entry = (297.57,69.43,.178,-.32)
garden_evidence = "学海路向北实拍 09-03 和校友标注，乐水园题石在十字路口西北角，题字朝若水路。与路缘距离按照片估算"


def entry_planting():
    donor = s.objects["水园 · 乔木.099"]
    name = "乐水园 · 题石左前的小树"
    mesh = donor.data.copy()
    mesh.name = name
    tree = bpy.data.objects.new(name,mesh)
    s.objects["乐水园 · 校友题名石"].users_collection[0].objects.link(tree)
    z = [v[2] for v in donor.bound_box]
    unit = 2.14/(max(z)-min(z))
    tree.matrix_world = W @ pose(garden_entry[0]-1.30,garden_entry[1]-1.08,.175-min(z)*unit,-.43) @ Matrix.Scale(unit,4)
    tree["影像依据"] = garden_evidence


def entry_opening():
    # The east path already extends under the verge to Ruoshui Road.
    # Split just the strip over this path, preserving its other entrances.
    obj = s.objects["两侧路缘 · 入口处留空"]
    to_site = inv @ obj.matrix_world
    local = to_site.inverted()
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.transform(to_site)
    def end(v,x):
        v.co.y -= .0165*(x-v.co.x)
        v.co.x = x
    grass = [v for v in bm.verts if 67<v.co.y<72 and
             (224.39<v.co.x<224.48 or 297.38<v.co.x<297.47) and v.co.z<.18]
    # The turf slab is the only box spanning the full width of this strip.
    grass = [v for v in grass if any(e.calc_length()>70 for e in v.link_edges)]
    assert len(grass)==8
    geom = grass + sorted({e for v in grass for e in v.link_edges},key=lambda e:e.index)
    geom += sorted({f for v in grass for f in v.link_faces},key=lambda f:f.index)
    other = bmesh.ops.duplicate(bm,geom=geom)["geom"]
    def axis(y):
        return 287.02-.133*(y-67.4)
    # Only the middle kerb stone spans the centre of the walk.
    middle = [v for v in bm.verts if 286.698<v.co.x<287.671 and
              67.30<v.co.y<67.51 and any(e.calc_length()>.85 for e in v.link_edges)
              and all(e.calc_length()<1 for e in v.link_edges)]
    assert len(middle)==8, [tuple(v.co) for v in middle]
    bmesh.ops.delete(bm,geom=middle,context="VERTS")
    for v in bm.verts:
        if not 67.30<v.co.y<67.51:continue
        if 286.68<v.co.x<286.698:end(v,286.30)
        elif 287.671<v.co.x<287.69:end(v,287.76)
    for part,side in ((grass,-1),(other,1)):
        for v in part:
            if isinstance(v,bmesh.types.BMVert) and side*(v.co.x-280)<0:
                end(v,axis(v.co.y-.0165*(287-v.co.x))+side*.685)
    bm.transform(local)
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    # Keep the blue lamp and both clipped shrubs, moving them clear of
    # the existing paving. These offsets are estimates, not surveyed points.
    lamp = s.objects["校道 · 路灯曲臂、双灯头和竖幅"]
    xf = inv @ lamp.matrix_world
    offset = xf.to_3x3().inverted() @ Vector((3.46,-.0165*3.46,0))
    for v in lamp.data.vertices:
        x,y,z = xf @ v.co
        if abs(x-286.951)<.39 and 65.65<y<68.78:
            v.co += offset
    lamp.data.update()
    for idx,x,y in ((71,284.93,70.65),(72,284.85,71.81)):
        bush = s.objects[f"若水路 · 林带边缘.{idx:03}"]
        at = inv @ bush.matrix_world.translation
        bush.matrix_world.translation = W @ Vector((x,y,at.z-.058))


def entry_grass(pt,scale):
    x,y,z = pt.co
    if 67.35<y<70.31 and abs(x-(287.02-.133*(y-67.4)))<.91:
        # Relocate tufts at the opening without changing the instance pools.
        pt.co.x = 287.02-.133*(y-67.4)+(.96+.15*sin(34*x+5*y))*(1 if x>286.8 else -1)
        scale.vector *= .54
        return
    cx,cy,_,a = garden_entry
    along = (x-cx)*cos(a)+(y-cy)*sin(a)
    across = (y-cy)*cos(a)-(x-cx)*sin(a)
    if abs(along)<1.34 and -1.39<across<.38:
        scale.vector *= .30


def marker_sites():
    global T,collection
    folder = Path(__file__).parent
    with np.load(folder/"inscribed.npz") as art:
        for i,(tag,label,title,name,base,anchor,bounds,size,keys,tint,depth,ref) in enumerate((
            ("garden","褶曲石英与朱砂","乐水园","乐水园 · 校友题名石","乐水园 · 树荫红砖路及圆心拼花节点",
             garden_entry,(42,118,1002,679),(2.51,1.47,1.34),
             [(-.103,93,953),(0,45,998),(.16,92,958),(.34,144,911),(.59,205,851),
              (.74,249,793),(.86,311,694),(.954,388,606),(.984,482,572),(1,516,534)],
             (215,58,40),.010,garden_evidence),
            ("bank","浅麻石与青绿填漆","岸芷汀兰","海苑 · 岸芷汀兰","海苑 · 滨水红砖道和花田外圈浅石路",
             (334.55,114.65,.119,.29),(336,197,1012,590),(1.54,.893,.88),
             [(-.103,373,969),(0,341,999),(.149,336,1008),(.35,346,995),(.49,369,967),
              (.72,501,884),(.932,623,822),(.987,681,772),(1,715,737)],
             (93,145,115),.006,"全景 18 的正面、左侧及路口，校区新闻中心图 2。东岸红砖路扩宽处北缘，尺度与转角估计"),
            ("gold","暖褐砾石与描金","海纳百川","厚德楼 · 草坪题名石与原照金字","厚德楼 · 四层球灯花架",
             (385.21,44.278,.053,pi+.625),(194,310,875,670),(2.545,1.356,1.391),
             [(-.103,258,811),(0,219,847),(.172,195,875),(.37,239,859),(.606,332,854),
              (.722,373,822),(.81,415,710),(.921,466,616),(.981,508,566),(1,531,546)],
             (232,183,69),.008,"厚德楼北草坪实拍与校区新闻中心图 10。沿用原址，右下款识不清，不另拟人名"))):
            collection = s.objects[base].users_collection[0]
            frame = W @ pose(*anchor)
            cut = art[tag+"_cut"].astype("f")/6.
            material = marker_surface(tag,label,art[tag+"_stone"],cut,tint,size,1397+i)
            ob = marker_shell(name,frame,material,keys,bounds,size,cut,depth,107+i*290,ref,title)
            print("TABLET",title,ob["题面采样"],flush=True)
            if tag=="bank":
                marker_companions("海苑 · 题石两翼浅色卧石",frame,material,
                    [(-.99,.17,.032,.96,.58,.55,.12),(.86,.48,.006,.71,.47,.27,-.24),
                     (1.33,.36,-.023,.45,.38,.34,.44),(1.67,.76,-.029,.39,.32,.26,-.6),
                     (-1.77,-6.31,.025,.71,.49,.37,-.39),(-1.34,-6.38,.027,.64,.45,.34,.09)],ref)
            if tag=="gold":
                for j in range(3):
                    rock = s.objects["厚德 · 散石"+(f".{j:03}" if j else "")]
                    me = rock.data
                    me.materials[0] = material
                    uv = me.uv_layers.active or me.uv_layers.new(name="Bedding")
                    for loop in me.loops:
                        p = me.vertices[loop.vertex_index].co
                        uv.data[loop.index].uv = (.5+.64*p.x,.659+.40*p.z+.28*p.y)
                    me.polygons.foreach_set("use_smooth",np.ones(len(me.polygons),dtype=bool))
                    rock["影像依据"] = ref
            marker_ground(tag,frame,size,ref)
    T = W
    water = s.objects["海苑 · 狭长河塘"]
    water.data.materials[0] = M["池岸 · 风掠暗水 2"]
    uv = water.data.uv_layers.active or water.data.uv_layers.new(name="Water metres")
    for loop in water.data.loops:
        p = inv @ (water.matrix_world @ water.data.vertices[loop.vertex_index].co)
        uv.data[loop.index].uv = (p.x-330,p.y-111)
    # The old photograph was only used on the replaced low-poly stone.
    old = bpy.data.materials.get("厚德 · 石面实拍")
    if old and old.users==0:
        images = [n.image for n in old.node_tree.nodes if n.type=="TEX_IMAGE" and n.image]
        bpy.data.materials.remove(old)
        for im in images:
            if not im.users:bpy.data.images.remove(im)
    marker_landing()
    entry_opening()
    entry_planting()
    marker_planting()
    marker_beds()
    T = W


def marker_ground(tag,frame,size,ref):
    global T
    T = frame
    rng = Random({"garden":317,"bank":614,"gold":991}[tag])
    r = rng.uniform
    w,h,d = size
    # Small glints at the shoulder of each grass blade and irregular areas
    # of exposed soil break up the straight intersection at turf height.
    for k in range(8490):
        x = r(-w*1.14,w*1.14)
        y = r(-d*2.0,d*1.26)
        # Fade the density into the existing turf, without a rectangular edge.
        edge = hypot(x/(w*.97),(y+.31*d)/(d*1.41))
        if edge>r(.68,1.19)+.06*sin(8*x+4*y):continue
        if tag=="gold" and -(1.24+x*.13)>y and x<-.65:continue
        if tag=="bank" and y<-1.36:continue
        if (x/(w*.41))**2+(y/(d*.41))**2<1:continue
        if tag=="garden":
            # Keep the roots between the kerb, the path and the drop to the garden lawn.
            gx,gy,_ = inv @ (frame @ Vector((x,y,0)))
            edge_y = 69.527-(gx-159)*.0165
            if gx>garden_entry[0]+1.30 or not edge_y+.26<gy<edge_y+2.69:continue
        if tag=="bank" and 334.55+x*cos(.29)-y*sin(.29)>336.11:continue
        z = -.009 if tag!="gold" else -.003
        for j in range(3):
            a = r(0,tau)
            radius = r(.013,.061)
            dz = r(.029,.086)
            p = Vector((x+r(-.03,.03),y+r(-.03,.03),z))
            u = Vector((cos(a),sin(a),0))
            v = Vector((-sin(a),cos(a),0))*r(.0019,.0044)
            tip = p+u*radius+Vector((0,0,dz))
            mid = p.lerp(tip,.45)+Vector((0,0,dz*.21))-u*.14*radius
            garden_patch([p-v,p+v,mid-v*.81,mid+v*.81,tip],[(0,1,3,2),(2,3,4)],
                         [(0,0),(1,0),(0,.53),(1,.53),(.5,1)],f"若水夏草 · 草叶 {rng.randrange(8):02}")
    if tag=="bank":
        for j in range(59):
            x = r(-.77,.71)
            y = r(-.49,-.31)
            for k in range(8):
                a = r(0,tau)
                garden_leaf((x,y,r(.006,.041)),(.078*cos(a),.078*sin(a),r(.022,.098)),
                            r(.012,.029),rng.choice(("蔷薇 · 阴叶","蔷薇 · 中叶","蔷薇 · 向阳叶")),.143)
    if tag=="garden":
        for k in range(62):
            x,y,a = r(-1.68,1.32),r(-1.55,-.55),r(0,tau)
            gx,gy,_ = inv @ (frame @ Vector((x,y,0)))
            if gy<69.527-(gx-159)*.0165+.31:continue
            l = r(.042,.113)
            garden_leaf((x,y,r(.011,.026)),(l*cos(a),l*sin(a),r(-.009,.006)),
                        l*r(.23,.45),"西园 · 枯叶 "+str(rng.randrange(5)),r(.08,.28))
    garden_batch({"bank":"海苑 · 题石根际草和蔓叶","garden":"乐水园 · 题石下的草叶和落叶",
                  "gold":"厚德楼 · 海纳百川石脚细草"}[tag],ref)


def marker_landing():
    global collection,T
    collection = s.objects["海苑 · 滨水红砖道和花田外圈浅石路"].users_collection[0]
    T = W
    ref = "全景 18 侧后视野 · 铺砖扩宽接水岸，石墩、拼心、岸草；局部尺寸推定"
    rng = Random(18046)
    r = rng.uniform
    def brick(i):return "园景实材 · 乐水园烧结砖 "+str(i)
    # Remove the legacy solid round plug and the pole at the corner of
    # the apron. Neither is present on the walk between the bin and the water.
    survey_remove("海苑 · 滨水红砖道和花田外圈浅石路",W,
                  lambda m,x,y,z,w,d,h: hypot(x-336.75,y-110.91)<.05 and w>1.51)
    survey_remove("水园 · 蓝色矮柱灯、监控和折臂庭院灯",W,
                  lambda m,x,y,z,w,d,h: hypot(x-335.39,y-109.12)<.15)
    for name in ("水园 · 曲线步道 21","海苑 · 滨水红砖道和花田外圈浅石路"):
        mats = s.objects[name].data.materials
        for i,m in enumerate(mats):
            if m.name.startswith("醉花樱 · 红砖 "):
                mats[i] = M[brick(1+int(m.name[-2:])%3)]
    # Replant any grass tufts crossed by the wider apron on the bank.
    for name in ("水园 · 驳岸草叶与雕塑草坪","水园 · 小径两侧麦冬和草尖","两侧林缘 · 麦冬丛"):
        mesh = s.objects[name].data
        for pt in mesh.vertices:
            x,y,z = pt.co
            if (282<x<289 or abs(x-garden_entry[0])<2.1) and 67<y<71:
                entry_grass(pt,mesh.attributes["size13"].data[pt.index])
            if abs(y-110.95)<2.29 and 333.31<x<337.64:
                border = 333.54+2.44*(abs(y-110.95)/2.08)**3.6
                if x>border-.47:
                    pt.co.x = min(border-.55,333.02)-.09*sin(x*67+y*21)
                    pt.co.z = .163
        mesh.update()
    # Clip the ends of each brick to an inclined edge per course, rather
    # than stopping whole bricks at the curve. A narrow grey soldier edge
    # follows the same curve against the grass.
    def curb(y):
        return 333.54+2.44*(abs(y)/2.08)**3.6
    for row in range(34):
        y = (row-16.5)*.12
        lo,hi = y-.058,y+.058
        pts = [(curb(t)+u,110.95+t) for t,u in ((lo,-.086),(lo,0),(hi,0),(hi,-.086))]
        poly(pts,.097,.078,"园景实材 · 条石凿纹")
        for j in range(20):
            x = 333.17+j*.233+.1165*(row%2)
            a,b = x+.002,min(x+.231,337.28+.14*(y+1.8))
            if b-a<.016:continue
            corners = [(a,lo),(b,lo),(b,hi),(a,hi)]
            shape = []
            for (ax,ay),(bx,by) in zip(corners,corners[1:]+corners[:1]):
                da,db = ax-curb(ay)-.003,bx-curb(by)-.003
                if da>=0:shape.append((ax,110.95+ay))
                if (da<0)!=(db<0):
                    t = da/(da-db)
                    shape.append((ax+t*(bx-ax),110.95+ay+t*(by-ay)))
            if len(shape)>=3:poly(shape,.108,.064,brick(rng.randint(1,3)))
    # Only the centre of the roundel is visible in the real panorama.
    cyl(335.19,110.95,.168,.821,.018,"水园 · 风化石缝",72)
    for row in range(12):
        radius = .034+row*.066
        count = max(4,round(tau*radius/.086))
        for j in range(count):
            angle = tau*(j+.5*(row%2))/count
            cx,cy = 335.19+radius*cos(angle),110.95+radius*sin(angle)
            u,v = Vector((cos(angle),sin(angle),0)),Vector((-sin(angle),cos(angle),0))
            c = Vector((cx,cy,.185))
            ring = [c+u*cos(a)*r(.025,.032)+v*sin(a)*r(.034,.045) for a in np.arange(7)*tau/7]
            pts = ring+[c+(p-c)*.62+Vector((0,0,r(.008,.015))) for p in ring]
            build(pts,[(i,(i+1)%7,(i+1)%7+7,i+7) for i in range(7)]+[tuple(range(7,14))],
                  "园林 · 乐水园 · 河卵石 "+str(rng.choice((0,1) if row in (0,5,11) else (2,3))))
    for x,y,z in [(335.2,110.95,.19),(333.45,109.61,.113),(333.47,112.49,.117)]:
        cyl(x,y,z-.015,.145,.35,"园景实材 · 条石凿纹",23)
        cyl(x,y,z+.331,.153,.033,"园景实材 · 浅色火烧板",29)
    survey_batch("海苑 · 岸边扩宽红砖与卵石座墩",ref,.0015)
    for j in range(142):
        x,y = r(332.32,333.12),r(113.8,119.82)
        z = .144
        height = r(.44,1.14)
        tip = Vector((x+r(-.16,.1),y+r(-.14,.14),z+height))
        rod((x,y,z),tip,.004,"花廊 · 石缝草 1",5)
        for k in range(6):
            p = Vector((x,y,z)).lerp(tip,.11+.15*k)
            a = r(0,tau)
            length = r(.16,.41)
            garden_leaf(p,(length*cos(a),length*sin(a),r(-.12,.23)),r(.005,.011),
                        "花廊 · 石缝草 "+str(rng.randrange(3)),r(.135,.34))
    garden_batch("海苑 · 岸芷汀兰背后的芦叶",ref)


def marker_planting():
    global collection,T
    collection = s.objects["厚德楼 · 四层球灯花架"].users_collection[0]
    ref = "校区新闻中心图 10 · 石后红枫、左侧棕榈的间距与树高按立面推定"
    # Use independent mesh names for these survey trees. The source meshes
    # are shared by large campus-wide instance groups, left intact here.
    def tree(source,title,x,y,h,heading):
        donor = s.objects[source]
        mesh = donor.data.copy()
        mesh.name = title
        z = [v[2] for v in donor.bound_box]
        unit = h/(max(z)-min(z))
        obj = bpy.data.objects.new(title,mesh)
        collection.objects.link(obj)
        obj.matrix_world = W @ pose(x,y,.057-min(z)*unit,heading) @ Matrix.Scale(unit,4)
        obj["影像依据"] = ref
    tree("水园 · 乔木.227","厚德楼 · 题石背后红枫",386.43,42.84,2.48,.51)
    tree("乐水园 · 棕榈","厚德楼 · 草坪东角棕榈",389.47,43.24,3.58,-.83)
    collection = s.objects["海苑 · 滨水红砖道和花田外圈浅石路"].users_collection[0]
    ref = "全景 18 正、背面 · 两张有靠背石凳及南侧双投口果皮箱，间距据红砖路宽度估计"
    grey = "园景实材 · 浅色火烧板"
    for x,y,a in [(336.51,120.26,1.51),(336.25,106.37,1.83)]:
        T = W @ pose(x,y,0,a)
        box(0,0,.495,1.76,.445,.067,grey)
        for u in (-.62,.62):
            box(u,0,.113,.119,.398,.397,"园景实材 · 条石凿纹")
            box(u,.181,.526,.088,.079,.436,"园景实材 · 条石凿纹")
        box(0,.19,.679,1.762,.071,.314,grey)
    T = W @ pose(335.86,108.37,.115,1.86)
    dark="园景实材 · 冰裂花格乌铁"
    wood="园景实材 · 褐木清漆"
    for side in (-1,1):
        x = side*.244
        for k in (-1,1):
            box(x,k*.195,.048,.458,.025,.62,wood)
            box(x+k*.22,0,.045,.025,.389,.623,dark)
        box(x,0,.5,.428,.365,.024,dark)
        for k in (-1,1):
            box(x+k*.215,0,.66,.021,.407,.019,dark)
            box(x,k*.19,.66,.449,.019,.019,dark)
    box(0,0,.009,1.002,.42,.056,dark)
    box(0,0,.619,.052,.387,.306,dark)
    box(0,0,.92,1.018,.469,.042,wood)
    box(0,-.241,.916,.179,.013,.048,"乐水园 · 蓝色庭院矮灯")
    survey_batch("海苑 · 池畔靠背石凳和双格果皮箱",ref,.004)


def marker_beds():
    """Set the south rose roots in a continuous bed. The curved red path
    underneath was an earlier approximation of the pergola centre line."""
    global T,collection
    collection = s.objects["乐水园 · 花架南侧红花灌丛"].users_collection[0]
    T = W
    def edges(j):
        x = 222.43+j*3.136
        y = 100.38+2.517*sin(j*.247)
        return [(x,y-d) for d in (1.43,1.51,3.34,3.42)]
    for j in range(10):
        # Preserve the two real breaks through the seats and planting.
        if j in (4,9):continue
        a,b = edges(j),edges(j+1)
        for k in range(3):
            poly([a[k],a[k+1],b[k+1],b[k]],.039,.137 if k==1 else .157,
                 "园景实材 · 院内腐殖土" if k==1 else "园景实材 · 条石凿纹")
        if j in (0,3,5,8):
            p = a if j in (0,5) else b
            box(p[1][0],(p[1][1]+p[2][1])/2,.056,.056,1.83,.14,"园景实材 · 条石凿纹")
    survey_batch("乐水园 · 花架南缘花床与过道收口","全景 13 至 17 · 坐凳南侧种植带，宽度依红花枝条估算",.002)


marker_sites()
