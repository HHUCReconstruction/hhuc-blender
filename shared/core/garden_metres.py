"""Shared metre-based surfaces for the two gardens and the water gallery.

Bake colour, tangent normals and roughness from the same field. The masks
are in real units; stone courses and mortar are still physical geometry.
"""
component("metric_image")


def garden_tile(tag,title,tint,span,rough,kind,seed,n=768):
    name = "园景实材 · "+title
    if name in M:return M[name]
    rng = np.random.default_rng(seed)
    def axis(count):
        t = np.arange(n,dtype="f")*(count/n)
        k = t.astype("i")
        t -= k
        return k,(k+1)%count,t*t*(3-2*t)
    def field(j,k=None):
        k = k or j
        a,b,x = axis(j)
        c,d,y = axis(k)
        base = rng.uniform(-1,1,(k,j)).astype('f')
        row = base[:,a]+(base[:,b]-base[:,a])*x
        return row[c]+(row[d]-row[c])*y[:,None]
    def chips(scale):
        # Angular chips in a cement matrix, with a gap at their boundaries.
        k = int(span/scale)
        g = np.arange(n,dtype='f')*(k/n)
        j = np.floor(g).astype('i')
        f = g-j
        data = rng.random((k,k,3),dtype='f')
        best = np.full((n,n),4,dtype='f')
        second = best.copy()
        pigment = np.zeros_like(best)
        for u in (-1,0,1):
            for v in (-1,0,1):
                pts = data[(j[:,None]+v)%k,(j+u)%k]
                score = (f[None,:]-u-.09-.82*pts[:,:,0])**2+(f[:,None]-v-.09-.82*pts[:,:,1])**2
                second = np.minimum(second,np.maximum(best,score))
                pigment = np.where(score<best,pts[:,:,2],pigment)
                best = np.minimum(best,score)
        return pigment,np.clip((np.sqrt(second)-np.sqrt(best)-.063)*10,0,1)
    grain = rng.normal(size=(n,n)).astype('f')
    wash = .6*field(4)+.35*field(11)+.15*field(27)
    fleck = field(n//3)
    grit = field(n//6)+.47*fleck
    pit = np.clip((-.54-grit)*3.44,0,1)
    h = .000083*grain+.000193*grit-.000224*pit
    tone = 13*wash+6*grain+11*grit-17*pit
    spec = rough+.085*wash+.028*grain+.081*pit
    if kind in ('granite','granolithic','stone'):
        mineral,edge = chips(.0087 if kind=='granolithic' else .0053)
        light = (mineral-.41)*edge
        tone += (83 if kind=='granolithic' else 55)*light
        spec -= .103*light+.044*edge
        h += edge*.00024+light*.00017
        if tag=="terrazzo":
            # Recessed charcoal grout around light 9 mm chips. Mud and wear
            # collect in the binder and do not cover the polished aggregate.
            tone += (edge-.76)*48+wash*18+(mineral-.55)*edge*27
            h += .00052*edge
            spec -= .071*edge
        if kind=='stone':
            bedding = field(7,53)+.36*field(9,116)
            h += .00055*bedding
            tone += 8.7*bedding+field(47,5)*7
    elif kind in ('lime','yard'):
        run = field(29,3)+.48*field(121,5)+.21*field(284,11)
        scale = 1. if kind=='yard' else .4
        streak = np.clip((-run+.26*wash-.227)*1.63,0,1)
        tone = 11*wash+3.52*grain+5.2*grit-8*pit-scale*44*streak
        h *= .68
        h -= .00072*streak*scale
        spec += .075*streak
    elif kind=='kiln':
        fired = field(6,13)+.39*field(38,28)
        tone += 12*fired-14*pit
        h += .00022*fired-.00037*pit
    elif kind=='wood':
        fiber = field(8,155)+.47*field(13,273)+.28*field(22,405)
        tone = 9*wash+11*fiber+grain*2.2
        h = fiber*.00016+.000033*grain
        spec += fiber*.046
    elif kind=='oxide':
        edge = np.clip((field(92)+.62*wash-.73)*3,0,1)
        tone = 6*wash+3*grain-26*edge
        h = .000044*grain-.00024*edge
        spec += .12*edge
    elif kind=='canvas':
        weave = np.arange(n,dtype='f')*tau*189/n
        cloth = np.cos(weave)[:,None]*np.sin(weave)[None,:]
        h = .000032*cloth+.000011*grain
        tone = 5*wash+2*cloth+1.5*grain-4*pit
    def slope(axis):return (np.roll(h,1,axis)-np.roll(h,-1,axis))*(.5*n/span)
    normal = np.stack((slope(1),slope(0),np.ones_like(h)),axis=-1)
    normal = .5+.5*normal/np.linalg.norm(normal,axis=-1,keepdims=True)
    albedo = (np.array(tint,'f')+tone[:,:,None]+wash[:,:,None]*np.array([4,1,-4],'f'))/255
    p = mat(name,bytes(tint).hex(),rough,.44 if kind=='oxide' else 0)
    p.inputs["Specular IOR Level"].default_value = .42 if kind=='oxide' else .28
    m = M[name]
    m["HHUC_metric_span"] = span
    m["材质工艺"] = kind
    uv = node("VectorMath",-1200,10)
    uv.operation = 'SCALE'
    uv.inputs['Scale'].default_value = 1/span
    link(node("TexCoord",-1460,90).outputs["UV"],uv.inputs[0])
    for ch,values,level in (('D',albedo,580),('N',normal,-201),('R',spec,169)):
        q = node('TexImage',-964,level)
        q.label = "HHUC_"+ch
        q.image = metric_image('GW',tag,ch,values)
        link(uv.outputs[0],q.inputs[0])
        if ch=='N':
            nm = node("NormalMap",-503,-298)
            link(q.outputs[0],nm.inputs['Color'])
            link(nm.outputs[0],p.inputs["Normal"])
        elif ch=='R':
            link(q.outputs[0],p.inputs["Roughness"])
        else:
            colour = q.outputs[0]
            pos = node("NewGeometry",-1510,-412).outputs["Position"]
            haze = noise(pos,.72,-1210,-512,4)
            colour = mult(colour,ramp(haze,"a09d90","fffef9",-663,-406,.25,.72),.41)
            if kind in ('stone','lime','yard','granite'):
                z = node("SeparateXYZ",-1160,-757)
                link(pos,z.inputs[0])
                v = node('Math',-934,-788)
                v.operation = 'MULTIPLY_ADD'
                link(haze,v.inputs[0])
                v.inputs[1].default_value = .14 if kind=='stone' else .37
                link(z.outputs[2],v.inputs[2])
                wet = ramp(v.outputs[0],"585445","ffffff",-589,-814,.237 if kind=='stone' else .32,
                           .404 if kind=='stone' else .79)
                colour = mult(colour,wet,{'stone':.81,'lime':.29,'yard':.67,'granite':.19}[kind])
            link(colour,p.inputs[0])
    if kind=='canvas':
        p.inputs['Sheen Weight'].default_value = .073
        back = node("BsdfTranslucent",40,-346)
        link(colour,back.inputs[0])
        diffuse = node("MixShader",339,170)
        diffuse.inputs[0].default_value = .326
        link(p.outputs[0],diffuse.inputs[1])
        link(back.outputs[0],diffuse.inputs[2])
        link(diffuse.outputs[0],next(o for o in N if o.type=="OUTPUT_MATERIAL").inputs[0])
    return m


def garden_slots(prefixes,palette):
    for ob in s.objects:
        if ob.type!='MESH' or not ob.name.startswith(prefixes):continue
        for slot in ob.material_slots:
            original = slot.name.removeprefix("园林 · ")
            if original in palette:
                slot.material = palette[original]
