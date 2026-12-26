"""Metric material tiles shared by Cycles and the real-time export.

No photograph is baked into the albedo. All heights and tile spans are metres.
The same tangent normal map is used in both renderers (reverse green in UE).
"""
component("metric_image")


def rs_image(label, channel, values):
    return metric_image("RS", label, channel, values)


def rs_surface(title, label, span, n, kind):
    rng = np.random.default_rng(2320 + len(label))
    def noise2(k):
        t = np.arange(n, dtype="f") * (k / n)
        a = t.astype("i")
        b = (a + 1) % k
        f = t - a
        f = f*f*(3-2*f)
        g = rng.random((k, k), dtype="f") - .5
        w = g[:, a]*(1-f) + g[:, b]*f
        return w[a]*(1-f[:, None]) + w[b]*f[:, None]

    v, u = np.mgrid[:n, :n].astype("f") / n
    grain = rng.standard_normal((n, n), dtype="f")
    wide = .66*noise2(4) + .44*noise2(11) + .25*noise2(33)
    grit = .64*noise2(n//3) + .36*noise2(n//6)
    if kind == "plane":
        # Patchy pale scales over vertically furrowed brown bark.
        field = noise2(9) + .47*noise2(19) + .21*noise2(47) + grit*.18
        pale = np.clip((field-.15)*23,0.,1.)
        # Stretch noise along the trunk, retaining smooth periodic ends.
        z = v*21
        x = u*183 + wide*1.85
        table = rng.standard_normal((21,183),dtype="f")
        ix,iz = np.floor(x).astype(int),np.floor(z).astype(int)
        fx,fz = x-ix,z-iz
        grooves = sum(table[(iz+j)%21,(ix+i)%183]*(fx if i else 1-fx)*(fz if j else 1-fz)
                      for j in (0,1) for i in (0,1))
        ridges = (grooves*13+wide*31+grain*6)*(1.-.56*pale)
        base = np.array([90,77,62]) + pale[:,:,None]*np.array([66,70,64]) + ridges[:,:,None]
        height = .0016*field + .0014*pale + .00073*grooves+.00033*grit
        rough = .86+.12*grit-.06*pale
    elif kind == "stone":
        # One continuous face across the monument. Break up the ochre-grey
        # feldspar with dark mineral flecks and a subdued, uneven soil line.
        cloud = wide*.81 + noise2(17)*.31 + noise2(53)*.24
        speck = grit + grain*.081
        quartz = np.clip((speck-.25)*10,0.,1.)
        mica = np.clip((-speck-.24)*12,0.,1.)
        coarse = noise2(107)*.53 + noise2(237)*.35 + grit*.23
        pores = np.clip((-coarse-.24)*15,0.,1.)**2
        # The darker flanking stones occupy their own strip of the map.
        side = v*span > 2.34
        ground = v*span - np.where(side,2.69,.45)
        soil = np.clip((.34-ground+cloud*.22+coarse*.054)/.38,0.,1.)
        soil = soil*soil*(3-2*soil)
        field = noise2(86)
        runoff = field[(v*n*.161).astype(int),
                       ((u*n+cloud*14+coarse*3).astype(int))%n]
        shade = (cloud*34 + coarse*13 + grit*19 + grain*3.4
                 + quartz*19 - mica*26 - pores*14 - soil*22 - 13*side
                 + runoff*np.clip(1.1-ground,0,1)*14)
        base = np.array([99,83,78],"f") + shade[:,:,None]
        base += (noise2(8)+.35*cloud)[:,:,None]*np.array([7,2,-3],"f")
        height = .0025*cloud + .00057*coarse + .00025*grit - .00022*pores + .000048*grain
        rough = .805 + .11*coarse + .051*grain + soil*.046 - quartz*.084
    elif kind == "brick":
        # Pano 2: each pair turns through ninety degrees at the next square.
        x, y = u*10, v*10
        ix, iy = x.astype("i"), y.astype("i")
        rev = ((ix + iy) & 1) != 0
        across = np.where(rev, x % 1, y % 1) * 2
        along = np.where(rev, y % 1, x % 1)
        dist = np.minimum(.5-abs(along-.5), (.5-abs(across % 1-.5))*.5)*.21 + grit*.003
        joint = np.clip((dist-.0016)/.0038, 0, 1)
        tile = rng.random((10,10,2),dtype="f")[iy,ix,across.astype("i")]
        colors = np.array([[150,93,79],[135,78,68],[157,98,86],[130,116,95],[154,138,110]],'f')
        c = colors[np.searchsorted([.29,.48,.70,.89],tile)]
        base = c * joint[:,:,None] + np.array([58,49,39])*(1-joint[:,:,None])
        base *= .81
        base += (wide*40 + grit*27 + grain*7)[:,:,None]
        height = joint*.0041 + grit*.0012 + grain*.00016 + wide*.0018
        rough = .84 - joint*.11 + wide*.12 + grit*.11
    elif kind == "pebble":
        # Rounded river stones set on edge, interrupted by the pale mosaic.
        x, y = u*30, v*43
        y += .38*np.sin(u*4*tau) + .12*np.cos(v*6*tau)
        x += .15*np.sin(v*5*tau)
        cell = rng.random((43,30,5),dtype="f")
        best = np.full_like(u,9.)
        col = np.zeros_like(u)
        for j in [-1,0,1]:
            yy = np.floor(y).astype("i")+j
            xx = x+.5*(yy%2)
            for i in [-1,0,1]:
                k = np.floor(xx).astype("i")+i
                dx, dy, tilt, size, tint = cell[yy%43,k%30].transpose(2,0,1)
                a = xx-k-.5-(dx-.5)*.25
                b = y-yy-.5-(dy-.5)*.31
                r = ((a+(tilt-.5)*b*.65)**2 + (b-(tilt-.5)*a*.42)**2)/(size*.087+.179)
                col = np.where(r<best, tint, col)
                best = np.minimum(best,r)
        dome = np.sqrt(np.maximum(0,1-best))
        tone = np.where(col>.947, 143+48*col, 42+64*col)
        light = 43+(tone-43)*np.minimum(1,dome*2.8)+wide*24+grain*5
        base = light[:,:,None]*np.array([1.02,.946,.821])
        height = dome*.0052+grit*.00036
        rough = .86-.28*dome + .09*grit
    else:
        # Mineral inclusions: quartz grains, feldspar and dark biotite.
        c = {"granite":[142,137,132], "band":[72,66,64], "seat":[175,171,161]}[kind]
        speck = np.where(grit<-.205, -54, np.where(grit>.23, 32, 0))
        factor = .54 if kind=="band" else 1.
        light = factor*(wide*34 + grit*43 + grain*10 + speck)
        base = np.array(c) + light[:,:,None]
        rough = (.57 if kind=="band" else .71) + .14*wide+.15*grit+.024*grain
        height = grit*.00056 + grain*.000075 + wide*.00082
    def slope(axis):
        return (np.roll(height,1,axis)-np.roll(height,-1,axis))*(.5*n/span)
    normal = np.stack((slope(1),slope(0),np.ones_like(height)),axis=-1)
    normal = .5 + .5*normal/np.linalg.norm(normal,axis=-1,keepdims=True)
    p = mat(title,"88837b",.69)
    m = M[title]
    m["HHUC_ruoshui_span"] = span
    m.diffuse_color = tuple((np.clip(base.mean(axis=(0,1))/255,0,1)**2.2).tolist())+(1.,)
    tc = node("TexCoord",-1280,0)
    uv = node("VectorMath",-1080,0)
    uv.operation = "SCALE"
    uv.inputs["Scale"].default_value = 1/span
    link(tc.outputs["UV"],uv.inputs[0])
    for channel, data, y in [("D",base/255,410),("R",rough,40),("N",normal,-330)]:
        q = node("TexImage",-780,y)
        q.image = rs_image(label,channel,data)
        q.label = "RS_"+channel
        link(uv.outputs[0],q.inputs[0])
        if channel=="N":
            nm = node("NormalMap",-330,-290)
            link(q.outputs[0],nm.inputs["Color"])
            link(nm.outputs[0],p.inputs["Normal"])
        else:
            link(q.outputs[0],p.inputs["Base Color" if channel=="D" else "Roughness"])
    return title


rs_brick = rs_surface("若水园路 · 红灰双砖编织", "basket", 2.1, 1536, "brick")
rs_pebble = rs_surface("若水园路 · 立嵌深色河卵石", "cobble", 1.32, 1024, "pebble")
rs_gray = rs_surface("若水旱喷 · 浅灰火烧麻石", "flame", 1.24, 1024, "granite")
rs_dark = rs_surface("若水旱喷 · 暗褐石嵌带", "basalt", 1.24, 512, "band")
rs_seat = rs_surface("若水林下 · 露骨料水磨石", "seat", .81, 512, "seat")
rs_rock = rs_surface("若水题石 · 赭红粗粒岩", "rust", 3.6, 2048, "stone")
rs_plane = rs_surface("若水林下 · 斑驳树皮", "plane", 1.8, 1024, "plane")
