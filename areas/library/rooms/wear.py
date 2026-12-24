"""Local weathering from the pre-move photographs. Does not move vertices."""
channel("d", "图书馆 · 岁月痕迹", 1.0, "0 关闭新增风化，1 为旧照参考，1.5 加重", 1.5)
control.update_tag()
wall_names = {"馆 | 白色小面砖","馆 | 釉面横砖","瓷砖 | 象牙白釉","瓷砖 | 背阴面","瓷砖 | 横贴"}
weather = {
    **{key:"wall" for key in wall_names},
    **{key:"roof" for key in ("馆 | 塔楼粗砾","馆 | 老屋面砖","馆 | 浅灰防水砖","馆 | 沥青防水卷材")},
    **{key:"paving" for key in (paving,"馆 | 广场拼方","馆 | 灰色踏面","台阶 | 火烧花岗岩",
                                "石材 | 青灰","石材 | 浅灰")},
    brass:"metal", "馆 | 旧铝压边":"metal", "馆外 | 展廊檐板":"metal",
    case_frame:"brushed", case_trim:"brushed", mail_paint:"enamel", mail_post:"metal",
    "馆 | 灰蓝凹带":"metal", "馆 | 黑铝":"metal",
    "馆内 | 磨光水磨石":"floor", oak:"wood", "馆内 | 红管椅":"wood",
}
# Make one shared shader per substrate. Connected to the existing tile colour,
# relief and wetness so the glaze, grout and foot traffic remain independent.
def finish_group(kind):
    tree = bpy.data.node_groups.new("图书馆 · 表面使用痕迹 / "+kind, "ShaderNodeTree")
    add = tree.interface.new_socket
    for direction in ("INPUT","OUTPUT"):
        add(name="底色",in_out=direction,socket_type="NodeSocketColor")
        add(name="粗糙度",in_out=direction,socket_type="NodeSocketFloat")
    add(name="岁月痕迹",in_out="INPUT",socket_type="NodeSocketFloat")
    def create(name,x,y):
        n = tree.nodes.new(name)
        n.location = (x,y)
        return n
    def put(socket,value):
        if isinstance(value,(float,int,tuple)):
            socket.default_value = value
        else:
            tree.links.new(value,socket)
    def math_node(op,a,b,x,y,clamp=False):
        n = create("ShaderNodeMath",x,y)
        n.operation = op
        n.use_clamp = clamp
        put(n.inputs[0],a)
        put(n.inputs[1],b)
        return n.outputs[0]
    def ramp01(src,lo,hi,x,y):
        n = create("ShaderNodeMapRange",x,y)
        n.clamp = True
        n.interpolation_type = "SMOOTHERSTEP"
        put(n.inputs[0],src)
        n.inputs[1].default_value, n.inputs[2].default_value = lo,hi
        return n.outputs[0]
    inp = create("NodeGroupInput",-500,630)
    out = create("NodeGroupOutput",2010,450)
    geo = create("ShaderNodeNewGeometry",-2300,60)
    pos = geo.outputs["Position"]
    def field(scales,y,detail=4):
        v = create("ShaderNodeVectorMath",-2030,y)
        v.operation = "MULTIPLY"
        put(v.inputs[0],pos)
        put(v.inputs[1],scales)
        tex = create("ShaderNodeTexNoise",-1800,y)
        put(tex.inputs["Vector"],v.outputs[0])
        tex.inputs["Scale"].default_value = 1
        tex.inputs["Detail"].default_value = detail
        tex.inputs["Roughness"].default_value = 0.62
        return tex.outputs[0]
    broad = field((0.48,0.48,0.37),250)
    grain0 = field((15,15,9),-180,3)
    layers = []
    if kind == "wall":
        sep = create("ShaderNodeSeparateXYZ",-2010,640)
        put(sep.inputs[0],pos)
        z = sep.outputs["Z"]
        # The face attribute stores the drip line above a wall panel in metres.
        eave = create("ShaderNodeAttribute",-2010,920)
        eave.attribute_name = "雨水起点"
        distance = math_node("SUBTRACT",eave.outputs["Fac"],z,-1750,850)
        reach = math_node("MULTIPLY",ramp01(broad,0.22,0.78,-1430,215),1.55,-1170,465)
        extent = math_node("ADD",reach,0.56,-950,580)
        edge = ramp01(distance,2.1,0.035,-710,830)
        put(edge.node.inputs[1],extent)
        ground = ramp01(z,1.22,0.06,-1460,560)
        streak = ramp01(field((4.7,4.7,0.24),-625),0.51,0.685,-1430,-610)
        wide = ramp01(field((1.29,1.29,0.18),-1050),0.42,0.69,-1430,-1000)
        fine = math_node("MULTIPLY",streak,edge,-980,-340)
        runoff = math_node("MULTIPLY",wide,edge,-980,-570)
        splash = math_node("MULTIPLY",ground,ramp01(broad,0.18,0.62,-1400,-45),-925,280)
        ao = create("ShaderNodeAmbientOcclusion",-1440,-1360)
        ao.samples = 4
        ao.inputs["Distance"].default_value = 0.38
        recess = math_node("SUBTRACT",1.0,ao.outputs["AO"],-1010,-925)
        layers = [(broad,"d4cfc4",0.55),(wide,"b5aca0",0.16),(fine,"746d60",0.39),
                  (runoff,"887e70",0.23),(splash,"6d6754",0.61),(recess,"645c4b",0.53)]
    elif kind in ("paving","roof"):
        patch = ramp01(broad,0.38,0.67,-1300,220)
        dirt = ramp01(grain0,0.51,0.68,-1300,-240)
        fine = ramp01(field((2.6,2.6,2.6),-700),0.46,0.70,-1300,-650)
        layers = [(patch,"64594f",0.48 if kind=="paving" else 0.68),
                  (dirt,"887c68",0.25),(fine,"867b6c",0.33)]
    elif kind == "gold":
        layers = [(1.0,"b29974",0.85),(broad,"594c38",0.48),(grain0,"988568",0.24)]
    elif kind == "metal":
        layers = [(broad,"8a806f",0.44),(grain0,"917d64",0.22)]
    elif kind == "brushed":
        streaks = field((13,13,0.68),-610,2)
        layers = [(broad,"858881",0.27),(streaks,"757573",0.16),(grain0,"92938e",0.12)]
    elif kind == "enamel":
        layers = [(broad,"998a60",0.22),(grain0,"8e7948",0.10)]
    elif kind == "wood":
        layers = [(broad,"9b8a72",0.33),(grain0,"a79984",0.16)]
    else:
        layers = [(broad,"aba18c",0.28),(grain0,"ab9987",0.13)]
    result = inp.outputs["底色"]
    for i,(mask,col,weight) in enumerate(layers):
        x = -175+i*278
        q = create("ShaderNodeMixRGB",x,460)
        q.blend_type = "MULTIPLY"
        put(q.inputs[0],math_node("MULTIPLY",mask,weight,x,100))
        put(q.inputs[1],result)
        put(q.inputs[2],rgb(col))
        result = q.outputs[0]
    strength = inp.outputs["岁月痕迹"]
    combine = create("ShaderNodeMixRGB",1610,504)
    combine.inputs[0].default_value = 1
    for ix,val in enumerate([strength,inp.outputs["底色"],result]):
        put(combine.inputs[ix],val)
    put(out.inputs["底色"],combine.outputs[0])
    amount = {"gold":0.255,"metal":0.24,"brushed":0.15,"enamel":0.16,
              "floor":0.15,"wood":0.20}.get(kind,0.25)
    variation = math_node("MULTIPLY",grain0,amount,815,-312)
    extra = math_node("MULTIPLY",variation,strength,1080,-275)
    rough = math_node("ADD",inp.outputs["粗糙度"],extra,1420,-156,True)
    put(out.inputs["粗糙度"],rough)
    return tree


