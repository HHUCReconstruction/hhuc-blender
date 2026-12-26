"""The lobby, open circulation and actual deck voids. Positions beyond the photos are inferred."""
T=HD
hd_cut("门厅 · 点式玻璃、四级踏步和三根吊杆",
       lambda x,y,z,w,d,h: (abs(x)>6.68 and d>6 and h>8)
       or (abs(x)<1.93 and y<.16 and abs(y)<.17 and .62<z<3.21 and w<1.4))
hd_cut("挑空门厅 · 玻璃栏板、黑石门套和格栅筒灯",
       lambda x,y,z,w,d,h: (abs(x)>6.5 and d>11 and h>7)
       or (abs(x)>6.52 and y>6.1 and h>6)
       or (abs(abs(x)-3.75)<.022 and abs(y-6.97)<.022 and h>7)
       or (6.47<y<6.59 and 4.91<z<6.22 and h<1.30)
       or (abs(y-5.939)<.01 and z>7.8)
       or (7.79<z<8.05 and abs(y-1.854)<.01 and w<.18)
       or (3.99<z<4.05 and w<.20 and 7.19<y<10.26)
       or (abs(y-12.7)<.04 and h>3)
       or (abs(y-10.391)<.04 and w>10)
       or (abs(y-10.50)<.04 and w>12)
       or (abs(x)>6.5 and d>8 and h<.02))
hd_cut("厚德 · 南入口与校园道路接缝",
       lambda x,y,z,w,d,h: abs(x+22.84)<3.05 and 22.17<y<22.75 and .17<z<3.31)
group("239 | 厚德楼 · 门厅与教学楼内廊")
for sign in [-1,1]:
    x=sign*6.979
    # The side doors visible under the bridge lead into the cross passage.
    box(x,3.54,.075,.728,7.412,4.532,hd_tilewall)
    # Only the lower lobby has this deep portal. Above it the wall ends at
    # the balustrade. Keep the clear sightline to the next landing.
    box(x,3.181,4.607,.728,6.694,3.645,hd_paint)
    box(sign*6.936,6.639,4.614,.519,.585,3.559,hd_paint)
    box(sign*6.936,6.668,4.636,.57,.585,.099,coal)
    box(sign*3.75,6.97,.61,.889,.981,4.013,hd_tilewall)
    # The stone sleeve terminates below the bridge. Only the core is visible above.
    box(sign*3.75,6.724,4.622,.534,.49,3.511,hd_paint)
    box(x,7.96,3.348,.728,1.43,1.014,hd_tilewall)
    box(sign*6.75,10.22,.61,.29,1.38,3.884,hd_tilewall)
    for h in [1.59+i*1.06 for i in range(3)]:
        box(sign*6.61,3.57,h,.016,7.33,.011,seam)
    for y in [7.26,9.50]:
        box(sign*6.78,y,.615,.44,.107,2.81,coal)
    box(sign*6.798,8.375,3.332,.465,2.38,.18,coal)
    # Fixed outer leaves, two central doors opened towards the plaza.
    x=sign*1.913
    plane(x,.0,.64,1.254,2.563,hd_clear)
    plane(x,-.014,1.59,1.254,.115,"门厅 · 蓝条")
    box(x,0,.627,1.253,.103,.045,steel)
    hd_rotate(sign*1.264,-.04,sign*1.507)
    x=-sign*.626
    plane(x,.0,.64,1.25,2.566,hd_clear)
    for h in [.635,3.146]:box(x,0,h,1.255,.081,.055,steel)
    for side9 in [-1,1]:
        cyl(-sign*1.14,side9*.079,1.113,.021,1.126,steel,12)
        for h in [1.15,2.21]:
            rod((-sign*1.14,0,h),(-sign*1.14,side9*.079,h),.013,steel)
    T=HD
    # Clock screen joints continue into the solid left panel.
    for v in [1.59,2.65,3.71]:
        hd_span(-2.89,2.89,11.13,v,.018,.013,seam) if sign<0 else None
    # At the second level the open landing continues to the west annex.
    box(sign*6.908,8.94,7.988,.494,4.858,.294,hd_paint)
    box(sign*6.909,11.463,4.635,.412,.194,3.403,hd_paint)
# Clear the actual route in front of the reception desk and behind the pillars.
box(0,8.48,4.05,13.6,3.98,.56,hd_ceiling)
# Slim clear panes, round handrail, saddle clamps and a continuous dark shoe.
box(0,6.566,4.641,13.35,.164,.116,coal)
for a,b,count in [(-6.653,-4.017,2),(-3.483,3.483,5),(4.017,6.653,2)]:
    width=(b-a)/count
    for j in range(count):
        u=a+(j+.5)*width
        plane(u,6.578,4.721,width-.009,1.043,hd_clear)
    rod((a,6.683,5.698),(b,6.683,5.698),.027,steel,14)
    for i in range(1,count):
        x=a+width*i
        cyl(x,6.673,4.723,.016,.974,steel,10)
        for dz in [4.89,5.557]:
            rod((x,6.559,dz),(x,6.683,dz),.021,steel,10)
            rod((x-.059,6.582,dz),(x+.059,6.582,dz),.014,steel,10)
    for x in (a,b):box(x,6.560,4.747,.021,.044,3.266,alu)
