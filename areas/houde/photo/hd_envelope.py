"""Front, side and rear openings seen in the aerial clips, P1046208 and panorama 16."""
group("80 | 厚德楼 · 五层主翼与两侧教学楼")
T = HD
# The long north windows rise above a blue-grey apron. Set the glass back from the
# two end fins. The shallow backing cards from the earlier pass are no longer needed.
for level in (1,2,3):
    z = HD_FLOORS[level]
    for left,right,n in [(-36.27,-26.17,11),(-26.02,-19.58,7),(-19.43,-9.33,11)]:
        hd_window(left,right,-.74,z+1.215,2.55,n,hd_glass,.45)
        hd_span(left,right,-.62,z-.217,.32,1.434,mid)
        hd_span(left,right,-.62,z+3.765,.32,.038,mid)
        for j in range(n):
            u=left+(j+.5)*(right-left)/n
            if (j+level*3+int(-left))%7 in (1,2,3):
                amount=3+(j*31+level*7)%8
                for k in range(amount):
                    box(u-.405+k*.077,-.522+.023*cos(k*2.8),z+1.232,.083,.046,2.50,
                        ("窗内 · 米色布帘","窗内 · 纱帘")[(level+j)%2])
        for dz in [.14,.345,.55,.755]:
            hd_span(left,right,-.538,z+1.215+dz,.024,.024,steel)
        for u in np.linspace(left,right,n+1):
            box(u,-.536,z+1.215,.027,.027,.78,steel)
    for x in [-37.35,-26.10,-19.50,-8.25]:
        box(x,-.735,z-.217,2.145 if abs(x+22.8)>14 else .218,.61,4.02,hd_ice)
    box(-22.8,-.935,z-.237,27.25,.375,.126,hd_ice)
    hd_batch("北翼 · 第%d层长窗、纱帘与护栏"%(level+1),"厚德楼航拍及正门地面照片。帘布开合按开间估计。",replace=True)

# Retain the photographed elevated entrance, stair guardrails and fascia.
hd_cut("北翼 · 首层内凹平台、双侧梯与顶层出檐",
       lambda x,y,z,w,d,h: (y>1.10 and z<4.22 and x<-24.6 and h>1.6 and w<5.9)
       or (y>1.10 and z<4.22 and x>-21.0 and h>1.6 and w<5.9)
       or (y>1.97 and 1.6<z<4.12 and abs(x+22.8)<2.68)
       or (z>4.35 and z<20.24 and y<1.8 and h>7 and abs(x+22.8)<14.4)
       or (17.72<z<20.11 and -1.1<y<1.6 and h>.55))
for x in [-38.25,-7.35]:
    box(x,1.906,.09,.29,5.937,20.75,hd_ice)
    box(x,6.2,16.44,.29,3.18,4.4,hd_ice)
    box(x,14.93,16.44,.29,14.27,4.4,hd_ice)
# No solid classroom block beneath the arched skylight.
z=HD_FLOORS[4]
for x in [-37.13,-8.47]:
    box(x,-.567,16.46,2.62,.50,1.41,hd_ice)
top_windows=[(-22.8+dx-ww/2,-22.8+dx+ww/2,1.437,2.018)
             for dx,ww in [(-11.52,3.71),(-5.76,5.12),(0,5.12),(5.76,5.12),(11.52,3.71)]]
hd_wall(-38.35,-7.25,-.22,z,4.075,top_windows,hd_ice)
for a,b,dz,h in top_windows:
    hd_window(a,b,-.33,z+dz,h,6 if b-a>4 else 4,hd_glass,.40)
for x in [-26.3,-19.3]:
    box(x,1.52,.616,.196,2.68,3.53,hd_paint)
for x in [-25.59,-20.01]:
    box(x,2.82,1.26,.88,.20,2.86,hd_paint)
box(-22.8,2.82,3.54,4.86,.2,.62,hd_paint)
for i in range(4):
    box(-22.8,3.036+i*.302,.61,4.93,.302,.65-i*.161,hd_floor)
hd_batch("厚德 · 顶层退窗和北侧平台内阶","由主楼长窗及一层架高平台推定进深。")

