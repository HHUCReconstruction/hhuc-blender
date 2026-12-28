"""Particle phase follows flight time. Fixed outlet, varying launch vectors, no global sway."""
def rs_flight_nodes(ob, tips, phase, cycles, fps):
    mesh = ob.data
    attr = mesh.attributes.new("jet_origin", "FLOAT_VECTOR", "POINT")
    attr.data.foreach_set("vector", tips.astype('f').ravel())
    attr = mesh.attributes.new("jet_phase", "FLOAT", "POINT")
    attr.data.foreach_set("value", phase.astype('f'))
    tree = bpy.data.node_groups.new(ob.name+" · 抛物线水滴", "GeometryNodeTree")
    tree.interface.new_socket(name="Geometry",in_out="INPUT",socket_type="NodeSocketGeometry")
    tree.interface.new_socket(name="Geometry",in_out="OUTPUT",socket_type="NodeSocketGeometry")
    def node(kind,x,y):
        a=tree.nodes.new(kind)
        a.location=(x,y)
        return a
    def connect(a,b):
        if isinstance(a,(int,float)):
            b.default_value=a
        else:
            tree.links.new(a,b)
    def op(kind,a,b,x,y,vec=False):
        q=node("ShaderNodeVectorMath" if vec else "ShaderNodeMath",x,y)
        q.operation=kind
        connect(a,q.inputs[0])
        connect(b,q.inputs[1])
        return q.outputs[0]
    def named(name,typ,y):
        a=node("GeometryNodeInputNamedAttribute",-1250,y)
        a.data_type=typ
        a.inputs["Name"].default_value=name
        return a.outputs["Attribute"]
    phi=named("jet_phase","FLOAT",380)
    origin=named("jet_origin","FLOAT_VECTOR",-200)
    clock=node("ShaderNodeValue",-1250,650).outputs[0]
    clock.driver_add("default_value").driver.expression=f"(frame-1)*{cycles/(42*fps):.12f}"
    t=op("FRACT",op("ADD",phi,clock,-990,540),0,-801,540)
    h=op("MULTIPLY",op("MULTIPLY",t,4,-620,568),op("SUBTRACT",1,t,-620,386),-446,468)
    scale=node("ShaderNodeCombineXYZ",-228,490)
    for idx,channel in enumerate((t,t,h)):
        connect(channel,scale.inputs[idx])
    relative=op("SUBTRACT",node("GeometryNodeInputPosition",-1230,16).outputs[0],origin,-785,78,True)
    offset=op("MULTIPLY",relative,scale.outputs[0],-8,319,True)
    pos=op("ADD",origin,offset,198,219,True)
    setpos=node("GeometryNodeSetPosition",424,435)
    connect(node("NodeGroupInput",170,600).outputs[0],setpos.inputs["Geometry"])
    connect(op("GREATER_THAN",phi,1.5,-798,266),setpos.inputs["Selection"])
    connect(pos,setpos.inputs["Position"])
    connect(setpos.outputs[0],node("NodeGroupOutput",700,430).inputs[0])
    ob.modifiers.new("按喷嘴独立出水","NODES").node_group=tree


def rs_prepare_flow(ob, side, basis, tips, indices, uv):
    """Rebuild the stream centrelines, then store the droplet launch envelopes on the neutral mesh."""
    rng = np.random.default_rng(8154 if side else 8155)
    n, steps, drops = (6,29,24) if side else (5,33,80)
    strands = 130  # 65 per side or 26 filaments per central head
    per = n*steps+6*drops
    pos = basis.reshape(strands,per,3)
    nozzle = tips.reshape(strands,per,3)[:,0,:]
    rings = pos[:,:n*steps].reshape(strands,steps,n,3)
    centre = rings.mean(2)
    radii = rings-centre[:,:,None,:]
    t = np.linspace(0,1,steps)[None,:,None]
    delta = (centre[:,-1]-nozzle)[:,None,:]
    delta[:,:,2] = 0
    apex = np.clip(centre[:,:,2].max(1)-nozzle[:,2],1,6)
    origin = nozzle[:,None,:]
    path = origin+t*delta
    path[:,:,2] += (4*t*(1-t))[:,:,0]*apex[:,None]
    # Resolve coherent thin cores, tapering into droplets on the descending side.
    taper = 1-(.54 if side else .68)*np.clip((t-.39)/.61,0,1)
    rings[:] = path[:,:,None,:]+radii*taper[:,:,None,:]
    beads = pos[:,n*steps:].reshape(strands,drops,6,3)
    sizes = beads-beads.mean(2,keepdims=True)
    target = origin+delta+rng.normal(size=(strands,drops,3))*(.108 if side else .27)
    target[:,:,2] = nozzle[:,None,2]+apex[:,None]*rng.uniform(.76,1.07,(strands,drops))
    beads[:] = target[:,:,None,:]+sizes*(.82 if side else .79)
    phase = np.empty((strands,per),'f')
    phase[:,:n*steps] = np.repeat(t.ravel(),n)
    phase[:,n*steps:] = np.repeat(2+rng.random((strands,drops)),6,axis=1)
    phase = phase.ravel()
    # Symmetric about 0.5, independent of the FBX importer's V convention.
    uv[:,1] = .5+phase[indices]
    ob.data.uv_layers["Nozzle"].data.foreach_set("uv",uv.ravel())
    ob.data.vertices.foreach_set("co",basis.ravel())
    blocks=ob.data.shape_keys.key_blocks
    blocks[0].data.foreach_set("co",basis.ravel())
    # Independent travel along each strand. Displacement is zero at both ends.
    alpha = np.repeat(np.arange(strands)*2.399963,per)
    v = np.clip(phase,0,1)
    amp = np.sin(pi*v)**2*(.005 if side else .012)
    theta = alpha+v*(14+2*np.sin(alpha))
    for j in range(2):
        a = theta-j*pi/2
        wiggle = np.column_stack((amp*np.cos(a),amp*np.sin(a),amp*.39*np.sin(a+.76)))
        blocks[j+1].data.foreach_set("co",(basis+wiggle).astype('f').ravel())
    rs_flight_nodes(ob,tips,phase,30 if side else 21,s.render.fps/s.render.fps_base)
