"""Fit the main block to the window axes. Ordinary room divisions are provisional."""
group("241 | 厚德楼 · 普通教室与楼梯前室")
T=HD


def hd_room(a,b,face,back,z,level,index):
    global T
    # x runs from the teaching wall to the back row. Looking at the board,
    # high windows are on the corridor side and daylight enters on the right.
    side=1 if back>face else -1
    length=b-a
    width=abs(back-face)
    hd_rotate(a if side==1 else b,face,0 if side==1 else pi)
    base=T
    door=1.193 if length>=5.2 else .96
    paired=length>5.2 and width>5.1
    half=.81 if paired else .58
    apertures=[(door-half,door+half,0,2.605 if paired else 2.53)]
    # The full-height opening and the high lights never overlap.
    n=max(0,int((length-door-1.082)/2.78))
    if n:
        pitch=(length-door-1.07)/n
        for i in range(n):
            start=door+.931+pitch*i
            apertures.append((start,start+pitch-.36,2.659,.526))
    hd_wall(0,length,0,z,3.77,apertures,hd_paint,.155)
    if paired:hd_pair_door(door,0,z,opened=width<=9.4 and index%3==0)
    else:hd_class_door(door,0,z,.104 if index%3 else 1.37)
    for left,right,sill,h in apertures[1:]:
        hd_window(left,right,0,z+sill,h,4,"海苑 · 掩映玻璃",0,jade)
    for lo,hi in [(0,door-half),(door+half,length)]:
        for off in (-.078,.078):
            hd_span(lo,hi,off,z,.018,.092,coal)
    # One division per bay. Avoid two skins superimposed at a shared wall.
    box(0,width/2,z,.148,width,3.77,hd_paint)
    box(.079,width/2,z,.015,width,.091,coal)
    T=base@pose(.074,0,z)
    hd_platform(width,length,width>9.4)
    if width>9.4:hd_class_devices(width,True)
    T=base@pose(.074,0,z+.235)@Matrix.Diagonal((1,1,.93,1))
    hd_lift_board(width)
    T=base
    # Two traversable aisles for the large rooms. Keep the full width of
    # each bench and the perimeter path independent of the number of seats.
    if width>9.4:
        gap=.91
        mid=4.01
        wing=(width-mid-2*gap-1.03)/2
        banks=[(.515,wing,3),((width-mid)/2,mid,7),(width-.515-wing,wing,3)]
    elif width>5.7:
        wing=(width-1.93)/2
        banks=[(.546,wing,max(3,int(wing/.531))),
               (width-.546-wing,wing,max(3,int(wing/.531)))]
    else:
        banks=[(.826,width-1.296,max(2,int((width-1.296)/.518)))]
    first=2.727 if length>6 else (2.605 if length>=5.2 else 1.955)
    rows=max(1,1+int((length-first-1.23)/1.016))
    for j in range(rows):
        for y,span,count in banks:
            hd_desk_run(first+j*1.016,y,z,span,count)
    if width>9.4:
        # Light curtains and a horizontal guard inboard of the ribbon glazing.
        for q,at in enumerate([.46,length*.31,length*.62,length-.491]):
            span=(1.608 if q==0 else .598)
            if q==0:at=.973
            for j in range(24):
                def fold(t,h):
                    u=at+span*(t/24-.5)*(1.04-h*.04)
                    return (u,width-.106+.065*cos(t*1.28)+.009*sin(t*2.47+h),z+.686+h*2.777)
                build([fold(j,0),fold(j+1,0),fold(j+1,1),fold(j,1)],[(0,1,2,3)],"窗内 · 米色布帘")
        for j in range(5):
            x=.126+j*(length-.252)/4
            cyl(x,width-.213,z+.567,.012,.769,steel,9)
        for dz in [.733,.919,1.109,1.319]:
            rod((.112,width-.213,z+dz),(length-.112,width-.213,z+dz),.012 if dz<1.3 else .025,steel,12)
        for y in [width-.212]:
            box(2.235,y,z+2.677,.227,.178,.342,slate)
            cyl(2.235,y,z+3.018,.013,.488,steel,10)
    # Projector, ceiling panels and louvres. Lamps are centred in their
    # own grid cells with the trim proud of the finished plane by 12 mm.
    high=z+3.496
    box(length/2,width/2,high,length-.07,width-.038,.04,"窗内 · 顶棚")
    nx,ny=round(length/.60),round(width/.60)
    sx,sy=length/nx,width/ny
    for j in range(1,nx):
        box(j*sx,width/2,high-.006,.008,width-.11,.007,hd_panel)
    for k in range(1,ny):
        box(length/2,k*sy,high-.006,length-.13,.008,.007,hd_panel)
    for j in range(1,nx-1,4):
        for k in range(1,ny-1,4):
            x,y=(j+.5)*sx,(k+.5)*sy
            box(x,y,high-.009,sx-.014,sy-.014,.01,metal)
            box(x,y,high-.012,sx-.039,sy-.039,.004,hd_tube)
            for bar in range(-2,3):
                box(x+bar*sx*.158,y,high-.02,.008,sy-.038,.009,alu)
    if length>6.8:
        x=length*.46
        cyl(x,width/2,high-.292,.022,.303,steel,10)
        box(x,width/2,high-.374,.337,.405,.116,hd_panel)
        rod((x-.168,width/2-.113,high-.307),(x-.211,width/2-.113,high-.307),.045,seal,12)
    if width>9.4:
        for x in [length*.28,length*.72]:
            for y in [width*.275,width*.725]:
                hd_lamp(f"教室 {level+1}F-{index:02d}-{x:.1f}-{y:.1f}",x,y,high-.137,
                        length*.435,width*.428,54,71,(.94,.975,1))
    else:
        hd_lamp(f"教室 {level+1}F-{index:02d}",length*.5,width*.49,high-.137,
                min(6.9,length*.72),min(4.98,width*.65),min(91,width*length*1.42),102)
    T=HD


