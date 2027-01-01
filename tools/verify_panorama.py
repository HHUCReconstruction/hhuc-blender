"""Reopen the campus and test the new walkthroughs, reveal depths, and clear apertures."""
import bpy
from math import atan2, pi, sin
from mathutils import Matrix, Vector


def verify_panorama():
    scene = bpy.context.scene

    def pose(x, y, a=0):
        return Matrix.Translation((x,y,0)) @ Matrix.Rotation(a,4,"Z")

    world = pose(0,13.78,-.123).inverted() @ pose(89.5,-71.3,atan2(.844,.536)) @ pose(-63,159,-pi/2)

    depsgraph = bpy.context.evaluated_depsgraph_get()

    def cast(ob, frame, xyz, direction, dist):
        ob = ob.evaluated_get(depsgraph)
        xf = ob.matrix_world.inverted() @ frame
        hit, point, normal, face = ob.ray_cast(xf @ Vector(xyz), xf.to_3x3() @ Vector(direction), distance=dist)
        if hit:
            return (xf.inverted() @ point,ob.data.materials[ob.data.polygons[face].material_index].name)
        return None

    reviewed = [o for o in scene.objects if o.get("全景复核")]
    assert len(reviewed) == 13, [o.name for o in reviewed]
    for ob in reviewed:
        assert ob["全景补面数"] > 0 and ob.data.uv_layers.active and ob.data.users == 1, ob.name
        assert all(slot.material for slot in ob.material_slots), ob.name

    hall = scene.objects["文体馆一楼多功能厅 · 地面旋纹、吸声墙、格栅与双门"]
    for u in (1.17,2.8,5.3):
        for z in (.88,1.97,2.63,3.65):
            pos, _ = cast(hall, world @ pose(-183.05,9.8,pi), (u,7.2,z),(0,1,0),1.4)
            assert pos.y > 8.15, pos

    dining = scene.objects["海苑 · 塔楼、陶板格栅、开孔立面与屋面机组"]
    sea = world @ pose(341.4,206.9)
    for t in (-.58,0,.58):
        for z in (9.45,10.18,11.39):
            assert not cast(dining,sea,(-20.8+t,5.74,z),(0,1,0),4.29)
            assert not cast(dining,sea,(-20.8,10.04+t,z),(1,0,0),19.4)
    for i in range(19):
        hit,mat = cast(dining,sea,(-20.5+i,10.03,10.3),(0,0,-1),1.1)
        assert abs(hit.z-9.364)<.002 and mat=="文体馆内 · 台阶红毯", (hit,mat)

    gate = scene.objects["二号管理站 · 门卫、铁门与廊下"]
    for x in (-.936,0,.936):
        for dx in (-.31,.31):
            for z in (.21,.89,1.65):
                assert not cast(gate,world,(114.94+x+dx,175.96,z),(0,1,0),3.4)

    bin_ob = scene.objects["醉花樱 · 050 和 063 树牌、双口分类箱"]
    frame = world @ pose(254.934,32.876,-.721)
    for x in (-.247,.247):
        for dx in (-.054,0,.054):
            assert not cast(bin_ob,frame,(x+dx,0,1.11),(0,0,-1),.17)
        assert cast(bin_ob,frame,(x+.095,0,1.11),(0,0,-1),.17)

    for i in range(23):
        x = 222.43+i*1.568
        y = 100.38+2.517*sin(i*.1235)
        for ob in reviewed:
            if ob.name.startswith("乐水园"):
                for t in (-.66,0,.66):
                    assert not cast(ob,world,(x,y+t,.3),(0,0,1),1.84),(ob.name,x,y)
    print("PANORAMA VERIFIED", len(reviewed), flush=True)


if __name__ == "__main__":
    verify_panorama()
