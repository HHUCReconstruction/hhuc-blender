"""近地散射。光学厚度在喷带边缘与上方连续衰减，不用不透明小球代替雾。"""
component("survey_detail")


def rs_mist():
    global T, collection
    collection = s.objects["若水水花 · 两侧内拱水帘"].users_collection[0]
    T = P
    name = "若水水花 · 水雾"
    p = mat(name,"d5dde1",.64)
    p.inputs["Emission Color"].default_value = (1.,.495,.21,1)
    m = M[name]
    m["HHUC_spray_opacity"] = .16
    tree = m.node_tree
    out = next(n for n in tree.nodes if n.type=='OUTPUT_MATERIAL')
    tree.links.remove(out.inputs['Surface'].links[0])
    box(0,38.86,.052,17.64,7.7,1.704,name)
    ob = survey_batch("若水水花 · 贴地低雾","若水晚霞视频 24–30、46–53 秒 · 雾带的消长按镜头推定")
    ob["HHUC_spray"] = True
    ob["周期（秒）"] = 42
    ob.visible_shadow = False
    uv = ob.data.uv_layers.new(name="Nozzle",do_init=False)
    for v in uv.data:v.uv=(135.,.5)
    ob.data.uv_layers.active_index=0
    ob.data.uv_layers[0].active_render=True
    # Closed volume for Cycles. The real-time shader integrates the same
    # soft-edged density profile through the box along the camera ray.
    def math_node(kind,a,b,x,y):
        q=node("Math",x,y)
        q.operation=kind
        for i,z in enumerate((a,b)):
            if isinstance(z,(float,int)):q.inputs[i].default_value=z
            else:link(z,q.inputs[i])
        return q.outputs[0]
    tex=node("TexCoord",-2140,410)
    channels=node("SeparateXYZ",-1940,460)
    link(tex.outputs["Generated"],channels.inputs[0])
    vector=node("VectorMath",-1940,-356)
    vector.operation='MULTIPLY'
    link(tex.outputs["Generated"],vector.inputs[0])
    vector.inputs[1].default_value=(9.4,6.2,1.91)
    n=node("TexNoise",-1690,-260)
    n.noise_dimensions='4D'
    link(vector.outputs[0],n.inputs["Vector"])
    n.inputs["Scale"].default_value=1
    n.inputs["Detail"].default_value=3.6
    n.inputs["Roughness"].default_value=.583
    fps=s.render.fps/s.render.fps_base
    # Smooth evolution over time, including the wrap at frame 1009.
    n.inputs["W"].driver_add("default_value").driver.expression=f"2.1*sin((frame-1)*{tau*2/(fps*42):.12f})"
    field=n.outputs["Fac"]
    edges=[]
    for i in range(2):
        a=math_node('SUBTRACT',channels.outputs[i],.5,-1660,680-i*230)
        a=math_node('ABSOLUTE',a,0,-1480,680-i*230)
        edge=node("MapRange",-1280,700-i*270)
        edge.interpolation_type="SMOOTHSTEP"
        link(a,edge.inputs[0])
        edge.inputs[1].default_value=.293 if i==0 else .238
        edge.inputs[2].default_value=.496
        edge.inputs[3].default_value=1
        edge.inputs[4].default_value=0
        edges.append(edge.outputs[0])
    border=math_node("MULTIPLY",*edges,-1050,534)
    fade=math_node("MULTIPLY",channels.outputs[2],.76,-1250,-66)
    cloud=math_node("SUBTRACT",field,fade,-1030,-91)
    cloud=math_node("MAXIMUM",cloud,0,-833,-60)
    density=math_node("MULTIPLY",cloud,cloud,-653,-26)
    density=math_node("MULTIPLY",density,border,-468,169)
    density=math_node("MULTIPLY",density,.712,-274,127)
    volume=node("VolumePrincipled",33,128)
    volume.inputs["Color"].default_value=(.898,.945,.98,1)
    volume.inputs["Anisotropy"].default_value=.28
    link(density,volume.inputs["Density"])
    volume.inputs["Emission Color"].default_value=(1,.48,.165,1)
    strength=math_node("MULTIPLY",density,0,-275,-71)
    link(strength,volume.inputs["Emission Strength"])
    link(volume.outputs[0],out.inputs["Volume"])
    on = "(mode>0 or (mode<0 and (h>=18.35 or h<5.8)))"
    for owner,prop,expression in [(ob,"hide_render","not "+on),(ob,"hide_viewport","not "+on),
            (p.inputs["Emission Strength"],"default_value",".018*"+on+"*(abs(h-12)>5.6)"),
            (strength.node.inputs[1],"default_value",".82*"+on+"*(abs(h-12)>5.6)")]:
        drv = owner.driver_add(prop).driver
        for var,attr in (("h","当地时间"),("mode","若水喷泉")):
            v = drv.variables.new()
            v.name = var
            v.targets[0].id = s.objects["HHUC · 环境控制"]
            v.targets[0].data_path = '["'+attr+'"]'
        drv.expression = expression
    ob.shape_key_add(name="雾峰",from_mix=False)
    key=ob.shape_key_add(name="消散",from_mix=False)
    for v in key.data:v.co.z*=.002
    curve=rs_pressure_curve(key,fps)
    pts=[]
    for i in range(421):
        t=(i*.1+33)%42
        def ramp(a,b):
            f=min(1,max(0,(t-a)/(b-a)))
            return f*f*(3-2*f)
        pressure=.48*(ramp(13.4,16)-ramp(18.5,21))+.93*(ramp(18.5,21)-ramp(23.3,25.6))
        pressure+=.18*(ramp(28,31)-ramp(36,40))
        pts.append((1+i*fps/10,1-pressure))
    curve.keyframe_points.add(len(pts))
    curve.keyframe_points.foreach_set("co",np.array(pts,'f').ravel())
    for pt in curve.keyframe_points:pt.interpolation='LINEAR'
    curve.update()
    T=W
    s.frame_set(s.frame_current)


rs_mist()
