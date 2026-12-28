"""One packed atlas, two non-overlapping full-length elevations. The bottom
strip is neutral stone for the reverse and occluded portions of both works.
"""


def stone_bake():
    name = "西园 · 白石分区精雕"
    mat = bpy.data.materials.new(name)
    M[name] = mat
    mat.use_nodes = True
    mat["HHUC_carved"] = True
    mat.diffuse_color = (.64,.59,.53,1)
    nodes = mat.node_tree.nodes
    link = mat.node_tree.links.new
    p = next(n for n in nodes if n.type=="BSDF_PRINCIPLED")
    p.inputs["Roughness"].default_value = .74
    p.inputs["Specular IOR Level"].default_value = .263
    p.inputs["Subsurface Weight"].default_value = .013
    p.inputs["Subsurface Scale"].default_value = .002
    dim = 2048
    rng = np.random.default_rng(75141)
    noise = rng.standard_normal((dim,dim),dtype="f")
    pits = np.maximum(0,-noise-1.63)
    mineral = .014*noise-.031*pits
    height = .026*noise-.058*pits
    value = 1+mineral
    with np.load(Path(__file__).parent/"stone-forms.npz") as maps:
        for key, shift, start, stop in (("pair",0,0,1024), ("reader",975,84,1000)):
            grain = maps[key+"_grain"][:,start:stop].astype("f")/180
            facet = maps[key+"_facet"][:,start:stop].astype("f")/48
            sl = np.s_[:len(grain),shift+start:shift+stop]
            if key=="reader":
                y,x = np.ogrid[:len(grain),start:stop]
                # The separately modelled book carries the edge and curved
                # leaves. Avoid printing a second book on the shirt behind it.
                mask = stone_fade((x-402)/30)*stone_fade((692-x)/35)
                mask = mask*stone_fade((y-362)/39)*stone_fade((519-y)/30)
                keep_hands = stone_fade((y-423)/20)*stone_fade((abs(x-545)-46)/23)
                k = 1-mask*(1-keep_hands)
                grain *= k
                facet *= k
            value[sl] += np.clip(1.03*grain,-.58,.27)
            height[sl] += .41*facet+.26*grain
    # Granite on the back of the plinth has coarser tool marks than the figures.
    for scale,amp in [(2,.034),(5,.037),(16,.028),(45,.024)]:
        a = np.arange(2048,dtype="f")/scale
        g = rng.standard_normal((int(a[-1])+2,)*2,dtype="f")
        band = stone_lookup(g,a[None,:],a[:,None]).astype("f")
        value[1540:] += band[1540:]*amp*.6
        value[1540:,1100:] += band[1540:,1100:]*amp
        height[1540:] += band[1540:]*amp*1.4
        height[1540:,1100:] += band[1540:,1100:]*amp*6.1
    dy,dx = np.gradient(height)
    normal = np.stack((-dx,dy,np.ones_like(dy)),-1)
    normal /= np.linalg.norm(normal,axis=-1,keepdims=True)
    color = np.clip(value[:,:,None]*np.array([.745,.716,.679],"f"),.095,.91)
    rough = np.clip(.735-mineral*.67+noise*.028+np.maximum(0,1-value)*.18,.53,.92)

    def texture(key,values,y):
        im = bpy.data.images.new("WestCarving_"+key+".png",width=dim,height=dim,alpha=False)
        im.colorspace_settings.name = "sRGB" if key=="D" else "Non-Color"
        data = np.ones((dim,dim,4),'f')
        data[:,:,:3] = values[::-1]
        im.pixels.foreach_set(data.ravel())
        im.update()
        im.pack()
        tex = nodes.new("ShaderNodeTexImage")
        tex.location = (-990,y)
        tex.label = "Carving_"+key
        tex.image = im
        tex.extension = "EXTEND"
        return tex.outputs[0]
    link(texture("D",color,400),p.inputs["Base Color"])
    link(texture("R",rough[:,:,None],80),p.inputs["Roughness"])
    n = nodes.new("ShaderNodeNormalMap")
    n.location = (-560,-310)
    link(texture("N",.5+.5*normal,-284),n.inputs["Color"])
    link(n.outputs[0],p.inputs["Normal"])
    return mat
