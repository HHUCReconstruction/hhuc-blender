"""2023 east-road panorama and IMG_20230824_221755. Posters are a new exhibition."""
group("206 | 图书馆 · 东侧橱窗与室内展墙")
prints = []
for i in range(24):
    name = f"校园影像 · {i+1:02}"
    p = mat(name, "f5f1eb", 0.59)
    tex = node("TexImage",-385,70)
    tex.image = bpy.data.images.load(str(D/"prints"/f"{i+1:02}.jpg"),check_existing=True)
    tex.image.name = name
    link(tex.outputs[0],p.inputs[0])
    prints.append(name)


def print_sheet(x,y,z,width,height,index):
    build([(x-width/2,y,z),(x+width/2,y,z),(x+width/2,y,z+height),(x-width/2,y,z+height)],
          [(0,1,2,3)],prints[index%24],[(0,0),(1,0),(1,1),(0,1)])


T = W
# Road, finished floor, drains and rounded curb share one plan in approach.py.
block(54.47,55.68,98.61,122.54,0.111,0.226,"绿地 | 裸土")
for j in range(24):
    box(55.68,99.08+j,0.098,0.147,0.991,0.175,"馆 | 白色小面砖")
for y in (103.64,116.30):
    cyl(56.88,y,0.144,0.365,0.0045,dark,48)
    cyl(56.88,y,0.1485,0.326,0.003,case_frame,48)
    for j in range(-5,6):
        size = sqrt(0.31**2-(j*0.054)**2)
        box(56.88,y+j*0.054,0.1515,2*size,0.012,0.002,dark)
    box(57.934,y,0.144,0.577,0.712,0.004,stainless)
    box(57.934,y,0.148,0.496,0.631,0.002,"石材 | 青灰")
# The tiled step returns around the end post under the yellow mailbox.
block(55.315,55.754,98.235,98.588,0.144,0.273,"馆 | 白色小面砖")
block(55.318,55.606,98.588,122.52,0.21,0.273,"馆 | 白色小面砖")
# Round cover at the foot of the slit windows, visible in both oblique flights.
cyl(56.50,97.92,0.144,0.282,0.0045,dark,48)
cyl(56.50,97.92,0.1485,0.256,0.003,case_frame,48)
for j in range(-4,5):
    size = sqrt(0.221**2-(j*0.048)**2)
    box(56.50,97.92+j*0.048,0.1515,2*size,0.008,0.002,dark)
flush("展廊 · 瓷砖台座、井盖与检修口",0.002)


def canopy(x0,x1):
    # Bent aluminium sheet and a light-coloured soffit. The end overhangs
    # the first upright and sits over the mailbox in the August close-up.
    def roof(y):
        return 2.489-0.28*(y+0.098)**2
    stations = np.linspace(-0.63,0.434,19)
    for offset,thickness,finish in [(0,0.018,"馆外 | 展廊檐板"),(-0.018,0.025,case_lining)]:
        points = [(x,y,roof(y)+offset-d) for y in stations
                  for x,d in ((x0,0),(x1,0),(x1,thickness),(x0,thickness))]
        panels = [(0,1,2,3),(75,74,73,72)]
        for k in range(0,72,4):
            for i in range(4):
                j=(i+1)%4
                panels.append((k+i,k+4+i,k+4+j,k+j))
        build(points,[tuple(reversed(f)) for f in panels],finish)
    for y in (stations[0],stations[-1]):
        box((x0+x1)*0.5,y,roof(y)-0.064,x1-x0,0.033,0.071,case_trim)
        box((x0+x1)*0.5,y,roof(y)-0.069,x1-x0,0.036,0.009,case_frame)
    for a,b in zip(stations,stations[1:]):
        rod((x0,a,roof(a)),(x0,b,roof(b)),0.009,case_trim,8)


