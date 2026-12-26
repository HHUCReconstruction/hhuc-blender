"""Ten open galleries over the HHUC seats. Each beam is a faceted, folded cassette."""
group("247 | 卓越楼 · 贯通天井与各层环廊")
zy_pearl="卓越实材 · 暖白墙裙"
zy_grid="卓越实材 · 砂灰骨架"


def zy_ring(offset):
    a,b=ZX+offset,ZD+offset
    c=.221+offset*.55
    return [(-a+c,ZY0-b),(a-c,ZY0-b),(a,ZY0-b+c),(a,ZY0+b-c),
            (a-c,ZY0+b),(-a+c,ZY0+b),(-a,ZY0+b-c),(-a,ZY0-b+c)]


def zy_segments(off):
    ring=zy_ring(off)
    return zip(ring,ring[1:]+ring[:1])


def zy_beam(z,top):
    # Lay the backer in the joint setback, fold the visible panels over the top.
    for i,((a,b),(c,d)) in enumerate(zip(zy_segments(0),zy_segments(.348))):
        n=(10 if i in (0,4) else 4) if i%2==0 else 1
        def quad(t0,t1,inside=0.):
            pa,pb,pc,pd=map(Vector,(a,b,c,d))
            a1,b1=pa.lerp(pb,t0),pa.lerp(pb,t1)
            return [a1.lerp(pc.lerp(pd,t0),inside),b1.lerp(pc.lerp(pd,t1),inside),
                    pc.lerp(pd,t1),pc.lerp(pd,t0)]
        poly(quad(0,1,.068),z-1.015,.996,seal)
        for j in range(n):
            gap=.007/max(.3,dist(a,b))
            q=quad(j/n+gap,(j+1)/n-gap)
            poly(q,z-1.006,.945,zy_ash)
            poly(q,z-.061,.075,zy_cap)
            poly(q,z-1.026,.021,zy_grid)
    # Close the four triangular gaps between the rectangular ceiling and the
    # chamfered beam return. Keep the inner arris clear of the void.
    for k in (-1,1):
        for l in (-1,1):
            a,b=ZX+.349,ZD+.349
            poly([(k*a,ZY0+l*b),(k*(a-.417),ZY0+l*b),(k*a,ZY0+l*(b-.417))],
                 z-.948,.073,zy_ceiling)
    if top:
        for a,b in zy_segments(.108):
            line9(a,b,.217,z+.008,.574,zy_paint)


def zy_rail(z):
    # A tubular handrail, five thin rails and flat uprights, behind the coping.
    for a,b in zy_segments(.305):
        length=dist(a,b)
        for dz,r in ((.147,.0115),(.312,.0115),(.477,.0115),(.642,.0115),(.807,.0115),(1.047,.034)):
            rod((*a,z+dz),(*b,z+dz),r,zy_steel,12 if r>.03 else 8)
        count=max(1,round(length/1.28))
        for j in range(count):
            x,y=Vector(a).lerp(Vector(b),j/count)
            if y<ZN and abs(x)<.41:
                continue
            w,d=(.024,.066) if abs(b[0]-a[0])>abs(b[1]-a[1]) else (.066,.024)
            box(x,y,z+.015,w,d,1.017,zy_steel)
            box(x,y,z+.014,.102,.102,.018,metal)


def zy_door(x,y,z):
    box(x,y,z,1.04,.082,2.249,zy_wood)
    for side9 in (-1,1):
        box(x+.51*side9,y,z,.056,.106,2.289,zy_wood)
    box(x,y,z+2.235,1.077,.11,.054,zy_wood)
    for sign in (-1,1):
        rod((x+.37,y,z+.971),(x+.37,y+.094*sign,z+.971),.017,steel,8)
        rod((x+.37,y+.094*sign,z+.971),(x+.254,y+.094*sign,z+.971),.013,steel,8)


