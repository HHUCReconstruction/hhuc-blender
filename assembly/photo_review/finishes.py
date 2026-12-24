"""Shared, metre-scale wear and leaf optics. Keep source pigments and wetness drivers."""
import re

def finish_profile(m, principled):
    name = m.name
    if re.search("玻璃|外窗|内窗|窗影|镜面|幕墙|灯|字|铭文|海报|画面|校园影像|画布|水面|树皮|树身|塑像|雕塑",name):
        return
    if (principled.inputs["Metallic"].default_value > .38
            or principled.inputs["Transmission Weight"].default_value > .05
            or principled.inputs["Emission Strength"].default_value > 0
            or any(n.type in ("BSDF_TRANSPARENT","BSDF_TRANSLUCENT","TEX_IMAGE") for n in m.node_tree.nodes)):
        return
    # Interior polish and existing architectural tile joints remain visible.
    if re.search("内厅|馆内|磨光|抛光|磨石|室内", name):
        return
    if name in ("为学 · 连廊蓝色防滑层","为学 · 褪色蓝面","为学 · 外廊绿色防滑层"):
        return ("walkway",.265,.101,.00026,.21)
    if name=="为学 · 屋面沥青收口":
        return ("bitumen",.225,.075,.00054,.16)
    if re.search("防滑层|褪色蓝面|面漆|门漆|漆门|墙漆|旧漆|喷漆|涂料|护墙砖|白漆",name):
        return ("coating",.09,.057,.00014,.32)
    if any(n.type=="TEX_BRICK" for n in m.node_tree.nodes):
        return ("facing",.095,.072,.00016,.34)
    if re.search("灰泥|粉刷|水泥|抹灰|混凝土|砂浆|水刷石|花岗|斧凿|勒脚|屋面|石材|麻石|压顶|石檐|沿石|石阶|水洗石|石墙|铺地|路缘|墙砖|贴面|外墙|面砖|墙面|砖墙|水泥瓦|砖红|旧红砖",name):
        return ("mineral",.145,.086,.00048,.255)


def surface_wear(m, p, profile):
    category, variation, scatter, depth, spec = profile
    nodes(m)
    m["HHUC_finish"] = category
    m["HHUC_variation"] = variation
    m["HHUC_scatter"] = scatter
    p.inputs["Specular IOR Level"].default_value = spec
    rough = p.inputs["Roughness"]
    base = p.inputs["Base Color"]
    pos = node("NewGeometry",-2200,-940).outputs["Position"]
    axes = node("VectorMath",-2020,-940)
    axes.operation = "MULTIPLY"
    axes.inputs[1].default_value = (1.,1.,.39)
    link(pos,axes.inputs[0])
    broad = noise(axes.outputs[0],.69,-1770,-940,3)
    grit = noise(pos,76.,-1760,-1330,2)
    q = node("MapRange",-1460,-945)
    for key,value in (("From Min",.245),("From Max",.735),("To Min",1-variation),("To Max",1.018)):
        q.inputs[key].default_value = value
    link(broad,q.inputs["Value"])
    # Preserve the original input chain (including simulated age and murals).
    old = base.links[0].from_socket if base.is_linked else None
    tint = node("MixRGB",-760,-875)
    tint.label = "日晒与局部积灰"
    tint.blend_type="MULTIPLY"
    tint.inputs[0].default_value=1
    if old is None:
        tint.inputs[1].default_value=base.default_value
    else:
        link(old,tint.inputs[1])
    link(q.outputs[0],tint.inputs[2])
    color=tint.outputs[0]
    if category=="walkway":
        # Worn resin in 76–78. Larger patches of old paint, small chips and
        # aggregate share the same position space on adjacent deck segments.
        patch=noise(pos,2.9,-1750,-1640,6)
        abrasion=ramp(patch,"70777e","ffffff",-1420,-1640,.36,.62)
        color=mult(color,abrasion,.76,-1080,-1680)
        color=mult(color,ramp(grit,"a6a29d","ffffff",-1420,-1900,.38,.61),.44,-812,-1690)
        erosion=node("MapRange",-1420,-2130)
        erosion.inputs["From Min"].default_value=.632
        erosion.inputs["From Max"].default_value=.731
        erosion.inputs["To Max"].default_value=.52
        link(patch,erosion.inputs[0])
        mix=node("MixRGB",-455,-1570)
        mix.label="防滑涂层露底"
        link(erosion.outputs[0],mix.inputs[0])
        link(color,mix.inputs[1])
        mix.inputs[2].default_value=rgb("998f81")
        color=mix.outputs[0]
    elif category=="bitumen":
        color=mult(color,"acaaa8",1,-438,-1260)
    link(color,base)
    if not rough.is_linked and not m.node_tree.animation_data:
        r = max(.47 if category=="coating" else .56 if category=="facing" else .65,rough.default_value)
        rough.default_value = r
        q=node("MapRange",-760,-1160)
        for key,value in (("From Min",.235),("From Max",.765),("To Min",min(.97,r+scatter)),("To Max",r-scatter)):
            q.inputs[key].default_value=value
        link(broad,q.inputs[0])
        link(q.outputs[0],rough)
    previous = p.inputs["Normal"].links[0].from_socket if p.inputs["Normal"].is_linked else None
    bump(p,grit,depth,.23,previous)


