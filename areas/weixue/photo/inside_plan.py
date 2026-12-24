"""Map the twenty measured wings onto a connected floor plan.

The 3DGS roof fit constrains the storey heights. Internal partitions are a
reconstruction; room IDs below are model keys and are not historical signs.
"""
group('222 | 为学楼 · 楼板、走廊与楼梯')
wx_core_collection=collection
group('223 | 为学楼 · 教室、自习室及办公室')
wx_room_collection=collection
collection=wx_core_collection
# Label, corner of first flight, progression angle, number of floors.
wx_wells=[
    ('北楼西梯',-51.9,11.68,0,5),('北楼东梯',-17.72,11.68,0,5),
    ('南楼西梯',-4.76,-18.4,0,5),('南楼东梯',39.1,-18.4,0,5),
    ('北院梯',6.25,34.25,0,2),('南院梯',-13.4,-38.55,pi,2),
    ('西南梯',-39.46,-19.40,pi,2),('东院梯',37.73,19.95,pi,2),
]
def wx_hole(x,y,ang):
    return (x-.027,x+3.427,y-.04,y+4.59) if not ang else (x-3.427,x+.027,y-4.59,y+.04)
wx_holes=[wx_hole(x,y,ang) for _,x,y,ang,_ in wx_wells]
# Floors use the same absolute landings at every abutment, including the
# junction of two wings with different roof parapet elevations.
T=W
for nm,(a,b,c,d,n,top,walk) in wx_blocks.items():
    if nm=='西横廊':c=-36.33
    if nm=='北横廊':d=28.38
    if nm=='东天井敞廊':c=-12.13
    if nm=='北横廊':c=17.57
    if nm=='南横廊':c,d=-35.29,-20.69
    if nm=='西天井敞廊':d=9.43
    if nm=='东北阶梯教室':a,b=7.90,30.
    for k in range(n):
        z=wx_floor[k]
        cut=wx_holes[:] if k else []
        if nm=='南院东楼' and k==0:cut.append((17.62,23.,-43.,-35.25))
        if nm=='北侧教学楼' and k==0:cut.append((28.10,34.,31.7,41.12))
        if nm=='东侧报告厅' and k==0:cut.append((37.1,49.45,21.4,26.10))
        for l,r,u,v in wx_pieces(a,b,c,d,cut):
            box((l+r)/2,(u+v)/2,z-.185,r-l,v-u,.17,wx_coat)
            box((l+r)/2,(u+v)/2,z-.015,r-l,v-u,.015,wx_floor_mat)
        if k==2 and walk=='S':
            box((a+b)/2,c+1.04,z+.001,b-a-.036,2.02,.012,'为学 · 外廊绿色防滑层')
            for j in range(int((b-a-.55)/1.72)):
                box(a+.91+j*1.72,c+1.07,z+.013,1.13,.065,.004,'为学 · 隔离虚线')
    box((a+b)/2,(c+d)/2,top-.146,b-a,d-c,.143,wx_coat)
    if walk:
        # Preserve solid parapet and cap to either side of a passage. Only
        # the narrow posts span the gap below the cap (views 76 and 78).
        for f in range(1,n):
            z=wx_floor[f]
            lo,hi=(a,b) if walk=='S' else (c,d)
            if nm=='西天井敞廊':lo=-17.04
            if nm=='东天井敞廊':hi=15.10
            holes=[(p-.5*w,p+.5*w,0,2) for p,w,count in wx_mouths.get((nm,walk),()) if f<count]
            T=W@pose(0,c-.04,0) if walk=='S' else W@pose(b+.04 if walk=='E' else a-.04,0,0,pi/2)
            for l,r,_,_ in wx_pieces(lo,hi,0,1,holes):
                length=r-l
                mid=(l+r)*.5
                box(mid,0,z-.065,length,.178,.895,'为学 | 白釉条砖')
                box(mid,0,z+.83,length,.20,.039,'为学 | 灰白石材')
                box(mid,0,z+.997,length,.207,.094,wx_skirt)
                m=max(1,round(length/.675))
                for j in range(m+1):
                    box(l+.037+j*(length-.074)/m,0,z+.869,.036,.044,.128,wx_dark)
            T=W
    ob=flush('为学楼板 · '+nm)
    if walk:
        bpy.context.view_layer.update()
        weixue_wear(s,[ob])
