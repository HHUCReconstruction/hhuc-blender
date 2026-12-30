"""B219. Seamless metric finishes for the room, independent of neighbouring offices."""
component("metric_image")


def media_surface(name, tag, span, tint, gloss, seed, n=512):
    rng = np.random.default_rng(seed)
    y,x = np.mgrid[:n,:n].astype("f")/n

    def field(nx, ny):
        a = rng.uniform(-1,1,(ny,nx)).astype("f")
        i,j = (x*nx).astype(int), (y*ny).astype(int)
        u,v = x*nx-i, y*ny-j
        u,v = u*u*(3-2*u), v*v*(3-2*v)
        return sum(a[(j+b)%ny,(i+c)%nx]*(v if b else 1-v)*(u if c else 1-u)
                   for b in (0,1) for c in (0,1))

    fine = rng.normal(0,1,(n,n)).astype("f")
    cloud = field(6,6)*.66+field(21,21)*.27+field(63,63)*.16
    rough = gloss + .031*cloud+.012*fine
    height = .000012*fine
    albedo = np.array(tint,dtype='f') + (cloud*5+fine*1.4)[...,None]
    if tag == "Maple":
        # Split rotary veneer, long fibres, satin clearcoat. Warp the large
        # figure separately so that the fine pore detail stays sharp.
        warp = field(3,7)+.27*field(5,19)
        bands = 2*np.pi*(y*29+.44*warp+.19*field(7,18))
        fibre = field(8,214)+.43*field(45,397)
        grain = np.sin(bands)*3 - (np.cos(bands)**12)*10 + fibre*12 + field(4,29)*10
        pores = np.clip((-fibre-.8)*3,0,1)
        albedo += (grain-13*pores)[...,None]*np.array([1.04,.93,.63])
        rough += .039*fibre+.052*pores
        height += .000038*fibre-.00006*pores
    elif tag == "Check":
        # 49 mm woven checks. A 1.6 mm stripe crosses the top and curved hem.
        def thread(t):
            dist = abs(5*t-np.rint(5*t))*.049
            return 1-np.clip((dist-.00067)/.0004,0,1)
        light = np.maximum(thread(x),thread(y))
        weave = np.sin(2*np.pi*x*186)*np.sin(2*np.pi*y*186)
        albedo += (light*87+weave*9+fine*2.9)[...,None]
        height = .000030*weave+.000014*light+.000006*fine
        rough += .035*weave
    elif tag == "Acoustic":
        pit = np.clip((field(182,182)+.24*fine-.65)*5,0,1)
        albedo -= (pit*69)[...,None]
        height += .00008*cloud-.00048*pit
    elif tag == "Slate":
        chalk = field(6,21)*3.4+field(22,87)*1.7+cloud*6
        albedo += chalk[...,None]
        rough += chalk*.006
    elif tag == "Ivory":
        height = .000005*fine
        albedo -= (2*cloud)[...,None]
    else:
        height += .000018*field(143,143)
    def slope(i):
        return (np.roll(height,1,i)-np.roll(height,-1,i))*n/(2*span)
    vec = np.stack((slope(1),slope(0),np.ones_like(height)),-1)
    normal = .5+.5*vec/np.linalg.norm(vec,axis=2,keepdims=True)
    bs = mat(name,bytes(tint).hex(),gloss)
    M[name]["HHUC_metric_span"] = span
    mul = node("VectorMath",-820,210)
    mul.operation = "SCALE"
    mul.inputs["Scale"].default_value = 1/span
    link(node("TexCoord",-1030,220).outputs["UV"],mul.inputs[0])
    for channel,data,level in (("D",albedo/255,560), ("N",normal,-150), ("R",rough,195)):
        tex = node("TexImage",-600,level)
        tex.label = "HHUC_"+channel
        tex.image = metric_image("B219",tag,channel,data)
        link(mul.outputs[0],tex.inputs[0])
        if channel=="N":
            nm = node("NormalMap",-330,-140)
            link(tex.outputs[0],nm.inputs["Color"])
            link(nm.outputs[0],bs.inputs["Normal"])
        else:
            link(tex.outputs[0],bs.inputs["Roughness" if channel=="R" else "Base Color"])


def media_finishes():
    media_surface(MB_WOOD,"Maple",1.23,(161,102,55),.365,2194,1024)
    media_surface(MB_CLOTH,"Check",.245,(135,138,138),.83,2195)
    media_surface(MB_STEEL,"Enamel",.46,(192,177,149),.405,2196)
    media_surface(MB_ABS,"Ivory",.29,(228,224,210),.39,2197)
    media_surface(MB_CEILING,"Acoustic",.60,(216,214,204),.84,2198)
    media_surface(MB_BOARD,"Slate",1.16,(27,63,53),.61,2199)
