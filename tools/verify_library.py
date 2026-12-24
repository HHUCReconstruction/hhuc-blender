"""Reopen the static campus in background mode and test the library control groups."""
import json
from math import sin
from pathlib import Path

import bpy


def verify():
    scene = bpy.context.scene
    control = scene.objects["HHUC · 环境控制"]
    sun = scene.objects["若水路 · 夏日穿林光"]
    report = {"library": json.loads(control["核验"]), "states": []}
    assert not bpy.data.actions and not bpy.data.cameras and not scene.timeline_markers
    assert not report["library"]["surface_conflicts"]
    assert not report["library"]["vegetation_conflicts"]
    assert report["library"]["alignment"]["mast_feet"] == 4
    assert report["library"]["stairs"] == {"steps":16,"openings":3}
    assert report["library"]["east_return"] == {"recessed_windows":3,"post_base_corners":4}
    assert report["library"]["north_openings"] == 4
    assert report["library"]["windows"] == {
        "opened":134, "tested":8, "tables":69, "shelves":68, "lights":18}
    covers = report["library"]["covers"]
    assert covers["covers"] == 14 and covers["samples"] == 1120
    assert covers["highest_mm"] < .08 and covers["lowest_mm"] > -4.1
    facades = [o for o in scene.objects if "可透视窗组" in o]
    assert len(facades) == 8 and sum(o["可透视窗组"] for o in facades) == 174
    for obj in facades:
        used = {obj.data.materials[f.material_index].name for f in obj.data.polygons}
        assert "馆内 | 烟灰窗玻璃" in used and "黑色密封胶" not in used, obj.name
        assert not any(name.startswith("阅览 · 远窗微光") for name in used), obj.name
    assert sum("六席长桌" in o.name for o in scene.objects) == 137
    assert sum("三跨双面书架" in o.name for o in scene.objects) == 156
    assert scene.objects["架空检修管、天沟与屋面栏杆"]["退台外机"] == 3
    for name in ("东廊 · 黄色信箱与独立底座","东翼 · 题词墙圆端三层窄窗"):
        assert scene.objects[name].visible_get() and not scene.objects[name].hide_render
    assert report["library"]["approach"] == {
        "plaza":1326,"bend":13,"east_walk":40,"west_apron":433,"court_link":560}
    roads = ("路面 | 沥青","广场西路 · 补面沥青")
    for name in roads:
        nodes = bpy.data.materials[name].node_tree.nodes
        shader = nodes["Principled BSDF"]
        asphalt = nodes["柏油路面"]
        assert all(shader.inputs[k].links[0].from_node == asphalt for k in ("Roughness","Normal"))
        wet_mix = shader.inputs["Base Color"].links[0].from_node
        assert wet_mix.inputs[1].links[0].from_node == asphalt
        maps = [n.image for n in asphalt.node_tree.nodes if n.type=="TEX_IMAGE"]
        assert len(maps) == 6 and all(im.packed_file for im in maps)
        assert {im.name for im in maps} == {"asphalt_02_"+suffix for suffix in (
            "diff_1k.jpg","rough_1k.jpg","disp_1k.png")}
    station = [o for o in scene.objects if o.name.startswith("基站塔 · ")]
    assert len(station)==5 and all(o.visible_get() and not o.hide_render for o in station)
    owners = [o.data for o in scene.objects if o.type == "LIGHT"] + [sun, scene.world.node_tree]
    owners.extend(m.node_tree for m in bpy.data.materials if m.node_tree and m.users)
    curves = [fc for o in owners if o.animation_data for fc in o.animation_data.drivers]
    # Only the library circuits share the following per-group on/off test.
    # Teaching rooms can be unoccupied at night, independently of this panel.
    fixture_group = scene.objects["二楼 · 轨道射灯"].users_collection[0]
    lamps = [o for o in fixture_group.objects if o.type == "LIGHT"]
    assert len(curves) > 130 and len(lamps) == 135
    assert all("灯组" in lamp for lamp in lamps)
    assert sum(lamp.name.startswith("校史陈列馆 · 展墙洗光") for lamp in lamps) == 4
    report["drivers"], report["lamps"] = len(curves), len(lamps)

    def update():
        control.update_tag()
        bpy.context.view_layer.update()
        assert all(fc.driver.is_valid and fc.is_valid for fc in curves)

    def socket(material, name):
        nodes = bpy.data.materials[material].node_tree.nodes
        return nodes["Principled BSDF"].inputs[name].default_value

    def state(hour, season, cloud, wet, temp):
        keys = ["当地时间", "季节", "云量", "地表湿度", "图书馆 · 灯带暖色"]
        for key, value in zip(keys, [hour, season, cloud, wet, temp]):
            control[key] = float(value)
        update()
        data = dict(
            hour=hour, season=season, clouds=cloud, wetness=wet,
            sun=sun.data.energy, sun_angle=sun.rotation_euler[0],
            azimuth=sun.rotation_euler[2], disk=sun.data.angle,
            sky=scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value,
            gallery=scene.objects["东廊 · 檐下灯"].data.energy,
            wall=scene.objects["二楼 · 轨道射灯"].data.energy,
            reading=scene.objects["阅览 · 吸顶格栅灯组"].data.energy,
            reader=socket("馆内 | 读卡灯","Emission Strength"),
            pavement=socket("馆外 | 方砖步道", "Coat Weight"),
            asphalt=[socket(road,"Coat Weight") for road in roads],
            strip=list(socket("馆外 | 檐口蓝白灯带", "Emission Color")),
            leaves=list(socket("馆外 | 盆栽叶0", "Base Color")),
        )
        report["states"].append(data)
        return data

    for strength in (0.0,1.5,1.0):
        control["图书馆 · 岁月痕迹"] = strength
        update()
        for name in ("馆 | 白色小面砖","馆 | 灰色踏面","图书馆 · 校训旧铜字"):
            weather = bpy.data.materials[name].node_tree.nodes["使用痕迹"]
            assert abs(weather.inputs[2].default_value-strength)<0.0001
    morning = state(9, 1, 0, 0, 0)
    afternoon = state(15, 1, 0, 0, 0)
    noon = state(12, 1, 0, 0, 0)
    assert sin(morning["azimuth"]-noon["azimuth"])>0>sin(afternoon["azimuth"]-noon["azimuth"])
    control["晴天直射光"] = 0.0
    indirect = state(12, 1, 0, 0, 0)
    assert indirect["sun"] == 0 and indirect["sky"] == noon["sky"]
    control["晴天直射光"] = 1.0
    control["天空散射光"] = 0.0
    direct = state(12, 1, 0, 0, 0)
    assert direct["sun"] == noon["sun"] and direct["sky"] < noon["sky"]*0.1
    control["天空散射光"] = 1.0
    cloudy = state(12, 1, 1, 1, 0)
    assert cloudy["sky"] > noon["sky"] and cloudy["disk"] > noon["disk"]
    winter = state(12, 3, 0, 0, 0)
    night = state(21, 2, 0.3, 0.45, 1)
    assert noon["sun"] > cloudy["sun"] > night["sun"] and noon["sun_angle"] < winter["sun_angle"]
    assert all(night[k] > noon[k] > 0 for k in ("wall", "gallery", "reading","reader"))
    assert cloudy["pavement"] > 0.7 > noon["pavement"]
    assert min(cloudy["asphalt"]) > 0.7 and max(noon["asphalt"]) == 0
    assert night["strip"][0] > noon["strip"][0] and noon["leaves"] != night["leaves"]
    groups = sorted({o["灯组"] for o in lamps})
    for group in groups:
        control[group] = 0.0
        update()
        for lamp in lamps:
            assert (lamp.data.energy < 0.001) == (lamp["灯组"] == group), lamp.name
        control[group] = 1.0
    for key, material in [("图书馆 · 门禁", "馆内 | 读卡灯"), ("图书馆 · 轮廓", "馆外 | 檐口蓝白灯带")]:
        update()
        assert socket(material, "Emission Strength") > 0
        control[key] = 0.0
        update()
        assert socket(material, "Emission Strength") == 0
        control[key] = 1.0
    report["lamp_groups"] = groups
    report["lights_individually_controllable"] = True
    return report


if __name__ == "__main__":
    if not bpy.app.background or not bpy.data.filepath:
        raise RuntimeError("Load the campus in background mode. This check never saves the model.")
    result = verify()
    output = Path(bpy.data.filepath).parent / "logs" / "library-checked.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2), "utf8")
    print("REOPEN VERIFIED", result["drivers"], result["lamps"], flush=True)
