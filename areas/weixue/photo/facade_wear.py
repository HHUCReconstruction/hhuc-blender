"""P1032240 and the entrance and courtyard panoramas, after opening the windows."""
import numpy as np


# Compare with P1032240, the main entrance and the original gallery views
# 76–78. Retain the mortar and edge deposits but avoid applying three layers
# of broad dirt on top of the white glaze. Do not alter the shared wall group.
WEIXUE_RAIN = {
    "现场 · 为学 为学 | 白釉条砖": .13,
    "为学 | 白釉条砖": .12,
    "现场 · 为学 为学 | 淡蓝腰线": .09,
    "横纹面砖": .12,
    "步廊 | 窄条陶砖": .10,
    "步廊 | 灰蓝立柱": .09,
}


def weixue_tone(scene):
    import bpy
    for mat in bpy.data.materials:
        name=mat.name
        plaster=name=="为学 | 暖白粉刷"
        deck=name in ("为学 · 连廊蓝色防滑层","为学 · 褪色蓝面","为学 · 外廊绿色防滑层")
        skirt=name=="为学 | 浅米护墙砖"
        if name not in WEIXUE_RAIN and not plaster and not deck and not skirt:
            continue
        tree=mat.node_tree
        if name in WEIXUE_RAIN:
            factor=WEIXUE_RAIN[name]
            mat["HHUC_runoff"]=factor
            layer=tree.nodes["为学外墙风化"]
            layer.inputs["岁月痕迹"].driver_add("default_value").driver.expression=f"{factor} * age"
        # Original pigments use mult() for the AO pass, object-space grit and
        # the old vertical stain. Leave normal maps and wetness drivers intact.
        variation=.054 if deck else .024 if plaster or skirt else .021
        mat["HHUC_variation"]=variation
        # The site material inherits a second set of streak and AO mixes
        # (.299, .295, .604) after the original tile nodes. Let the actual
        # overhangs and the independent runoff layer provide this contrast.
        gains=({.76:.14,.44:.105,.38:.16} if deck else
               {.50:.085,.193:0.,.38:.083,.33:.051,.34:.086,
                .299:0.,.295:0.,.604:0.})
        for node in tree.nodes:
            if node.type=="TEX_BRICK" and name in WEIXUE_RAIN:
                # Pale, neutral glaze in the pre-move courtyard photograph.
                # Keep joint spacing and the blue trim independent.
                if "白釉条砖" in name or name=="横纹面砖":
                    for pin,colour in [("Color1",(.788,.798,.81,1.)),
                                       ("Color2",(.858,.866,.875,1.)),
                                       ("Mortar",(.336,.34,.345,1.))]:
                        node.inputs[pin].default_value=colour
                    node.inputs["Mortar Size"].default_value=.00228
            elif node.label=="日晒与局部积灰":
                field=node.inputs[2].links[0].from_node
                field.inputs["To Min"].default_value=1-variation
            elif deck and node.label=="防滑涂层露底":
                node.inputs[0].links[0].from_node.inputs["To Max"].default_value=.115
            elif node.type=="MIX_RGB" and node.blend_type=="MULTIPLY" and not node.inputs[0].is_linked:
                value=round(node.inputs[0].default_value,3)
                if value in gains:
                    node.inputs[0].default_value=gains[value]
    scene.objects["HHUC · 环境控制"].update_tag()
    bpy.context.view_layer.update()


