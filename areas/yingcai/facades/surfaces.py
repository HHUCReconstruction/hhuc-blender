# New shading data belongs only to the rebuilt facade and roof meshes.
def separate(key):
    m = M[key].copy()
    m.name = key + " · V6"
    M[key] = m
    nodes(m)
    return N.get("Principled BSDF")


mat("英才 | 门厅净玻", "afc6c4", .064)
grain("英才 | 卷材搭边", "383735", "534f4b", 0.9, 2.8, 0.003)
grain("英才 | 窗下积灰", "615850", "ada69f", 0.72, 6, 0.0012)
grain("英才 | 窗帘背光", "606967", "a7a69d", 0.71, 4, 0.0003)
grain("英才 | 旧白窗帘", "8b8982", "c3b9a6", 0.54, 7.7, 0.00051)
for key in [iv, wt, rf, "英才 | 斑驳卷材"]:
    p = separate(key)
    src0 = p.inputs["Base Color"].links[0].from_socket
    tex = node("TexCoord", -1810, -1220)
    vec = node("VectorMath", -1510, -1170)
    vec.operation = "MULTIPLY"
    wallmat = key in [iv, wt]
    vec.inputs[1].default_value = (2.91, 2.91, 0.35) if wallmat else (0.624, 0.624, 1)
    link(tex.outputs["Object"], vec.inputs[0])
    n0 = noise(vec.outputs[0], 1, -1190, -1120, 5)
    n1 = noise(tex.outputs["Object"], 0.42, -1234, -1520, 6)
    mask0 = ramp(n0, "755f4c" if wallmat else "524136", "fffefb", -928, -1211, 0.258, 0.617)
    mask1 = ramp(n1, "867a6c" if wallmat else "746356", "fffefa", -911, -1611, 0.339, 0.661)
    fac = 0.26 if wallmat else 0.55
    t = mult(src0, mask0, fac, -530, -1108)
    link(mult(t, mask1, 0.28 if wallmat else 0.48, -277, -1243), p.inputs["Base Color"])
    for nd in N:
        if nd.type == "TEX_BRICK":
            if wallmat:
                nd.inputs["Mortar Size"].default_value = 0.0036
                nd.inputs["Mortar"].default_value = rgb("7e736a")
            else:
                nd.inputs["Mortar Size"].default_value = 0.009
                nd.inputs["Color1"].default_value = rgb("a59582")
                nd.inputs["Color2"].default_value = rgb("bbae9c")
for j in range(14):
    p = separate(gl + str(j))
    if j < 7:
        p.inputs["Coat Weight"].default_value = 0.19
        p.inputs["Roughness"].default_value = 0.246
        p.inputs["Base Color"].default_value = rgb(
            ["454747", "525e62", "697475", "2d3337", "757671", "525956", "565452"][j]
        )
    elif j < 10:
        p.inputs["Roughness"].default_value = 0.219
        p.inputs["Coat Weight"].default_value = 0.175
        p.inputs["Base Color"].default_value = rgb(["302b29", "473d33", "222529"][j - 7])
    else:
        p.inputs["Coat Weight"].default_value = 0.131
        p.inputs["Roughness"].default_value = 0.247
        p.inputs["Metallic"].default_value = 0.14
    p.inputs["Coat Roughness"].default_value = 0.225
    # Small variations in reflected sky across individual panes.
    tex = node("TexCoord", -1380, -647)
    map0 = node("VectorMath", -1163, -647)
    map0.operation = "MULTIPLY"
    map0.inputs[1].default_value = (1.02, 1.02, 0.227)
    link(tex.outputs["Object"], map0.inputs[0])
    t = noise(map0.outputs[0], 2.87, -870, -638, 3)
    bump(p, t, 0.007, 0.3)
p = separate("英才 | 烟蓝板")
p.inputs["Base Color"].default_value = rgb("202e3c")
p.inputs["Metallic"].default_value = 0.65
p.inputs["Roughness"].default_value = 0.243
