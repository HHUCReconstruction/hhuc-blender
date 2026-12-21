bpy.context.view_layer.update()
# Level, right-handed project datum. The library entrance line is now exactly the X axis.
rot = G.inverted()
for ob in list(s.objects):
    if ob.parent is None:
        ob.matrix_world = rot @ ob.matrix_world
bpy.context.view_layer.update()
# physically lit daytime study
world = bpy.data.worlds.new("晴间多云 | Kloofendal")
s.world = world
world.use_nodes = True
nodes(world)
bg = N.get("Background")
env = node("TexEnvironment", -556, 195)
env.image = imagefile("kloofendal_48d_partly_cloudy_2k.hdr")
t = node("TexCoord", -1160, 150)
mapping = node("Mapping", -945, 160)
mapping.inputs["Rotation"].default_value[2] = radians(39) - 0.123
link(t.outputs["Generated"], mapping.inputs[0])
link(mapping.outputs[0], env.inputs[0])
link(env.outputs[0], bg.inputs[0])
bg.inputs[1].default_value = 0.67
# Hazy daylight sky at camera exposure
out = N.get("World Output")
lp = node("LightPath", -410, -180)
sky = node("Background", 30, -200)
sky.inputs[1].default_value = 2.05
z = node("MixRGB", -218, -238)
z.inputs[0].default_value = 0.145
link(env.outputs[0], z.inputs[1])
z.inputs[2].default_value = (0.46, 0.62, 0.91, 1)
link(z.outputs[0], sky.inputs[0])
mix = node("MixShader", 320, 90)
link(lp.outputs["Is Camera Ray"], mix.inputs[0])
link(bg.outputs[0], mix.inputs[1])
link(sky.outputs[0], mix.inputs[2])
link(mix.outputs[0], out.inputs[0])
s.render.engine = "CYCLES"
s.cycles.samples = 36
s.cycles.use_denoising = True
s.cycles.max_bounces = 5
s.cycles.diffuse_bounces = 2
s.cycles.transparent_max_bounces = 12
s.cycles.adaptive_threshold = 0.031
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
