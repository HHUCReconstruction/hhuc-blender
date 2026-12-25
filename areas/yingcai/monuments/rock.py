group("71 | 英才楼 · 心系河海题名石")
T = S
granite = "题名石 · 褐红色花岗岩"
gild = "题名石 · 刻槽贴金"
p = mat(granite, "544442", 0.79)
v = node("TexCoord", -1680, 15).outputs["Object"]
vector = node("VectorMath", -1440, 180)
vector.operation = "MULTIPLY"
vector.inputs[1].default_value = (6.7, 3.3, 0.75)
link(v, vector.inputs[0])
wash = noise(vector.outputs[0], 2.52, -1210, 240, 5)
sand = noise(v, 157, -1270, -33, 4)
stone = noise(v, 4.76, -1260, 591, 5)
pit = noise(v, 62, -1261, -381, 4)
tone = mult(
    ramp(stone, "3a3131", "806a5f", -943, 575, 0.21, 0.764),
    ramp(wash, "534444", "ffede1", -953, 269, 0.35, 0.66),
    0.783,
    -620,
    501,
)
tone = mult(tone, ramp(sand, "513e36", "fff3ea", -914, -99, 0.296, 0.675), 0.84, -422, 271)
light = node("MixRGB", -181, 280)
light.blend_type = "ADD"
light.inputs[0].default_value = 0.48
link(tone, light.inputs[1])
link(ramp(sand, "000000", "bfa896", -672, -198, 0.62, 0.79), light.inputs[2])
link(light.outputs[0], p.inputs[0])
bump(p, sand, 0.0029, 0.59, bump(p, pit, 0.0065, 0.51))
p = shade(gild, "c08127", "ffd574", 0.38, 37, 0.00042, 0.69)
p.inputs["Coat Weight"].default_value = 0.18


def yingcai_boulder(data):
    """Revolve the measured inscription boundary into an asymmetric boulder."""
    u, t, di, rim = (data[k] for k in ("u", "t", "dist", "ed"))
    a = 2*u-1
    # A continuous quarter ellipse at each corner. The high point is left of
    # the second character, with a much longer, lower right-hand shoulder.
    side = np.maximum(0, (np.abs(a)-.25)/.75)
    cap = np.maximum(0, (t-.44)/.56)
    x = 1.144*(a-.75*np.sign(a)*side*(1-np.sqrt(1-.49*cap**2)))
    z = -.044+1.774*(t-.56*cap*(1-np.sqrt(1-.49*side**2)))
    # Apply the lean in the rounded coordinates to avoid folding the corners.
    a, t = x/1.144, (z+.044)/1.774
    x *= 1-.067*(1-t)**4+.026*np.sin(4.1*t-.7)
    x += -.045*t*t+.018*np.sin(4.05*t+2*a)*a**2
    z += (.019-.087*(x+.48)**2-.025*x)*t**2.6
    z += .014*np.sin(6.1*x-.55)*t**4-.021*np.cos(4.3*a+1.3)*(1-t)**4
    # Low, slightly raked face. Preserve the full-precision traced outline
    # and apply the cut only after the stone's larger undulations.
    y = (-.525+.145*a**2+.109*a**4+.048*a**8+.142*t**5
         +.081*(1-t)**5-.044*np.exp(-((a-.53)/.34)**2-((t-.52)/.4)**2)+.019*a*(t-.48)+.019*np.sin(4.5*a-3.7*t)
         +.014*np.sin(3.1*a+7.4*t)-.009*np.cos(9.5*a+4.1*t))
    face = np.column_stack((x,y,z))
    rows = [face]
    border = face[rim]
    # Dense rings share all 402 vertices of the front perimeter. A broad
    # rounding at the crown and a long taper down the back replace the flat cap.
    phase = np.linspace(-.645, np.pi/2, 61)
    centre = np.array([-.038, 1.125, .711])
    for angle in phase[1:-1]:
        f = (np.sin(angle)-np.sin(phase[0]))/(1-np.sin(phase[0]))
        taper = np.cos(angle)
        bx,by,bz = border.T
        taper_x = taper*(1+.095*np.exp(-((f-.21)/.33)**2))
        taper_z = taper*(1+.061*np.exp(-((f-.18)/.27)**2))
        # Blend from the incised surface with a soft rolled lip, avoiding
        # a hard line where the returned faces meet the stone's front.
        edge = (1-f)**5
        xx = bx*(taper_x + (1-np.cos(phase[0])*(1+.095*np.exp(-(.21/.33)**2)))*edge)
        zz = .76+(bz-.76)*(taper_z + (1-np.cos(phase[0])*(1+.061*np.exp(-(.18/.27)**2)))*edge)
        xx += centre[0]*f+.061*np.sin(np.pi*f)*np.cos(3.34*bz+bx*.82)
        zz += (centre[2]-.76)*f-.028*np.sin(np.pi*f)*(bx+.35)
        yy = by+(centre[1]-by)*f
        rows.append(np.column_stack((xx,yy,zz)))
    rows.append(centre[None,:])
    pts = np.concatenate(rows)
    x,y,z = pts.T.copy()
    # Broad mineral planes, asymmetric spalls and finer chips, all in metres.
    # Three-dimensional noise is continuous through the rim and the rear seam.
    r = np.clip((y+.47)*1.65,0,1)
    weight = .31+.51*r+.18*np.clip((z-1.18)*2,0,1)
    def field(seed):
        gen = np.random.default_rng(seed)
        w = np.zeros_like(x)
        for freq,amp in ((7,.012),(16,.006),(36,.0034),(77,.0016),(138,.0008)):
            for _ in range(3):
                axis = gen.normal(size=3)
                axis *= freq/np.linalg.norm(axis)
                w += amp*np.sin(axis[0]*x+axis[1]*y+axis[2]*z+gen.uniform(0,6.28))
        return w
    pts[:,0] += weight*field(106)*np.clip(abs(x),0,1)
    pts[:,1] += (.64+.42*r)*field(378)
    pts[:,2] += weight*field(452)*np.clip(abs(z-.71),0,1)
    # Flatten the buried foot, and ease off the very top toward the right.
    pts[:,2] -= .061*np.maximum(0,1-(pts[:,2]+.10)/.49)**2
    depth = np.where(di>0,.00039+.0098*(1-np.exp(-di*.104)),0)
    pts[:len(u),1] += depth
    faces = data["faces"].tolist()
    last = rim
    size = len(rim)
    # Metric UVs on the face. Continue out from the edge on the front
    # shoulder. The unseen rear gets a separate chart at the widest girth.
    uv = np.empty((len(pts),2),dtype=np.float32)
    uv[:len(u)] = face[:,(0,2)]
    direction = np.column_stack((2*u[rim]-1,2*t[rim]-1))
    direction /= np.linalg.norm(direction,axis=1)[:,None]
    for i in range(len(rows)-2):
        cur = np.arange(size)+len(u)+i*size
        faces.extend(np.column_stack((last,np.roll(last,-1),np.roll(cur,-1),cur)).tolist())
        arc = np.linalg.norm(rows[i+1]-(border if not i else rows[i]),axis=1)
        uv[cur] = uv[last]+arc[:,None]*direction
        last = cur
    faces.extend(np.column_stack((last,np.roll(last,-1),np.full(size,len(pts)-1))).tolist())
    uv[-1] = centre[[0,2]]
    gold = np.pad(data["gold"],(0,len(faces)-len(data["gold"])))
    return pts, faces, gold, uv, depth


