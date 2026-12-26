"""Ruoshui summer turf, using the P1046976 lawn and the brick-path close-ups.

The short blades below the camera and the aerial colour pattern have separate
scales. The latter uses a single survey-space map, never one per grass patch.
"""
def rs_field_map():
    rng = np.random.default_rng(6976)
    n = 2048
    def field(k):
        t = np.arange(n,dtype='f')*(k/n)
        lo = t.astype('i')
        hi = (lo+1)%k
        f = (t-lo).astype('f')
        f = f*f*(3-2*f)
        a = rng.random((k,k),dtype='f')-.5
        r = a[:,lo]*(1-f)+a[:,hi]*f
        return r[lo]*(1-f[:,None])+r[hi]*f[:,None]

    x = ((np.arange(n,dtype='f')+.5)*144/n-72)[None,:]
    y = ((np.arange(n,dtype='f')+.5)*144/n-53)[:,None]
    fine = field(575)
    medium = field(135)
    broad = field(25)+.68*field(61)
    lush = .35*broad+.26*medium+.15*fine
    # Darker islands of growth around the lawn axis are conspicuous from
    # Yingcai. Concentrations and diameters are estimated, not surveyed.
    patches = np.zeros_like(lush)
    for i in range(159):
        side = -1 if i%2 else 1
        cx = side*rng.uniform(1,22)
        cy = rng.uniform(-13,30)
        if cy<6.6 and abs(cx)<7.6:
            continue
        u,v = round((cx+72)*n/144),round((cy+53)*n/144)
        sx = slice(u-39,u+40)
        sy = slice(v-39,v+40)
        a,b = rng.uniform(.36,1.26),rng.uniform(.31,.96)
        dx = (x[:,sx]-cx+.23*medium[sy,sx])/a
        dy = (y[sy]-cy+.22*medium[sy,sx])/b
        r = np.sqrt(dx**2+dy**2)+.38*fine[sy,sx]
        mask = np.clip((1.25-r)*2.6,0,1)
        mask *= .78+.22*np.sin(r*7)
        patches[sy,sx] = np.maximum(patches[sy,sx],mask*rng.uniform(.17,.48))
    # Narrow worn strips at the stepping stones and the raised flag apron.
    sides = np.abs(x)+.08*fine
    wear = np.clip((1.09-sides)*3.5,0,1)*((y>7.35)&(y<30.94))
    apron = np.maximum(sides-7.45,np.abs(y)-6.46)
    wear += .84*np.clip(1-np.abs(apron)*2.3,0,1)
    edge = np.clip((sides-12+.28*y-3*medium)/10,0,1)
    cover = np.clip(.5+lush,.03,.98)
    tone = 1.-patches+.19*broad+.15*medium+.11*fine-.09*edge
    red = (.665-.27*cover+.20*wear)*tone
    green = (.785-.10*cover-.113*wear)*tone
    blue = (.57+.11*cover-.09*wear)*tone
    return np.stack((red,green,blue),axis=-1)


