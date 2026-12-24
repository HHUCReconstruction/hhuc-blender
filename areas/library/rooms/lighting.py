"""Lamp groups follow the same controller as the visible tubes and trim."""
group("207 | 图书馆 · 分区灯光与檐口线灯")
for name in (lamp_blue, lamp_green):
    p = M[name].node_tree.nodes.get("Principled BSDF")
    bind(p.inputs["Emission Strength"], "default_value", f"k*(0.105+0.64*{dusk})", "khs")
p = M[strip].node_tree.nodes.get("Principled BSDF")
for i,(a,b) in enumerate(zip(rgb("75acff")[:3],rgb("ffd7a1")[:3])):
    bind(p.inputs["Emission Color"], "default_value", f"{a:.5f}*(1-t)+{b:.5f}*t","t",i)


def lamp(name, point, watts, sx, sy, color, token, aim=None):
    data = bpy.data.lights.new(name,"AREA")
    data.shape = "RECTANGLE"
    data.size, data.size_y = sx,sy
    data.color = color
    data.energy = watts
    o = bpy.data.objects.new(name,data)
    collection.objects.link(o)
    o.location = W @ Vector(point)
    q = Vector(aim)-Vector(point) if aim else Vector((0,0,-1))
    o.rotation_euler = (W.to_quaternion() @ q.to_track_quat("-Z","Y")).to_euler()
    o["灯组"] = channels[token]
    if token == "b":
        bind(data,"energy",f"{watts}*b*(0.54+0.46*max(f,{dusk}))","bhfs")
    elif token in ("g","e"):
        minimum = 0.035 if token=="g" else 0.04
        bind(data,"energy",f"{watts}*{token}*({minimum}+(1-{minimum})*{dusk})",token+"hs")
    else:
        power(data,"energy",watts,token)
    return o


neutral = (1,0.925,0.80)
for x,y,z,w,d,watts in lamp_positions:
    lamp("阅览 · 吸顶格栅灯组",(x,y,z),watts,w,d,(0.97,0.983,1.0),"b")
for point in pendants:
    lamp("中庭 · 钢架下照灯",point,36,0.38,0.24,(1,0.885,0.73),"a")
for z in (3.205,6.055):
    for x,y in [(25.66,92.91),(29.87,92.76),(37.76,95.42),(41.87,101.01),
                (27.73,104.88),(34.34,104.75),(39.35,104.95)]:
        lamp("回廊 · 嵌入筒灯",(x,y,z),23,0.34,0.34,neutral,"a")
for i in range(8):
    x = 24.46+i*1.213
    lamp("二楼 · 轨道射灯",(x,91.67,5.845),21,0.092,0.092,(1,0.72,0.46),"g",(x,91.1,5.12))
for i in range(7):
    x = -4.25+1.227*i
    src = inv @ E @ Vector((x,4.885,5.871))
    aim = inv @ E @ Vector((x,4.46,5.13))
    lamp("二楼 · 正厅射灯",tuple(src),18,0.089,0.089,(1,0.705,0.421),"g",tuple(aim))
for j in range(12):
    y = 98.697+(j+0.5)*bay
    lamp("东廊 · 橱窗内衬灯",(55.594,y,2.122),3.4,1.68,0.034,(1,0.93,0.82),"e",
         (55.556,y,1.16))
    lamp("东廊 · 檐下灯",(55.93,y,2.27),13.6,1.62,0.064,neutral,"e",(55.55,y,1.44))
# The remaining white post stands just inside the main-road verge. The
# last light stands beyond the northern cabinet in the August night photo.
pole = s.objects["转角 · 双臂灯与监控杆"]
to_local = inv @ pole.matrix_world
to_mesh = to_local.inverted().to_3x3()
for v in pole.data.vertices:
    x,y,z = to_local @ v.co
    if x > 55:
        v.co += to_mesh @ Vector((0,17.76,0))
    elif -20<x<-19 and 72.6<y<73.1:
        v.co += to_mesh @ Vector((1.27,1.06,0))
pole.data.update()
# Locate only the three remaining lamp faces. No light over the west island.
# Keep the lighting and the visible luminous inserts on the same brackets.
heads = []
for face in pole.data.polygons:
    if face.normal.z > -0.99:
        continue
    x,y,z = inv @ pole.matrix_world @ face.center
    if abs(z-5.77)<0.001 and abs(face.area-0.466*0.263)<0.001:
        heads.append((x,y))
assert len(heads)==3, heads
for x,y in heads:
    lamp("馆外 · 曲臂路灯",(x,y,5.738),102,0.49,0.255,(1,0.92,0.8),"l")
    box(x,y,5.752,0.475,0.278,0.021,street_lamp)
for x in (-3.92,-2,0,2,3.92):
    point = inv @ FR @ Vector((x,1.058,2.48))
    lamp("门廊 · 下照灯",tuple(point),23,0.245,0.221,neutral,"a")
# Colour-temperature alternatives observed in P1046304 and IMG_20230824_205418.
T = FR
box(-2.85,-0.039,5.428,16.74,0.033,0.032,strip)
for x in (-11.192,5.493):
    box(x,-0.052,2.607,0.03,0.031,2.849,strip)
box(0.932,-0.032,2.603,9.13,0.032,0.029,strip)
T = W
tower_level = s.objects["塔楼 · 整块回钩形屋面、圆头压顶和检修管线"]["屋面标高"]
east_level = s.objects["东阅览室 · 两层退台、上层天线和沿边检修栏"]["屋面标高"]
for pts,z in [
    ([(-17.78,86.409),(23.49,86.409),(23.49,96.603)],18.199),
    ([(15.593,96.508),(26.202,96.508)]+[
        (26.202+1.896*cos(t),98.402+1.896*sin(t)) for t in np.linspace(-pi/2,pi/2,36)[1:]
    ]+[(23.387,100.298),(23.387,112.897)],tower_level + 0.299),
    ([(23.32,108.854),(43.45,108.854),(43.45,117.383)],east_level + 0.366),
    ([(43.258,96.427),(54.84,96.427)]+[
        (54.84+1.011*cos(t),97.438+1.011*sin(t)) for t in np.linspace(-pi/2,pi/2,24)[1:]
    ]+[(55.08,98.449),(55.08,113.03)],11.009)
]:
    for a,b in zip(pts,pts[1:]):
        span(a,b,z,0.039,0.049,strip)
flush("馆外 · 塔楼、阅览楼、入口及题词墙连续线灯",0.002)
# The raised gold face and grazing light follow the original relief contour.
letters = [o for o in list(s.objects) if o.name.startswith("馆名 ") and o.type=="MESH"]
assert len(letters)==3
for i,obj in enumerate(sorted(letters,key=lambda o:o.name)):
    old = obj.data.materials[0]
    gold = old.copy()
    gold.name = "图书馆 · 夜间发光边缘 " + str(i+1)
    obj.data.materials[0] = gold
    nodes(gold)
    p = N.get("Principled BSDF")
    p.inputs["Emission Color"].default_value = rgb("fff2bd" if i==1 else "ddedff")
    power(p.inputs["Emission Strength"],"default_value",1.1 if i==1 else 2.35,"r")
    center = inv @ obj.matrix_world @ (sum((Vector(v) for v in obj.bound_box),Vector())/8)
    normal = Vector((sin(0.6197),-cos(0.6197),0))
    lamp("馆名 · 字背反射",tuple(center+normal*0.29),5.5,0.74,0.87,
         (1,0.806,0.42) if i==1 else (0.64,0.802,1),"r",tuple(center))