def weixue_wear(scene, additions=None):
    # Reuse the library's wall treatment. Keep building controls independent.
    group = bpy.data.node_groups["图书馆 · 表面使用痕迹 / wall"]
    control = scene.objects["HHUC · 环境控制"]
    channel = "为学楼 · 外墙岁月痕迹"
    if channel not in control:
        control[channel] = 1.0
    control.id_properties_ui(channel).update(
        min=0.0, max=1.5, default=1.0, description="0 关闭外墙风化，1 参考旧照，1.5 加重")
    strength = WEIXUE_RAIN
    coated = set()
    panels = 0
    for obj in scene.objects if additions is None else additions:
        if obj.type != "MESH" or not obj.users_collection:
            continue
        # The street pass uses object-level material overrides. Reading only
        # mesh.materials here would miss the teaching wings and blue bands.
        slots = {i: slot.material for i, slot in enumerate(obj.material_slots)
                 if slot.material and slot.material.name in strength}
        if not slots:
            continue
        part = obj.users_collection[0].name.split(" ")[0]
        assert part in ("21", "26", "27", "28", "35", "37", "221", "222"), obj.name
        mesh = obj.data
        assert mesh.users == 1 and len(mesh.uv_layers) == 1, obj.name
        xyz = np.empty(len(mesh.vertices) * 3, np.float32)
        mesh.vertices.foreach_get("co", xyz)
        world = np.asarray(obj.matrix_world)
        points = xyz.reshape((-1, 3)) @ world[:3, :3].T + world[:3, 3]
        indices = np.empty(len(mesh.polygons), np.int32)
        mesh.polygons.foreach_get("material_index", indices)
        selected = np.flatnonzero(np.isin(indices, list(slots)))
        if not len(selected):
            continue
        # The cut wall panels terminate at the actual opening, even on the
        # taller lecture rooms. Skip narrow reveals and sheltered undersides.
        top = np.zeros(len(mesh.polygons), np.float32)
        for i in selected:
            f = mesh.polygons[int(i)]
            p = points[list(f.vertices)]
            high = p[:, 2].max()
            dx, dy, height = np.ptp(p, axis=0)
            exposed = height > .14 and (max(dx, dy) > .45 or height > 2.8)
            top[i] = high if exposed else high + 3.
            panels += int(exposed)
        rain = mesh.attributes.new("雨水起点", "FLOAT", "FACE")
        rain.data.foreach_set("value", top)
        # UV0 retains the tile courses. UV1.x interpolates metres below the
        # same drip line in UE. Use U only to avoid FBX's flipped V convention.
        face_rows = np.empty(len(mesh.polygons), np.int32)
        mesh.polygons.foreach_get("loop_total", face_rows)
        vid = np.empty(len(mesh.loops), np.int32)
        mesh.loops.foreach_get("vertex_index", vid)
        uv = np.zeros((len(vid), 2), np.float32)
        uv[:, 0] = np.maximum(0., np.repeat(top, face_rows) - points[vid, 2])
        uv[:, 1] = (points[vid, 0] + .63 * points[vid, 1]) * .05
        mesh.uv_layers.new(name="HHUC_Drips", do_init=False).data.foreach_set("uv", uv.ravel())
        mesh.uv_layers.active_index = 0
        mesh.uv_layers[0].active_render = True
        mesh.update()
        for material in slots.values():
            if additions is not None:
                assert "HHUC_runoff" in material, material.name
                continue
            if material.name in coated:
                continue
            coated.add(material.name)
            factor = strength[material.name]
            material["HHUC_runoff"] = factor
            tree = material.node_tree
            shader = tree.nodes["Principled BSDF"]
            layer = tree.nodes.new("ShaderNodeGroup")
            layer.node_tree = group
            layer.name = "为学外墙风化"
            layer.label = "檐下雨痕、窗台积灰和墙脚溅水"
            layer.location = (-120, -1510)
            for j, name in enumerate(("Base Color", "Roughness")):
                socket = shader.inputs[name]
                if socket.is_linked:
                    tree.links.new(socket.links[0].from_socket, layer.inputs[j])
                else:
                    layer.inputs[j].default_value = socket.default_value
                tree.links.new(layer.outputs[j], socket)
            drive = layer.inputs["岁月痕迹"].driver_add("default_value").driver
            age = drive.variables.new()
            age.name = "age"
            age.targets[0].id = control
            age.targets[0].data_path = '["' + channel + '"]'
            drive.expression = f"{factor} * age"
    if additions is None:
        assert coated == set(strength) and panels > 100
        weixue_tone(scene)
    control.update_tag()
    bpy.context.view_layer.update()


weixue_wear(s)
