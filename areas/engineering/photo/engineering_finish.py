"""Packed metric finishes for the engineering block and its southern yard."""
component("metric_image")


def engineering_maps(key, colour, span, n, roughness, seed):
    rng = np.random.default_rng(4380 + seed)

    def field(nx, ny=None):
        ny = ny or nx
        def interpolate(data, count):
            x = np.arange(n, dtype="f") * (count/n)
            i = x.astype("i")
            f = x-i
            f = (f*f*(3-2*f)).astype("f")
            return data[:,i]*(1-f) + data[:,(i+1)%count]*f
        patch = rng.random((ny,nx),dtype="f")-.5
        return interpolate(interpolate(patch,nx).T,ny).T

    broad = field(5)*.71 + field(11)*.53 + field(26)*.35
    middle = field(63)*.63 + field(147)*.49
    grain = rng.standard_normal((n,n),dtype="f")
    aggregate = field(n//3)*.66 + field(n//6)*.43 + grain*.086
    pores = np.clip((-aggregate-.235)*8,0,1)
    rough = roughness + middle*.132 + .037*grain + .05*pores
    if key in ("cast","render","skirt","pier"):
        rain = field(123,6)*.44 + field(39,5)*.64 + field(229,27)*.27
        runoff = np.clip(-rain-.14,0,.55)
        tone = broad*14 + middle*6 + aggregate*9 + grain*2.5 - runoff*16 - pores*6
        if key=="skirt":
            tone += middle*5 + broad*5
        height = broad*.001 + middle*.00046 + aggregate*.00049 + grain*.000047
    elif key in ("drive","walk","retaining"):
        # Different scales for the laitance, worn wheel paths and aggregate.
        chalk = field(16)*.79 + middle*.32 + broad*.61
        frost = np.clip((chalk+aggregate*.23-.18)*4,0,1)
        pits = np.clip((-middle-grain*.061-.21)*6,0,1)
        tone = 36*broad + 18*middle + 22*aggregate + grain*5 + 13*frost - 12*pits - 14*pores
        height = .003*broad + .0018*middle + .0018*aggregate + grain*.00032 - .001*pits
        rough += .052*chalk - frost*.036
        if key=="retaining":
            tone += field(73,4)*28 + field(189,13)*11
    elif key in ("terrazzo","granite"):
        chips = np.clip((aggregate-.138)*13,0,1)
        tone = broad*15 + 11*middle + aggregate*24 + 29*chips - 47*pores + grain*5
        height = aggregate*.00025 + grain*.000021 + broad*.00028
        if key=="granite":
            height *= 2.5
        rough -= .057*chips
    else:
        # Rough mineral felt on the arches, shallower noise on prepainted sheet.
        tone = broad*18 + 9*middle + aggregate*11 + grain*2.9
        height = broad*.0013 + .00084*middle + .00042*aggregate + grain*.00009
        if key=="felt":
            tone*=.49
        if key in ("blue","oxide"):
            tone += field(47,8)*12
            height *= .36

    def slope(axis):
        return (np.roll(height,1,axis)-np.roll(height,-1,axis))*(.5*n/span)
    normal = np.stack((slope(1), slope(0), np.ones_like(height)),axis=-1)
    normal = .5 + .5*normal/np.linalg.norm(normal,axis=-1,keepdims=True)
    tint = np.array(colour,"f")+tone[:,:,None]
    tint += broad[:,:,None]*np.array([5,1,-4],"f")
    return {ch:metric_image("ENG",key,ch,buffer) for ch,buffer in
            (("D",tint/255),("N",normal),("R",rough))}


def engineering_finish(names, key, colour, span, n, roughness, seed, metal=0):
    maps = engineering_maps(key, colour, span, n, roughness, seed)
    for name in names:
        m = M["工训 · "+name]
        m["HHUC_metric_span"] = span
        nodes(m)
        # Retain any existing weather drivers on these materials by using
        # their original surface node and keeping its roughness input.
        p = N.get("Principled BSDF")
        p.inputs["Specular IOR Level"].default_value = .24 if not metal else .39
        p.inputs["Metallic"].default_value = metal
        m.diffuse_color = tuple((np.array(colour)/255)**2.2)+(1.,)
        uv = node("VectorMath",-1740,1430)
        uv.operation = "SCALE"
        uv.inputs["Scale"].default_value = 1/span
        link(node("TexCoord",-1940,1430).outputs["UV"],uv.inputs[0])
        for ch,y in (("D",1800),("N",1420),("R",1040)):
            q = node("TexImage",-1490,y)
            q.image = maps[ch]
            q.label = "HHUC_"+ch
            link(uv.outputs[0],q.inputs[0])
            if ch=="N":
                nm = node("NormalMap",-865,1440)
                link(q.outputs[0],nm.inputs["Color"])
                link(nm.outputs[0],p.inputs["Normal"])
            elif ch=="R":
                pin = p.inputs["Roughness"]
                if pin.is_linked:
                    # Bias the existing wet/dry curve by the local grain.
                    bias = node("Math",-935,960)
                    bias.operation = "SUBTRACT"
                    bias.inputs[1].default_value = roughness
                    link(q.outputs[0],bias.inputs[0])
                    vary = node("Math",-651,953)
                    vary.operation = "ADD"
                    vary.use_clamp=True
                    link(pin.links[0].from_socket,vary.inputs[0])
                    link(bias.outputs[0],vary.inputs[1])
                    link(vary.outputs[0],pin)
                else:
                    link(q.outputs[0],pin)
            else:
                pigment=q.outputs[0]
                if key in ("drive","walk","render","skirt","retaining","granite"):
                    pos=node("NewGeometry",-2070,2190).outputs["Position"]
                    scale = .137 if key=="drive" else .43
                    grain=noise(pos,scale,-1740,2230,5)
                    mask=ramp(grain,"cccac7" if key=="drive" else "e5e4df","ffffff",
                              -1430,2240,.275,.657)
                    pigment=mult(pigment,mask,.83,-757,1830)
                link(pigment,p.inputs["Base Color"])


def engineering_palette_review():
    window_optics(M["工训 · 中性薄玻璃"],film=((.914,.95,.964),.052,.073,0.))
    # Printed and enamel finishes are passive. The metal signs should only catch
    # light from the three porch downlights and the sky.
    for key in ("left12","right12","plan12","show12","post12","intro12","badge12",
                "bin12","medals12","drip12","drip13","work12"):
        nodes(M["工训实拍 · "+key])
        pin=N.get("Principled BSDF").inputs["Emission Strength"]
        for wire in list(pin.links):
            L.remove(wire)
        pin.default_value=0.
    # Use the same neutral optics on the existing jambs without retinting any other building.
    for o in s.objects:
        if o.type=="MESH" and o.users_collection[0].name.startswith(("140 |","141 |")):
            for slot in o.material_slots:
                if slot.material and slot.material.name=="门厅 · 无色夹胶":
                    slot.material=M["工训 · 中性薄玻璃"]
    engineering_finish(["象牙抹灰"],"render",(225,219,207),6.27,1024,.845,13)
    engineering_finish(["青灰墙裙"],"skirt",(141,147,152),3.61,768,.781,17)
    engineering_finish(["浅砂面柱"],"pier",(217,207,194),2.75,512,.727,18)
    engineering_finish(["门厅水磨石"],"terrazzo",(182,175,164),1.08,1024,.453,19)
    engineering_finish(["灰麻石踏步"],"granite",(169,164,156),1.41,1024,.72,23)
    engineering_finish(["旧场地%d"%i for i in range(6)],"drive",(156,150,142),14.641,2048,.822,25)
    engineering_finish(["旧混凝土"],"walk",(159,156,148),6.27,1024,.84,27)
    engineering_finish(["坡道挡墙"],"retaining",(139,138,133),4.28,768,.879,31)
    engineering_finish(["沥青防水层%d"%i for i in range(3)]+["防水涂层"],
                       "felt",(52,51,53),8.37,1024,.874,32)
    engineering_finish(["彩钢"],"blue",(37,126,175),6.12,768,.56,37,.196)
    engineering_finish(["旧板"],"oxide",(108,158,179),5.87,512,.64,41,.153)
    # The porch is shaded by two storeys. Retain the time-of-day and night falloff.
    for o in s.objects:
        if o.type!="LIGHT" or not o.name.startswith(("工训 · 外廊反射","工训门厅 · 灯盘反射","工训门厅 · 门外散射")):
            continue
        lamp=o.data
        if not lamp.animation_data:
            continue
        for c in lamp.animation_data.drivers:
            if c.data_path=="energy":
                gain=2.1 if "外廊" in o.name else 1.54
                expr=f"({c.driver.expression})*{gain}"
                if "外廊" in o.name:
                    expr=f"max(19*min(1,max(0,abs(h-12)-5)),{expr})"
                c.driver.expression=expr
                assert len(c.driver.expression)<250
    bpy.context.view_layer.update()


engineering_palette_review()
