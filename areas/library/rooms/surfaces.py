"""Optically thin glazing, coated metal, terrazzo, oak veneer and printed matter."""
channel("a", "图书馆 · 中庭", 1, "门廊、顶棚和回廊")
channel("b", "图书馆 · 阅览", 1, "阅览室与书库照明")
channel("e", "图书馆 · 展廊", 1, "橱窗灯，参考 2023 年 8 月夜景")
channel("r", "图书馆 · 轮廓", 1, "馆名与蓝白线条灯")
channel("l", "图书馆 · 路灯", 1, "东侧路灯")
channel("f", "图书馆 · 白天补光", 0.07, "白天阅览及门厅照明的最低比例")
channel("k", "图书馆 · 门禁", 1, "通行指示灯与刷卡灯")
channel("g", "图书馆 · 展墙", 1, "室内展墙洗墙灯")
channel("t", "图书馆 · 灯带暖色", 0, "0 蓝白，1 暖白，两个状态均见于实拍")
control.update_tag()


def power(owner, path, peak, circuit):
    indoor = circuit in ("a", "b")
    fac = f"(f+(1-f)*{dusk})" if indoor else dusk
    bind(owner, path, f"{peak}*{circuit}*{fac}", circuit + ("f" if indoor else "") + "hs")


def luminous(name, color, peak, circuit):
    p = mat(name, "d4d5cc", 0.36)
    p.inputs["Emission Color"].default_value = rgb(color)
    power(p.inputs["Emission Strength"], "default_value", peak, circuit)
    return name


def glass(name, tone, roughness, haze=0):
    # Two interfaces with Fresnel reflection. The transmitted ray stays straight,
    # including for shadow rays through the laminated skylight and the cabinet doors.
    p = mat(name, "bbcbd2", roughness, 1)
    p.inputs["Base Color"].default_value = rgb("edf4f5")
    trans = node("BsdfTransparent", 0, 340)
    trans.inputs[0].default_value = rgb(tone)
    # Symmetric thin-pane Fresnel. The reverse interface must not trap a ray
    # which already travelled straight through the first surface.
    geo = node("NewGeometry", -1290, 620)
    dot = node("VectorMath", -1070, 620)
    dot.operation = "DOT_PRODUCT"
    link(geo.outputs["Incoming"], dot.inputs[0])
    link(geo.outputs["Normal"], dot.inputs[1])
    last_socket = dot.outputs["Value"]
    for j, (op, v) in enumerate([("ABSOLUTE",0),("SUBTRACT",1),("POWER",5),
                                 ("MULTIPLY",0.96),("ADD",0.04)]):
        edge = node("Math", -850+188*j, 620)
        edge.operation = op
        if op == "SUBTRACT":
            edge.inputs[0].default_value = 1
            link(last_socket, edge.inputs[1])
        else:
            link(last_socket,edge.inputs[0])
            edge.inputs[1].default_value = v
        last_socket = edge.outputs[0]
    mix = node("MixShader", 340, 375)
    link(last_socket, mix.inputs[0])
    transmitted = trans.outputs[0]
    if haze:
        # A little diffuse transmission through the weathered laminate.
        # Unlike a fill light it only scatters what reaches the roof.
        diffuse = node("BsdfTranslucent", -10, 820)
        diffuse.inputs[0].default_value = rgb(tone)
        scatter = node("MixShader", 210, 820)
        scatter.inputs[0].default_value = haze
        link(transmitted, scatter.inputs[1])
        link(diffuse.outputs[0], scatter.inputs[2])
        transmitted = scatter.outputs[0]
    link(transmitted, mix.inputs[1])
    link(p.outputs[0], mix.inputs[2])
    link(mix.outputs[0], N.get("Material Output").inputs[0])
    return name


clear = glass("馆内 | 清玻", "f8fcfb", 0.08)
tinted = glass("馆内 | 烟灰窗玻璃", "d2dbdb", 0.12)
roofglass = glass("馆内 | 蓝灰夹胶采光玻璃", "cedbe3", 0.13, 0.068)
cabinet = glass("馆外 | 橱窗浮法玻璃", "f2f7f5", 0.115, 0.028)
for name, prefix, new in [
    ("门厅 · 斜切蓝灰采光顶、分片板与明框", "馆 | 蓝灰采光板", roofglass),
    ("下沉式入口 · 玻璃门与金属拉手", "玻璃", clear),
    ("临广场东翼 · 三层三开间", "阅览窗", tinted),
    ("东端 · 北墙", "阅览窗", tinted),
    ("五层阅览室 · 八开间逐层出挑", "阅览窗", tinted),
    ("五层阅览室 · 后院通长窗", "阅览窗", tinted),
]:
    slots = s.objects[name].data.materials
    matches = [i for i, m in enumerate(slots) if m.name.startswith(prefix)]
    assert matches, (name, prefix)
    for i in matches:
        slots[i] = M[new]

