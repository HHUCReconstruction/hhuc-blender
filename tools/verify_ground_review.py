"""Check the reviewed foliage, low fixtures and removable court overlays."""
import ast
from collections import Counter
from math import atan2, pi
import bpy
from mathutils import Matrix, Vector


def verify_ground_review():
    scene = bpy.context.scene
    def pose(x,y,a=0):
        return Matrix.Translation((x,y,0)) @ Matrix.Rotation(a,4,"Z")

    world = pose(0,13.78,-.123).inverted() @ pose(89.5,-71.3,atan2(.844,.536)) @ pose(-63,159,-pi/2)
    counts = Counter()
    changed = [o for o in scene.objects if o.get("地面复核")]
    assert len(changed)==20, [o.name for o in changed]
    for obj in changed:
        assert obj.data.users==1 and obj.data.uv_layers.active
        assert 0 < obj["地面补面数"] < len(obj.data.polygons)
        counts.update(ast.literal_eval(obj["现场明细"]))
    assert counts['shrubs']>530 and counts['stone seats']==2
    assert counts['tablets']==1 and counts['badminton courts']==3
    assert counts['hump modules']==48 and counts['covered boards']==1
    assert counts['lattice apron']==1

    def floor(name,x,y,top):
        ob=scene.objects[name]
        xf=ob.matrix_world.inverted() @ world
        hit,p,_,_=ob.ray_cast(xf @ Vector((x,y,top)),xf.to_3x3() @ Vector((0,0,-1)))
        assert hit,(name,x,y)
        return (xf.inverted() @ p).z

    for dx in (-9.24,0,9.24):
        z=floor("文体馆内 · 错缝枫木运动地板",-182.66+dx,-17.78,7.)
        assert 6.352 < z < 6.355,z
    for j in range(4):
        z=floor("文体馆南 · 三层灰墙、横向白线、回翼和门斗",-208.56,-51.61+.312*j,1)
        assert abs(z-(.535-.111*j))<.004,(j,z)
    parking="南区 · 后巷、小路、屋后围墙和分段压顶"
    for j in (1,19,67,143):
        x,y=-224.236+8.5*.234,-29.32+(j+.5)*.234
        assert abs(floor(parking,x,y,.12)-.034)<.001
        assert .049<floor(parking,x+.079,y+.076,.12)<.055
    hall=scene.objects["商院北门 · 玻璃入口、棋盘地面、灯盘和梯段"]
    xf=hall.matrix_world.inverted() @ world
    for y in (35.79,36.5,37.5,38.38):
        for z in (1.73,2.06,2.35,3.13):
            hit,p,_,_=hall.ray_cast(xf@Vector((-19,y,z)),xf.to_3x3()@Vector((1,0,0)))
            assert hit and -15.28<(xf.inverted()@p).x<-15.255,(y,z)
    print('GROUND VERIFIED',len(changed),dict(counts),flush=True)


if __name__ == '__main__':
    verify_ground_review()
