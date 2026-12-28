"""Leaf shape, wax and shallow water are shared by the two ponds."""
component("survey_detail")


def pond_finish():
    # Retain the measured outer edges, flowers, roots and gaps between rafts.
    # Do not distort flower petals when lifting the young folded pads.
    colours = []
    for i,(lo,hi) in enumerate((("213e2c","699058"),("384c2b","8e9b50"),("545f34","aaae68"),
                                ("264633","648967"),("603e26","ab7834"))):
        key = "池岸 · 蜡质睡莲叶 "+str(i+1)
        p = grain(key,lo,hi,.364,23,.000069)
        M[key]["薄片"] = "pad"
        colours.append(M[key])
        p.inputs["Coat Weight"].default_value = .094
        p.inputs["Coat Roughness"].default_value = .319
        uv = node("SeparateXYZ",-1445,-410)
        link(node("TexCoord",-1635,-461).outputs["UV"],uv.inputs[0])
        rib = node("Math",-1200,-534)
        rib.operation = "PINGPONG"
        rib.inputs[1].default_value = .03125
        link(uv.outputs[0],rib.inputs[0])
        vein = ramp(rib.outputs[0],"ffffd1","acbe9c",-863,-641,.00041,.00257)
        old = p.inputs[0].links[0].from_socket
        rim = ramp(uv.outputs[1],"ffffff","b47840",-862,-790,.92,.998)
        colour = mult(mult(old,vein,.59),rim,.59)
        link(colour,p.inputs[0])
        # A thin leaf carries a little transmitted light onto the water.
        back = node("BsdfTranslucent",48,-462)
        link(colour,back.inputs[0])
        mix = node("MixShader",415,97)
        mix.inputs[0].default_value = .147
        link(p.outputs[0],mix.inputs[1])
        link(back.outputs[0],mix.inputs[2])
        link(mix.outputs[0],next(o for o in N if o.type=="OUTPUT_MATERIAL").inputs[0])
        signal = noise(node("NewGeometry",-1450,-175).outputs["Position"],72,-872,-272,4)
        b = bump(p,vein,.00029,.43,p.inputs["Normal"].links[0].from_socket)
        bump(p,signal,.000102,.35,b)
        link(ramp(signal,"858585","bcbcbc",-647,-377,.22,.78),p.inputs["Roughness"])
    for seed,(name,water,level) in enumerate((("西园 · 双湾岛状睡莲","为学楼西 · 镜水双湾",.146),
                                               ("乐水园 · 柳岸睡莲","乐水园 · 东西相连的池塘",.139))):
        ob = s.objects[name]
        mesh = ob.data
        slots = [k for k,m in enumerate(mesh.materials) if m.get("薄片")=="pad"]
        for i in slots:
            mesh.materials[i] = colours[int(mesh.materials[i].name[-1])-1]
        indices = np.empty(len(mesh.polygons),'i')
        mesh.polygons.foreach_get("material_index",indices)
        # Each blade starts at UV (0,.002). The short flower stalks also
        # share the leaf material, but use metric coordinates.
        uv = np.empty((len(mesh.loops),2),'f')
        loops = np.empty(len(mesh.polygons),'i')
        mesh.uv_layers.active.data.foreach_get('uv',uv.ravel())
        mesh.polygons.foreach_get("loop_start",loops)
        first = np.flatnonzero(np.isin(indices,slots) & (uv[loops,0]==0) & np.isclose(uv[loops,1],.002))
        assert len(first)==ob["浮叶"],(len(first),ob["浮叶"])
        start = np.array([mesh.polygons[int(k)].vertices[0] for k in first])
        pts = np.empty((len(mesh.vertices),3),'f')
        mesh.vertices.foreach_get('co',pts.ravel())
        idx = start[:,None]+np.arange(260)
        pads = pts[idx].reshape(-1,65,4,3)
        roots = pads[:,:,0,:2].mean(axis=1)[:,None,None,:]
        rng = np.random.default_rng(1954+seed)
        def draw(a,b):return rng.uniform(a,b,(len(first),1,1))
        angle = np.linspace(0,tau,65)[None,:,None]
        phase = draw(0,tau)
        radius = np.array([0,.35,.794,1.])[None,None,:]
        wave = np.cos(angle+phase)
        young = draw(0,1)<.069
        fold = np.abs(wave)**2.4*radius**2
        xy = pads[:,:,:,:2]-roots
        scale = draw(.976,1.103)*(1+.029*np.sin(3*angle+phase))
        scale = scale*np.where(young,1-.55*fold,1-.063*fold)
        pads[:,:,:,:2] = roots+xy*scale[:,:,:,None]
        # At the feeding bird keep the tip of the bill clear of raised leaves.
        invlocal = inv @ ob.matrix_world
        centre = roots[:,0,0,:]@np.asarray(invlocal.to_3x3())[:2,:2].T+np.asarray(invlocal.translation)[:2]
        near = np.linalg.norm(centre-[-117.84,18.75],axis=1)<.19
        lift = radius**2*(draw(.0002,.0026)*(1+wave)+.0011*np.sin(6*angle+phase))
        lift += fold*np.where(young,draw(.024,.061),draw(.0002,.0024))
        lift[near] *= .14
        z = level-ob.location.z + (pads[:,:,:,2]+ob.location.z-level)*.49+lift+draw(.00016,.00048)
        pads[:,:,:,2] = np.maximum(z,level-ob.location.z+.00038)
        pts[idx] = pads.reshape(-1,260,3)
        mesh.vertices.foreach_set("co",pts.ravel())
        mesh.update()
        ob["卷叶"] = int(young.sum())
        label = "池岸 · 风掠暗水 "+str(seed+1)
        p = mat(label,"141915",.043)
        p.inputs["IOR"].default_value = 1.333
        M[label]["园池水"] = True
        pos = node("NewGeometry",-1680,225).outputs["Position"]
        wind = node("VectorMath",-1400,-41)
        wind.operation = 'MULTIPLY'
        wind.inputs[1].default_value = (2.61,.91,1)
        link(pos,wind.inputs[0])
        current = noise(wind.outputs[0],1.74,-962,-101,3)
        quiet = noise(pos,.334,-980,351,3)
        link(ramp(quiet,"101b18","28322a",-610,370,.23,.76),p.inputs[0])
        link(ramp(quiet,"2c2c2c","505050",-621,212,.19,.82),p.inputs["Roughness"])
        a = bump(p,current,.0053,.53)
        bump(p,noise(pos,23,-962,-399,2),.00043,.32,a)
        s.objects[water].data.materials[0] = M[label]


pond_finish()
