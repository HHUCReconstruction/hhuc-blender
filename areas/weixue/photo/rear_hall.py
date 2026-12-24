"""South return. E 74, 79 show the same glazing, bike shelter and ramp.
The depth of the foyer and the position of its internal partition are estimates.
"""
collection = s.objects["南院东楼 · 南立面"].users_collection[0]
T = W
wall_w = "为学 | 白釉条砖"
plaster_w = "为学 | 暖白粉刷"
trim_w = "为学 | 静电喷涂铝框"
base_w = "为学 | 青灰踢脚"
stone_w = "为学 | 灰白石材"
glass_w = "大厅玻璃"
red_w = "为学 · 消防箱漆面"
grain("后厅 · 旧红水磨石","977f72","b79e91",.42,47,.0006)
grain("后厅 · 绿灰水磨石","83857a","9da79a",.43,47,.0006)
mat("后厅 · 车棚浅蓝板","799cae",.53,.33)


def open_return(ob):
    # Components are separate closed solids. Shorten the wall of the upper storey
    # down to the new lintel, retaining the original upper windows and roof UVs.
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    xf = inv @ ob.matrix_world
    inverse = xf.inverted()
    kill = []
    for v in bm.verts:
        v.tag = False
    for seed in bm.verts:
        if seed.tag:
            continue
        seed.tag = True
        comp = [seed]
        for vertex in comp:
            for e in vertex.link_edges:
                nxt = e.other_vert(vertex)
                if not nxt.tag:
                    nxt.tag = True
                    comp.append(nxt)
        points = [xf @ q.co for q in comp]
        x0, x1 = min(q.x for q in points), max(q.x for q in points)
        z0, z1 = min(q.z for q in points), max(q.z for q in points)
        if x1 < 13.81 or z0 > 3.72:
            continue
        if z1 > 3.74 and (x1-x0 > 2 or x0 > 13.8):
            for q,pt in zip(comp,points):
                if pt.z < 3.71:
                    pt.z = 3.71
                    q.co = inverse @ pt
        elif x0 < 13.8 and x1-x0 > 4:
            for q,pt in zip(comp,points):
                if pt.x > 13.8:
                    pt.x = 13.8
                    q.co = inverse @ pt
        else:
            kill.extend(comp)
    bmesh.ops.delete(bm,geom=kill,context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()
    ob.data.update()


for side in ("南","北","东"):
    open_return(s.objects["南院东楼 · "+side+"立面"])
box(7.1,-38.86,.023,13.4,7.08,3.688,wall_w)
box(15.74,-38.86,.023,3.88,7.09,3.689,wall_w)
box(17.68,-38.86,.46,.11,7.08,3.26,plaster_w)
box(17.742,-38.86,.464,.035,7.08,.135,base_w)
# Raised landing, four shallow risers and the three high casements beside the door.
for j in range(4):
    d = 3.9-.334*j
    box(18.33,-42.43-d/2,.022,9.15-.19*j,d,.116*(j+1),stone_w)
    box(18.33,-42.43-d,.116*(j+1),9.17-.19*j,.095,.03,"暖灰石檐")
box(18.33,-43.86,3.651,9.28,3.12,.238,"檐底 | 灰泥")
box(18.33,-45.385,3.63,9.38,.178,.881,wall_w)
box(18.33,-45.385,4.511,9.41,.211,.051,stone_w)
for x in (13.75,22.91):
    box(x,-43.79,3.69,.157,3.18,.82,wall_w)
for x in (15.27,18.57,21.49):
    cyl(x,-43.88,3.615,.123,.042,trim_w)
    cyl(x,-43.88,3.61,.093,.016,"灯罩")
for x in (15.11,15.82,16.53):
    frame(x,-42.50,1.937,.58,1.05,.05,.17,trim_w)
    box(x,-42.489,1.97,.5,.049,.98,"窗玻璃 | 3")
    box(x,-42.584,1.913,.65,.238,.05,stone_w)
box(17.855,-42.41,.486,.37,.204,3.23,wall_w)
box(21.89,-42.41,.486,1.92,.204,3.23,wall_w)
frame(19.485,-42.445,.474,2.95,3.22,.09,.174,trim_w)
box(19.485,-42.44,3.016,2.88,.025,.596,glass_w)
box(19.485,-42.472,2.845,2.91,.157,.174,trim_w)
for j in range(4):
    x = 19.485+(j-1.5)*.69
    box(x,-42.45,.506,.683,.017,2.338,glass_w)
    box(x,-42.466,1.468,.682,.022,.092,"防撞条 | 蓝")
    box(x,-42.45,.51,.685,.066,.061,steel)
    if j in (1,2):
        u = 19.485+(j-1.5)*.255
        for y in (-42.546,-42.354):
            cyl(u,y,1.182,.018,.633,steel,12)
            for z in (1.235,1.756):
                rod((u,-42.45,z),(u,y,z),.016,steel,10)
for x in (17.841,21.245):
    box(x,-42.527,1.802,.362,.036,.313,"为学 · 通道门牌")
    for z in (1.893,1.998):
        box(x,-42.548,z,.253,.012,.03,"白漆")
for x,w in ((18.34,1.32),(21.945,1.81)):
    box(x,-35.366,.419,w,.158,3.31,plaster_w)
box(20.015,-35.366,3.311,2.123,.158,.4,plaster_w)
box(20.263,-38.834,3.648,5.24,7.18,.068,plaster_w)
box(22.762,-38.878,.418,.183,7.024,.572,plaster_w)
box(22.762,-38.878,3.134,.183,7.024,.58,plaster_w)
for y,d in ((-41.98,.86),(-36.517,2.327)):
    box(22.762,y,.972,.183,d,2.188,plaster_w)
box(22.75,-39.616,.978,.02,3.945,2.158,glass_w)
box(22.743,-39.616,.957,.273,3.99,.064,stone_w)
for i in range(8):
    for j in range(11):
        box(18.015+i*.642,-42.09+j*.618,.337,.641,.617,.149,
            "后厅 · 旧红水磨石" if (i+j)%2 else "后厅 · 绿灰水磨石")
for x in (18.92,21.483):
    for y in (-41.27,-38.912,-36.431):
        box(x,y,3.601,.58,.58,.048,trim_w)
        box(x,y,3.592,.535,.534,.014,"顶灯")
        for j in range(6):
            box(x-.225+j*.09,y,3.581,.013,.536,.02,trim_w)
ob=flush("为学后厅 · 台阶、三扇窄窗、落地门和棋格地面")
ob["依据"]="全景74、79。门厅进深与车棚跨数按南院屋面和通道宽度推定。"
# 74. The inscription faces east. Lettering and the hollow heart are solid geometry.
T=W@pose(17.7405,-39.65,0,pi/2)
box(0,-.295,.486,4.17,.543,.165,"白漆")
box(.24,-.743,.486,3.19,.378,.111,red_w)
for x in (-1.769,):
    box(x,-.299,.653,.365,.178,.093,"白漆")
    box(x,-.299,1.529,.365,.178,.093,"白漆")
    box(x,-.299,.719,.129,.178,.851,"白漆")
for x in (-.247,.553):
    for dx in (-.268,.268):
        box(x+dx,-.297,.655,.142,.198,.956,"白漆")
    box(x,-.297,1.054,.45,.198,.143,"白漆")
# The U curves continuously around the bottom, unlike the square H rails.
for sg in (-1,1):box(1.367+sg*.268,-.297,.993,.142,.198,.618,'白漆')
for j in range(36):
    pts=[(1.367+cos(a)*r,y,.993+sin(a)*r) for y in (-.396,-.198)
         for a,r in ((pi+j*pi/36,.339),(pi+(j+1)*pi/36,.339),(pi+(j+1)*pi/36,.197),(pi+j*pi/36,.197))]
    build(pts,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(2,6,7,3)],'白漆')