for level,z in enumerate(HD_FLOORS):
    # The central opening under the north-side stairs and the south doors meet
    # the spine on the first floor. The north-side rooms above bridge this gap.
    front=[(-38.21,-26.03),(-19.57,-7.27)] if not level else [(-38.21,-26.10),(-26.10,-19.50),(-19.50,-7.27)]
    if level==1:
        # Shorter bays replace the two long, narrow trial rooms.
        front=[(-38.21,-28.05),(-28.05,-17.525),(-17.525,-7.27)]
    if level<4:
        front+=[(-57.91,-54.09),(-49.84,-44.21),(-44.21,-38.39)]
    if level in [2,3]:
        front+=[(-7.18,.006),(.006,7.08),(7.08,14.35),(14.35,22.65)]
    for i,(a,b) in enumerate(front):
        depth=-.324 if b<=-7.25 and a>=-38.3 else (4.93 if a<-38.3 else 8.16)
        face=5.904 if depth<0 else 11.283
        if level==1 and -50<a<-38.30:
            # Turn the corridor around the lecture room, leaving the end
            # of the east wing accessible from the atrium on this floor.
            face=8.425
        hd_room(a,b,face,depth,z,level,i+1)
        if not any(abs(bb-a)<.02 for aa,bb in front):
            box(a,(depth+face)/2,z,.137,face-depth,3.788,hd_paint)
    # Above the two stepped lecture rooms the south ribbon admits three
    # broad, flat classrooms per floor, with side glazing along each run.
    spans=[-38.25,-28.05,-17.525,-7.22] if level>=2 else [-38.25,-32.03,-25.66,-19.945,-13.37,-7.22]
    if level<4:spans=[-57.97,-48.25]+spans+[7.20,14.44,21.63,28.71]
    rear=[(a,b) for a,b in zip(spans,spans[1:]) if not (a<0<b) and not (not level and a<-22<b)]
    for i,(a,b) in enumerate(rear):
        if level==1 and -38.26<=a<-7.23:continue
        front_line=11.687 if level>=2 and -38.26<=a<-7.23 else 14.388
        hd_room(a,b,front_line,21.976,z,level,21+i)
        if not any(abs(aa-b)<.02 for aa,bb in rear) or level==1 and b==-38.25:
            box(b,(front_line+21.976)*.5,z,.14,21.976-front_line,3.785,hd_paint)
    if level<=1:
        # The western cross-passage reaches the annexe, leaving a gap in the front partition.
        box(15.233,9.72,z,.116,3.123,3.768,hd_paint)
        hd_room(15.29,22.59,11.283,8.16,z,level,46)
        for dx in [8.633,12.22]:
            hd_fixture(dx,9.651,z+3.77)
        hd_lamp(f"西连廊 {level+1}",10.96,9.668,z+3.265,4.86,1.22,51,72)
    for dx in [-5.02,5.02]:
        for y in [16.12,19.66]:
            if not level and dx>0 and y<17:continue  # open over the lobby stair
            hd_fixture(dx,y,z+3.77 if level<4 else 20.452)
        hd_lamp(f"楼梯前室 {level+1}F-{int(dx)}",dx,19.718 if dx>0 and not level else 18.115,z+3.185,1.42,3.21,27,38)
    hd_batch(f"厚德 · {level+1}层房间、木门和家具",
             "木门和光带据 P1046206。普通房间按教室布置，分隔和排数推定。",.002).modifiers[0].segments=1