def set_yingcai_stone(ob, data):
    pts, faces, gold, uv, depth = yingcai_boulder(data)
    me = ob.data
    me.clear_geometry()
    me.from_pydata(pts.tolist(),[],faces)
    stone_index = me.materials.find("题名石 · 褐红色花岗岩")
    gold_index = me.materials.find("题名石 · 刻槽贴金")
    assert min(stone_index,gold_index)>=0
    me.polygons.foreach_set("material_index",np.where(gold,gold_index,stone_index).astype(np.int32))
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    assert all(e.is_manifold for e in bm.edges)
    bm.to_mesh(me)
    bm.free()
    me.polygons.foreach_set("use_smooth",np.ones(len(me.polygons),bool))
    layer = me.uv_layers.new(name="Granite metres")
    indices = np.empty(len(me.loops),np.int32)
    me.loops.foreach_get("vertex_index",indices)
    mapped = uv[indices]
    start = me.polygons[len(data["faces"])+21*len(data["ed"])].loop_start
    mapped[start:] = pts[indices[start:]][:,(0,2)]
    layer.data.foreach_set("uv",mapped.ravel())
    me.update()
    ob["外包尺寸 m"] = np.ptp(pts,axis=0).tolist()
    ob["石形"] = "据西北角照片重建偏左高点、长右肩和弧形前额。背面及埋深推定。"
    ob["最大槽深/mm"] = float(depth.max()*1000)
    ob["原笔描金面数"] = int(gold.sum())
    ob["题名石背部截面"] = 59


ob = bpy.data.objects.new("心系河海 · 原石及阴刻金字",bpy.data.meshes.new("心系河海 · 原石及阴刻金字"))
collection.objects.link(ob)
ob.matrix_world = T
for name in (granite,gild):
    ob.data.materials.append(M[name])
with np.load(D/"proof/relief.npz") as stone_data:
    set_yingcai_stone(ob,stone_data)
ob["题名"] = "心系河海"
ob["贺词"] = "贺母校办学二十周年"
ob["赠者"] = "河海大学常州校友  /  常州河海创业促进中心  赠"
ob["落款"] = "二〇〇六年十一月廿六日"
ob["提取自"] = "script.png · 原笔形与各行相对位置，未以字体替换"
T = Y
