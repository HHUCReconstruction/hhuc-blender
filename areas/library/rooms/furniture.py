"""Repeated furniture uses shared mesh data. Local templates face -Y."""
T = Matrix.Identity(4)
group("203 | 图书馆 · 书架与阅览家具")
oakchair = "馆内 | 钢架灰"
paper = "馆内 | 书页"
red = "馆内 | 红管椅"
mat("馆内 | 存包蓝", "205486", 0.39, 0.23)
mat("馆内 | 提示蓝", "21467d", 0.41)
mat("馆内 | 读卡器", "101a21", 0.24, 0.23)
mat("馆内 | 门禁绿", "60be96", 0.31)
mat("馆内 | 藤条", "ba9257", 0.48)
grain("馆内 | 布帘","afa998","dcd8ca",0.84,175,0.00013)
templates = {}


def keep(key):
    o = flush(key)
    mesh = o.data
    mesh.transform(Matrix.Translation(o.location))
    templates[key] = mesh
    bpy.data.objects.remove(o, do_unlink=True)


def place(key, x, y, z, a=0, bevel=None):
    ob = bpy.data.objects.new(key, templates[key])
    collection.objects.link(ob)
    ob.matrix_world = W @ pose(x,y,z,a)
    if bevel:
        mod = ob.modifiers.new("封边圆角","BEVEL")
        mod.width,mod.segments = bevel,2
    return ob


def caption(name, text, x,y,z, size, angle, paint, face=W):
    curve = bpy.data.curves.new(name, "FONT")
    curve.font = next(f for f in bpy.data.fonts if f.name.startswith("SimHei"))
    curve.body = text
    curve.size = size
    curve.align_x, curve.align_y = "CENTER","CENTER"
    curve.extrude = 0.002
    curve.materials.append(M[paint])
    obj = bpy.data.objects.new(name, curve)
    collection.objects.link(obj)
    obj.matrix_world = face @ pose(x,y,z,angle) @ Matrix.Rotation(pi/2,4,"X")
    return obj


# A shelf consists of real boards, three independent bays, varied book blocks,
# pale spine labels, oak end panels and a framed catalogue card.
grain("馆内 | 书架实木封板","6c3723","a65c36",0.32,7,0.00019)
shelves = []
for variant in range(4):
    for x in (-1.32,1.32):
        box(x,0,0,0.047,0.52,2.152,"馆内 | 书架实木封板")
        side0 = copysign(1,x)
        box(x+side0*0.026,0,1.456,0.012,0.236,0.304,brass)
        box(x+side0*0.033,0,1.469,0.006,0.211,0.278,paper)
        # The heading and rows are visible in the photograph. The class
        # numbers vary from shelf to shelf and cannot be read reliably.
        for row in range(7):
            width = 0.108 if not row else 0.158-0.023*((variant+row)%3)
            box(x+side0*0.0365,0,1.709-row*0.034,0.001,width,
                0.008 if not row else 0.0028,ink if not row else oakchair)
        for y in (-0.202,0.202):
            box(x+side0*0.025,y,0.127,0.017,0.021,1.925,oak)
        for z in (0.13,0.62):
            box(x+side0*0.025,0,z,0.018,0.41,0.026,oak)
        for j in range(15):
            v = -0.202+j*0.404/14
            rim = (x+side0*0.025,v,2.036+0.047*cos(v*pi/0.404))
            if j:
                rod(previous_rim,rim,0.011,oak,8)
            previous_rim = rim
    for i in range(4):
        box(-1.295+i*0.864,0,0.056,0.024,0.465,2.05,oakchair)
    box(0,0,0.069,2.61,0.014,2.01,oakchair)
    for j in range(7):
        z = 0.09+j*0.331
        box(0,0,z,2.618,0.484,0.026,oakchair if j<6 else oak)
        if j==6:
            break
        for sg in (-1,1):
            for col in range(3):
                start = -1.272+col*0.864
                x = start
                series = rng.randrange(12)
                while x < start+0.775:
                    width = rng.uniform(0.022,0.063)
                    ht = rng.uniform(0.208,0.295)
                    depth = rng.uniform(0.17,0.225)
                    if rng.random()<0.35:
                        series = rng.randrange(12)
                    cx=x+width/2
                    box(cx,sg*(0.015+depth/2),z+0.026,width-0.001,depth,ht,
                        f"馆内 | 装帧 {series:02}")
                    if rng.random()<0.88:
                        box(cx,sg*(0.016+depth),z+0.059,width*0.86,0.002,0.037,paper)
                    if rng.random()<0.46:
                        box(cx,sg*(0.016+depth),z+ht-0.031,width*0.63,0.003,0.006,paper)
                    x += width + 0.002
    key = "阅览 · 三跨双面书架 " + str(variant+1)
    keep(key)
    shelves.append(key)
for vintage in (False,True):
    m0 = red if vintage else oak
    for dx0 in (-0.198,0.198):
        for dy0 in (-0.196,0.196):
            rod((dx0,dy0,0.014),(dx0*0.93,dy0*0.91,0.448),0.016 if vintage else 0.022,m0)
            cyl(dx0,dy0,0,0.019,0.018,skirting,8)
        rod((dx0,0.176,0.41),(dx0,0.226,0.823),0.017,m0)
        rod((dx0,-0.176,0.395),(dx0,0.176,0.395),0.017,m0)
    box(0,0,0.423,0.426,0.42,0.041,"馆内 | 椅面" if vintage else oak)
    box(0,0.212,0.675,0.398,0.035,0.121,"馆内 | 椅面" if vintage else oak)
    rod((-0.2,0.224,0.813),(0.2,0.224,0.813),0.019,m0)
    keep("阅览 · 红色钢管椅" if vintage else "阅览 · 木椅")
for x in (-1.038,1.038):
    for y in (-0.46,0.46):
        box(x,y,0,0.065,0.065,0.717,oak)
    box(x,0,0.175,0.06,0.946,0.071,oak)
box(0,0,0.64,2.153,0.918,0.087,oak)
box(0,0,0.717,2.29,1.16,0.046,oak)
keep("阅览 · 六席长桌")
# Small reading group in the upper gallery.
cane = "馆内 | 藤条"
for sx in (-1,1):
    for sy in (-1,1):
        rod((sx*0.245,sy*0.25,0),(sx*0.216,sy*0.22,0.59),0.022,cane)
    rod((sx*0.216,-0.22,0.581),(sx*0.216,0.22,0.581),0.025,cane)
for i in range(17):
    u = pi*i/16
    x = cos(u)*0.227
    y = sin(u)*0.19+0.069
    rod((x,y,0.42),(x*1.09,y*1.12,0.752+0.063*sin(u)),0.011,cane,8)
    tip = (x*1.09,y*1.12,0.752+0.063*sin(u))
    if i:
        rod(last,tip,0.021,cane,8)
    last = tip
cyl(0,0,0.385,0.254,0.053,cane)
keep("回廊 · 弧背藤椅")
T = W