# West elevation. The oblique flight shows an almost blind end wall and a stair
# strip, instead of a repeated row of classroom windows.
for level,z in enumerate(HD_FLOORS):
    if level==4:
        hd_rotate(-.10,11.19,0)
        slots=[(-6.9+i*2.045,-5.45+i*2.045,.62,2.62) for i in range(7)]
        hd_wall(-7.08,7.17,0,z,4.0,slots,hd_ice)
        for a,b,lo,h in slots:hd_window(a,b,0,z+lo,h,2)
        T=HD
        for x in [-7.,6.97]: box(x,16.63,z,.24,10.88,4.04,hd_ice)
        break
    start = -7.24 if level>=2 else 7.16
    slots=[(u-.244,u+.244,.69,2.28) for u in [-5.7,-4.68,21.92,22.91,27.9] if u>start]
    for i in range(4):
        x=.057+i*6.066
        if x<start or (level<2 and i<2):continue
        slots.append((x-2.646,x+2.646,.69,2.35))
    if level<2:
        slots.append((9.31,13.88,0,3.055))
        slots=[entry for entry in slots if entry[0]<9.32 or entry[0]>14]
    hd_wall(start,28.91,7.925,z-.219,4.02,slots,hd_ice)
    for a,b,dz,h in slots:
        if dz:hd_window(a,b,7.816,z+dz-.219,h,1 if b-a<1 else 5,hd_glass,.48)
    hd_rotate(28.825,14.957,pi/2)
    slots=[(-6.22,-5.73,.62,2.29),(-3.50,-1.16,.15,3.45)]
    hd_wall(-7.01,7.21,0,z-.219,4.02,slots,hd_ice)
    for a,b,dz,h in slots:hd_window(a,b,-.11,z-.219+dz,h,1 if b-a<1 else 2)
    T=HD
for x in [-6.68,5.81,21.10,26.21]:
    cyl(x,7.664,8.38 if x<7 else .12,.068,8.24 if x<7 else 16.53,metal,12)
for j in range(13):
    box(-7.1+j*2.958,7.825,16.43,.251,.312,1.27,hd_ice)
box(10.72,7.82,17.627,36.1,.39,.23,hd_ice)
for x in [-5.7,-4.68,21.92,22.91,27.9]:
    box(x,7.92,-.01,1.05,.22,.41,hd_ice)
for x,y,w,d,z in [(10.85,15.03,36.16,14.24,16.48),(-.08,16.69,14.38,11.02,20.68)]:
    for sign in [-1,1]:
        box(x+sign*(w/2-.084),y,z,.168,d,.53,hd_ice)
        box(x,y+sign*(d/2-.084),z,w,.168,.53,hd_ice)
hd_batch("西翼 · 楼梯窄窗、屋顶透空框架和退台","第四天厚德楼侧面航拍。楼梯窄窗、透空屋架和机房退台。",replace=True)

# East return with the service entrance visible in panorama 16.
for i,z in enumerate(HD_FLOORS[:4]):
    slots=[(-56.08,-55.13,.78,2.32),(-54.99,-48.96,0,4.02),
           (-47.92,-43.96,.78,2.32),(-43.42,-39.37,.78,2.32)]
    hd_wall(-58.12,-38.28,4.73,z-.215,4.02,slots,hd_ice)
    for a,b,dz,h in slots:
        if dz:hd_window(a,b,4.643,z+dz-.215,h,4 if b-a>2 else 1)
    hd_rotate(-58.06,13.433,-pi/2)
    slots=[(-.86,.98,0,2.77)] if i==0 else [(-.79,.87,.46,2.82)]
    slots+=[(a,a+.82,.93,1.64) for a in (-6.17,-4.97,4.92,6.13)]
    hd_wall(-8.73,8.76,0,z-.215,4.02,slots,hd_ice)
    for a,b,dz,h in slots:
        if dz:hd_window(a,b,-.075,z-.215+dz,h,1)
        else:
            for x in [-.87,.98]:box(x,-.034,z,.075,.18,2.596,dark)
            for j in range(4):box(.04,-1.26+j*.35,.025,2.54,.35,.148*(j+1),hd_floor)
            box(.04,-.73,z+.003,1.82,1.295,.018,"门厅 · 门毡")
    T=HD
