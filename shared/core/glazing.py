def glazing(n, color, refl, blur):
    p = mat(n, color, blur, 0.04)
    tr = node("BsdfTransparent", -360, 570)
    tr.inputs[0].default_value = rgb(color)
    gl = node("BsdfGlossy", -360, 910)
    gl.inputs[0].default_value = rgb("d7e5e9")
    gl.inputs["Roughness"].default_value = blur
    fr = node("Fresnel", -1000, 520)
    fr.inputs[0].default_value = 1.46
    u = node("Math", -651, 465)
    u.operation = "ADD"
    link(fr.outputs[0], u.inputs[0])
    u.inputs[1].default_value = refl
    mx = node("MixShader", 55, 595)
    link(u.outputs[0], mx.inputs[0])
    link(tr.outputs[0], mx.inputs[1])
    link(gl.outputs[0], mx.inputs[2])
    link(mx.outputs[0], N.get("Material Output").inputs[0])


clear9 = "门厅 · 无色夹胶"
curtain9 = "厚德 · 中空玻璃"
tinted = "东区 · 蓝绿幕墙"
