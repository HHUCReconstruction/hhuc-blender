"""Local finishes only. The same campus brick and granite also occur outside the gardens."""


def garden_facing( material, lo, hi, surface):
    prefix = "园林 · "
    original = material.name
    label = prefix+original
    if label not in M:
        wood = surface=="wood"
        metal = surface=="gilt"
        sculpt = surface=="marble"
        rough = dict(wood=.48,gilt=.365,marble=.69,cut=.81,brick=.79,lime=.86,river=.596)[surface]
        p = mat(label,lo,rough,.74 if metal else 0)
        m = M[label]
        m["园林表面"] = surface
        m["中间色"] = [(a+b)*.5 for a,b in zip(rgb(lo)[:3],rgb(hi)[:3])]
        pos = node("NewGeometry",-1550,280).outputs["Position"]
        vec = node("VectorMath",-1340,155)
        vec.operation = "MULTIPLY"
        link(pos,vec.inputs[0])
        vec.inputs[1].default_value = (1.4,1.4,23) if wood else (1,1,1)
        coarse = noise(vec.outputs[0],2.14 if wood else 1.37,-1080,301,5)
        quartz = noise(pos,78 if sculpt else 36,-1050,18,4)
        fine = noise(pos,366 if sculpt else 221,-1010,-247,2)
        tone = ramp(coarse,lo,hi,-782,365,.29,.695)
        grains = ramp(fine,"62635c","fffef8",-646,48,.325,.68)
        pigment = mult(tone,grains,.086 if sculpt or metal else .27)
        if surface in ("lime","brick","cut"):
            # Fine pitting under a less uniform veil of warm and cool aggregates.
            freckles = ramp(quartz,"636252","fffdf6",-761,-94,.337,.59)
            pigment = mult(pigment,freckles,.31)
            separate = node("SeparateXYZ",-992,-795)
            link(pos,separate.inputs[0])
            drift = node("MapRange",-748,-610)
            link(coarse,drift.inputs[0])
            drift.inputs[3].default_value = -.43
            drift.inputs[4].default_value = .43
            h = node("Math",-562,-851)
            h.operation = "ADD"
            link(separate.outputs[2],h.inputs[0])
            link(drift.outputs[0],h.inputs[1])
            foot = ramp(h.outputs[0],"656956","ffffff",-372,-840,.098,.502)
            pigment = mult(pigment,foot,.68 if surface!="brick" else .38)
        link(pigment,p.inputs[0])
        scatter = node("MapRange",-328,433)
        scatter.inputs[3].default_value = rough-.143
        scatter.inputs[4].default_value = min(.99,rough+.161)
        link(quartz,scatter.inputs[0])
        link(scatter.outputs[0],p.inputs["Roughness"])
        depth = dict(wood=.00023,gilt=.000043,marble=.00017,cut=.00194,brick=.0011,
                     lime=.00105,river=.00049)[surface]
        n = bump(p,quartz,depth,.42)
        bump(p,fine,depth*.37,.46,n)
        if sculpt:
            p.inputs["Subsurface Weight"].default_value = .046
            p.inputs["Subsurface Scale"].default_value = .004
        elif wood:
            p.inputs["Coat Weight"].default_value = .105
            p.inputs["Coat Roughness"].default_value = .38
    return M[label]


def garden_weather():
    palette = {
        "师生 · 米白细粒石":("adb3ab","deddd2","marble"),"师生 · 凿毛灰麻":("777b72","b2afa2","cut"),
        "乐水园 · 断面浅灰条石":("95958c","d1d0c5","cut"),"水园 · 斧凿灰麻":("827e73","c5c3b7","cut"),
        "水廊 · 深灰石板":("524f4a","8e8c81","cut"),"花廊 · 湿墙脚":("4f5347","a7a594","lime"),
        "花廊 · 旧白灰":("a09f92","e2e0d3","lime"),"花廊 · 院内方板":("888879","b9b6a7","cut"),
        "花廊 · 小青瓦":("363735","716d65","brick"),"西园 · 润湿的桥侧石":("34382d","696b5c","cut"),
        "西园 · 花岗岩桥柱":("6f6c63","b6b3a9","cut"),"西园小屋 · 灰白墙":("96988c","d9d6cd","lime"),
        "师泽亭 · 赭色木匾":("3a170f","6d3020","wood"),"师泽亭 · 匾额描金":("b88239","fbd982","gilt"),
        "师泽亭 · 紫褐木构":("3b211b","734538","wood"),"师泽亭 · 旧漆与裸木":("6c241b","ae4437","wood"),
    }
    for i,(a,b) in enumerate((("393933","605e55"),("5e645f","838984"),("88877e","bab8ab"),("b4ae9c","d4cfbb"))):
        palette[f"乐水园 · 河卵石 {i}"] = a,b,"river"
    for i,(a,b) in enumerate((("514e46","888178"),("666158","99978b"),("575951","908f83"),("45483c","797b6e")),1):
        palette[f"西园 · 桥身条石 {i}"] = a,b,"cut"
    for i,c in enumerate(("94573f","ae6c4b","985542","a36048","875244","9f614c","ab674d")):
        palette[f"醉花樱 · 红砖 {i:02}"] = "61392d",c,"brick"
    for i,c in enumerate(("848478","919084","84867d","969588","7a7c74")):
        palette[f"林间 · 青灰地砖 {i}"] = "53544e",c,"cut"
    for ob in s.objects:
        if ob.type!="MESH" or not ob.name.startswith((
            "南沿矮房 · 西","南沿矮房 · 三进","南花廊 · 草缝","西园 · 池腰","西园 · 随坡青砖路 05",
            "西园 · 南坡岔路","西园石桥 · 方望柱","西园 · 草坪南侧","西园 · 搀扶","师生 · ",
            "师泽亭 · 横匾","师泽亭 · 師澤亭","师泽亭 · 两段台阶","师泽亭 · 三层放射","乐水园 · 十一跨",
            "乐水园 · 花架凿面","乐水园 · 五处红砖","乐水园 · 池腰砖","乐水园 · 两端桥引道","乐水园 · 树荫红砖")):
            continue
        for slot in ob.material_slots:
            if slot.name in palette:
                slot.material = garden_facing(slot.material,*palette[slot.name])


garden_weather()