# Each pair of hinged cases shares posts and an overhanging folded sheet roof.
bay = 1.984
station = W @ pose(55.524,98.697,0,pi/2)
T = station
for j in range(13):
    x = j*bay
    box(x,0,0.274,0.112,0.151,2.163,case_frame)
    box(x,0,0.273,0.158,0.196,0.029,case_trim)
    box(x,-0.055,2.344,0.076,0.734,0.083,case_frame)
    rod((x,0.044,2.075),(x,-0.34,2.366),0.017,case_frame,10)
    if j==12:
        continue
    c = x+bay/2
    box(c,0,0.622,bay-0.112,0.115,0.151,case_frame)
    for z in (0.627,0.754):
        box(c,-0.063,z,bay-0.113,0.015,0.013,case_trim)
    box(c,0,2.251,bay-0.112,0.132,0.072,case_frame)
    for j2 in range(2):
        u=c+(j2-0.5)*0.925
        box(u,0.015,0.841,0.909,0.089,1.365,"馆外 | 展廊檐板")
        frame(u,-0.08,0.843,0.906,1.364,0.044,0.098,case_frame)
        frame(u,-0.123,0.879,0.831,1.292,0.011,0.017,case_trim)
        print_sheet(u,-0.033,0.893,0.812,1.262,2*j+j2)
        box(u,-0.094,0.887,0.818,0.007,1.274,cabinet)
        for z in (1.034,1.978):
            cyl(u-0.435,-0.135,z,0.016,0.105,stainless,10)
        rod((u+0.419,-0.124,1.441),(u+0.419,-0.15,1.441),0.017,stainless,12)
        box(u,-0.079,2.143,0.79,0.059,0.017,case_lamp)
    canopy(x-(0.408 if j==0 else 0),x+bay+(0.242 if j==11 else -0.001))
    flush(f"东廊 · 第{j+1:02}跨双开玻璃展柜",0.002)
T = W
flush("东廊 · 北端收边立柱",0.003)
# Structure and foliage vary independently. Retain the clear stretch near the first two bays.
grain("馆外 | 盆栽枝干","47342a","816347",0.81,8,0.001)
for i,y in enumerate((103.98,106.32,108.64,110.91,113.37,115.64,117.51,119.44,121.39)):
    x = 56.02+rng.uniform(-0.071,0.075)
    pot = "馆外 | 赭红花盆"
    radius = 0.201+0.011*cos(i*2.45)
    rim = 0.47+0.024*sin(i*1.72)
    rod((x,y,0.145),(x,y,rim-0.012),0.74*radius,pot,32,radius)
    cyl(x,y,rim-0.04,radius+0.008,0.043,pot,32)
    cyl(x,y,rim+0.003,radius-0.012,0.005,"绿地 | 裸土",32)
    for j in range(9):
        a = j*2.401+i
        length = rng.uniform(0.3,0.91)*(1+0.14*sin(i*2.23))
        b = Vector((x+0.041*cos(a),y+0.04*sin(a),rim))
        end = Vector((x+cos(a)*rng.uniform(0.12,0.295),y+sin(a)*0.27,rim+length))
        rod(b,end,0.009,"馆外 | 盆栽枝干",7,0.002)
        for k in range(18):
            pt = b.lerp(end,rng.uniform(0.36,1))
            theta = a+k*2.4
            vec = Vector((cos(theta),sin(theta),rng.uniform(-0.48,0.76)))
            ort = Vector((-sin(theta),cos(theta),0))*0.022
            tip = pt+vec*rng.uniform(0.082,0.156)
            mid = (pt+tip)*0.5
            build([pt,mid-ort,tip,mid+ort,mid+Vector((0,0,0.012))],
                  [(0,1,4),(1,2,4),(2,3,4),(3,0,4)],leaves+str(rng.randrange(4)))
    flush(f"东廊 · 沿线盆栽 {i+1:02}")
# Indoor, visible on the 2nd floor opposite the stair, lit by separate warm track lights.
for i in range(8):
    x = 24.46+i*1.213
    box(x,91.089,F1+0.572,1.157,0.053,1.622,stainless)
    T = W @ pose(x,91.127,F1+0.606,pi)
    print_sheet(0,0,0,1.082,1.552,i+8)
    T = W
    cyl(x,91.81,5.979,0.039,0.214,dark,10)
    rod((x,91.81,6.01),(x,91.706,5.899),0.057,ivory,12)
    rod((x,91.706,5.899),(x,91.693,5.886),0.048,warm,12)
box(28.655,91.81,6.136,9.84,0.048,0.045,dark)
for j in range(4):
    T = E @ pose(1.92+j*0.917,4.37,F0,pi)
    frame(0,0,0,0.902,1.965,0.027,0.045,stainless)
    box(0,0,0.01,0.84,0.035,1.91,ivory)
    print_sheet(0,-0.023,0.326,0.82,1.335,j+3)
    for u in (-0.365,0.365):
        box(u,0,0,0.068,0.436,0.025,stainless)
