"""Run with Blender -b build/HHUC.blend -P tools/verify_ruoshui.py. Never save."""
import bpy
import numpy as np

scene = bpy.context.scene
control = scene.objects["HHUC · 环境控制"]
flag = scene.objects["若水旗台 · 五星红旗"]
sprays = [o for o in scene.objects if o.get("HHUC_spray")]
lights = [o for o in scene.objects if o.type=="LIGHT" and o.name.startswith("若水旱喷 · ")]
assert len(lights)==28 and len(sprays)==3
assert scene.objects["若水旱喷 · 三道箅板与铜喷嘴"]["中列主喷"]==5
assert list(scene.objects["若水旱喷 · 火烧石分块与深色嵌带"]["格栅净长 m"])==[16.36,9.78,16.36]
assert "椭圆铺地 · 三排铸铁排水箅" not in scene.objects
# Keep the foot wide and in the soil. A perspective-traced occluder used
# to make the right side end in a point and leave a gap under the signature.
rock = scene.objects["若水广场 · 原笔阴刻与圆拱石背"]
points = np.empty((len(rock.data.vertices),3),"f")
rock.data.vertices.foreach_get("co",points.ravel())
ground = points @ np.array(rock.matrix_world[2][:3]) + rock.matrix_world[2][3]
toe = points[(ground>-.05) & (ground<.08),0]
assert ground.min()<-.1 and np.ptp(toe)>2.61 and toe.max()>1.27
paint = np.empty(len(rock.data.polygons),"i")
rock.data.polygons.foreach_get("material_index",paint)
assert np.count_nonzero(paint==rock.data.materials.find("碑文 | 描金"))==rock["刻金面数"]==24231
assert rock.data.materials[0].get("HHUC_ruoshui_span")>=3.5
flank = [o for o in scene.objects if o.name.startswith("若水广场 · 入土配石")]
assert len(flank)==3
assert all(min((o.matrix_world@v.co).z for v in o.data.vertices)<0 for o in flank)
print("STONE VERIFIED",rock["刻金面数"],"gilded faces, foot width",np.ptp(toe))
trees = [o for o in scene.objects if "若水树根标高" in o]
collars = scene.objects["林下乔木 · 主干和分杈"]
assert len(trees)==collars["连续树干数量"]==31
assert all(-.1<o.matrix_world.translation.z<0 for o in trees)
assert not any(o.name.startswith("tree_small_02") and o.matrix_world.translation.z>4.4
               for o in collars.users_collection[0].objects)
print("GROVE VERIFIED",len(trees),"continuous trunks")
for material in bpy.data.materials:
    if not material.get("HHUC_ruoshui_span"):
        continue
    images = [n for n in material.node_tree.nodes if n.type=="TEX_IMAGE"]
    tiles = {n.label:n.image for n in images if n.label.startswith("RS_")}
    # Alternate brick projection must reuse the same packed pigment.
    assert all(n.image in tiles.values() for n in images)
    expected = {"RS_D"} if material.name.startswith("若水国旗") else {"RS_D","RS_N","RS_R"}
    if material.name == "若水广场 · 夏草":
        expected.add("RS_G")
    assert set(tiles)==expected
    assert all(i.packed_file and min(i.size)>=512 for i in tiles.values())
    assert all(i.colorspace_settings.name=="Non-Color" for k,i in tiles.items() if k!="RS_D")


verge = scene.objects["若水草坪 · 汀步缝与弧形路缘草簇"]
assert verge["草簇数"] == len(verge.data.vertices)//15 > 1500
for key,region in [("英才 | 米白竖条面砖 · V6","wall"),("馆 | 白色小面砖","wall"),
                   ("路面 | 沥青","road"),("若水园路 · 红灰双砖编织","walk")]:
    material = bpy.data.materials[key]
    assert material.get("HHUC_exterior_field")==region,key
    p = material.node_tree.nodes.get("Principled BSDF")
    assert p.inputs["Base Color"].links[0].from_node.label=="连续使用痕迹"
    if region=="wall":
        assert p.inputs["Specular IOR Level"].default_value<=.241
print("FIELD VERIFIED",verge["草簇数"],"tufts",sum(bool(m.get("HHUC_exterior_field")) for m in bpy.data.materials),"finishes")


def vertices(ob,frame):
    scene.frame_set(frame)
    mesh = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    pos = np.empty((len(mesh.vertices),3),"f")
    mesh.vertices.foreach_get("co",pos.ravel())
    return pos


state = control["若水喷泉"],control["当地时间"],scene.frame_current
try:
    assert state[0] == 1, "The delivered scene should spray in daylight"
    for mode,hour,on,lit in [(1,10,True,False),(1,21,True,True),(-1,10,False,False),
                             (-1,21,True,True),(0,21,False,False),(0,12,False,False)]:
        control["若水喷泉"] = mode
        control["当地时间"] = float(hour)
        control.update_tag()
        bpy.context.view_layer.update()
        assert all(o.hide_render!=on and o.hide_viewport!=on for o in sprays)
        assert all((o.data.energy>0)==lit for o in lights)
        if on:
            for ob in sprays:
                if "低雾" in ob.name:
                    assert np.max(abs(vertices(ob,1)-vertices(ob,745)))>1
                else:
                    assert np.max(abs(vertices(ob,1)-vertices(ob,7)))>.01
    pos = np.stack([vertices(flag,t) for t in (1,8,16,24,32,40,48,60,80)])
    uv = flag.data.uv_layers.active.data
    u = np.zeros(pos.shape[1])
    for loop in flag.data.loops:
        u[loop.vertex_index] = uv[loop.index].uv.x
    travel = np.ptp(pos,axis=0)
    assert (u==0).sum()==65 and np.max(travel[u==0])<.00001
    assert .22 < np.max(travel[u>.99]) < 1.12
    print("RUOSHUI VERIFIED",len(sprays),"sprays",len(lights),"wet lights",
          "hoist travel",np.max(travel[u==0]),"fly travel",np.max(travel[u>.99]),flush=True)
finally:
    control["若水喷泉"],control["当地时间"],frame = state
    control.update_tag()
    scene.frame_set(frame)
