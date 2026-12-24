"""Apply the observations in campus coordinates after the road and light passes."""
from math import *
import bpy
import bmesh
import numpy as np
from mathutils import Matrix,Vector

bpy.ops.wm.open_mainfile(filepath=str(previous_blend))
s=bpy.context.scene
component("survey")
assert not s.objects.get("厚德东梯 · 弧窗平台与双跑梯")
run_part("joints")
run_part("east_stair")
run_part("clerestory")
run_part("rear_hall")
run_part("tower_frames")
run_part("porcelain")
run_part("pond_light")
run_part("hall_clearance")
run_part("summer_lawn")
run_part("finishes")
run_part("air")

# Daylight bounce cards stay off after dusk. The original controller also
# switched off the ceiling fixtures, even inside the dining hall and auditorium.
fixtures=('海苑餐区 · 灯盘','档口照明','报告厅 · 暖光','礼堂 · 墙面洗光',
          '宿舍走道 · 吸顶灯','寝室 · 顶灯','厚德 · 桥下灯','内廊灯','工训门厅 · 灯盘反射','陶板画 · 洗墙','门厅 · 柔光','商院 · 室内天光')
for ob in s.objects:
    if ob.type!='LIGHT' or not ob.name.startswith(fixtures):
        continue
    lamp=ob.data
    if not lamp.animation_data:
        continue
    curve=next((c for c in lamp.animation_data.drivers if c.data_path=='energy'),None)
    if not curve:
        continue
    expression=curve.driver.expression
    gain=round(float(lamp.energy)*1.16,4)
    if gain>0:
        curve.driver.expression=f"max({gain}*min(1,max(0,abs(h-12)-5)),{expression})"
        assert len(curve.driver.expression)<250
        ob['灯组']='室内 · 原有灯盘与壁灯'
bpy.context.view_layer.update()
run_part("clear_courts")
run_part("window_optics")
run_part("window_bays")
run_part("windows")
run_part("court_rocks")
run_part("court_path")
run_part("court_garden")
run_part("facade_wear")
run_part("north_windows")
run_part("inside_shell")
run_part("landing")
run_part("inside_rooms")
run_part("inside_plan")
run_part("inside_links")
run_part("west_gallery")
run_part("classroom_detail")
run_part("history")
run_part("rear_glass")
run_part("wayfinding")
run_part("entry_beds")
run_part("evening")
