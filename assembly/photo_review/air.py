"""One direct solar source, an HDR sky and a bounded outdoor scattering layer."""
ctl=s.objects["HHUC · 环境控制"]
tree=s.world.node_tree
bg=tree.nodes.get("Background")
# Limit the stationary disk in the HDR illumination. The moving sun sets the shadow direction.
source=bg.inputs[0].links[0].from_socket
limit=tree.nodes.new("ShaderNodeVectorMath")
limit.operation="MINIMUM"
limit.label="抑制环境贴图中的第二个太阳"
limit.location=(-120,714)
limit.inputs[1].default_value=(3.25,3.38,3.68)
tree.links.new(source,limit.inputs[0])
tree.links.new(limit.outputs[0],bg.inputs[0])
# Keep the sky blue toward zenith, less saturated near the hazy horizon.
visible=next(n for n in tree.nodes if n.type=="BACKGROUND" and n!=bg)
source=visible.inputs[0].links[0].from_socket
coords=tree.nodes.new("ShaderNodeTexCoord")
coords.location=(-1320,-1570)
sep=tree.nodes.new("ShaderNodeSeparateXYZ")
sep.location=(-1120,-1570)
tree.links.new(coords.outputs["Generated"],sep.inputs[0])
angle=tree.nodes.new("ShaderNodeMath")
angle.location=(-934,-1570)
angle.operation="ABSOLUTE"
tree.links.new(sep.outputs["Z"],angle.inputs[0])
fade=tree.nodes.new("ShaderNodeMapRange")
fade.location=(-755,-1570)
fade.inputs["From Max"].default_value=.42
fade.inputs["To Min"].default_value=.33
fade.inputs["To Max"].default_value=0
tree.links.new(angle.outputs[0],fade.inputs[0])
horizon=tree.nodes.new("ShaderNodeMixRGB")
horizon.location=(-535,-1570)
horizon.inputs[2].default_value=(.82,.856,.912,1)
tree.links.new(fade.outputs[0],horizon.inputs[0])
tree.links.new(source,horizon.inputs[1])
tree.links.new(horizon.outputs[0],visible.inputs[0])

def weather_driver(pin,expression,channels):
    curve=pin.driver_add("default_value")
    dr=curve.driver
    dr.type="SCRIPTED"
    for name,label in channels.items():
        var=dr.variables.new()
        var.name=name
        var.type="SINGLE_PROP"
        var.targets[0].id=ctl
        var.targets[0].data_path='["'+label+'"]'
    dr.expression=expression

# Finite layer, so distant views get air perspective without an infinite world volume.
# UE uses SkyAtmosphere and ExponentialHeightFog instead of importing this Cycles volume.
collection=ctl.users_collection[0]
T=W
name="校园 · 低空薄霭"
mat(name,"ffffff")
out=N.get("Material Output")
L.remove(out.inputs["Surface"].links[0])
scatter=node("VolumeScatter",-145,-520)
scatter.inputs["Color"].default_value=(.73,.835,.958,1)
scatter.inputs["Anisotropy"].default_value=.31
weather_driver(scatter.inputs["Density"],"(.00019+.00021*c+.00008*w)*min(1,max(.07,1.65-abs(h-12)/4.5))",
               {"c":"云量","w":"地表湿度","h":"当地时间"})
link(scatter.outputs[0],out.inputs["Volume"])
box(97,51,-22,1660,1490,204,name)
medium=flush(name)
medium.display_type="WIRE"
medium.hide_select=True
medium["HHUC_cycles_volume"]=True
# Light fixtures at the rear entrance. Cloud and time remain editable in the saved model.
for k,y in enumerate((-41.05,-37.24)):
    data=bpy.data.lights.new("为学后厅 · 格栅灯盘","AREA")
    data.shape="RECTANGLE"
    data.size=3.1
    data.size_y=1.64
    data.color=(1.,.948,.869)
    light=bpy.data.objects.new(data.name,data)
    # These two large rectangles give the six modelled grilles their bounce.
    # Only the actual grilles should appear in reflections and through glass.
    light.visible_glossy=False
    light.visible_transmission=False
    s.objects["为学后厅 · 台阶、三扇窄窗、落地门和棋格地面"].users_collection[0].objects.link(light)
    light.matrix_world=W@pose(20.29,y,3.55)
    data.energy=36.
    driver=data.driver_add("energy").driver
    driver.type="SCRIPTED"
    var=driver.variables.new()
    var.name="h"
    var.type="SINGLE_PROP"
    var.targets[0].id=ctl
    var.targets[0].data_path='["当地时间"]'
    driver.expression="28+19*min(1,max(0,abs(h-12)-5))"
bpy.context.view_layer.update()
