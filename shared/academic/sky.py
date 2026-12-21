nodes(s.world)
wcam = next(j for j in N if j.type == "BACKGROUND" and j.name != "Background")
cs = wcam.inputs["Color"]
oldcol = cs.links[0].from_socket
sunsky = next(v for v in N if v.type == "TEX_ENVIRONMENT" and "partly" in v.image.name)
day = node("MixRGB", -45, -861)
day.inputs[0].default_value = 0.444
link(sunsky.outputs[0], day.inputs[1])
day.inputs[2].default_value = (0.254, 0.488, 0.893, 1)
smix = node("MixRGB", -188, -420)
link(oldcol, smix.inputs[1])
link(day.outputs[0], smix.inputs[2])
link(smix.outputs[0], cs)
smix.inputs[0].default_value = 1.0
wcam.inputs[1].default_value = 0.984