def rs_field_surface():
    # A seamless tile of overlapping fine blades and thatch. Tangent slopes
    # and roughness follow the same strokes as the diffuse colour.
    n,span = 1024,1.5
    rng = np.random.default_rng(1978)
    m = 96000
    x,y = rng.uniform(0,n,(2,m))
    turn = rng.uniform(0,tau,m)+.38*np.sin(x*.056)
    length = rng.uniform(4,23,m)
    dx,dy = np.cos(turn)*length,np.sin(turn)*length
    tone = rng.normal(.95,.175,m)
    aged = rng.random(m)<.065
    base = np.full((n,n,3),[57,75,29],dtype='f')
    height = np.zeros((n,n),dtype='f')
    for t in np.linspace(0,1,19):
        u = ((x+t*dx).astype(int))%n
        v = ((y+t*dy).astype(int))%n
        color = (tone*(.78+.36*t))[:,None]*np.where(aged[:,None],[146,126,60],[89,109,56])
        for w in (0,1):
            j = (u+w)%n
            base[v,j] = color*(1-.07*w)
            height[v,j] = tone*(.25+.75*t)-.1*w
    base += rng.normal(0,3.6,(n,n,1))
    normal = np.stack(((np.roll(height,1,1)-np.roll(height,-1,1))*.45,
                       (np.roll(height,1,0)-np.roll(height,-1,0))*.45,np.ones_like(height)),axis=-1)
    normal = .5+.5*normal/np.linalg.norm(normal,axis=-1,keepdims=True)
    title = "若水广场 · 夏草"
    p = mat(title,"49642b",.85)
    p.inputs["Specular IOR Level"].default_value = .19
    mtl = M[title]
    mtl["HHUC_ruoshui_span"] = 1/96
    uv = node("TexCoord",-1240,40).outputs["UV"]
    zoom = node("VectorMath",-960,20)
    zoom.operation = "SCALE"
    zoom.inputs["Scale"].default_value = 96
    link(uv,zoom.inputs[0])
    def tex(key,data,y):
        q = node("TexImage",-680,y)
        q.image = rs_image("turf",key,data)
        q.label = "RS_"+key
        link(uv if key=="G" else zoom.outputs[0],q.inputs[0])
        return q.outputs[0]
    pigment = tex("D",base/255,380)
    field = tex("G",rs_field_map(),740)
    link(mult(pigment,field,1.,-310,390),p.inputs[0])
    link(tex("R",.902-.074*height,10),p.inputs["Roughness"])
    nm = node("NormalMap",-280,-280)
    link(tex("N",normal,-310),nm.inputs["Color"])
    link(nm.outputs[0],p.inputs["Normal"])
    lawn = s.objects["草坪 · 交替汀步 · 环园路"]
    idx = lawn.data.materials.find("草地 | 冷季草")
    assert idx>=0
    lawn.material_slots[idx].material = mtl
    lawn.material_slots[1].material = M[rs_gray]
    rs_uv(lawn,0.)
    mesh = lawn.data
    uv = mesh.uv_layers.active.data
    for face in mesh.polygons:
        if face.material_index!=idx or face.normal.z<.8:
            continue
        for j in face.loop_indices:
            u,v = uv[j].uv
            uv[j].uv = ((u+72)/144,(v+53)/144)
    mesh.update()


def rs_shoots():
    palette = ["426124","59792f","38521e","61762f","416026","87783f","4a6929","496428"]
    for i,c in enumerate(palette):
        p = mat(f"若水夏草 · 草叶 {i:02}",c,.87)
        p.inputs["Sheen Weight"].default_value = .023
        p.inputs["Specular IOR Level"].default_value = .16
    patches = {}
    for ob in list(s.objects):
        if not ob.name.startswith(("草甸 · 修剪草","边缘草带")):
            continue
        x,y,z = P.inverted() @ ob.matrix_world.translation
        if not (-18<y<33 and abs(x)<29):
            continue
        original = ob.data
        if original not in patches:
            me = original.copy()
            patches[original] = me
            # The old three-blade clumps had broad, almost horizontal leaves.
            # Thin the blades, shorten their lean and vary the cut within each
            # patch rather than changing the height of a whole 3 m square.
            co = np.empty((len(me.vertices),3),'f')
            me.vertices.foreach_get("co",co.ravel())
            blades = co.reshape(-1,5,3)
            root = blades[:,:2,:2].mean(axis=1)
            blades[:,:,:2] = root[:,None,:]+.48*(blades[:,:,:2]-root[:,None,:])
            a,b = root.T
            gain = .83+.12*np.sin(5*a+4*b)*np.cos(7*b-2*a)+.12*np.cos(15*a+6*b)
            blades[:,:,2] *= gain[:,None]
            me.vertices.foreach_set("co",co.ravel())
            me.update()
        ob.data = patches[original]
        for slot in ob.material_slots:
            i = int(slot.name[-2:])
            slot.link = "OBJECT"
            slot.material = M[f"若水夏草 · 草叶 {i:02}"]
        taper = max(.25,min(1.,(20-abs(x))*.24,(33.-y)*.42))
        ob.scale.z = (.48+.045*sin(1.61*x+.91*y))*taper


