"""Canopy crossheads, tensioned panels, exposed gutter and bell-shaped pendants."""
group("182 | 水文化长廊 · 双排膜峰和屋面设备")
T = W
WG_ROOF = "全景 48 仰拍、东西向地面照片及航拍。保留两排五跨及蓝棚水箱，按檐下视角补节点、灯和雨槽。"
wg_canvas = "长廊 · 暖白透光涂层织膜"
wg_finish = "长廊 · 亚光浅灰桁架"
wg_pin = "长廊 · 深灰铸钢索夹"
grain(wg_finish,"b0ada6","c6c2b8",.51,2.3,.00023).inputs["Metallic"].default_value = .34
grain(wg_pin,"584f44","756352",.47,1.2,.00021).inputs["Metallic"].default_value = .58
wg_p = grain(wg_canvas,"d6c9b3","eee3cd",.76,.63,.00015)
wg_p.inputs["Specular IOR Level"].default_value = .22
wg_diffuse = node("BsdfTranslucent", 50, -280)
wg_diffuse.inputs[0].default_value = rgb("f0d6af")
wg_mix = node("MixShader", 290, 60)
wg_mix.inputs[0].default_value = .345
link(wg_p.outputs[0],wg_mix.inputs[1])
link(wg_diffuse.outputs[0],wg_mix.inputs[2])
link(wg_mix.outputs[0],N.get("Material Output").inputs[0])
wg_peaks = [o for o in s.objects if o.name.startswith("长廊 · 独立张拉膜峰")]
assert len(wg_peaks) == 10
for o_wg in wg_peaks:
    assert o_wg.data.materials[0].name == cloth
    o_wg.data.materials[0] = M[wg_canvas]
    o_wg["影像依据"] = WG_ROOF
    # The former material used generated coordinates only. Use a common warp
    # direction on all ten panels, including the shortened row beside the annex.
    mesh_wg = o_wg.data
    lay_wg = mesh_wg.uv_layers.active or mesh_wg.uv_layers.new(name="Membrane UV")
    world_wg = W.inverted() @ o_wg.matrix_world
    for loop_wg in mesh_wg.loops:
        q_wg = world_wg @ mesh_wg.vertices[loop_wg.vertex_index].co
        lay_wg.data[loop_wg.index].uv = (q_wg.x, q_wg.y)
    mesh_wg.update()
# The previous pass fitted lamps to every edge, including the edge against the wall.
wg_truss = survey_remove("长廊 · 弧桁架、尖顶压盘、八道拼缝与檐下吊灯", W,
                         lambda m,x,y,z,w,d,h: m==lamp10 or
                         (m==alu and 6.7 < z < 7.5 and max(w,d)<.38 and h<.32))
for ms_wg in wg_truss.material_slots:
    if ms_wg.name == metal:
        ms_wg.material = M[wg_finish]
wg_xs = np.linspace(-37.79,2.312,6)
wg_ys = (149.91,157.639,165.317)
for j,(x1,x2) in enumerate(zip(wg_xs,wg_xs[1:])):
    x = (x1+x2)/2
    for n in (0,1):
        y1 = 153.182 if not n and j < 3 else wg_ys[n]
        y2 = wg_ys[n+1]
        y = (y1+y2)/2
        cyl(x,y,8.195,.157,.143,wg_pin,20)
        cyl(x,y,8.328,.201,.036,alu,20)
        for k in (-1,1):
            for t in (-1,1):
                a,b = x+k*(x2-x1)/2,y+t*(y2-y1)/2
                rod((x,y,8.227),(a,b,7.193),.021,wg_finish,8)
                rod((x+k*.094,y+t*.094,8.231),(x+k*.536,y+t*.423,8.118),.046,wg_pin,8,.033)
                rod((a,b,7.22),(a-k*.364,b-t*.313,7.337),.039,wg_pin,8)
                cyl(x+.097*k,y+.098*t,8.17,.019,.039,steel,8)
        for a,b in ((x,y1),(x,y2),(x1,y),(x2,y)):
            rod((x,y,8.273),(a,b,7.985),.036,wg_finish,8)
    survey_light("长廊天光 · 织膜漫射",W,(x,159.11,6.91),227,0,5.92,(1,.941,.862))
    survey_light("长廊檐下 · 桁架吊灯",W,(x,157.639,6.95),0,143,3.24,(1,.854,.674))