def heart_point(t,scale,y):
    xx=16*sin(t)**3
    zz=13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)
    return (-1.04+xx*.029*scale,y,1.157+zz*.029*scale)
for j in range(72):
    a,b = tau*j/72,tau*(j+1)/72
    build([heart_point(t,r,y) for y in (-.422,-.192) for t,r in ((a,1),(b,1),(b,.59),(a,.59))],
          [(0,1,2,3),(7,6,5,4),(0,4,5,1),(2,6,7,3)],red_w)
# Continuous campus outline in 74, including the small spire and high lobby.
def rear_ink(path):
    for (x,z),(u,v) in zip(path,path[1:]):
        rod((x,-.002,z),(u,-.002,v),.006,base_w,8)
def rear_window(x,z,w=.044,h=.025):
    rear_ink([(x,z),(x+w,z),(x+w,z+h),(x,z+h),(x,z)])
rear_ink([(-2.57,1.942),(-2.12,1.942),(-2.08,2.041),(-1.92,2.041),(-1.9,2.21),
          (-1.88,2.08),(-1.84,2.08),(-1.82,1.961),(-1.51,1.961),(-1.51,2.245),
          (-1.24,2.245),(-1.237,2.209),(-.678,2.209),(-.678,2.265),(-.514,2.265),
          (-.514,2.341),(-.28,2.341),(-.28,2.435),(.175,2.435),(.175,2.37),(.32,2.37),
          (.32,2.292),(.603,2.292),(.603,1.953),(.66,1.953),(.66,2.222),(1.212,2.36),
          (1.212,2.206),(1.51,2.206),(1.538,2.109),(1.62,2.109),(1.62,1.891),
          (1.676,1.891),(1.676,2.006),(1.762,2.006),(1.762,2.278),(2.18,2.278),
          (2.15,2.203),(2.192,2.203),(2.192,2.037),(2.298,1.967),(2.613,1.967)])