plaster = "馆内 | 米白乳胶漆"
stonewall = "馆内 | 暖灰石材"
stainless = "馆内 | 缎面不锈钢"
brass = "馆内 | 香槟色氧化铝"
case_frame = "馆外 | 展柜灰色拉丝金属"
case_trim = "馆外 | 展柜折边银灰"
case_lining = "馆外 | 展廊浅灰檐底"
mail_paint = "馆外 | 信箱旧黄烤漆"
mail_post = "馆外 | 信箱深褐立柱"
oak = "馆内 | 蜂蜜色木皮"
floor = "馆内 | 磨光水磨石"
paving = "馆外 | 方砖步道"
leaves = "馆外 | 盆栽叶"
grain(plaster, "d9d6cd", "efece2", 0.81, 5, 0.00032)
grain(stonewall, "c1b7aa", "ded6c7", 0.32, 8, 0.00043)
tile(floor, "9e9d99", "b1b1aa", "777975", 0.81, 0.81, 0.0018)
nodes(M[floor])
p = N.get("Principled BSDF")
p.inputs["Roughness"].default_value = 0.182
p.inputs["Coat Weight"].default_value = 0.36
p.inputs["Coat Roughness"].default_value = 0.155
tile(paving, "aaa9a5", "d2d1ca", "595858", 0.146, 0.146, 0.003)
for name, tone, metal, rough in [
    (stainless, "a9aca9", 0.86, 0.245), (brass, "af9772", 0.77, 0.30),
    ("馆内 | 搪瓷白", "e1e1d8", 0.18, 0.31), ("馆内 | 深红球节点", "812b22", 0.37, 0.35),
    ("馆内 | 藏青门扇", "46545b", 0.21, 0.43), ("馆内 | 钢架灰", "7b8786", 0.43, 0.35),
    ("馆内 | 红管椅", "922c25", 0.28, 0.31), ("馆内 | 椅面", "8e2b25", 0.04, 0.47),
    ("馆内 | 书页", "ede2c8", 0, 0.75),
    (case_frame, "777977", 0.74, 0.31), (case_trim, "a7aaa7", 0.80, 0.28),
    (case_lining, "c4c3b9", 0.16, 0.49), ("馆外 | 展廊檐板", "8b8d8b", 0.64, 0.36),
    (mail_post, "554b43", 0.45, 0.47), ("馆外 | 信箱暗腔", "201d19", 0.19, 0.59),
    ("馆外 | 信箱窗框", "684936", 0.32, 0.38),
    ("馆内 | 深踢脚", "332f2b", 0.06, 0.37),
]:
    p = mat(name, tone, rough, metal)
    if name in (stainless, brass, case_frame, case_trim):
        p.inputs["Anisotropic"].default_value = 0.36
        q = noise(node("TexCoord", -1100, -130).outputs["Object"], 215, detail=2)
        bump(p, q, 0.00008, 0.16)
grain("馆外 | 赭红花盆","632f27","9f5848",0.64,18,0.00023)
p = mat(mail_paint, "d6ae39", 0.39, 0.095)
co = node("TexCoord",-1440,10).outputs["Object"]
link(ramp(noise(co,5.7,detail=3),"c99c24","eac94b"),p.inputs["Base Color"])
bump(p,noise(co,362,-870,-380,2),0.00007,0.14)
p = mat(oak, "af763e", 0.32)
v = node("VectorMath", -1230, 0)
v.operation = "MULTIPLY"
v.inputs[1].default_value = (0.9, 26, 8)
link(node("TexCoord", -1470, 0).outputs["UV"], v.inputs[0])
q = noise(v.outputs[0], 2.3, detail=3)
link(ramp(q, "784e36", "cfa877"), p.inputs[0])
bump(p, q, 0.00019, 0.18)
p.inputs["Coat Weight"].default_value = 0.28
for idx, col in enumerate(("4f6069", "7c3429", "416575", "c7b799", "c4c7bc", "ded4b5",
                           "274350", "8e8566", "7b9892", "a36741", "37534b", "795452")):
    mat(f"馆内 | 装帧 {idx:02}", col, 0.54)
for i, (spring, summer, autumn) in enumerate([
    ("829446", "334820", "a57635"), ("617b33", "4b632c", "b99546"),
    ("98ab58", "5c7638", "bf8a41"), ("71863a", "31441b", "8a582e")
]):
    p = mat(leaves + str(i), summer, 0.58)
    for k, values in enumerate(zip(rgb(spring)[:3], rgb(summer)[:3], rgb(autumn)[:3])):
        a, b, t = (round(n, 5) for n in values)
        bind(p.inputs["Base Color"], "default_value",
             f"{b}+({a}-{b})*max(0,abs(s-2)-1)+({t}-{b})*max(0,1-abs(s-2.28))", "s", k)

# Dry-to-wet transition affects only surfaces exposed to rain.
for name in (paving, "馆 | 广场拼方", "馆 | 灰色踏面", "馆外 | 展廊檐板", mail_paint, "路面 | 沥青",
             "广场西路 · 补面沥青"):
    nodes(M[name])
    p = N.get("Principled BSDF")
    bind(p.inputs["Coat Weight"], "default_value", "0.72*w", "w")
    bind(p.inputs["Coat Roughness"], "default_value", "0.33-0.24*w", "w")
    base = p.inputs["Base Color"]
    if base.is_linked:
        mix = node("MixRGB", -130, -800)
        mix.blend_type = "MULTIPLY"
        mix.inputs[2].default_value = (0.44, 0.48, 0.51, 1)
        link(base.links[0].from_socket, mix.inputs[1])
        link(mix.outputs[0], base)
        bind(mix.inputs[0], "default_value", "w", "w")

warm = luminous("馆内 | 回廊筒灯", "ffe4bf", 7.5, "a")
tube = luminous("馆内 | 阅览灯管", "fff4d9", 7.2, "b")
strip = luminous("馆外 | 檐口蓝白灯带", "83bcff", 11.5, "r")
case_lamp = luminous("馆外 | 橱窗灯管", "ffedce", 4.4, "e")
street_lamp = luminous("馆外 | 路灯灯罩", "ffefca", 10, "l")
