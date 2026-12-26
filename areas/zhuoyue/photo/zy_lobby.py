"""Ground glass, public desk and paired side passages. Pano 95, facing south."""
group("249 | 卓越楼 · 首层门厅与两翼通道")
T=ZY
for k in (-1,1):
    # Centre mullion and one clear pair of walking openings, visible from outside.
    for j in range(8):
        x=k*(.319+(j+.5)*1.054)
        sill=2.612 if j==2 else 0.
        box(k*(.319+j*1.054),-.245,zf+sill,.053,.11,3.526-sill,alu)
        if j not in (1,2):
            plane(x,-.233,zf+.027,1.051,2.61,zy_glass)
            box(x,-.255,zf+1.031,1.047,.008,.079,"门厅 · 蓝条")
        else:
            # Swing both leaves into the lobby, carrying the push bars with them.
            side9=1 if j==1 else -1
            T=ZY@pose(x-k*side9*.518,-.237,zf,side9*1.449*k)
            sign=k*side9
            plane(sign*.518,0,.019,1.036,2.568,zy_glass)
            for dz in (.015,2.541):
                box(sign*.518,0,dz,1.037,.051,.055,alu)
            box(sign*.518,-.009,1.031,1.029,.009,.079,"门厅 · 蓝条")
            for yy in (-.074,.074):
                cyl(sign*.918,yy,.676,.016,1.017,steel,12)
                for h in (.748,1.619):
                    rod((sign*.918,0,h),(sign*.918,yy,h),.013,steel,8)
            T=ZY
        plane(x,-.234,zf+2.659,1.052,.866,zy_glass)
    for dz in (2.61,3.476):
        box(k*4.549,-.256,zf+dz,8.492,.118,.069,alu)
    box(k*2.43,.632,zf+.007,2.03,1.12,.009,"门厅 · 门毡")
box(0,-.32,zf,.605,.615,3.6,zy_wall)
# A clear opening beside each exhibit niche and a cross passage to both wings.
for k in (-1,1):
    x=k*6.715
    for lo,hi in ((-.16,2.833),(4.223,4.559),(6.768,8.92),(12.02,16.76)):
        box(x,(lo+hi)/2,zf,.222,hi-lo,3.087,zy_wall)
    for a,b in ((4.559,6.768),(8.92,12.02)):
        box(x,(a+b)/2,zf+2.595,.259,b-a,.548,zy_wall)
        for y in (a,b):
            box(x,y,zf,.254,.098,2.595,zy_wood)
        box(x,(a+b)/2,zf+2.531,.254,b-a,.077,zy_wood)
    if k==1:
        for lo,hi in ((0,.948),(2.13,3.121)):
            box(x,3.528,zf+lo,.225,1.39,hi-lo,zy_wall)
        box(x,3.528,zf+.941,.369,1.554,.052,zy_wall)
        T=ZY@pose(x,3.528,zf+.974,pi/2)
        band(0,0,0,1.382,1.148,2,alu,"馆内 | 烟灰窗玻璃",None,.066,.034)
        T=ZY
        box(7.83,3.51,zf,.166,3.23,3.18,zy_paint)
    else:
        box(x,3.528,zf,.222,1.391,3.1,zy_wall)
    for a,b in ((-16.205,-6.82),(6.82,16.205)):
        if k==-1:
            box((a+b)/2,ZY0+k*1.575,zf,b-a,.213,3.788,zy_paint)
    # Gallery end at the south wall, facing the shaft.
    T=ZY@pose(0,15.392)
    if k==1:
        zy_hall_wall(13.475,zf,3.868,[-4.31,-1.88,1.88,4.31])
    T=ZY
    box(k*4.769,6.541,zf+2.918,3.895,3.451,.098,zy_ceiling)
    box(k*11.482,ZY0,zf+3.011,9.34,2.946,.084,zy_ceiling)
    box(k*9.403,5.816,zf, .192,6.49,3.73,zy_paint)
    box(k*8.11,8.766,zf,2.371,.201,3.646,zy_paint)
# The bands are straight in plan. The foyer panorama curves them optically.
for x in (-5.45,-3.48,-1.74,0,1.74,3.48,5.45):
    box(x,7.577,zf+.0008,.087,15.44,.0032,zy_black)
for k in (-1,1):
    box(k*11.432,ZY0+1.379,zf+.001,9.522,.069,.003,zy_black)
    box(k*11.432,ZY0-1.379,zf+.001,9.522,.069,.003,zy_black)
box(0,3.238,3.606,13.361,6.849,.104,zy_ceiling)
for j in range(-5,6):
    box(j*1.194,3.174,3.597,.009,6.69,.011,zy_grid)
for j in range(1,6):
    box(0,j*1.096,3.597,13.193,.009,.011,zy_grid)
for x in (-5.233,-3.48,-1.751,0,1.751,3.48,5.233):
    for y in (.97,3.029,5.143):
        cyl(x,y,3.558,.092,.047,alu,16)
        cyl(x,y,3.553,.065,.013,zy_led,16)
for x in (-3.054,3.054):
    box(x,3.157,3.505,.105,6.704,.095,zy_cap)
zy_local_uv(zy_batch("一楼玻璃正门、门厅灯槽与展墙两侧通道",.003))
for k in (-1,1):
    zy_light(f"门厅灯 {k}",k*3.232,4.43,3.447,4.29,1.72,69,157)
    zy_light(f"侧廊灯 {k}",k*4.67,8.166,3.382,2.625,1.56,71,112)
    zy_light(f"走廊灯 1F-{k}",k*11.387,ZY0,3.445,6.22,1.136,75,142)
zy_light("南廊展灯",0,14.157,3.403,6.44,1.08,112,168)
# The consultation lectern is a low, tilted table at the west service window.
box(5.274,1.822,zf,1.382,.692,.068,alu)
box(5.274,1.822,zf+.068,.704,.402,.823,zy_grid)
T=ZY@pose(5.274,1.822,zf+.932,-1.21)@Matrix.Rotation(.426,4,"X")
box(0,0,0,1.682,.803,.067,alu)
for k in (-1,1):
    box(k*.4,0,.068,.784,.728,.004,zy_pearl)
    box(k*.4,.324,.073,.782,.075,.004,zy_sea)
    for j in range(10):
        box(k*.4,.249-j*.058,.073,.706,.005,.003,zy_grid)
T=ZY
box(5.237,2.965,zf+.074,.376,.414,.588,zy_sea)
box(5.237,2.965,zf+.656,.423,.455,.065,zy_sea)
box(5.237,2.747,zf+.289,.261,.023,.156,zy_cap)
for k in (-1,1):
    rod((5.237+k*.182,3.128,zf+.08),(5.237+k*.226,3.128,zf+.08),.078,dark,12)
# East wall campus exhibition rack.
T=ZY@pose(-6.381,2.407,zf,pi/2)
for x in (-1.732,0,1.732):
    box(x,0,0,.044,.075,2.16,alu)
    box(x,0,0,.123,.397,.024,metal)
for i in range(2):
    box(-.866+i*1.732,0,.456,1.668,.043,1.582,zy_wall)
    for j in range(3):
        for k in range(2):
            render_print(-1.275+i*1.732+k*.811,-.026,.545+j*.467,.774,.435,i*6+j*2+k+1)
T=ZY
zy_batch("西侧服务窗查询台与东侧校园展架",.003)
