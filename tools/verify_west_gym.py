"""Ray checks for open dormitory landings, upper glazing and gym circulation."""
from pathlib import Path
import sys
from math import pi

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))
from cameras import WORLD, pose


def verify():
    s = bpy.context.scene
    gym = WORLD @ pose(-183.05, 9.8, pi)
    dg = bpy.context.evaluated_depsgraph_get()

    def cast(xf, p, ray, limit):
        ok, loc, _, _, ob, _ = s.ray_cast(dg, xf @ Vector(p), xf.to_3x3() @ Vector(ray), distance=limit)
        if ok:
            return ob.name, xf.inverted() @ loc
        return None

    def clear(xf, p, ray, limit):
        found = cast(xf, p, ray, limit)
        assert not found, (p, found)

    for k, x, y in ((2, 67.67, 194.58+12.65*.75), (3, 67.46, 160.91+12.54*.75)):
        prefix = str(k)+" 号楼 · "
        for i in range(1,6):
            z = .303+3.12*i
            for dy in (-.59,.05,.61):
                # No generic wall or black window card is permitted across the threshold.
                start = x-1.85 if k==2 else x-1.06
                clear(WORLD, (start,y+dy,z+1.432), (1,0,0), 5.6)
                if k==3:
                    name, loc = cast(WORLD, (x-1.85,y+dy,z+1.432), (1,0,0), .86)
                    assert name.startswith(prefix) and abs(loc.x-x+1.22)<.11
                name, loc = cast(WORLD,(x-.491,y+dy,z+.613),(0,0,-1),.8)
                assert name.startswith(prefix) and abs(loc.z-z)<.015
            for sign in (-1,1):
                if k==2:
                    clear(WORLD, (x-.447, y, z+1.327),(0,sign,0),2.17)
                clear(WORLD, (x-.357,y,z+.312),(0,sign,0),1.59)
                name, loc = cast(WORLD, (x-.357,y,z+.63),(0,sign,0),1.6)
                assert name.startswith(prefix) and 1.14 < abs(loc.y-y) < 1.22
            clear(WORLD,(x-1.87,y+.379,z+.31),(1,0,0),2.49)
        name, loc = cast(WORLD, (x-2.3,y+.28,1.11), (1,0,0), 2.8)
        assert name.startswith(prefix) and .04 < loc.x-x < .22, (name,loc)

    # No.4 has a recessed flat window, not the projecting corner of Nos.2 and 3.
    end4 = s.objects["4 号楼 · 楼体、山墙、楼梯窗及屋顶"]
    west = 90.47-38.48/2
    local = end4.matrix_world.inverted() @ WORLD
    for i in range(6):
        z = .303+3.12*i
        for offset in (-.183, .183):
            p = Vector((west-1.8, 129.11+8.54/2-.189+offset, z+1.71))
            ok, q, _, face = end4.ray_cast(local @ p, local.to_3x3() @ Vector((1,0,0)), distance=2.2)
            assert ok and end4.data.materials[end4.data.polygons[face].material_index].name.startswith("窗玻璃 | ")
            assert .10 < (local.inverted() @ q).x-west < .19, (i, q)
    for vertex in end4.data.vertices:
        p = local.inverted() @ vertex.co
        if 129.5 < p.y < 137.5 and .31 < p.z < 18.86:
            assert p.x > west-.10, ("No.4 west projection", p)

    # Use the full scene, including legacy infills, instead of just the new meshes.
    for side in (-1,1):
        for h in (.27,1.58,2.13):
            clear(gym,(0,6.31,.504+h),(side,0,0),15.74)
            clear(gym,(0,4.4,6.348+h),(side,0,0),15.89)
            for x in (15.19,15.89,16.57):
                clear(gym,(side*x,4.4,6.348+h),(0,1,0),16.62)
        for z in (9.56,13.47):
            for y in (17.131,20.911,24.691,32.251,36.031):
                name, loc = cast(gym, (side*13.59,y,z),(side,0,0),5)
                assert name.endswith("两翼入口及端窗洞口") and abs(abs(loc.x)-18.119)<.012, (name,loc)
        for x in (-7.93,7.93):
            for i in range(12):
                y = 29+side*(9.98+i*.75+(.0 if i<7 else 1.016)+.566)
                name, loc = cast(gym,(x,y,12.2),(0,0,-1),6.2)
                assert name.endswith("横廊与阶梯") and abs(loc.z-(6.348+.505+.34*i+(.17 if i==6 else .51 if i>=7 else 0)))<.01,(loc,name)
        # A continuous level landing separates the seventh and eighth rows.
        for x in (-11, -7.93, 0, 7.93, 11):
            y = 29+side*(9.98+5.758)
            name, loc = cast(gym, (x,y,10.4), (0,0,-1), 1.5)
            assert name.endswith("横廊与阶梯") and abs(loc.z-9.233)<.006, (name,loc)
        seats = s.objects["文体馆内 · %s区橙色连排座椅" % ("北" if side<0 else "南")]
        assert (seats["下段排数"], seats["上段排数"], seats["中央下段排数"]) == (7,5,4 if side<0 else 7)
        xf = seats.matrix_world.inverted() @ gym
        # Probe a seat in each of the three banks on every row, including the
        # three rows that must be absent behind the north rostrum.
        for i in range(12):
            y = 29+side*(9.98+i*.75+(1.016 if i>=7 else 0)+.443)
            z = 6.348+.505+.34*i+(.51 if i>=7 else 0)
            for x in (-11.525, .259, 11.525):
                p = xf @ Vector((x,y,z+.79))
                hit, q, _, _ = seats.ray_cast(p, xf.to_3x3() @ Vector((0,0,-1)), distance=.55)
                expected = not (side<0 and i<3 and abs(x)<7.25)
                assert hit==expected, (seats.name, i, x, hit)
                if hit:
                    assert .42 < (xf.inverted() @ q).z-z < .46, (seats.name, i, x, q)
        for x in (2.36,6.61,11.39):
            for y in (23.14,28.23,32.52,35.81):
                name, loc = cast(gym,(side*x,y,9.86),(0,0,-1),4.1)
                assert name.endswith(("枫木运动地板","红褐边带")) and abs(loc.z-6.348)<.008, (name,loc)
    assert len([o for o in s.objects if o.name.startswith("文体馆内场 · 灯组 ")])==30
    for v, height in ((-.5,.505),(.90,1.015)):
        name, loc = cast(gym,(6.95,19.02-v,8.33),(0,0,-1),1.9)
        assert "北侧主席台" in name and abs(loc.z-6.348-height)<.006, (name,loc)
    for x, depth in ((1.62,6.4175),(-.84,6.4175),(2.156,6.375)):
        name, loc = cast(gym,(x,-5.5,1.49),(0,-1,0),1.2)
        assert "梯下嵌门" in name and abs(loc.y+depth)<.003, (name,loc)
    for side in (-1,1):
        clear(WORLD,(238.605,151.37,1.4),(0,side,0),8.2)
    for y in (148.25, 149.47, 150.55):
        clear(WORLD, (237.3,y,.8), (1,0,0), 9.0)
    verge = []
    inv = WORLD.inverted()
    for ob in s.objects:
        if ob.name.startswith("组团 · 灌木"):
            x, y, _ = inv @ ob.matrix_world.translation
            if 241 < x < 245 and 147.1 < y < 156:
                assert y > 151.9, (ob.name, x, y)
                verge.append(ob.name)
    assert len(verge) >= 7, verge
    # The curved exterior window lining must not project into the corridors.
    for side in (-1,1):
        for y in (5.22,7.68,7.94):
            for z in (.83,1.64,3.81):
                name, loc = cast(gym,(15.27*side,y,z),(side,0,0),1.81)
                assert "一楼帆船" in name and abs(side*loc.x-16.8435)<.003,(name,loc)
    # The west-hand passage is level through both open leaves and into
    # the multi-purpose room. Probe the entire scene for old solid infill.
    for x in (15.47,15.93,16.39):
        for h in (.23,1.36,2.13):
            clear(gym,(x,6.325,.504+h),(0,1,0),5.61)
        for y in (7.32,8.179,8.42,8.91,10.02):
            name, loc = cast(gym,(x,y,1.21),(0,0,-1),.81)
            assert abs(loc.z-.504)<.006,(x,y,name,loc)
    # Passage to the clear dance circle and an unobstructed projection screen.
    clear(gym,(15.93,13.24,1.96),(-1,0,0),6.79)
    clear(gym,(9.14,13.24,1.96),(0,1,0),8.42)
    for x in (8.34,9.14,9.94):
        name,loc=cast(gym,(x,17.61,2.32),(0,1,0),7.23)
        assert "投影幕" in name and abs(loc.y-24.253)<.008,(name,loc)
        name,loc=cast(gym,(x,22.78,1.77),(0,0,-1),1.04)
        assert "弧形灯光舞台" in name and .809<loc.z<.827,(name,loc)
    for x in (6.84,9.14,11.44):
        name,loc=cast(gym,(x,16.42,1.87),(0,0,-1),1.48)
        assert "地面旋纹" in name and abs(loc.z-.504)<.006,(name,loc)
    assert sum(o.name.startswith("多功能厅 · 场灯 ") for o in s.objects)==12
    screen=s.objects["文体馆内 · 端墙木饰面、立柱和吊屏"]
    led=screen.data.materials["文体馆内 · 熄屏LED模组"]
    surface=led.node_tree.nodes["Principled BSDF"].inputs
    assert surface["Emission Strength"].default_value==0 and max(surface["Base Color"].default_value[:3])<.015
    for y in (26.06,29,31.94):
        for z in (11.37,12.21,13.47):
            name,loc=cast(gym,(15.40,y,z),(1,0,0),2.41)
            assert name==screen.name and abs(loc.x-17.105)<.003,(name,loc)
    print("SCREEN HALL VERIFIED off-state LED modules, west passage, level entry, floor, stage and projector")
    ctrl = s.objects["HHUC · 环境控制"]
    hour = ctrl["当地时间"]
    lamps = [o for o in s.objects if o.name.startswith(("文体馆广场 · 锥笼灯 ", "英才西门 · 树间路灯 "))]
    assert len(lamps)==6
    face = bpy.data.materials["文体馆 · 夜照钛金正面"]
    try:
        for hr, on in ((13,False), (21,True)):
            ctrl["当地时间"] = float(hr)
            ctrl.update_tag()
            bpy.context.view_layer.update()
            for light in lamps:
                assert (light.data.energy > 1)==on, (light.name,hr,light.data.energy)
            glow = face.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value
            assert (glow>.5)==on, (hr,glow)
    finally:
        ctrl["当地时间"] = hour
        ctrl.update_tag()
        bpy.context.view_layer.update()
    print("WEST GYM VERIFIED 10 landings, 6 No.4 windows, 20 high panes, 48 stair treads, "
          "7+5 rows, 2 decks, 2 cross aisles, lobby routes, inset doors, gates and night lights")


if __name__ == "__main__":
    verify()
