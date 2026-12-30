"""Weixue B, from the open blue gallery along a single straight corridor.

2022 IoT orientation photographs and the alumnus' walking directions.
Separate fitted shells only. The stair flights are perpendicular to the gallery.
"""
from math import cos, sin, pi
import json
from pathlib import Path

component("survey_detail")
B2_FLOOR = 4.032
B2_WALL = "为学 | 暖白粉刷"
B2_TILE = "为学 | 浅米护墙砖"
B2_EDGE = "为学 | 青灰踢脚"
B2_AL = "为学 | 静电喷涂铝框"
B2_STEEL = "拉丝不锈钢"
B2_INK = "为学导视 · 院名深蓝"
B2_WHITE = "为学导视 · 亚克力白"
B2_BLUE = "为学导视 · 校徽蓝"
B2_DOOR = "为学 | 湖蓝漆门"
B2_GOLD = "英才内装 · 大厅黄铜"
B2_REF = ("物联网工程学院 2022 入学攻略图 2、3、5，西天井全景 64、78。"
          "校友确认B216、B217、楼梯、B218、B219 沿同一条直廊右侧排列。两室等大。B219 在同一走廊墙两端开门，按手绘图定位，开间、门宽及门轴为估计。")


def b2_oval(x,y,z,w,h,m,depth=.003):
    # The cast rim has two small ears, rather than a rectangular sign.
    ring = []
    for j in range(56):
        a = j*pi/28
        ring.append((x+.5*w*cos(a)*(1+.044*cos(a)**20),z+.5*h*sin(a)))
    build([(u,v,t) for v in (y-depth,y) for u,t in ring],
          [tuple(range(56)),tuple(reversed(range(56,112)))] +
          [(j,j+56,56+(j+1)%56,(j+1)%56) for j in range(56)],m)


def b2_door(key,caption,hand,secondary=False):
    global T
    base = T
    for side in (-1,1):
        box(side*.516,0,0,.049,.157,2.202,B2_DOOR)
        box(side*.493,-.058,.008,.012,.025,2.138,B2_INK)
    box(0,0,2.153,1.052,.157,.051 if key=="B219" else .052,B2_DOOR)
    box(0,0,0,1.079,.218,.012,B2_EDGE)
    # Right-hand lock on B216, left-hand locks on both inner rooms.
    T = base@pose(.479*hand,.038,.014,-hand*1.522)
    paint = "英才内装 · 科协铁门蓝漆" if key=="B218" else B2_DOOR
    box(-.477*hand,0,0,.955,.044,2.128,paint)
    for z in (.19,1.025,1.842):
        cyl(0,.003,z,.011,.104,B2_STEEL,12)
    for f in (1,-1):
        T = base@pose(.479*hand,.038,.014,-hand*1.522)@pose(-.477*hand,0,0,0 if f==1 else pi)
        if not secondary:
            b2_oval(0,-.022,1.735,.217,.112,"老铜")
            b2_oval(0,-.025,1.735,.206,.103,B2_GOLD)
            b2_oval(0,-.028,1.735,.188,.088,"老铜",.001)
            b2_oval(0,-.029,1.735,.182,.082,B2_GOLD,.001)
            survey_caption(key,T@pose(0,-.031,1.735),.133,.045,"黑色密封胶",.0015)
            for side in (-1,1):
                rod((side*.096,-.028,1.735),(side*.096,-.032,1.735),.0037,"老铜")
        x = -hand*f*.40
        box(x,-.029,.827,.062,.014,.201,"老铜")
        for z in (.844,.968):
            rod((x,-.035,z),(x,-.045,z),.017,B2_GOLD,16)
        rod((x,-.042,.957),(x,-.093,.957),.017,"老铜",16)
        rod((x,-.088,.957),(x+hand*f*.112,-.088,.957),.015,B2_GOLD,16)
    T = base
    if secondary:
        return
    box(-.698,-.096,1.246,.086,.017,.086,"白漆")
    box(-.698,-.108,1.258,.054,.008,.056,"白漆")
    # Slim return bracket and a double-sided blade, readable along the hall.
    if not caption:return
    box(-.685,-.105,1.981,.039,.038,.156,B2_AL)
    box(-.685,-.291,1.992,.018,.353,.126,B2_BLUE)
    for side in (-1,1):
        T = base@pose(-.685,-.291,2.054,side*pi/2)
        box(0,-.009, -.045,.337,.004,.091,B2_WHITE)
        survey_caption(caption,T@pose(0,-.012,0),.266,.032,B2_INK,.0015)
    T = base


B2_AXIS = -56.23
B2_SPAN = 5.74
B2_DEPTH = 4.18
B2_START = -13.86


B2_MEDIA_DOORS = (.79, 4.95)