def zy_hall_wall(length,z,h,centres):
    start=-length/2
    for edge in list(centres)+[length/2+.55]:
        end=edge-.55
        if end>start+.005:
            x=(start+end)/2
            box(x,0,z,end-start,.152,h,zy_paint)
            for height,depth,thick,finish in ((0,.168,.103,zy_black),(.103,.163,1.155,zy_pearl),
                                              (1.258,.175,.018,zy_grid)):
                box(x,0,z+height,end-start,depth,thick,finish)
        if edge<length/2:
            box(edge,0,z+2.24,1.1,.152,h-2.24,zy_paint)
            zy_door(edge,0,z)
        start=edge+.55


def zy_make_ceiling(z,first):
    """Suspended tile strips stop at the beam. No ceiling quad across the void."""
    for k in (-1,1):
        for across in (True,False):
            if first and across and k==-1:
                continue
            width=15.68 if across else 2.32
            depth=2.29 if across else 5.076
            x=0 if across else k*(ZX+.348+width/2)
            y=ZY0+k*(ZD+.348+depth/2) if across else ZY0
            box(x,y,z,width,depth,.082,zy_ceiling)
            nx,ny=round(width/.6),round(depth/.6)
            for j in range(1,nx):
                box(x-width/2+width*j/nx,y,z-.006,.014,depth,.007,zy_grid)
            for j in range(1,ny):
                box(x,y-depth/2+depth*j/ny,z-.006,width,.014,.007,zy_grid)
            for j in ([-8,0,8] if across else [0]):
                xx=x+j*width/nx+width/nx/2
                yy=y+depth/ny/2
                box(xx,yy,z-.023,width/nx-.015,depth/ny-.015,.023,zy_grid)
                for r in (-1,0,1):
                    box(xx+r*.161,yy,z-.027,.12,.503,.006,zy_led)
                for r in range(7):
                    box(xx,yy+(r-3)*.072,z-.03,.498,.009,.005,alu)


T=ZY
for i,z in enumerate(ZY_FLOORS[1:]+[ZY_ROOF],2):
    zy_beam(z,i==12)
    if i<12:
        zy_rail(z)
    zy_make_ceiling(z-.948,i==2)
    zy_local_uv(zy_batch(f"{i-1}层顶 · 切角包梁、压顶和格栅灯"))
    if i==12:
        break
    above=ZY_FLOORS[i] if i<11 else ZY_ROOF
    for sign in (-1,1):
        y=ZY0+sign*(ZD+2.663)
        T=ZY@pose(0,y)
        zy_hall_wall(32.43,z,above-z,[-13.68,-8.91,-4.197,-.68,4.197,8.91,13.68])
        T=ZY@pose(sign*7.88,ZY0,0,pi/2)
        # The short ends open onto the cross corridors.
        for end in (-1,1):
            box(end*3.09,0,z,3.36,.185,above-z,zy_paint)
        box(0,0,z+2.665,2.82,.185,above-z-2.665,zy_paint)
        T=ZY
        box(0,y-sign*.181,z+.001,32.38,.139,.003,zy_black)
        for k in (-1,1):
            if k==-1:
                T=ZY@pose(sign*12.08,ZY0+k*1.51)
                zy_hall_wall(8.28,z,above-z,[-2.35,1.92])
                T=ZY
        # Align the underside of the inner passage with the beam return.
        box(sign*12.08,ZY0,above-.948,8.28,2.9,.077,zy_ceiling)
        zy_light(f"回廊灯 {i}F-{sign}",0,ZY0+sign*3.91,above-1.028,7.4,1.03,54,102)
    zy_local_uv(zy_batch(f"{i}层 · 米色墙裙与两端过道",0,"房间按走廊可见的门洞和墙裙简化"))
# The single post stands against the exhibition wall on the north side.
for i,z in enumerate(ZY_FLOORS):
    upper=(ZY_FLOORS+[ZY_ROOF])[i+1]
    box(0,ZN-.21,z,.849,.766,upper-z,seal)
    for j in range(4):
        h=(upper-z)/4
        box(0,ZN-.21,z+j*h+.007,.866,.79,h-.014,zy_wall if i==0 else zy_ash)
zy_batch("展墙中柱 · 通高银灰包板",.004)