def canopy(m, p):
    # A separate backside colour is important for plane trees in direct sun.
    name = m.name
    if re.search("花瓣|花丝|花蕊|水面|落叶|枯叶|花梗|树枝|树皮|树身|果实|叶脉|彩钢|张拉膜",name):
        return False
    if not re.search("叶色|色叶|新叶|树叶|绿篱叶|树冠|竹叶|树种|枫掌|枝叶|石楠|柳叶|灌木叶|灌丛叶|掌状叶|阔叶|梧桐叶|枫叶|嫩叶|初生叶|leaves|twig|shrub_02|黄杨 · 日照",name,re.I):
        return False
    nodes(m)
    trans=next((n for n in N if n.type=="BSDF_TRANSLUCENT"),None)
    group_node=next((n for n in N if n.type=="GROUP" and n.inputs.get("Alpha") and n.inputs.get("Diffuse")),None)
    if not trans and group_node is None and not p:
        return False
    value = .39 if "行道" in name or "梧桐" in name else .24 if "篱" in name or "黄杨" in name else .32
    m["HHUC_leaf"] = value
    if p:
        p.inputs["Specular IOR Level"].default_value=.19
        if not p.inputs["Roughness"].is_linked:
            p.inputs["Roughness"].default_value=max(.61,p.inputs["Roughness"].default_value)
    if trans:
        back = trans.inputs[0]
        if not back.is_linked:
            m["HHUC_back"] = list(back.default_value)[:3]
            # Veins and areas of varying thickness, without adding an emissive term.
            f=noise(node("NewGeometry",-1550,-900).outputs["Position"],16.,-1310,-840,2)
            color=node("MixRGB",-655,-742)
            color.inputs[1].default_value=tuple(.73*c for c in back.default_value[:3])+(1.,)
            color.inputs[2].default_value=tuple(min(1.,c*1.2) for c in back.default_value[:3])+(1.,)
            link(f,color.inputs[0])
            link(color.outputs[0],back)
        for l in trans.outputs[0].links:
            if l.to_node.type=="MIX_SHADER" and not l.to_node.inputs[0].is_linked:
                l.to_node.inputs[0].default_value=value if l.to_socket==l.to_node.inputs[2] else 1-value
    elif group_node:
        # Keep the original normal, alpha cutouts and front surface of scanned cards.
        output = next(n for n in N if n.type=="OUTPUT_MATERIAL")
        original=output.inputs[0].links[0].from_socket
        diffuse,alpha=group_node.inputs["Diffuse"],group_node.inputs["Alpha"]
        if diffuse.is_linked and alpha.is_linked:
            q=node("BsdfTranslucent",30,-680)
            col=mult(diffuse.links[0].from_socket,"efffc3",1,-240,-725)
            link(col,q.inputs[0])
            amount=node("Math",5,-458)
            amount.operation="MULTIPLY"
            amount.inputs[1].default_value=value*.62
            link(alpha.links[0].from_socket,amount.inputs[0])
            mix=node("MixShader",352,-136)
            link(amount.outputs[0],mix.inputs[0])
            link(original,mix.inputs[1])
            link(q.outputs[0],mix.inputs[2])
            link(mix.outputs[0],output.inputs[0])
    elif p:
        # Hand-modelled maple, bamboo and hedge leaves have solid geometry
        # and no alpha map. Pass incident light through the same pigment.
        surface=next(n for n in N if n.type=="OUTPUT_MATERIAL").inputs[0]
        original=surface.links[0].from_socket
        pigment=p.inputs["Base Color"]
        back=node("BsdfTranslucent",15,-620)
        if pigment.is_linked:
            link(pigment.links[0].from_socket,back.inputs["Color"])
        else:
            back.inputs["Color"].default_value=pigment.default_value
        mixed=node("MixShader",365,-180)
        mixed.inputs[0].default_value=value
        link(original,mixed.inputs[1])
        link(back.outputs[0],mixed.inputs[2])
        link(mixed.outputs[0],surface)
    return True


counts={"leaves":0,"finishes":0}
for m in list(bpy.data.materials):
    if not m.node_tree or not m.users:
        continue
    p=next((n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"),None)
    if canopy(m,p):
        counts["leaves"]+=1
    elif p:
        profile=finish_profile(m,p)
        if profile:
            surface_wear(m,p,profile)
            counts["finishes"]+=1
print("HHUC FINISHES",counts,flush=True)
