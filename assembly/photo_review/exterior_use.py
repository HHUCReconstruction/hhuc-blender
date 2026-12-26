"""Break repeated exterior finishes without changing the joints or the age control.

These are small reflectance differences in metres. Nothing is attached to a
camera, and painted signs, windows, indoor walls and polished metals are excluded.
"""
def exterior_use():
    import re
    roads = {"路面 | 沥青","广场西路 · 补面沥青","西门 · 旧沥青","现场 · 文体馆 路面 | 沥青"}
    walks = {"若水园路 · 红灰双砖编织","若水园路 · 立嵌深色河卵石","若水旱喷 · 浅灰火烧麻石",
             "若水旱喷 · 暗褐石嵌带","馆外 | 方砖步道","馆 | 广场拼方","馆 | 灰色踏面","铺地 | 刷面"}
    def spread(src,low,high,x,y):
        q=node("MapRange",x,y)
        q.interpolation_type="SMOOTHERSTEP"
        for key,v in (("From Min",.29),("From Max",.71),("To Min",low),("To Max",high)):
            q.inputs[key].default_value=v
        link(src,q.inputs["Value"])
        return q.outputs[0]

    def blend(old,new,amount,x,y):
        q=node("MixRGB",x,y)
        q.label="整砖换色 · 保留接缝"
        link(amount,q.inputs[0])
        link(old,q.inputs[1])
        link(new,q.inputs[2])
        return q.outputs[0]

    def modulate(pin,amount,y):
        q=node("MixRGB",-255,y)
        q.label="连续使用痕迹"
        q.blend_type="MULTIPLY"
        q.inputs[0].default_value=1.
        if pin.is_linked:
            link(pin.links[0].from_socket,q.inputs[1])
        else:
            c=pin.default_value
            q.inputs[1].default_value=(c,c,c,1) if isinstance(c,float) else c
        link(amount,q.inputs[2])
        link(q.outputs[0],pin)

    count=0
    for m in bpy.data.materials:
        name=m.name
        if not m.users or not m.node_tree or re.search("内装|室内|馆内|窗内|屋面|门牌|水池|泳池|地砖|玻璃|字|油画|贴图",name):
            continue
        wall=bool(re.search("外墙|面砖|护墙砖|墙砖|白粉刷|驼粉刷|黄粉刷|瓷砖 [|]",name))
        if not wall and name not in roads and name not in walks:
            continue
        nodes(m)
        p=N.get("Principled BSDF")
        if not p or p.inputs["Metallic"].default_value>.2:
            continue
        pos=node("NewGeometry",-2380,-2400).outputs["Position"]
        axes=node("VectorMath",-2160,-2400)
        axes.operation="MULTIPLY"
        axes.inputs[1].default_value=(.78,.78,.23) if wall else (.32,.32,.32)
        link(pos,axes.inputs[0])
        mottling=noise(axes.outputs[0],1.,-1930,-2520,4)
        fine=noise(pos,3.8 if wall else 2.15,-1930,-2990,3)
        if name=="若水园路 · 红灰双砖编织":
            # Two whole pairs in one axis, four in the other. The mortar
            # lines and alternating bond coincide in both texture samples.
            src=next(q for q in N if q.label=="RS_D")
            uv=src.inputs[0].links[0].from_socket
            shift=node("VectorMath",-1820,1100)
            shift.operation="ADD"
            shift.inputs[1].default_value=(.4,.2,0)
            link(uv,shift.inputs[0])
            alternate=node("TexImage",-1540,1100)
            alternate.image=src.image
            link(shift.outputs[0],alternate.inputs[0])
            mask=spread(mottling,.03,.97,-1270,1250)
            link(blend(src.outputs[0],alternate.outputs[0],mask,-970,1060),p.inputs[0])
        if wall:
            spec=p.inputs["Specular IOR Level"]
            if not spec.is_linked:
                spec.default_value=min(spec.default_value,.24)
            # A thin contact band at grade. Long, subtle local variations
            # follow vertical runoff. Keep the original age under the sills.
            height=node("SeparateXYZ",-1800,-2100)
            link(pos,height.inputs[0])
            foot=node("MapRange",-1510,-2120)
            foot.interpolation_type="SMOOTHERSTEP"
            foot.inputs["From Min"].default_value=.045
            foot.inputs["From Max"].default_value=.52
            foot.inputs["To Min"].default_value=.903
            foot.inputs["To Max"].default_value=1
            link(height.outputs["Z"],foot.inputs[0])
            tone=mult(spread(mottling,.947,1.043,-1380,-2400),foot.outputs[0],1,-940,-2200)
        else:
            tone=spread(mottling,.831,1.105,-1370,-2160)
        modulate(p.inputs["Base Color"],tone,-2210)
        # Do not replace the dry-fountain film, or roughness driven by rain.
        rough=p.inputs["Roughness"]
        if not name.startswith("若水旱喷") and (rough.is_linked or not m.node_tree.animation_data):
            modulate(rough,spread(fine,.91,1.087,-1110,-2650),-2580)
        m["HHUC_exterior_field"]="wall" if wall else "road" if name in roads else "walk"
        count+=1
    print("HHUC exterior finishes",count,flush=True)


exterior_use()