for label,x,y,ang,count in wx_wells:
    for k in range(count-1):
        z=wx_floor[k]
        wx_stair(label+' '+str(k+1),W@pose(x,y,z,ang),wx_floor[k+1]-z)
    T=W@pose(x,y,wx_floor[count-1],ang)
    for xx in (.014,3.386):box(xx,2.286,0,.109,4.627,2.96,wx_coat)
    box(1.7,4.57,0,3.4,.124,2.96,wx_coat)
    box(.88,.071,0,1.676,.109,1.017,wx_skirt)
    box(.88,.071,1.017,1.726,.128,.046,wx_base)
    for j in range(6):cyl(1.687,.08+j*.544,0,.018,.986,wx_steel,8)
    rod((1.687,.063,.991),(1.687,3.08,.991),.035,wx_steel)
    flush('为学楼梯 · '+label+' 顶层护栏')
    T=W

# Each block of rooms uses the same two open doors and the same window
# recesses as the corridor side of the room. No separate "viewing cell".
def wx_range(title,k,start,end,base,angle,depth,ceiling,number,kind='教室'):
    global collection
    collection=wx_room_collection
    z=wx_floor[k]
    h=(wx_floor[k+1]-.185 if k<4 and ceiling>10 else (4.032-.185 if k==0 else ceiling-.146))-z
    w=(end-start)/number
    for j in range(number):
        q=start+(j+.5)*w
        if angle==0:x,y=q-w/2,base
        elif angle==pi:x,y=q+w/2,base
        elif angle>0:x,y=base,q-w/2
        else:x,y=base,q+w/2
        lab=f'{title} {k+1}F-{j+1:02}'
        wx_room(lab,W@pose(x,y,z,angle),w,depth,h,kind)
    collection=wx_core_collection

for k in range(5):
    for name,a,b,n,high in [
        ('北楼西端',-60.36,-52.,1,17.18),('北楼西段',-48.4,-24.2,3,17.18),
        ('北楼中段',-21.56,-17.84,1,17.25),('北楼东段',-14.22,5.57,2,17.31)]:
        wx_range(name,k,a,b,11.68,0,5.68,high,n,'办公室' if b-a<5 else '自习室' if k==0 else '教室')
    for name,a,b,n,high in [
        ('南楼西端',-10.52,-4.875,1,17.14),('南楼西段',-1.26,20.62,2,17.14),
        ('南楼中段',23.38,38.98,2,17.19),('南楼东段',42.63,50.99,1,17.26),
        ('南楼东端',53.52,57.40,1,17.26)]:
        wx_range(name,k,a,b,-18.4,0,6.055,high,n,'办公室' if b-a<6 else '教室')
    if k>=2:
        for label,x,y,depth,top in [('北',-22.87,11.68,5.67,17.18),('南',22,-18.4,6.05,17.14),('东',52.23,-18.4,6.05,17.26)]:
            h=(wx_floor[k+1]-.185 if k<4 else top-.146)-wx_floor[k]
            T=W
            box(x,y,wx_floor[k],2.62,.151,h,wx_coat)
            box(x,y-.089,wx_floor[k],2.62,.035,1.04,wx_skirt)
            box(x,y+depth*.5,wx_floor[k]+.73,1.89,.61,.054,wx_wood)
            for sg in (-1,1):box(x+sg*.804,y+depth*.5,wx_floor[k],.075,.53,.73,wx_trim)
    flush('为学 · 上层窗间墙 '+str(k+1))