def b2_inner_office(i,key,label,old):
    global T,collection
    collection = s.objects[old].users_collection[0]
    hi = B2_START-i*B2_SPAN
    lo = hi-B2_SPAN
    base = W@pose(B2_AXIS,lo,B2_FLOOR,pi/2)
    T = base
    # Door centres measured from the end of the room farthest from the stair.
    u = B2_SPAN-1.263 if key == "B218" else B2_MEDIA_DOORS[1]
    doors = (u,) if key=="B218" else B2_MEDIA_DOORS
    for a,b in zip((0,)+tuple(v+.542 for v in doors),tuple(v-.542 for v in doors)+(B2_SPAN,)):
        box((a+b)/2,0,0,b-a,.17,3.494,B2_WALL)
        box((a+b)/2,-.092,.014,b-a,.016,1.029,B2_TILE)
        box((a+b)/2,.09,0,b-a,.023,.119,B2_EDGE)
    for centre in doors:
        box(centre,0,2.204,1.084,.17,1.29,B2_WALL)
    # Half of the common partition is built from each room to keep the
    # finished dimensions of both spaces and their openings identical.
    for x in (.028,B2_SPAN-.028):
        box(x,2.13,0,.056,4.10,3.494,B2_WALL)
        box(x,2.13,0,.079,4.10,.12,B2_EDGE)
    T = base@pose(u,0)
    b2_door(key,label,1)
    if key=="B219":
        T = base@pose(doors[0],0)
        b2_door(key,"",-1,secondary=True)
    T = base
    # B219 has an acoustic ceiling at +3.455. Fit the shallow trays below it.
    tray, tube = (.025,3.417) if key=="B219" else (.060,3.426)
    for offset in (1.107,3.073):
        box(B2_SPAN/2,offset,3.43,1.218,.286,tray,"为学 · 哑光灯盘")
        if key=="B219":
            for side in (-1,1):
                box(B2_SPAN/2+side*.59,offset,3.402,.020,.246,.028,"为学 · 哑光灯盘")
        for side in (-1,1):
            rod((B2_SPAN/2-.58,offset+.079*side,tube),(B2_SPAN/2+.58,offset+.079*side,tube),
                .012,"为学 · 乳白荧光灯管 · 日用",12)
    ob = sr_finish(old,"为学室内 · "+key+" · "+label,B2_REF)
    ob["房号"],ob["用途"],ob["模型座位"] = key,label,0
    ob["开间与进深"] = [B2_SPAN,B2_DEPTH]
    ob["门外点"] = [-55.04,lo+u,B2_FLOOR]
    ob["走廊门轴线"] = [lo+d for d in doors]
    ob["门内点"] = [-56.97,lo+u,B2_FLOOR]
    ob["室内点"] = [-58.32,(lo+hi)*.5,B2_FLOOR]
    ob["状态"] = "独立空室，待现场照片校对陈设"


def b2_offices():
    global T,collection
    # The gallery continues south. Its change of finish is NOT a turn.
    for i,(key,label) in enumerate((("B218","团委办公室"),("B219","传媒中心"))):
        old = "为学室内 · 西天井 2F-0%d · 办公室" % (2-i)
        b2_inner_office(i,key,label,old)
    gallery="为学西天井 · 首层水磨石与二层蓝色外廊"
    # Retire only the grilles and display over the former generic office.
    survey_remove(gallery,W,lambda m,x,y,z,w,d,h:
                  -56.17<x<-56.05 and -16.8<y<-10.36 and 5.0<z<6.9 and w<.1)
    SR_EDITS.add(gallery)
    s.objects[gallery]["依据"]=B2_REF
    for j,key,sign,caption in ((4,"B216",-1,"辅导员办公室"),(3,"B217",1,"")):
        end = "为学室内 · 西天井 2F-0%d · 办公室" % j
        collection = s.objects[end].users_collection[0]
        cy = -23.33+(j-1)*6.506+1.32
        door = W@pose(B2_AXIS,cy,B2_FLOOR,pi/2)
        survey_remove(end,door,lambda m,x,y,z,w,d,h:
                      abs(x)<.605 and -.31<y<1.18 and z<2.56 and w<1.23 and d<1.18 and h<2.36)
        SR_EDITS.add(end)
        s.objects[end]["房号"]=key
        T = door
        for dx in (-.549,.549):box(dx,0,0,.026,.16,2.27,B2_WALL)
        box(0,0,2.196,1.1,.16,.073,B2_WALL)
        b2_door(key,caption,sign)
    T=W
    box(-56.006,-6.44,B2_FLOOR+.008,.209,.40,.601,"为学 · 消防箱漆面")
    box(-55.897,-6.44,B2_FLOOR+.04,.012,.35,.514,"为学 · 消防箱漆面")
    box(-55.885,-6.35,B2_FLOOR+.316,.022,.083,.019,B2_STEEL)
    # Close the court-side edge at the indoor portion. Preserve the existing
    # east branch and the continuous north/south passage in front of all doors.
    for a,b in ((-17.03,-13.86),(-25.49,-19.47)):
        y=(a+b)/2
        box(-53.979,y,5.125,.098,b-a,2.383,B2_WALL)
        box(-54.029,y,4.041,.038,b-a,1.087,B2_TILE)
        for j in range(2 if b-a<4 else 4):
            u=a+(j+.5)*(b-a)/(2 if b-a<4 else 4)
            box(-54.04,u,5.36,.021,1.30,.938,B2_AL)
            box(-54.052,u,5.387,.006,1.238,.881,"为学导视 · 展板浅蓝")
            box(-54.058,u,5.39,.007,1.22,.86,"门厅 · 无色夹胶")
    box(-55.087,-19.658,4.031,2.048,11.594,.014,"窗内 · 旧水磨石")
    ob=survey_batch("为学西天井 · B216与B217门扇和直廊展窗",B2_REF,floor_space=W)
    SR_EDITS.add(ob.name)
    # Match the lights to the new bay centres, keeping their existing circuits.
    for ob in s.objects:
        if ob.type!="LIGHT" or not ob.name.startswith("为学室内 · 格栅灯"):continue
        x,y,z=W.inverted()@ob.matrix_world.translation
        if abs(x+58.32)>.05:continue
        if abs(y+13.571)<.05:
            ob.location=W@Vector((x,-16.73 if z>5 else -15.35,z))
        elif abs(y+20.077)<.05 and z>5:
            ob.location=W@Vector((x,-22.47,z))
    T=W


b2_offices()
