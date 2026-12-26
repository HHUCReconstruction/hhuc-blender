"""A single UV-printed cloth. All travelling waves vanish on the hoist."""
def rs_flag():
    # Retain the mast, finial and halyard. Remove the separate raised stars.
    mast = s.objects["拉丝旗杆 · 旗帜"]
    bm = bmesh.new()
    bm.from_mesh(mast.data)
    discard = [v for v in bm.verts if all(mast.material_slots[f.material_index].name
                                         in ("旗帜", "星") for f in v.link_faces)]
    bmesh.ops.delete(bm, geom=discard, context="VERTS")
    bm.to_mesh(mast.data)
    bm.free()
    mast.name = "若水旗台 · 拉丝旗杆与升旗绳"
    mast.data.name = mast.name
    # Normalized 30 by 20 drawing grid. Each small star points to the large one.
    y, x = np.mgrid[:1024,:1536].astype("f")
    x, y = (x+.5)/51.2, 20-(y+.5)/51.2
    flag = np.empty((*x.shape,3), dtype="f")
    flag[:] = [.815,.067,.098]
    for cx,cy,r in ((5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)):
        ang = -pi/2 if r==3 else atan2(5-cy,5-cx)
        a = abs((np.arctan2(y-cy,x-cx)-ang+pi/5)%(tau/5)-pi/5)
        inside = np.hypot(x-cx,y-cy)*np.cos(a-2*pi/5) < r*cos(2*pi/5)
        flag[inside] = [1.,.811,.145]
    seam = np.minimum(np.minimum(x,30-x),np.minimum(y,20-y))
    flag[seam<.18] *= .87
    flag[(abs(seam-.13)<.012)&((x+y)%.073<.046)] *= 1.19
    flag *= (1+.018*np.sin(x*131)*np.cos(y*135))[:,:,None]
    fabric = "若水国旗 · 双面印染织物"
    p = mat(fabric,"c51220",.87)
    m = M[fabric]
    m["HHUC_ruoshui_span"] = 1.
    p.inputs["Sheen Weight"].default_value = .068
    p.inputs["Specular IOR Level"].default_value = .18
    q = node("TexImage",-620,300)
    q.image = rs_image("cloth","D",flag)
    q.label = "RS_D"
    q.extension = "EXTEND"
    link(q.outputs[0],p.inputs[0])
    bump(p,noise(node("TexCoord",-1420,-210).outputs["Object"],415,-870,-290,2),.00021,.25)
    drape = node("BsdfTranslucent",0,-250)
    link(q.outputs[0],drape.inputs[0])
    mix = node("MixShader",345,50)
    mix.inputs[0].default_value = .17
    link(p.outputs[0],mix.inputs[1])
    link(drape.outputs[0],mix.inputs[2])
    link(mix.outputs[0],N.get("Material Output").inputs["Surface"])

    # The rest length is 2.115 m. Leave slack for the crosswind displacement.
    nx, ny = 96, 64
    v,u = np.mgrid[:ny+1,:nx+1].reshape(2,-1) / np.array([[ny],[nx]])
    along = 1.925*u - .035*u*v
    lateral = .031*np.sin(14*u+3*v)*u
    base = np.column_stack((.069+.8660254*along+.5*lateral,
                            -.5*along+.8660254*lateral,
                            17.49-1.41*v-.226*u**1.45+.022*u*np.sin(12*u-4*v)))
    faces = [(a,a+nx+1,a+nx+2,a+1) for j in range(ny) for i in range(nx)
             for a in [j*(nx+1)+i]]
    mesh = bpy.data.meshes.new(fabric)
    mesh.from_pydata(base.tolist(),[],faces)
    mesh.materials.append(m)
    uv = mesh.uv_layers.new(name="Cloth")
    uv.data.foreach_set("uv", np.column_stack((u,1-v))[np.ravel(faces)].astype("f").ravel())
    mesh.polygons.foreach_set("use_smooth",np.ones(len(faces),dtype=bool))
    mesh.update()
    ob = bpy.data.objects.new("若水旗台 · 五星红旗",mesh)
    collection.objects.link(ob)
    ob.matrix_world = P
    ob["HHUC_cloth"] = True
    ob.shape_key_add(name="原幅",from_mix=False)
    # Fourier components driven by scene time. No bake, handlers or actions.
    # Amplitudes are decomposed into sine and cosine keys for a travelling,
    # rather than standing, wave. The UE material uses identical phases.
    for i,(a,f,amp,lift,shrink) in enumerate((
            (7.1*u-1.27*v+.54*np.sin(4*v),4.2,.19*u**.78,.064,.043),
            (13.6*u+2.65*v,6.7,.057*u**1.32,.026,.022),
            (22.1*u-4.1*v,10.4,.022*u**2,.018,.009),
            (2.2*u+.36*v,1.58,.165*u**1.35,.074,.034))):
        for j,fn in enumerate(("cos","sin")):
            wave = a-j*pi/2
            q = np.sin(wave)*amp
            r = np.cos(wave)*shrink*u*u
            z = np.sin(wave+1.18)*lift*u**1.4
            delta = np.column_stack((.5*q+.8660254*r,.8660254*q-.5*r,z))
            key = ob.shape_key_add(name=f"风褶 {i+1} · {fn}",from_mix=False)
            key.data.foreach_set("co",(base+delta).astype("f").ravel())
            key.slider_min = -1.
            dr = key.driver_add("value").driver
            dr.expression = f"{fn}((frame-1)*{f}*rate/fps)"
            for k,path in (("rate","render.fps_base"),("fps","render.fps")):
                var = dr.variables.new()
                var.name = k
                var.targets[0].id_type = "SCENE"
                var.targets[0].id = s
                var.targets[0].data_path = path
    ob.data.shape_keys.name = "若水国旗 · 行波"
    return ob


rs_flag()
