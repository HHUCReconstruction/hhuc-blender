"""Reading wing and periodicals room. Interior subdivisions are inferred."""
group("204 | 图书馆 · 西阅览楼与东刊阅室")
T = W
lamp_positions = []
mat("馆内 | 浅绿门", "96a78b", 0.49)
lamp_green = luminous("馆内 | 通行提示", "36ff99", 2.6, "a")
lamp_blue = luminous("馆内 | 读卡灯", "196fff", 3.8, "a")


def light_bank(x,y,z, length=2.98):
    box(x,y,z,0.192,length,0.054,stainless)
    for q in (-0.042,0.042):
        rod((x+q,y-length/2+0.06,z),(x+q,y+length/2-0.06,z),0.019,tube,10)
    for j in range(15):
        box(x,y-length*0.465+length*j*0.066,z-0.024,0.19,0.012,0.047,ivory)


def ceiling_fan(x,y,z,angle):
    cyl(x,y,z-0.295,0.017,0.305,ivory)
    cyl(x,y,z-0.319,0.109,0.088,ivory)
    cyl(x,y,z-0.359,0.079,0.045,ivory)
    for i in range(3):
        a = angle+i*tau/3
        poly([(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
              for u,v in [(0.073,-0.024),(0.28,-0.063),(0.625,-0.061),
                          (0.681,0.035),(0.37,0.077),(0.073,0.032)]],z-0.31,0.012,ivory)


def table(x,y,z,old=False,study=True):
    place("阅览 · 六席长桌",x,y,z,bevel=0.008)
    for j in range(3):
        for side0 in (-1,1):
            place("阅览 · 红色钢管椅" if old else "阅览 · 木椅",
                  x+(j-1)*0.738+rng.uniform(-0.04,0.04),
                  y+side0*rng.uniform(0.76,0.903),z,
                  (0 if side0>0 else pi)+rng.uniform(-0.085,0.085))
    if study:
        for u,v in [(-0.72,-0.33),(0.21,0.28)]:
            h = z+0.763
            for j in range(rng.randrange(1,4)):
                a0 = f"馆内 | 装帧 {rng.randrange(12):02}"
                box(x+u,y+v,h,0.18,0.253,0.029,a0)
                box(x+u+0.004,y+v,h+0.003,0.177,0.25,0.022,paper)
                h += 0.029
        cyl(x-0.12,y-0.16,z+0.763,0.035,0.194,ink,16)
        cyl(x-0.12,y-0.16,z+0.957,0.036,0.022,stainless,16)
        # Exercise book, ruled pages and pen, all resting on the table.
        box(x+0.59,y-0.31,z+0.763,0.355,0.239,0.01,"馆内 | 装帧 02")
        for side in (-1,1):
            box(x+0.59+side*0.086,y-0.31,z+0.773,0.169,0.231,0.003,paper)
        rod((x+0.63,y-0.371,z+0.781),(x+0.725,y-0.275,z+0.781),0.005,ink,8)


def reading_drapery(z,top):
    # Pre-move reading-room view. Four separately hanging lengths on
    # a continuous track, with the top pleats opening towards the hem.
    box(-17.57,92.031,top-0.042,0.052,5.05,0.042,stainless)
    cloth = "馆内 | 布帘"
    for j,(a,b) in enumerate(((89.52,90.77),(90.782,92.09),(92.141,93.35),(93.363,94.53))):
        pts,quads = [],[]
        for i in range(81):
            u = i/80
            angle = 8*tau*u + 0.33*sin(u*11+j)
            for k in range(7):
                t = k/6
                y = a+(b-a)*u+0.011*t*sin(6*u+j)
                x = -17.57+(0.046+0.022*t)*sin(angle+0.35*t*sin(u*9+j))
                v = (top-0.043)*(1-t)+(z+0.071+0.009*cos(angle))*t
                pts.append((x,y,v))
                n = len(pts)-1
                if i and k:
                    quads.append((n-8,n-7,n,n-1))
        build(pts,quads,cloth)
    # The tall cream floor unit is tucked into the far, window-side corner.
    box(-17.263,89.974,z,0.358,0.529,1.859,ivory)
    box(-17.081,89.974,z+1.505,0.014,0.47,0.272,ink)
    for j in range(8):
        box(-17.067,89.974,z+1.512+j*0.034,0.019,0.462,0.014,ivory)
    box(-17.076,89.974,z+1.352,0.021,0.163,0.049,stainless)


def pillar_card(x,z):
    for side in (-1,1):
        x0 = x+side*0.166
        box(x0,94.254,z+1.406,0.005,0.297,0.221,ivory)
        for h in (1.409,1.582):
            box(x0+side*0.003,94.254,z+h,0.002,0.296,0.041,"馆内 | 提示蓝")
        for i in range(5):
            box(x0+side*0.003,94.254,z+1.469+i*0.023,0.002,0.24-0.019*(i%3),0.004,ink)


west_floors = [F0,F1,7.243,10.826,14.409,17.715]
for level,z in enumerate(west_floors[:-1]):
    top = west_floors[level+1]-0.22
    # Clear opening between floors, including the stair to the upper stacks.
    for a,b,c,d in [(-17.86,21.85,89.36,94.63),(-17.86,12.27,94.63,98.85),
                    (15.21,21.85,94.63,98.85), (12.27,15.21,98.43,98.85)]:
        block(a,b,c,d,z-0.207,z,floor)
        if level==4:
            continue
        block(a,b,c,d,top,top+0.014,plaster)
    if level==0:
        block(12.27,15.21,94.63,98.43,0.48,z,floor)
    if level<4:
        stairs(12.32,94.68,z,west_floors[level+1],f"阅览楼 · {level+1}F 楼梯")
    if level:
        balustrade((12.24,94.67),(12.24,98.48),z)
        balustrade((15.24,94.67),(15.24,98.48),z)
    block(-17.94,-17.72,89.37,98.81,z,top,plaster)
    reading_drapery(z,top)
    block(-17.72,21.75,89.407,89.465,z,z+0.123,skirting)
    for x in (-15.77,-10.48,-5.19,0.1,5.39,10.68,16.2):
        box(x,94.254,z,0.328,0.328,top-z,plaster)
        box(x,94.254,z,0.342,0.342,0.117,skirting)
        if x in (-10.48,0.1,10.68):
            pillar_card(x,z)
    for n in range(14):
        x = -16.38+n*2.01
        place(shelves[(level+n)%4],x,96.746,z,pi/2)
    for j in range(10):
        x = -15.98+3.13*j
        table(x,91.34,z,False,(j+level)%4==0)
        for y in (91.82,96.27):
            light_bank(x,y,top-0.069)
        if j%2==0:
            ceiling_fan(x+1.53,93.12,top,rng.random()*tau)
    for j in range(4):
        lamp_positions.append((-13.22+j*8.38,93.97,top-0.132,7.72,5.28,246))
    # Frosted partition, pale green door and square clock near the exit (video 0:12–0:22).
    T = W @ pose(15.87,91.95,z,pi/2)
    for u in (-1.85,-0.64):
        frame(u,0,0,1.214,top-z,0.048,0.092,dark)
        box(u,0,0.03,1.156,0.019,top-z-0.07,tinted)
        box(u,0,1.105,1.18,0.034,0.054,red)
        box(u,0,1.173,1.18,0.023,0.695,"馆内 | 布帘")
    box(0.397,0,0,0.862,0.11,top-z,plaster)
    box(2.96,0,0,1.36,0.11,top-z,plaster)
    box(1.544,0,2.107,1.48,0.11,top-z-2.107,plaster)
    box(1.058,0,0,0.457,0.087,2.092,"馆内 | 浅绿门")
    box(2.325,0,0,0.119,0.15,2.126,"馆内 | 浅绿门")
    box(0.382,0.08,1.844,0.398,0.067,0.397,dark)
    box(0.382,0.121,1.863,0.361,0.014,0.36,ivory)
    for i in range(12):
        box(0.382+sin(i*pi/6)*0.148,0.139,2.035+cos(i*pi/6)*0.148,0.013,0.011,0.022,ink)
    for a in (0.41,2.77):
        rod((0.382,0.146,2.044),(0.382+sin(a)*0.112,0.146,2.044+cos(a)*0.112),0.008,ink,6)
    T = W
    flush(f"西阅览楼 · {level+1}F 吊扇、灯盘、隔断和楼板",0.002)
# East wing floors follow the three facade bays (one bay starts behind the return).
for level,z in enumerate((F0,F1,7.18)):
    top = (3.45,6.965,10.49)[level]
    block(44.28,53.57,101.28,112.12,z-0.214,z,floor)
    block(44.28,53.57,101.28,112.12,top,top+0.075,plaster)
    block(44.28,53.55,101.38,101.58,z,top,plaster)
    for j in range(3):
        place(shelves[(level+j+1)%4],45.23,105.89+2.85*j,z,pi/2)
        place(shelves[(level+j)%4],45.96+2.77*j,101.914,z)
    for j in range(3):
        for i in range(2):
            x,y = 47.86+3.41*i,103.79+3.119*j
            table(x,y,z,level==0,(i+j+level)%3==0)
            light_bank(x,y,top-0.077,2.19)
            lamp_positions.append((x,y,top-0.121,2.2,1.28,39))
    for y in (104.66,108.07):
        ceiling_fan(49.52,y,top,rng.random()*pi)
    flush(f"东翼 · {level+1}F 桌面、吊扇与刊阅空间",0.003)

group("205 | 图书馆 · 门禁、存包柜与回廊陈设")
# Threshold station, measured in the entrance frame without scaling its equipment.
E = W @ pose(41.725,91.65,0,0.6197)
T = E
for j in range(6):
    x = -3.68+j*0.932
    y = 5.10
    box(x,y,F0,0.228,0.918,0.955,stainless)
    for sg in (-1,1):
        cyl(x,y+sg*0.46,F0,0.114,0.962,stainless,24)
        cyl(x,y+sg*0.46,F0+0.807,0.117,0.014,lamp_green,24)
        box(x,y+sg*0.402,F0+0.953,0.127,0.199,0.016,"馆内 | 读卡器")
        box(x,y+sg*0.402,F0+0.97,0.067,0.055,0.004,lamp_green)
        box(x+sg*0.116,y,F0+0.174,0.012,0.187,0.589,"馆内 | 读卡器")
        box(x+sg*0.123,y,F0+0.217,0.004,0.028,0.497,lamp_blue)
    if j<5:
        box(x+0.233,y,F0+0.229,0.236,0.022,0.47,clear)
    box(x,6.12,F0,0.145,0.535,0.063,stainless)
    box(x,6.12,F0+0.06,0.109,0.459,1.484,ivory)
    box(x,6.12,F0+0.245,0.113,0.462,0.066,stainless)
    box(x,6.355,F0+1.371,0.078,0.018,0.029,"馆内 | 读卡器")
flush("门厅 · 五通道不锈钢闸机和独立防盗门",0.018)
box(2.44,5.36,F0,1.842,0.78,0.793,oak)
box(2.44,5.36,F0+0.793,1.975,0.87,0.058,oak)
box(2.82,5.47,F0+0.897,0.47,0.067,0.29,ink)
box(2.82,5.47,F0+0.844,0.084,0.075,0.078,ink)
for n in range(4):
    x = 1.8+0.124*n
    box(x,5.23,F0+0.851+0.033*n,0.226,0.283,0.032,paper)
for x in (-5.624,-4.86):
    cyl(x,5.068,F0,0.161,0.047,stainless)
    cyl(x,5.068,F0,0.022,0.94,stainless)
box(-5.241,5.068,F0+0.855,0.764,0.029,0.061,"馆内 | 提示蓝")
for j in range(5):
    y = 7.15+j*1.29
    x = -1.26+j*0.635
    poly([(x+u,y+v) for u,v in [(-0.07,0.12),(-0.07,-0.058),(-0.13,-0.058),(0,-0.21),
                               (0.13,-0.058),(0.07,-0.058),(0.07,0.12)]],F0+0.002,0.002,"馆内 | 提示蓝")
flush("门厅 · 值班桌、隔离带及地面导向",0.004)
T = W
for j in range(15):
    y=100.48+j*0.307
    for k in range(5):
        z=F0+k*0.361
        box(23.83,y,z,0.491,0.306,0.36,stainless)
        box(24.086,y,z+0.009,0.023,0.29,0.342,"馆内 | 存包蓝")
        box(24.105,y+0.099,z+0.149,0.018,0.024,0.054,stainless)
        box(24.101,y-0.044,z+0.275,0.009,0.099,0.034,paper)
        for n in range(3):
            box(24.099,y,z+0.048+n*0.014,0.005,0.103,0.005,ink)
flush("中庭 · 西侧蓝色寄存柜",0.003)
caption("中庭 · 静","静",35.18,103.76,F1-0.284,0.438,0,"馆内 | 提示蓝")
for i in range(4):
    x = 26.91+i*2.19
    for sign in (-1,1):
        place("回廊 · 弧背藤椅",x+sign*0.57,92.55,F1,-sign*pi/2)
    cyl(x,92.55,F1,0.208,0.039,oak)
    cyl(x,92.55,F1,0.056,0.54,oak)
    cyl(x,92.55,F1+0.525,0.35,0.041,oak)
flush("回廊 · 藤椅间的木圆桌",0.006)
