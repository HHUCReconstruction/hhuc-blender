"""An editable Blender rig. All drivers use simple expressions, no load handlers."""
group("200 | 校园环境 · 时间与天气")
control = bpy.data.objects.new("HHUC · 环境控制", None)
collection.objects.link(control)
control.empty_display_type = "PLAIN_AXES"
control.empty_display_size = 0.35
control.hide_render = True
channels = {}


def channel(token, label, value, description, maximum=1.0):
    control[label] = float(value)
    control.id_properties_ui(label).update(
        min=0.0, max=maximum, soft_min=0.0, soft_max=maximum,
        description=description, default=float(value)
    )
    channels[token] = label


channel("h", "当地时间", 13.5, "小时，0–24。黄昏自动开灯。", 24)
channel("s", "季节", 1, "0 春分 · 1 夏至 · 2 秋分 · 3 冬至 · 4 春分，连续过渡", 4)
channel("c", "云量", 0.12, "直射衰减与天空漫射")
channel("w", "地表湿度", 0, "雨后路面与室外金属的水膜")
channel("u", "晴天直射光", 1.0, "晴天太阳的相对强度", 1.6)
channel("v", "天空散射光", 1.0, "不改变天空背景的亮度，独立调整阴影里的天光", 1.8)


def bind(owner, path, expression, variables, index=None):
    curve = owner.driver_add(path) if index is None else owner.driver_add(path, index)
    driver = curve.driver
    driver.type = "SCRIPTED"
    # A copied emissive material can inherit the original circuit's variables.
    for variable in list(driver.variables):
        driver.variables.remove(variable)
    for token in variables:
        var = driver.variables.new()
        var.name = token
        var.type = "SINGLE_PROP"
        var.targets[0].id = control
        var.targets[0].data_path = '["' + channels[token] + '"]'
    driver.expression = expression
    assert len(expression) < 250
    return curve


# Approximate local solar time (31.82° N). The sky and sun fade separately at dusk.
decl = "(0.4091*sin(1.570796*s))"
hour_angle = "((h-12)*0.261799)"
alt = f"(0.5272*sin({decl})+0.8497*cos({decl})*cos({hour_angle}))"
azimuth = f"atan2(-sin({hour_angle}),0.5272*cos({hour_angle})-0.8497*tan({decl}))"
day = "min(1,max(0,(" + alt + "+0.10)*4.5))"
dusk = "(1-min(1,max(0,(" + alt + "+0.05)*7)))"
sun = s.objects["若水路 · 夏日穿林光"]
for obj in list(s.objects):
    if obj.type != "LIGHT" or obj.data.energy <= 0:
        continue
    lamp = obj.data
    if obj == sun:
        bind(lamp, "energy", "7.8*u*max(0," + alt + ")**0.36*(1-0.985*c**1.45)", "hscu")
        bind(lamp, "angle", "0.0093+0.040*c+0.13*c*c", "c")
        lamp.color = (1,0.926,0.809)
        obj.rotation_mode = "XYZ"
        bind(obj, "rotation_euler", "acos(min(1,max(-1," + alt + ")))", "hs", 0)
        bind(obj, "rotation_euler", azimuth + f"+({W.to_euler().z:.6f})", "hs", 2)
    elif lamp.type == "SUN":
        # There is only one solar direction. Keep other regional suns available, disabled.
        lamp.energy = 0
    elif lamp.type == "AREA":
        bind(lamp, "energy", str(round(lamp.energy, 5)) + "*(0.07+0.36*c)*v*" + day, "hscv")

tree = s.world.node_tree
for bg in [n for n in tree.nodes if n.type == "BACKGROUND"]:
    strength = bg.inputs["Strength"]
    orig = strength.default_value
    # The first branch lights the model, the other is the camera sky.
    # Overcast days transfer light from the solar disk to the whole sky.
    if bg == tree.nodes.get("Background"):
        bind(strength, "default_value",f"{orig:.6f}*(0.022+{day}*(0.355+0.62*c)*v)","hscv")
    else:
        bind(strength, "default_value", f"{orig:.6f}*(0.022+0.978*{day})*(1-0.42*c)", "hsc")
    col = bg.inputs["Color"]
    if col.is_linked:
        old = col.links[0].from_socket
        mix = tree.nodes.new("ShaderNodeMixRGB")
        mix.location = (bg.location.x - 195, bg.location.y - 235)
        mix.blend_type = "MULTIPLY"
        mix.label = "暮色 · 夜空"
        mix.inputs[2].default_value = (0.225, 0.39, 0.87, 1)
        tree.links.new(old, mix.inputs[1])
        tree.links.new(mix.outputs[0], col)
        bind(mix.inputs[0], "default_value", "1-" + day, "hs")
