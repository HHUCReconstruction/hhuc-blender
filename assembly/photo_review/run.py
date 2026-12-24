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
run_part("tower_frames")
run_part("porcelain")
run_part("pond_light")
run_part("hall_clearance")
run_part("summer_lawn")

# Daylight bounce cards stay off after dusk. The original controller also
# switched off the ceiling fixtures, even inside the dining hall and auditorium.
fixtures=('海苑餐区 · 灯盘','档口照明','报告厅 · 暖光','礼堂 · 墙面洗光',
          '宿舍走道 · 吸顶灯','寝室 · 顶灯','厚德 · 桥下灯','内廊灯','工训门厅 · 灯盘反射')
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