for x in wg_xs:
    for y in (165.311,153.181 if x < wg_xs[3] else 149.926):
        cyl(x,y,.094,.245,.026,slate,20)
        ring9(x,y,7.387,.167,.024,wg_pin,16)
        for j in range(6):
            a = j*pi/3
            cyl(x+.198*cos(a),y+.198*sin(a),.119,.021,.044,steel,6)
    if x == wg_xs[0] or x == wg_xs[-1]:
        cyl(x,157.639,7.27,.197,.102,wg_pin,16)
# Pendants are hung from transverse trusses, with rolled rims and a recessed diffuser.
for j, x in enumerate(wg_xs):
    for a,b in ((153.182 if j<3 else 149.91,157.639),(157.639,165.317)):
        for t in (.32,.74):
            y = a+t*(b-a)
            z = 7.068+.461*sin(pi*t)
            cyl(x,y,z-.154,.012,.164,slate,8)
            cyl(x,y,z-.228,.056,.083,alu,12)
            rod((x,y,z-.337),(x,y,z-.217),.177,alu,20,.058)
            ring9(x,y,z-.337,.169,.011,wg_finish,20)
            cyl(x,y,z-.344,.109,.014,"馆外 | 路灯灯罩",16)
            cyl(x,y,z-.361,.057,.026,"馆外 | 路灯灯罩",12)
for a,b,y in ((-37.79,2.312,165.211),(-37.79,wg_xs[3],153.257),(wg_xs[3],2.312,149.991)):
    box((a+b)/2,y,7.44,b-a,.213,.047,wg_finish)
    for k in (-1,1):
        box((a+b)/2,y+k*.099,7.486,b-a,.015,.102,alu)
for x in (-37.53,-21.41,-5.36,2.07):
    cyl(x,165.027,.128,.054,7.272,wg_finish,12)
    for z in (.587,2.538,4.513,6.477):
        cyl(x,165.027,z,.069,.043,alu,12)
    rod((x,165.027,7.392),(x,165.227,7.484),.054,wg_finish,10)
survey_batch("长廊 · 膜下索夹、交叉撑、灯罩及檐沟",WG_ROOF,.001)
# A recessed clerestory instead of an opaque box behind south-facing glass.
wg_back = "长廊 · 后排高窗与排水管"
survey_remove(wg_back, W, lambda m,x,y,z,w,d,h:
              (m==oldw and w>39 and h>7.9) or
              (165.20 < y < 168.97 and z < 6.26 and h<3.2 and
               (m.startswith(("外窗","窗内 ·")) or m in (alu,slab))))
group("97 | 水文化长廊 · 膜结构、钢桁架与后楼")
for low,high in ((.045,1.707),(2.727,4.807),(5.827,7.961)):
    box(-17.443,165.766,low,40.254,.302,high-low,oldw)
for a in (-37.421,2.535):
    box(a,170.73,.043,.298,9.93,7.907,oldw)
box(-17.443,175.574,.048,40.254,.29,7.881,oldw)
box(-17.443,170.67,3.822,40.15,9.93,.159,frost)
box(-17.443,169.692,.051,40.107,.154,7.887,"窗内 · 灰白粉刷")
for j in range(10):
    x = -35.512+j*3.979
    for z in (1.707,4.807):
        band(x,165.744,z,2.774,1.02,3,alu,"门厅 · 无色夹胶",0,.073,.036)
        box(x,165.661,z-.045,2.944,.229,.046,slab)
        for k in (-1,1):
            if j and k<0:
                continue
            a,b = ((x+1.387,x+3.979-1.387 if j<9 else 2.684) if k==1 else (-37.57,x-1.387))
            box((a+b)/2,165.766,z,b-a,.302,1.02,oldw)
    box(x-1.72,167.79,.081,.129,3.744,7.835,"窗内 · 灰白粉刷")
survey_batch("长廊 · 后楼内退高窗、窗台和内侧遮墙",WG_ROOF,.002)