finish_groups = {}
def finish_material(material,kind):
    if kind not in finish_groups:
        finish_groups[kind] = finish_group(kind)
    tree = material.node_tree
    shader = tree.nodes["Principled BSDF"]
    layer = tree.nodes.new("ShaderNodeGroup")
    layer.node_tree = finish_groups[kind]
    layer.name = "使用痕迹"
    layer.location = (-50,-700)
    layer.width = 220
    for j,label in enumerate(("Base Color","Roughness")):
        socket = shader.inputs[label]
        if socket.is_linked:
            tree.links.new(socket.links[0].from_socket,layer.inputs[j])
        else:
            layer.inputs[j].default_value = socket.default_value
        tree.links.new(layer.outputs[j],socket)
    bind(layer.inputs[2],"default_value","d","d")


def drip_lines(obj,slots):
    # Register sill undersides only on the shallow masonry panels below windows.
    # Roof runoff on longer returns starts at their own parapet.
    points = coords(obj)
    highest = float(points[:,2].max())
    h = highest
    if obj.name.startswith("五层屋顶"):
        h = 19.99
    if obj.name.startswith("后院敞廊"):
        h = 24.97
    mesh = obj.data
    heights = np.full(len(mesh.polygons),h,np.float32)
    for face in mesh.polygons:
        if face.material_index not in slots:
            continue
        v = points[list(face.vertices)]
        dz = np.ptp(v[:,2])
        top = v[:,2].max()
        span = max(np.ptp(v[:,0]),np.ptp(v[:,1]))
        if 0.6<dz<1.37 and span>1.21 and top>1.01:
            heights[face.index] = top
        elif obj.name.startswith("低窗墙") and top < 3.19:
            heights[face.index] = 3.105
    attr = mesh.attributes.new("雨水起点","FLOAT","FACE")
    attr.data.foreach_set("value",heights)


scoped = {}
for obj in s.objects:
    if obj.type!="MESH":
        continue
    part = obj.users_collection[0].name.partition(" |")[0]
    if obj.name.startswith(("校训 ","落款 ","馆名 ")):
        if not obj.name.startswith("馆名 "):
            if "inscription" not in scoped:
                aged = obj.data.materials[0].copy()
                aged.name = "图书馆 · 校训旧铜字"
                finish_material(aged,"gold")
                scoped["inscription"] = aged
            obj.data.materials[0] = scoped["inscription"]
        else:
            finish_material(obj.data.materials[0],"gold")
        obj["金属表面"] = "保留原铸字起伏，旧铜色与磨光高点可调"
        continue
    if part not in ("02","03","61","62","63","64","68","206","208","209"):
        continue
    slots = set()
    for j,material in enumerate(obj.data.materials):
        key = material.name
        if key not in weather:
            continue
        if key in wall_names:
            slots.add(j)
        # Keep shared campus materials like ivory tile and granite local here.
        if not key.startswith(("馆 |","馆外 |","馆内 |")):
            if key not in scoped:
                local = material.copy()
                local.name = "图书馆 · "+key
                finish_material(local,weather[key])
                scoped[key] = local
            obj.data.materials[j] = scoped[key]
    if slots:
        drip_lines(obj,slots)
for key,kind in weather.items():
    if key.startswith(("馆 |","馆内 |","馆外 |")):
        finish_material(M[key],kind)
control.update_tag()