for k in range(2):
    # Northeast. The east high windows light the two rooms separated by a
    # passage that leads south to the dog-leg bridge.
    wx_range('东北阶梯',k,10.22,26.0,19.95,pi,4.62,7.672,2,'教室')
    wx_range('东报告厅',k,28.95,34.19,19.95,pi,4.62,8.62,1,'办公室')
    wx_range('东阶梯',k,37.92,50.97,19.95,pi,4.62,8.62,1,'阶梯教室')
    wx_range('东院侧室',k,22.23,25.86,53.4,-pi/2,4.02,7.672,1,'办公室')
    wx_range('东天井',k,-11.96,19.54,53.4,-pi/2,4.02,7.672,5,'办公室')
    wx_range('西天井',k,-23.33,9.20,-56.23,pi/2,4.18,7.672,5,'办公室')
    wx_range('西横廊',k,-36.18,-25.75,-57.55,pi/2,3.925,7.672,2,'办公室')
    wx_range('北横廊',k,17.82,28.12,-24.01,pi/2,3.19,7.672,2,'办公室')
    wx_range('南横廊',k,-35.12,-20.87,21.39,-pi/2,3.36,7.672,3,'办公室')
    wx_range('西南阶梯',k,-53.77,-43.,-19.40,pi,8.43,8.47,1,'阶梯教室')
    wx_range('西南中段',k,-39.32,-32.77,-19.40,pi,8.43,8.47,1,'教室')
    wx_range('西南东段',k,-32.58,-13.24,-19.40,pi,5.83,7.22,3,'自习室')
    wx_range('北院联络',k,-14.79,-3.0,34.34,0,5.32,7.672,2,'办公室')
    wx_range('北院西段',k,-2.81,6.10,34.25,0,8.29,8.64,1,'阶梯教室')
    wx_range('北院东段',k,9.79,27.26,34.25,0,8.29,8.64,2,'阶梯教室')
    wx_range('南院西段',k,-61.45,-43.57,-38.55,pi,6.29,7.34,2,'教室')
    wx_range('南院西厅',k,-43.4,-29.34,-38.55,pi,8.35,8.43,1,'阶梯教室')
    wx_range('南院大教室',k,-29.16,-16.93,-38.55,pi,8.35,8.75,1,'阶梯教室')
    wx_range('南院小间',k,-13.27,-10.47,-38.55,pi,8.23,8.75,1,'办公室')
    wx_range('南院东厅',k,-10.27,.28,-38.55,pi,7.64,8.43,1,'阶梯教室')
    wx_range('南院东段',k,.54,17.57,-38.55,pi,3.67,7.31,3,'办公室')
    if k:wx_range('南院东端',k,17.71,22.62,-38.55,pi,3.67,7.31,1,'办公室')
# Continuous cable trays, their angle-iron hangers, ceiling lights and fire
# cabinets. The axis is a walking centreline, not a camera or a fixed route.
def wx_gallery(label,start,end,n,high,angle=0,side=1):
    global T
    x,y=start
    for k in range(n):
        length=17.605-x if label=="南院" and k==0 else hypot(end[0]-x,end[1]-y)
        z=wx_floor[k]
        h=(wx_floor[k+1]-.185 if k<n-1 else high-.146)-z
        T=W@pose(x,y,z,angle)
        edge=.846*side
        box(length/2,edge,h-.37,length,.162,.104,wx_tube)
        box(length/2,edge,h-.301,length,.138,.043,wx_dark)
        m=max(2,round(length/3.82))
        for j in range(m):
            u=(j+.5)*length/m
            box(u,edge,h-.401,.035,.236,.038,wx_trim)
            for off in (-.098,.098):box(u,edge+off,h-.397,.019,.019,.397,wx_trim)
            cyl(u,-.086*side,h-.087,.147,.082,wx_al,14)
            cyl(u,-.086*side,h-.098,.128,.024,wx_fixture,16)
            if j%3==1 or (j==0 and m==2):
                wx_lamp(u,0,h-.141,2.39,.55,41,'走廊灯',1.08,
                        day=.0 if label=='北院' and x+u>0 else 1.)
            if j%4==2:
                box(u+.21,0,h-.188,.163,2.14,.188,wx_coat)
        flush('为学通廊 · '+label+' '+str(k+1)+'F')
    T=W
wx_gallery('北楼',(-60.4,10.55),(7.67,10.55),5,17.17)
wx_gallery('南楼',(-10.5,-19.52),(57.43,-19.52),5,17.14)
wx_gallery('北院',(-14.88,33.18),(28.55,33.18),2,7.67)
wx_gallery('西南',(-54,-18.23),(-11,-18.23),2,7.22,0,-1)
wx_gallery('南院',(-61.48,-37.43),(22.57,-37.43),2,7.3,0,-1)
wx_gallery('东北',(8.15,21.05),(51.02,21.05),2,7.67,0,-1)
for lab,x,a,b,side in [('西端',-55.04,-25.51,9.42,1),('西横',-56.32,-36.32,-25.55,1),
                        ('南横',20.2,-35.27,-20.71,-1),('北横',-22.82,17.61,28.35,1),
                        ('东院',52.24,-12.12,25.83,-1)]:
    wx_gallery(lab,(x,a),(x,b),2,7.67,pi/2,side)
print('Rooms',len(wx_rooms),'chairs',sum(ob['模型座位'] for ob in wx_rooms),'stairs',len(wx_stairs),flush=True)
