"""Check wall materials and drainage distances without writing the Blender file."""
import bpy
import numpy as np


def verify():
    scene = bpy.context.scene
    control = scene.objects["HHUC · 环境控制"]
    channel = "为学楼 · 外墙岁月痕迹"
    saved = control[channel]
    library = control["图书馆 · 岁月痕迹"]
    group = bpy.data.node_groups["图书馆 · 表面使用痕迹 / wall"]
    walls = [mat for mat in bpy.data.materials if "HHUC_runoff" in mat]
    assert len(walls) == 6, [mat.name for mat in walls]
    assert all(.08 <= mat["HHUC_runoff"] <= .14 for mat in walls)
    for mat in walls:
        assert 0 < mat["HHUC_variation"] <= .025,mat.name
    for mat in walls + [bpy.data.materials[name] for name in
                        ("为学 | 暖白粉刷","为学 · 连廊蓝色防滑层","为学 · 外廊绿色防滑层")]:
        layer=next(n for n in mat.node_tree.nodes if n.label=="日晒与局部积灰")
        value=layer.inputs[2].links[0].from_node.inputs["To Min"].default_value
        assert abs(1-value-mat["HHUC_variation"]) < .0001 and value > .9, mat.name
    found = set()
    count = 0
    for ob in scene.objects:
        if ob.type != "MESH":
            continue
        slots = {i: slot.material for i, slot in enumerate(ob.material_slots)
                 if slot.material in walls}
        if not slots:
            continue
        mesh = ob.data
        used = {f.material_index for f in mesh.polygons}.intersection(slots)
        if not used:
            continue
        found.update(slots[i] for i in used)
        assert mesh.uv_layers[0].active_render, ob.name
        assert mesh.uv_layers[1].name == "HHUC_Drips", ob.name
        rain = mesh.attributes["雨水起点"]
        assert rain.domain == "FACE" and rain.data_type == "FLOAT", ob.name
        tops = np.empty(len(mesh.polygons), np.float32)
        sizes = np.empty(len(mesh.polygons), np.int32)
        indices = np.empty(len(mesh.loops), np.int32)
        xyz = np.empty(3 * len(mesh.vertices), np.float32)
        uv = np.empty(2 * len(mesh.loops), np.float32)
        rain.data.foreach_get("value", tops)
        mesh.polygons.foreach_get("loop_total", sizes)
        mesh.loops.foreach_get("vertex_index", indices)
        mesh.vertices.foreach_get("co", xyz)
        mesh.uv_layers[1].data.foreach_get("uv", uv)
        z = np.asarray(ob.matrix_world)[2]
        height = (xyz.reshape(-1, 3) @ z[:3] + z[3])[indices]
        distance = np.maximum(0., np.repeat(tops, sizes) - height)
        assert np.isfinite(uv).all() and distance.max() > .03, ob.name
        assert np.allclose(uv[::2], distance, atol=.0001), ob.name
        count += 1
    assert found == set(walls) and count >= 65, count

    def set_age(value):
        control[channel] = value
        control.update_tag()
        bpy.context.view_layer.update()

    try:
        for value in (0., 1., 1.5):
            set_age(value)
            assert control["图书馆 · 岁月痕迹"] == library
            for mat in walls:
                nodes = mat.node_tree.nodes
                layer = nodes["为学外墙风化"]
                assert layer.node_tree == group, mat.name
                for i, name in enumerate(("Base Color", "Roughness")):
                    link, = nodes["Principled BSDF"].inputs[name].links
                    assert link.from_socket == layer.outputs[i], mat.name
                amount = layer.inputs["岁月痕迹"].default_value
                assert abs(amount - value * mat["HHUC_runoff"]) < .0001, mat.name
    finally:
        set_age(saved)
    print(f"Weixue wear verified: {count} meshes, {len(walls)} finishes, age {saved}")


if __name__ == "__main__":
    verify()
