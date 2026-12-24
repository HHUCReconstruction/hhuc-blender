"""Reopen the final campus and check actual material overrides and light states."""
import bpy


def verify():
    s = bpy.context.scene
    ctl = s.objects["HHUC · 环境控制"]
    original = ctl["当地时间"], ctl["季节"]
    lamps = [o for o in s.objects if o.type == "LIGHT" and o.name.startswith("为学正门 · ")]
    fixtures = [o for o in s.objects if "格栅光源" in o]
    assert len(fixtures) == len({o["格栅光源"] for o in fixtures}) == 153
    assert len([o for o in lamps if "楼名投光" in o.name]) == 3
    # A single surface, including the unetched portions of the crest and names.
    pane = s.objects["为学后厅 · 磨砂玻璃与透明校徽校名"].data
    assert [m["HHUC_window"] for m in pane.materials] == ["etched", "clear"]
    assert pane.materials[1]["HHUC_opacity"] < .1 < pane.materials[0]["HHUC_opacity"]
    assert pane.materials[1]["HHUC_roughness"] < pane.materials[0]["HHUC_roughness"]
    etched, clear_glass = pane.materials
    assert .05 < etched["HHUC_frost_cone"] < .25 and "HHUC_frost_cone" not in clear_glass
    blur, = [n for n in etched.node_tree.nodes if n.type == 'BSDF_REFRACTION']
    assert blur.inputs['Normal'].links[0].from_socket.name == 'Incoming'
    assert blur.inputs['Roughness'].is_linked and blur.outputs[0].is_linked
    assert not any(n.type == 'BSDF_REFRACTION' for n in clear_glass.node_tree.nodes)
    panels = [o for o in s.objects if o.type == 'LIGHT' and o.name.startswith('为学后厅 · 格栅灯盘')]
    assert len(panels) == 2 and all(not o.visible_glossy and not o.visible_transmission for o in panels)
    assert all(abs(v.co.y) < .00001 for v in pane.vertices)
    assert abs(sum(f.area for f in pane.polygons) - 2.299 * 2.141) < .0001
    for bottom, top in ((2.08, 2.70), (1.72, 2.07), (1.5, 1.7)):
        clear = sum(f.area for f in pane.polygons
                    if f.material_index == 1 and bottom < f.center.z + 1.005 < top)
        assert .01 < clear < .15, (bottom, top, clear)
    assert all(slot.material.name != "为学 · 窗下磨砂玻璃"
               for slot in s.objects["为学衔接 · 青年之家过厅与南院"].material_slots)
    for key in ("正厅 · 落地玻璃与不锈钢拉手", "为学衔接 · 正厅两侧柱廊与门扇"):
        panes = [slot.material for slot in s.objects[key].material_slots if slot.material.get("HHUC_window")]
        assert len(panes) == 1 and panes[0].name == "为学正门 · 无框白玻", key
    for han in "为学楼":
        obj = s.objects["为学楼原字 · " + han]
        assert obj.type == "MESH" and obj.material_slots[1].material.name == "为学正门 · 楼名字面受光"
        assert all((face.material_index == 1) == (face.normal.z > .999 and face.center.z > .05)
                   for face in obj.data.polygons), han

    def emission(m):
        return m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value

    def hour(t, season):
        ctl["当地时间"], ctl["季节"] = t, season
        ctl.update_tag()
        bpy.context.view_layer.update()

    try:
        for season in (1., -1.):
            for t in (13., 21.):
                hour(t, season)
                night = t == 21.
                assert all((lamp.data.energy > .001) == night for lamp in lamps)
                for label in ("楼名字面受光", "蓝白线灯", "投光灯透镜", "檐底筒灯", "西侧暖光槽", "门厅暖白灯盘"):
                    assert (emission(bpy.data.materials["为学正门 · " + label]) > .001) == night, label
                assert emission(bpy.data.materials["蓝色烤漆楼名"]) == 0
                lit = 0
                for obj in fixtures:
                    tube, = [sl.material for sl in obj.material_slots if sl.material.name.startswith("为学 · 乳白荧光灯管")]
                    on = s.objects[obj["格栅光源"]].data.energy > .01
                    assert on == (emission(tube) > .01), obj.name
                    lit += int(on)
                print("WEIXUE LIGHTS", season, t, len(lamps), "entrance sources,", lit, "of", len(fixtures), "rooms lit")
        hour(18.8, 1.)
        power = s.objects["为学正门 · 楼名投光 为"].data.energy
        hour(21., 1.)
        assert 0 < power < s.objects["为学正门 · 楼名投光 为"].data.energy
    finally:
        hour(*original)


if __name__ == "__main__":
    verify()