for j in range(7):rear_window(-1.195+.068*j,2.118,.031,.064)
for x in (-.457,-.357,-.258,.188,.288,.388,.488):
    for j in range(4):rear_window(x,1.992+j*.077)
for j in range(3):
    rear_window(-.157+j*.089,2.334,.058,.041)
    rear_window(-.157+j*.089,2.139,.063,.142)
rear_window(-.14,1.964,.21,.089)
for x in (.74,.843,.946,1.049,1.251,1.354,1.457):
    for z in (2.043,2.118):rear_window(x,z,.058,.027)
for x in (1.882,1.958,2.034):
    for z in (2.053,2.116):rear_window(x,z,.056,.039)
flush("为学后厅 · I ♥ HHU 立体装置及校园线稿",.003)
cu=bpy.data.curves.new("后厅英文墙字","FONT")
cu.body="Where the dream begins..."
cu.align_x="CENTER"
cu.size=.333
cu.extrude=.004
cu.materials.append(M[red_w])
obj=bpy.data.objects.new("为学后厅 · 英文墙字",cu)
collection.objects.link(obj)
obj.matrix_world=T@pose(.056,-.0035,2.902)@Matrix.Rotation(pi/2,4,"X")
T=W
# Accessible landing beside the window, slim stainless rails and corrugated cycle canopy.
box(23.542,-41.797,.021,1.37,4.42,.465,stone_w)
for x in (22.994,24.092):
    for i in range(6):
        y=-43.91+i*.857
        cyl(x,y,.473,.025,.931,steel,12)
    for z in (.82,1.088,1.395):
        rod((x,-43.91,z),(x,-39.625,z),.025,steel,12)
for a,b in ((-39.59,-34.72),):
    x0,x1=22.86,24.23
    build([(x,y,z) for z0 in (0,-.122) for x,y,z in ((x0,a,.486+z0),(x1,a,.486+z0),(x1,b,.061+z0),(x0,b,.061+z0))],
          [(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],stone_w)
for y in (-45.64,-42.27,-38.9,-35.53):
    for x in (24.67,27.51):
        cyl(x,y,.03,.049,2.691,trim_w)
        rod((x,y,2.094),(26.09,y,2.711),.033,trim_w,8)
    box(26.09,y,2.676,3.08,.078,.097,trim_w)
box(26.09,-40.58,2.77,3.33,10.67,.066,"后厅 · 车棚浅蓝板")
for j in range(53):
    box(26.09,-45.77+.2*j,2.836,3.345,.032,.032,trim_w)
flush("为学后门 · 扶手、坡道和自行车棚",.004)
# Retain the surveyed mast footprint on the corrected roof.
dish = s.objects["西端屋顶 · 抛物面天线及独立支架"]
dish.location.z = 17.18+.187
# Close the gap above the two-storey bridge portals, below the parapet.
for x,y,h in ((27.51,15.11,7.672),(-22.51,-17.03,7.22)):
    box(x,y,7.294 if h>7.4 else 6.886,3.04,.091,.396,wall_w)
flush("为学连廊 · 二层门楣收边")
T=W