def rs_verge(support):
    """Fill the missing centre strip without planting through stone or lamps."""
    rng = np.random.default_rng(200606)
    # Sample the exact top footprints, including the small gaps between
    # paired slabs. Keep the blades just inside the grass on each side.
    from mathutils.bvhtree import BVHTree
    lawn = s.objects["草坪 · 交替汀步 · 环园路"]
    mesh = lawn.data
    inv = P.inverted() @ lawn.matrix_world
    tops = [tuple(f.vertices) for f in mesh.polygons if f.material_index==1 and f.normal.z>.8]
    steps = BVHTree.FromPolygons([inv@v.co for v in mesh.vertices],tops)
    def tuft(x,y,factor):
        phase = rng.uniform(0,tau)
        for j in range(3):
            angle = phase+2.1*j
            a,b = cos(angle),sin(angle)
            h = rng.uniform(.017,.039)*factor
            w = rng.uniform(.0011,.0025)
            lean = rng.uniform(.004,.014)
            build([(x-w*a,y-w*b,-.003),(x+w*a,y+w*b,-.003),
                   (x+lean*b+.54*w*a,y-lean*a+.54*w*b,.64*h),
                   (x+lean*b-.54*w*a,y-lean*a-.54*w*b,.64*h),
                   (x+2.2*lean*b,y-2.2*lean*a,h)],
                  [(0,1,2,3),(3,2,4)],f"若水夏草 · 草叶 {rng.integers(8):02}")
    for x,y in rng.uniform([-.904,7.25],[.904,30.97],(32700,2)):
        if steps.find_nearest(Vector((x,y,.031)),.035)[0] is None:
            tuft(x,y,.72+.18*abs(x))
    # Varying, discontinuous tufts along the actual curved red-brick verge.
    # Use the same pavement triangles as the leaf support check.
    curb = support[2]
    for x,y in rng.uniform([-25,-14],[25,43],(164000,2)):
        pos = P @ Vector((x,y,.055))
        hit,normal,index,dist = curb.find_nearest(pos,.45)
        if hit is None or dist<.035 or rng.random()>.73-.85*dist:
            continue
        if any(tree.ray_cast(pos+Vector((0,0,.08)),Vector((0,0,-1)),.14)[0] is not None for tree in support):
            continue
        tuft(x,y,1.+.23*sin(5*x+4*y))
    # Stop short of the stone faces and of the curved brick edging.
    rocks = []
    for ob in s.objects:
        if ob.name.startswith(("若水广场 · 原笔阴刻","若水广场 · 入土配石")):
            basis = P.inverted() @ ob.matrix_world
            rocks.append(BVHTree.FromPolygons([basis@v.co for v in ob.data.vertices],
                                               [tuple(f.vertices) for f in ob.data.polygons]))
    for x,y in rng.uniform([3.39,45.22],[9.46,46.74],(24500,2)):
        start = Vector((x,y,.026))
        if any(t.ray_cast(start,Vector((0,0,-1)),.072)[0] is not None for t in rocks):
            continue
        if any(tree.ray_cast(P@Vector((x,y,.14)),Vector((0,0,-1)),.17)[0] is not None
               for tree in support):
            continue
        distance = min(t.find_nearest(start)[3] for t in rocks)
        if distance>1.06 or rng.random()>.88-.36*distance:
            continue
        tuft(x,y,.8+.42*max(0.,1.-distance*4.)+.24*sin(9.*x-3.*y)*cos(11.*y+x))
    ob = flush("若水草坪 · 汀步缝与弧形路缘草簇")
    ob["草簇数"] = len(ob.data.vertices)//15


rs_field_surface()
rs_shoots()
