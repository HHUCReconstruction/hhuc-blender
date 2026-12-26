"""Open shop doors, upper landings and the stair behind the fixed sidelight.

Only the ground-floor hall is photographed from inside. The upper circulation
follows the posted floor diagram. No equipment or room numbers are assumed.
"""


def wall_openings12(a,b,doors,z,h,outer=False):
    left=a
    for x,w in sorted(doors)+[(b,0)]:
        end=x-w/2
        if end>left:
            wall10(left,end,0,z,.164,h,warm)
            wall10(left,end,-.088,z,.017,1.244,base12)
            wall10(left,end,-.104,z,.022,.11,joint)
            wall10(left,end,.084,z,.011,1.244,base12)
        if w:
            wall10(end,x+w/2,0,z+2.477,.164,h-2.477,warm)
            if not outer:
                for u in [end,x+w/2]:
                    box(u,0,z,.062,.211,2.494,wood)
                box(x,0,z+2.447,w+.079,.211,.072,wood)
                box(x,0,z+.003,w+.012,.194,.012,tread12)
        left=x+w/2


def dogleg12(z):
    # 22 equal rises, ten independent treads per run and a full-depth landing.
    rise=3.854/22
    run=.255
    y0=1.348
    y1=y0+10*run
    middle=z+11*rise
    rect10(.205,3.55,y1,5.104,middle-.168,.168,tread12)
    for x,d,base,begin in [(2.735,1,z,y0),(1.011,-1,middle,y1)]:
        for i in range(10):
            y=begin+d*run*(i+.5)
            ht=base+(i+1)*rise
            box(x,y,ht-rise-.023,1.596,run+.001,rise+.023,tread12)
            box(x,y-d*.116,ht-.022,1.573,.028,.024,tread12)
            for offset in [.058,.083]:
                box(x,y+d*(offset-.127),ht,1.543,.008,.0017,base12)
        # Use explicit vertical sections to keep the sloped support below
        # every nosing. A centred rotated box would emerge through the tread.
        def pitched(x0,x1,lo,hi,finish):
            profile=[(begin,base+lo),(begin+d*2.55,base+10*rise+lo),
                     (begin+d*2.55,base+10*rise+hi),(begin,base+hi)]
            if d<0:
                profile.reverse()
            build([(u,y,h) for u in (x0,x1) for y,h in profile],
                  [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],finish)
        pitched(x-.791,x+.791,-.249,-.008,warm)
        # Dado sits on the inside plane of each return wall.
        a,b=(3.537,3.554) if d>0 else (.201,.218)
        pitched(a,b,-.012,1.057,base12)
        pitched(a-.003,b+.003,.053,.163,joint)
        u=x-.735*d
        a=(u,begin,base+rise)
        b=(u,begin+d*2.55,base+11*rise)
        rail(a,b,.854,.151,.011,zinc)
        rod((u,a[1],a[2]+.884),(u,b[1],b[2]+.884),.034,wood,12)
        for t in (0.,.5,1.):
            zz=base+(1+10*t)*rise
            cyl(u,begin+d*2.55*t,zz-.064,.021,.947,zinc,10)
    rod((1.746,y1,middle+.884+rise),(2.,y1,middle+.884),.034,wood)
    # The hall side remains open across the full width of the west landing.
    for x in [.119,3.635]:
        box(x,3.233,z,.17,3.782,3.854,warm)
        side=-1 if x<1 else 1
        box(x+side*.092,3.236,z,.016,3.78,1.201,base12)
        box(x+side*.098,3.236,z,.023,3.78,.115,joint)
    box(1.877,5.188,z,3.702,.168,3.854,warm)
    box(1.877,5.096,z,3.702,.021,1.213,base12)
    box(1.877,5.286,z,3.702,.034,1.213,base12)


def teaching_floors12():
    global T
    T=HT
    for a,b in ((N12,-3.762),(3.762,S12)):
        rect10(a,b,0,depth12,.043,.508,floor12)
    for floor in levels12[1:]:
        for a,b,c,d in ((N12,.201,0,depth12),(3.553,S12,0,depth12),
                        (.201,3.553,0,1.348),(.201,3.553,5.104,depth12)):
            rect10(a,b,c,d,floor-.16,.16,floor12)
        for a,b,c,d in ((N12,.024,.207,8.5),(3.74,S12,.207,8.5),
                        (.024,3.74,.207,1.339),(.024,3.74,5.267,8.5)):
            rect10(a,b,c,d,floor-.18,.021,ceil12)
    rect10(N12,S12,0,depth12,12.042,.187,ceil12)
    for floor in levels12[:2]:
        dogleg12(floor)
    # Enclose the upper stairwell and protect the return edges.
    for u in [.119,3.635]:
        box(u,3.232,8.259,.17,3.785,3.788,warm)
    box(1.877,5.188,8.259,3.701,.168,3.788,warm)
    rail((1.919,1.334,8.26),(3.541,1.334,8.26),1.075,.122,.014,zinc)
    rail((1.919,1.345,8.26),(1.919,3.82,8.26),1.075,.122,.014,zinc)
    # Ground floor north shop reached through both doors. South shop off the rear passage.
    T=HT @ pose(3.766,8.71,0,-pi/2)
    wall_openings12(.205,8.5,[(2.063,1.397)],.551,3.692)
    for floor in levels12[1:]:
        for side in (-1,1):
            T=HT @ pose(side*3.766,0 if side<0 else 8.71,0,-side*pi/2)
            if floor<8:
                wall_openings12(.209,8.502,[(6.953 if side<0 else 1.757,1.49)],floor,3.694)
                continue
            wall_openings12(.205 if side<0 else 2.67,6.042 if side<0 else 8.505,[],floor,3.794)
        if floor < 8:
            continue
        T=HT @ pose(0,6.042,0,pi)
        # The third-floor directory shows a continuous corridor with small rooms on one side.
        for a,b,n in ((-S12+.205,-3.77,6),(3.77,-N12-.205,4)):
            for i in range(n):
                left=a+i*(b-a)/n
                right=left+(b-a)/n
                wall_openings12(left,right,[(left+.921,1.012)],floor,3.794)
                if i:
                    box(left,2.902,floor,.139,5.91,3.797,warm)
    T=HT
    for a,b in ((N12+.41,-3.77),(3.77,S12-.41)):
        for z in levels12:
            for y in ([2.41,5.828] if z<8 else [3.61,7.274]):
                for x in np.arange(a+1.97,b,4.117):
                    height=(z+3.612 if z<8 else 11.985)
                    box(x,y,height,1.22,.211,.054,zinc)
                    for dy in (-.052,.052):
                        box(x,y+dy,height-.013,1.157,.048,.017,iv)
    T=HT


teaching_floors12()