hd_lamp("门厅漫射天光",0,3.836,7.623,10.84,4.105,936,58,(.884,.959,1.))
hd_lamp("门厅侧向补光",-4.91,4.02,7.747,2.37,3.596,282,21,(.873,.951,1.))
for x in np.arange(-5.45,5.51,1.09):
    for y in [7.213,8.767,10.24]:
        cyl(x,y,4.041,.092,.012,steel,16)
        cyl(x,y,4.039,.067,.004,hd_tube,16)
    cyl(x,1.854,7.923,.071,.17,"东区 · 背光",12)
for x in [-2.3,2.3]:
    box(x-22.84,22.215,.617,1.181,.097,2.458,hd_clear)
    frame(x-22.84,22.215,.617,1.181,2.458,.066,.12,alu)
box(-22.84,22.205,3.066,5.796,.144,.246,metal)
for j in range(3):
    box(-22.84,22.429+.27*j,.154,4.26,.271,.462-j*.154,hd_floor)
hd_batch("厚德 · 门厅通道与半开玻璃门","大厅全景 15 和正门 19。两侧门洞、前后玻璃门与二楼桥下灯。",.003)

# A single deck builder subtracts stair cores, the lobby and its double-height void.
def hd_deck(bounds,z,holes,m):
    x0,x1,y0,y1=bounds
    xcuts=sorted({x0,x1}|{q for hole in holes for q in hole[:2] if x0<q<x1})
    for a,b in zip(xcuts,xcuts[1:]):
        intervals=[(y0,y1)]
        for left,right,front,back in holes:
            if not left<(a+b)/2<right:continue
            intervals=[(i,j) for lo,hi in intervals for i,j in [(lo,min(front,hi)),(max(back,lo),hi)] if j-i>.001]
        for lo,hi in intervals:
            box((a+b)/2,(lo+hi)/2,z-.224,b-a,hi-lo,.224,m)
            box((a+b)/2,(lo+hi)/2,z-.25,b-a,hi-lo,.026,hd_ceiling)


for level,z in enumerate(HD_FLOORS):
    cores=[(-53.89,-50.07,4.58,8.77),(-2.08,2.08,15.73,21.94),(22.8,28.69,9.97,13.98)] if level else []
    if level:
        cores.extend((a,b,8.039,9.486) for a,b in HD_WELLS)
    if level==0:cores.append((-6.58,6.58,0,13.491))
    if level==1:
        cores.extend([(-6.64,6.64,0,6.54),(2.244,5.96,13.645,19.023)])
    if level<4:
        hd_deck((-58.05,-38.3,4.64,22.05),z,cores,hd_tile)
        hd_deck((-7.22,28.86,7.92,22.05),z,cores,hd_tile)
        if level==1:hd_deck((-6.65,6.65,6.54,7.92),z,[],hd_tile)
    else:
        hd_deck((-58.09,-38.35,4.615,22.07),16.48,[],roof)
        hd_deck((-7.22,28.86,7.92,22.05),16.48,[(-7.18,7.13,11.,22.16)],roof)
        hd_deck((-7.18,7.13,11.,22.05),z,cores,hd_tile)
    hd_deck((-38.3,-7.22,-.46,22.05),z,cores+([(-26.1,-19.5,-.5,4.21)] if not level else []),hd_tile)
    if level==4:
        hd_deck((-38.3,-7.22,-.43,22.05),20.835,[(-37.6,-7.9,7.997,12.24)],roof)
        hd_deck((-7.14,7.11,11.,22.05),20.702,[],roof)
    # The lift in elevation and room boundaries are inferred from the window bays.
    xa,xb=(-57.88,22.49) if level<4 else (-38.08,6.83)
    if level==1:xa=-57.88
    # The tile shader supplies the joints across adjacent floor slabs.
    for y in [11.605,14.18]:
        if not level:hd_span(xa,xb,y,z+.002,.115,.004,coal)
        elif level==1 and y>13:
            for a,b in [(xa,-38.3),(-7.21,2.244),(5.96,xb)]:hd_span(a,b,y,z+.002,.115,.004,coal)
        else:
            for a,b in [(xa,-38.3),(-7.21,xb)]:hd_span(a,b,y,z+.002,.115,.004,coal)
    for x in np.arange(xa+1.66,xb-1.,3.91):
        if (not level and abs(x)<6.8) or (level>0 and -38.3<x<-7.2):continue
        hd_fixture(x,12.88,z+3.395)
    for a,b in ([(xa,-7.22),(7.22,xb)] if level==0 else [(xa,xb)]):
        if not level:hd_span(a,b,12.883,z+3.395,3.12,.096,hd_ceiling)
        else:
            hd_span(a,-38.3,12.883,z+3.395,3.12,.096,hd_ceiling)
            hd_span(-7.21,b,12.883,z+3.395,3.12,.096,hd_ceiling)
    for j,x in enumerate(([-53,-43,-33,-23,-13,0,11,20] if level<4 else [-33,-23,-13,0])):
        if level>0 and -38.3<x<-7.2:continue
        hd_lamp(f"走廊灯 {level+1}F-{j+1}",x,12.97,z+3.189,6.9,.68,64 if level<2 else 41,86)
    hd_batch(f"厚德 · {level+1}层楼板与内廊","按幕墙高度和门厅楼板分层。走廊、楼梯洞口位置为推定。")