for x,w in [(-56.57,3.04),(-43.68,10.53)]:
    box(x,4.74,-.07,w,.26,.48,hd_ice)
for x in [-58.06,-38.41]:
    box(x,13.39,16.46,.17,17.36,.58,hd_ice)
for y in [4.72,22.05]:
    box(-48.25,y,16.46,19.86,.17,.58,hd_ice)
for j in range(18):
    a,b=[pi+pi*k/18 for k in (j,j+1)]
    x,y=(-51.98+3.067*cos(a),4.22+3.23*sin(a))
    u,v=(-51.98+3.067*cos(b),4.22+3.23*sin(b))
    hd_rotate((x+u)/2,(y+v)/2,atan2(v-y,u-x))
    width=hypot(u-x,v-y)
    plane(0,0,.026,width,16.54,hd_glass)
    box(-width/2,-.009,0,.049,.12,16.655,alu)
    for i in range(4):
        for h in [.07,1.18,3.43]:
            box(0,-.014,i*4.02+h,width+.012,.096,.062,metal)
    for z in [.02,16.465]:box(0,0,z,width+.021,.18,.16,dark)
T=HD
for u in [-54.99,-48.97]:
    box(u,4.423,.01,.162,.757,16.62,alu)
hd_batch("东翼 · 四层教室与半圆玻璃楼梯间","全景16、P1034213、P1034514与正面航拍。",replace=True)

# South. The centre service bay has two separated slit windows per floor.
hd_rotate(0,HD_BACK,pi)
for i,z in enumerate(HD_FLOORS):
    slots=[]
    if i!=4:
        for j in range(4):
            x=-25.87+6.06*j
            slots.append((x-2.47,min(x+2.47,-7.51),.87,2.39))
        for j in range(4):
            x=40.87+4.89*j
            slots.append((x-1.955,x+1.955,.87,2.39))
    for x in [-4.73,-.05,4.58]:
        for dh in [1.68,2.48]:slots.append((x-1.85,x+1.85,dh,.458))
    for x in [8.17,37.44]:slots.append((x-.325,x+.325,.812,2.49))
    if i==0:
        slots.extend([(9.52,19.70,.825,2.46),(19.93,25.75,0,2.92),(25.98,36.11,.825,2.46)])
    else:slots.append((9.52,36.11,.825,2.46))
    # Build split strips as one opening with a solid transom.
    merged=[(a,b,lo,1.258 if lo==1.68 else h) for a,b,lo,h in slots if lo!=2.48]
    hd_wall(-28.95 if i<4 else -7.14,58.16 if i<4 else 38.39,0,z-.215,4.02,merged,hd_wash)
    for a,b,lo,h in slots:
        if not lo:continue
        if lo==1.68:hd_span(a,b,0,z-.215+2.138,.27,.342,hd_wash)
        hd_window(a,b,-.035,z-.215+lo,h,2 if lo==2.48 else 4 if lo==1.68 else max(1,round((b-a)/.97)),
                  hd_glass,0 if h<1 else .46)
        if lo==1.68:
            hd_span(a,b,-.145,z-.215+lo+h,.05,.049,dark)
    for u in [7.34,9.41,36.18,38.26]:
        box(u,-.11,z-.215,.278,.312,4.02,hd_ice)
    for a,b in [(-28.9,-7.16),(9.55,36.11)]:
        if i==4 and a<0:continue
        hd_span(a,b,-.131,z+3.32,.071,.463,mid)
for x in [6.9,38.519,-7.738]:cyl(x,-.268,0,.079,20.49 if x>0 else 16.5,metal)
hd_span(-28.91,58.14,0,-.04,.227,.442,hd_wash)
T=HD
hd_batch("南立面 · 53 号全景长窗、开间与雨落管","卓越楼门口全景及 P1046208。双层高侧窗、实墙横档和退入窗框。",replace=True)
