"""World-space worn road surface. All measurements below use metres.

Both the lane and the square use the same scan, including its height and
roughness. Changing an object's origin or joining two meshes leaves the grain
in place. Only previously designated asphalt slots are touched.
"""


def asphalt_group():
    tree = bpy.data.node_groups.new("校道 · 旧沥青与碎石骨料", "ShaderNodeTree")
    for kind, label in [("Color","干燥底色"),("Float","粗糙度"),("Vector","法线")]:
        tree.interface.new_socket(name=label, in_out="OUTPUT", socket_type="NodeSocket"+kind)

    def add(kind, name, x, y):
        nd = tree.nodes.new("ShaderNode"+kind)
        nd.name = nd.label = name
        nd.location = x,y
        return nd

    def put(src, dst):
        if isinstance(src,(float,int,tuple)):
            dst.default_value = src
        else:
            tree.links.new(src,dst)

    def mix(label, op, fac, a, b, x, y):
        nd = add("MixRGB",label,x,y)
        nd.blend_type = op
        for i,src in enumerate((fac,a,b)):
            put(src,nd.inputs[i])
        return nd.outputs[0]

    def variation(label, scale, detail, x, y):
        nd = add("TexNoise",label,x,y)
        put(pos,nd.inputs["Vector"])
        put(scale,nd.inputs["Scale"])
        put(detail,nd.inputs["Detail"])
        put(0.62,nd.inputs["Roughness"])
        return nd.outputs[0]

    def window(label, src, lo, hi, a, b, x, y):
        nd = add("MapRange",label,x,y)
        nd.clamp = True
        nd.interpolation_type = "SMOOTHERSTEP"
        for i,v in enumerate((src,lo,hi,a,b)):
            put(v,nd.inputs[i])
        return nd.outputs[0]

    pos = add("NewGeometry","连续道路坐标",-2240,260).outputs["Position"]
    offset = add("TexNoise","不规则裂纹走向",-2720,1080)
    put(pos,offset.inputs["Vector"])
    put(0.41,offset.inputs["Scale"])
    put(2.0,offset.inputs["Detail"])
    warped = add("VectorMath","路面投影偏移",-2350,1030)
    warped.operation = "MULTIPLY_ADD"
    put(offset.outputs["Color"],warped.inputs[0])
    put((0.36,0.36,0),warped.inputs[1])
    put(pos,warped.inputs[2])
    scans = []
    # Two differently oriented projections break up repetition in long views.
    # Use one smooth mask for all three channels to keep the stones registered.
    for i,(size,angle,tx,ty) in enumerate(((3.18,0.37,0,0),(3.87,-0.96,0.34,0.61))):
        base = add("Mapping","实尺度投影 "+str(i+1),-1960,830-950*i)
        put(warped.outputs[0],base.inputs["Vector"])
        put((tx,ty,0),base.inputs["Location"])
        put((0,0,angle),base.inputs["Rotation"])
        put((1/size,)*3,base.inputs["Scale"])
        uv = base.outputs[0]
        if i == 1:
            # The scan has two large parallel cracks close to its edges.
            # Mirror only the intact middle strip for the unbroken surface.
            xy = add("SeparateXYZ","完整路段",-2220,-475)
            put(uv,xy.inputs[0])
            fold = add("Math","无缝折回",-2220,-680)
            fold.operation = "PINGPONG"
            put(xy.outputs["X"],fold.inputs[0])
            put(0.399,fold.inputs[1])
            shift = add("Math","避开纵裂",-2210,-905)
            shift.operation = "ADD"
            put(fold.outputs[0],shift.inputs[0])
            put(0.228,shift.inputs[1])
            intact = add("CombineXYZ","连续骨料",-1970,-695)
            put(shift.outputs[0],intact.inputs["X"])
            put(xy.outputs["Y"],intact.inputs["Y"])
            uv = intact.outputs[0]
        layer = []
        for j,(key,ext,name) in enumerate((("diff","jpg","骨料颜色"),("rough","jpg","粗糙度"),
                                            ("disp","png","颗粒高差"))):
            tex = add("TexImage",name+" "+str(i+1),-1650,980-315*j-950*i)
            tex.image = bpy.data.images[f"asphalt_02_{key}_1k.{ext}"]
            assert tex.image.colorspace_settings.name == ("sRGB" if j==0 else "Non-Color")
            put(uv,tex.inputs["Vector"])
            layer.append(tex.outputs[0])
        scans.append(layer)
    mask = variation("补面分区",0.37,3,-1950,-1080)
    weight = window("交叠过渡",mask,0.29,0.485,0.2,1,-1620,-1020)
    albedo,rough,height = [
        mix(label,"MIX",weight,a,b,-1230,y)
        for a,b,label,y in zip(*scans,("沥青底色","粗糙度拼合","高差拼合"),(780,150,-310))
    ]
    dust = variation("碾压与磨耗",0.49,4,-1250,1230)
    tone = window("旧路色差",dust,0.265,0.735,0.49,0.82,-1010,1230)
    color = mix("老化沥青","MULTIPLY",1,albedo,tone,-755,850)
    color = mix("灰色结合料","MULTIPLY",1,color,(0.85,0.92,1.015,1),-525,1180)
    # The scan resolves the coarser aggregate. The smaller pits also affect
    # roughness and normals. They do not displace the level of the carriageway.
    chips = variation("嵌入式骨料",64,2.4,-1230,-710)
    grit = variation("细砂与孔隙",245,2,-1230,-1090)
    flecks = window("骨料明暗",chips,0.337,0.666,0.38,1.55,-910,-670)
    color = mix("碎石与沥青结合料","MULTIPLY",0.82,color,flecks,-445,850)
    grain = window("孔隙阴影",grit,0.34,0.64,0.45,1.08,-900,-1090)
    color = mix("砂粒细部","MULTIPLY",0.5,color,grain,-165,850)
    rough = mix("颗粒反光","MIX",0.19,rough,chips,-480,160)
    normal = None
    for j,(label,source,depth,strength) in enumerate((
            ("扫描起伏",height,0.008,0.82),("骨料浮凸",chips,0.0048,0.80),
            ("细砂浮凸",grit,0.00105,0.51))):
        nd = add("Bump",label,-615+j*260,-338-j*98)
        put(source,nd.inputs["Height"])
        put(depth,nd.inputs["Distance"])
        put(strength,nd.inputs["Strength"])
        if normal is not None:
            put(normal,nd.inputs["Normal"])
        normal = nd.outputs[0]
    out = tree.nodes.new("NodeGroupOutput")
    out.location = (285,320)
    for i,src in enumerate((color,rough,normal)):
        put(src,out.inputs[i])
    return tree


def install_asphalt(names):
    group_tree = asphalt_group()
    for name in names:
        material = M[name]
        nodes(material)
        p = N["Principled BSDF"]
        for item in list(N):
            if item.type not in {"BSDF_PRINCIPLED","OUTPUT_MATERIAL"}:
                N.remove(item)
        surface = node("Group",-610,190)
        surface.node_tree = group_tree
        surface.name = "柏油路面"
        surface.width = 215
        for i,key in enumerate(("Base Color","Roughness","Normal")):
            link(surface.outputs[i],p.inputs[key])
        material.diffuse_color = rgb("474647")
        p.inputs["Specular IOR Level"].default_value = 0.35
        p.inputs["IOR"].default_value = 1.48
