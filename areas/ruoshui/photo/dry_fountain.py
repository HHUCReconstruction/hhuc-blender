"""Five rising plumes between two inward curtains. Heights inferred from the evening photo."""
def rs_drive(owner, prop, expression):
    driver = owner.driver_add(prop).driver
    driver.expression = expression
    for name,attr in (("h","当地时间"),("mode","若水喷泉")):
        var = driver.variables.new()
        var.name = name
        var.targets[0].id = s.objects["HHUC · 环境控制"]
        var.targets[0].data_path = '["'+attr+'"]'


def rs_fountain():
    control = s.objects["HHUC · 环境控制"]
    control["若水喷泉"] = 1
    control.id_properties_ui("若水喷泉").update(min=-1,max=1,description="1 全天开喷（默认），0 停喷，−1 仅暮夜开喷")
    on = "(mode>0 or (mode<0 and (h>=18.35 or h<5.8)))"
    # Wet only the spray footprint. Outer paths and stone edging stay dry.
    for name in (rs_gray,rs_dark):
        m = M[name]
        nodes(m)
        p = N.get("Principled BSDF")
        r = p.inputs["Roughness"]
        xyz = node("SeparateXYZ",-1150,-690)
        link(node("TexCoord",-1400,-670).outputs["UV"],xyz.inputs[0])
        masks = []
        for i,mid,span in ((0,0.,9.),(1,RS_Y,3.58)):
            q = node("Math",-870,-600-i*220)
            q.operation = "SUBTRACT"
            link(xyz.outputs[i],q.inputs[0])
            q.inputs[1].default_value = mid
            a = node("Math",-690,-600-i*220)
            a.operation = "ABSOLUTE"
            link(q.outputs[0],a.inputs[0])
            f = node("MapRange",-510,-600-i*220)
            link(a.outputs[0],f.inputs[0])
            f.inputs[1].default_value,f.inputs[2].default_value = span-1.,span+.21
            f.inputs[3].default_value,f.inputs[4].default_value = 1.,0.
            masks.append(f.outputs[0])
        wet = node("Math",-270,-720)
        wet.operation = "MULTIPLY"
        link(masks[0],wet.inputs[0])
        link(masks[1],wet.inputs[1])
        amount = node("Math",-60,-620)
        amount.operation = "MULTIPLY"
        link(wet.outputs[0],amount.inputs[0])
        rs_drive(amount.inputs[1],"default_value",f".92*{on}")
        p.inputs["Coat Roughness"].default_value = .09
        link(amount.outputs[0],p.inputs["Coat Weight"])
        mix = node("MixRGB",-100,130)
        link(amount.outputs[0],mix.inputs[0])
        link(r.links[0].from_socket,mix.inputs[1])
        mix.inputs[2].default_value = (.094,.094,.094,1)
        link(mix.outputs[0],r)
        darken = node("MixRGB",-80,440)
        darken.blend_type = "MULTIPLY"
        link(amount.outputs[0],darken.inputs[0])
        link(p.inputs[0].links[0].from_socket,darken.inputs[1])
        darken.inputs[2].default_value = (.34,.36,.4,1)
        link(darken.outputs[0],p.inputs[0])
        n = p.inputs["Normal"].links[0].from_node
        rs_drive(n.inputs["Strength"],"default_value",f"1-.91*{on}")

    iron, brass, throat, lens = ("若水旱喷 · "+k for k in ("铸铁箅","氧化黄铜","回水槽","埋灯压花玻璃"))
    grain(iron,"3d3d39","777067",.49,10,.00091).inputs["Metallic"].default_value = .68
    grain(brass,"67543a","be995c",.39,19,.00041).inputs["Metallic"].default_value = .74
    mat(throat,"151816",.72)
    p = mat(lens,"786d52",.22,.16)
    p.inputs["Emission Color"].default_value = (1.,.483,.135,1)
    rs_drive(p.inputs["Emission Strength"],"default_value",f"12*{on}*(abs(h-12)>5.6)")
    jets = []
    lamps = []
    for offset,half,width in RS_RUNS:
        y = RS_Y+offset
        box(0,y,.015,half*2,width,.005,throat)
        for side in (-1,1):
            box(0,y+side*(width/2-.011),.019,half*2,.022,.029,iron)
            box(0,y+side*.072,.019,half*2,.013,.029,iron)
            box(side*(half-.009),y,.019,.018,width,.029,iron)
        count = 65 if offset else 5
        pitch = .245 if offset else 2.04
        heads = [(i-(count-1)/2)*pitch for i in range(count)]
        lights = ([1.96*k for k in range(-4,5)] if offset else heads)
        for x in heads:
            r = .035 if offset else .058
            cyl(x,y,.02,r+.006,.021,brass,16)
            cyl(x,y,.041,r,.006,iron,16)
            cyl(x,y,.047,r*.58,.001,throat,16)
            jets.append((x,y,offset))
        for x in lights:
            cy = y+(.141 if offset>=0 else -.141)
            cyl(x,cy,.02,.061,.024,brass,24)
            cyl(x,cy,.044,.053,.0035,lens,24)
            lamps.append((x,cy))
        # Cross bars stop at the central jet manifold and light recesses.
        for j in range(-int((half-.03)/.049),int((half-.03)/.049)+1):
            x = j*.049
            for side in (-1,1):
                if side==(-1 if offset<0 else 1) and min(abs(x-u) for u in lights)<.071:
                    continue
                box(x,y+side*(width/4+.028),.021,.018,width/2-.097,.026,iron)
            if min(abs(x-u) for u in heads)>(.05 if offset else .073):
                box(x,y,.021,.018,.132,.026,iron)
    grate = flush("若水旱喷 · 三道箅板与铜喷嘴")
    grate["中列主喷"] = 5
    grate["侧列喷嘴数（推定）"] = 65
    grate["面层标高"] = .048

    def light(x,y,power,idx):
        data = bpy.data.lights.new(f"若水旱喷 · 水底投光 {idx:02}","AREA")
        data.shape = "DISK"
        data.size = .19
        data.color = (1.,.39,.096)
        data.spread = radians(98)
        ob = bpy.data.objects.new(data.name,data)
        collection.objects.link(ob)
        ob.matrix_world = P @ pose(x,y,.071) @ Matrix.Rotation(pi,4,"X")
        ob["灯组"] = "若水广场 · 暖色旱喷"
        rs_drive(data,"energy",f"{power}*{on}*(abs(h-12)>5.6)")
    for i,(x,y) in enumerate(lamps):
        light(x,y,32 if abs(y-RS_Y)<.2 else 10,i+1)

    # Indirect return from the lit spray onto the wet deck, and the four
    # existing poles closest to the court. Do not treat the water as a lamp.
    for i,(x,y,z) in enumerate([(i*2.04,RS_Y,1.32) for i in range(-2,3)]
                              +[(-9.10,47.66,2.75),(9.50,47.5,2.75),
                                (-12.1,33.14,2.59),(12.4,33.3,2.59)]):
        bounce = i<5
        data = bpy.data.lights.new(("若水旱喷 · 水雾反射 " if bounce else "若水园路 · 庭院灯 ")+str(i+1),"AREA")
        data.size = 1.37 if bounce else .31
        data.color = (1.,.425,.106) if bounce else (1.,.694,.373)
        ob = bpy.data.objects.new(data.name,data)
        collection.objects.link(ob)
        ob.matrix_world = P @ pose(x,y,z)
        ob["灯组"] = "若水广场 · 暖色旱喷" if bounce else "若水广场 · 园路"
        rs_drive(data,"energy",f"11*{on}*(abs(h-12)>5.6)" if bounce else "34*(abs(h-12)>5.6)")

    rng = np.random.default_rng(1013)
    def water(label,opacity,glow):
        name = "若水水花 · "+label
        p = mat(name,"b4c6cc",.185)
        p.inputs["IOR"].default_value = 1.333
        p.inputs["Transmission Weight"].default_value = .29
        p.inputs["Emission Color"].default_value = (1.,.375,.071,1)
        rs_drive(p.inputs["Emission Strength"],"default_value",f"{glow}*{on}*(abs(h-12)>5.6)")
        m = M[name]
        m["HHUC_spray_opacity"] = opacity
        p.inputs["Alpha"].default_value = opacity
        return name
    streams = water("水帘",.50,.135)
    foam = water("高喷",.24,.084)
    mist = water("散沫",.38,.142)

    def spray(label):
        ob = flush("若水水花 · "+label)
        ob["HHUC_spray"] = True
        ob.visible_shadow = False
        # Let the flow break up slightly along its height without detaching
        # it from the nozzle. Two orthogonal keys form the moving ripple.
        mesh = ob.data
        coords = np.empty((len(mesh.vertices),3),"f")
        mesh.vertices.foreach_get("co",coords.ravel())
        world = coords+np.array(ob.location)
        h = world[:,2]
        amp = np.clip((h-.06)*.33,0,1)
        phase = 5.7*h + 1.8*world[:,0] - 1.3*world[:,1]
        ob.shape_key_add(name="静态轨迹",from_mix=False)
        for j,fn in enumerate(("cos","sin")):
            k = ob.shape_key_add(name="水纹 "+fn,from_mix=False)
            ang = phase-j*pi/2
            vec = np.column_stack((.024*np.cos(ang),.021*np.sin(ang),.034*np.sin(ang+.7)))
            k.data.foreach_set("co",(coords+amp[:,None]*vec).astype("f").ravel())
            k.slider_min = -1.
            k.driver_add("value").driver.expression = f"{fn}(.39*frame)"
        ob.data.polygons.foreach_set("use_smooth",np.ones(len(ob.data.polygons),dtype=bool))
        for attr in ("hide_render","hide_viewport"):
            rs_drive(ob,attr,"not "+on)
        return ob

    def stream(start,delta,height,radius,mat,n,steps,rough):
        # Analytic ballistic path, with ripples growing toward the break-up zone.
        rings,faces = [],[]
        for j in range(steps+1):
            t = j/steps
            pos = start+t*delta+Vector((0,0,4*height*t*(1-t)))
            tangent = (delta+Vector((0,0,4*height*(1-2*t)))).normalized()
            side = Vector((delta.y,-delta.x,0)).normalized()
            cross = tangent.cross(side)
            if .43<t<1:
                pos += Vector((rng.normal(0,.034),rng.normal(0,.042),rng.normal(0,.04)))*(t-.43)*rough*9*min(1.,(1-t)*7.)
            r = radius*(.86+.32*sin(pi*t)+rng.uniform(-.16,.16))
            for k in range(n):
                a = k*tau/n
                pt = pos+(side*cos(a)+cross*sin(a))*r*rng.uniform(1-rough,1+rough)
                pt.z = max(.047,pt.z)
                rings.append(pt)
                if j:
                    a0,a1 = (j-1)*n+k,(j-1)*n+(k+1)%n
                    faces.append((a0,a1,a1+n,a0+n))
        build(rings,faces,mat)

    def bead(x,y,z,r,h):
        z = max(z,.048+h)
        build([(x+r,y,z),(x,y+r,z),(x-r,y,z),(x,y-r,z),(x,y,z+h),(x,y,z-h)],
              [(i,(i+1)%4,4) for i in range(4)]+[((i+1)%4,i,5) for i in range(4)],mist)

    for x,y,offset in jets:
        if not offset:
            continue
        reach = -offset*.88
        height = 2.43+.09*cos(x*.78)+rng.uniform(-.044,.044)
        stream(Vector((x,y,.047)),Vector((.12,reach,0)),height,.0106,streams,6,28,.07)
        for k in range(24):
            t = rng.uniform(.38,1.)
            bead(x+.12*t+rng.normal(0,.04),y+t*reach+rng.normal(0,.043),
                 .069+4*height*t*(1-t),.008,rng.uniform(.014,.036))
    spray("两侧内拱水帘")
    for x,y,offset in jets:
        if offset:
            continue
        for k in range(26):
            angle = k*tau/26
            r = rng.uniform(.16,.84)
            height = 5.27-1.06*(r-.43)+rng.uniform(-.33,.17)
            delta = Vector((.47+r*cos(angle),r*sin(angle),0))
            stream(Vector((x,y,.047)),delta,height,rng.uniform(.008,.018),foam,5,32,.32)
            for j in range(80):
                t = rng.uniform(.24,1.)
                puff = .04+.13*t
                bead(x+t*delta.x+rng.normal(0,puff),y+t*delta.y+rng.normal(0,puff),
                     .084+4*height*t*(1-t),rng.uniform(.008,.022),rng.uniform(.013,.062))
    spray("五束高喷与散沫")
    control.update_tag()


rs_fountain()