# Clockwise turns at the curved east landing. The half-level landing is the one
# seen from the interior in both P1034213 and P1034514.
T=HD
for x in [-54.05,-49.915]:
    box(x,7.66,.616,.16,6.16,15.591,hd_paint)
cyl(-51.25,1.66,.099,.205,16.392,hd_paint,36)
for i in range(4):
    z=HD_FLOORS[i]
    at=z+2.01 if i<3 else 16.44
    def arc(j,off=0):
        a=pi+pi*j/36
        return (-51.98+(2.974+off)*cos(a),4.22+(3.124+off)*sin(a))
    outline=[(-54.969,4.55),arc(0)]+[arc(j) for j in range(1,37)]+[(-48.99,4.55)]
    if not i:poly(outline,.32,.296,hd_floor)
    poly(outline,at-.17,.17,hd_floor if i<3 else roof)
    if i==3:break
    box(-51.98,4.939,at-.17,3.864,.844,.17,hd_floor)
    for sign in (-1,1):
        box(-51.98+sign*1.944,6.65,at-.13,.139,4.31,.13,hd_floor)
    cyl(-51.25,1.66,at,.223,.131,slate,36)
    for j in range(36):
        a,b=arc(j,-.145),arc(j+1,-.145)
        for h,r in [(.18,.009),(.39,.009),(.60,.009),(.808,.009),(1.052,.032)]:
            rod((*a,at+h),(*b,at+h),r,steel,9)
        poly([arc(j,-.01),arc(j+1,-.01),arc(j+1,-.069),arc(j,-.069)],at,.089,coal)
        if j%4==0:
            cyl(*a,at,.019,1.055,steel,10)
            cyl(*a,at,.047,.026,steel,10)
    for j in range(-2,3):
        y1=4.22-3.122*sqrt(1-(j*.897/2.975)**2)
        box(-51.98+j*.897,(4.485+y1)/2,at+.0007,.006,4.485-y1,.0015,seam)
    for j in range(1,4):
        w=5.91*sqrt(1-(j*.793/3.122)**2)
        box(-51.98,4.22-j*.793,at+.0007,w,.006,.0015,seam)
    hd_flight(-52.956,8.77,5.36,z,1.805,2.01,inside=1)
    hd_flight(-51.004,5.36,8.77,at,1.805,2.01,inside=-1)
    for y,h in [(5.36,at),(8.77,z+4.02)]:
        rod((-52.1,y,h+1.05),(-51.86,y,h+1.05),.03,steel)
    hd_lamp(f"东梯 {i+1}",-51.98,3.67,at+3.13,2.1,1.12,16,54)
hd_batch("厚德东梯 · 弧窗平台与双跑梯","两段东梯视频可见偏心圆柱、外弧四道横杆和梯井竖杆。标高由窗带推定。",replace=True)

# Centre stair continues to the setback fifth floor. A separate transverse
# stair is tucked into the west return facing its tall opening.
group("240 | 厚德楼 · 楼梯与连廊")
for i,z in enumerate(HD_FLOORS[:4]):
    T=HD
    for x in [-2.157,2.157]:
        box(x,18.827,z,.152,6.315,3.791,hd_paint)
    hd_flight(-1.058,15.73,19.16,z,1.949,2.01)
    hd_flight(1.058,19.16,15.73,z+2.01,1.949,2.01,inside=-1)
    box(0,20.574,z+1.828,4.16,2.828,.182,hd_floor)
    rod((-.138,19.16,z+3.059),(.138,19.16,z+3.059),.032,steel)
    hd_fixture(0,20.566,z+5.848 if i<3 else 20.452)
    hd_lamp(f"中梯 {i+1}",0,20.48,z+5.38,1.83,1.17,33,47)
    if i==3:break
    hd_rotate(22.80,11.975,-pi/2)
    hd_flight(-1.036,0,3.43,z,1.888,2.01)
    hd_flight(1.036,3.43,0,z+2.01,1.888,2.01,inside=-1)
    box(0,4.683,z+1.827,3.995,2.508,.183,hd_floor)
    rod((-.134,3.43,z+3.059),(.134,3.43,z+3.059),.032,steel)
    hd_lamp(f"西梯 {i+1}",0,4.61,z+5.158,1.49,1.89,26,45)
T=HD
for y in [9.901,14.061]:box(25.795,y,.616,5.976,.146,15.631,hd_paint)
hd_batch("厚德 · 中梯与西端折返梯","根据退台和西山墙梯窗推定。无原竣工平面，楼梯位置及梯段长度待核。",.003)