T = W
flush("门厅 · 落地展架及楼上摄影展墙",0.002)
# The panels continue around the splayed face, directly above the check-in gates.
for i in range(7):
    x = -4.25 + 1.227*i
    T = E @ pose(x,4.438,F1,pi)
    box(0,0,0.565,1.148,0.045,1.613,stainless)
    print_sheet(0,-0.026,0.598,1.089,1.548,16+i)
    cyl(0,-0.594,2.318,0.033,0.214,dark,10)
    rod((0,-0.594,2.369),(0,-0.483,2.248),0.053,ivory,12)
    rod((0,-0.483,2.248),(0,-0.47,2.235),0.044,warm,12)
T = E
box(-0.569,5.032,6.164,8.63,0.047,0.046,dark)
for x in (-3.43,-0.72,2.39):
    for sign in (-1,1):
        here = inv @ E @ Vector((x+sign*0.51,5.12,F1))
        place("回廊 · 弧背藤椅",*here,0.6197-sign*pi/2)
    cyl(x,5.12,F1,0.191,0.039,oak)
    cyl(x,5.12,F1,0.052,0.54,oak)
    cyl(x,5.12,F1+0.525,0.31,0.041,oak)
T = W
flush("回廊 · 门上方展陈和藤椅茶座",0.002)

# The pictures in the stairwell are visible from the hall and half-landing.
# Use campus photographs for their subjects, with the mat and frame as geometry.
def stair_print(x,y,z,angle,w,h,index):
    global T
    name = "梯间 · 校园影像 "+str(index)
    p = mat(name,"ded8c8",0.52)
    texture = node("TexImage",-880,200)
    texture.image = bpy.data.images[prints[index-1]]
    tone = node("HueSaturation",-502,180)
    tone.inputs["Saturation"].default_value = 0.22
    link(texture.outputs[0],tone.inputs["Color"])
    link(tone.outputs[0],p.inputs["Base Color"])
    T = W @ pose(x,y,z,angle)
    box(0,0,0,w,0.044,h,ivory)
    frame(0,-0.006,0,w,h,0.037,0.063,skirting)
    a,b = w*0.5-0.092,h-0.086
    build([(-a,-0.024,0.086),(a,-0.024,0.086),(a,-0.024,b),(-a,-0.024,b)],
          [(0,1,2,3)],name,[(0.064,0.45),(0.936,0.45),(0.936,0.851),(0.064,0.851)])
    for f in (-0.31,0.31):
        box(f*w,0,h,0.024,0.026,0.043,stainless)


stair_print(25.62,north_face+0.228,1.71,pi,2.19,1.18,17)
stair_print(23.601,98.40,2.96,pi/2,1.89,0.953,2)
stair_print(29.88,105.618,4.53,0,1.71,0.97,23)
stair_print(26.09,105.618,1.98,0,1.53,0.91,20)
stair_print(23.625,103.83,4.59,pi/2,1.59,0.88,18)
# A small framed picture to the right of the lockers, and the low exhibition
# facing the first-floor concourse. Subjects are from the replacement show.
stair_print(23.612,105.445,1.739,pi/2,0.766,0.526,13)
stair_print(28.36,91.071,1.607,pi,2.64,1.228,6)
stair_print(31.26,91.071,1.607,pi,2.64,1.228,11)
# Freestanding sign at the end of the exhibition. Leave the western doorway
# and the path between the desk and the gates clear.
T = W @ pose(33.398,91.534,F0,pi-0.23)
for u in (-0.314,0.314):
    box(u,0,0,0.068,0.479,0.028,stainless)
    box(u,0,0.028,0.029,0.042,1.638,stainless)
box(0,0,0.336,0.713,0.041,1.39,ivory)
print_sheet(0,-0.022,0.413,0.668,1.046,1)
box(0,-0.023,1.506,0.669,0.008,0.174,"馆内 | 提示蓝")
# Aluminium transoms above the locker run and the upper landing.
T = W @ pose(23.60,100.23,0,pi/2)
for z,u in ((F0,1.05),(F0,3.42),(F1,4.12)):
    box(u,-0.01,z+2.026,0.91,0.046,0.389,ink)
    frame(u,-0.045,z+2.026,0.91,0.389,0.031,0.058,stainless)
    box(u,-0.053,z+2.037,0.024,0.051,0.363,stainless)
    box(u,-0.086,z+2.054,0.846,0.008,0.333,tinted)
box(2.71,0,F1,5.38,0.025,0.148,skirting)
door(1.086,0,F1,"二层后廊")
T = W
flush("中庭 · 梯间挂画、回廊门窗与装框校园照片",0.003)
