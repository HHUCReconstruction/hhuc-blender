"""Haiyuan stairs. Portals are confirmed. Run lengths are inferred from the slab openings."""
def dn_bend(y,z,direction):
    # Shared inner handrail rounds the well at each change in direction.
    pts=[(.119*cos(t),y+direction*.119*sin(t),z) for t in np.linspace(0,pi,13)]
    for a,b in zip(pts,pts[1:]):
        rod(a,b,.024,steel,12)


def dn_sea_run(x,first,z,rise):
    direction=-1 if first else 1
    start=5.94 if first else 1.74
    end=start+4.2*direction
    def at(t):
        return start+.30*t*direction,z+t*rise
    # One closed sawtooth section per flight. The slope below meets the full landing slab.
    profile=[(start,z-.152)]
    for i in range(14):
        a,b=at(i)
        c,h=at(i+1)
        profile.extend(((a,h-.027),(c,h-.027)))
        box(x,(a+c)/2,h-.027,1.73,.3,.027,dn_stair)
        for u in (.033,.054):
            box(x,a+direction*u,h,1.593,.009,.0015,dark)
        # The skirting steps with the flight and lies on the wall.
        box(direction*1.758,(a+c)/2,h-rise,.026,.3,rise+.111,dark)
    profile.append((end,z+14*rise-.152))
    dn_profile(x,0,0,1.73,profile,dn_paint)
    # Keep the sloping rails inside the slab. Each baluster stands on a horizontal tread.
    for u in (.119*direction,1.666*direction):
        rod((u,start,z+1.01),(u,end,z+14*rise+1.01),.024,steel,16)
        rod((u,start,z+.254),(u,end,z+14*rise+.254),.012,steel,10)
        for i in range(14):
            for f in (.18,.5,.82):
                post=f==.5 and i in (0,4,9,13)
                y,h=at(i+f)
                foot=z+(i+1)*rise
                cyl(u,y,foot if post else h+.254,.018 if post else .009,
                    h+1.01-(foot if post else h+.254),steel,10)
                if post:
                    cyl(u,y,foot,.039,.014,steel,16)


def dn_landing_rail(y,z):
    # The photo shows horizontal intermediate tubes here, distinct from the stair balusters.
    box(0,y,z,3.539,.129,.112,dark)
    box(0,y,z+.112,3.539,.136,.021,dn_stair)
    for x in (-1.706,-.57,.57,1.706):
        cyl(x,y,z+.133,.022,.927,steel,12)
        cyl(x,y,z+.133,.043,.022,steel,16)
    for h in (.334,.575,.816,1.064):
        rod((-1.768,y,z+h),(1.768,y,z+h),.024 if h>1 else .015,steel,14)


def dn_sea_flights(base,side):
    global T
    T=base
    for sign in (-1,1):
        # West wall already carries the original first-storey mural.
        start=4.714 if side=="西" and sign<0 else DN_SZ[0]
        if start>1:
            # The mural face is set back 61 mm. Return the dark trim to its surface.
            box(-1.801,.872,DN_SZ[0]+4.381/2,.065,1.738,.111,dark)
            for i in range(14):
                box(-1.801,5.79-.30*i,DN_SZ[0]+i*4.381/28,.065,.3,4.381/28+.111,dark)
        box(sign*1.829,2.961,start,.118,5.956,13.46-start,dn_paint)
    for j,(lo,hi) in enumerate(zip(DN_SZ,DN_SZ[1:])):
        mid=(lo+hi)/2
        rise=(hi-lo)/28
        dn_rect(-1.77,1.77,0,1.74,mid-.19,.163,dn_paint)
        dn_rect(-1.77,1.77,0,1.74,mid-.027,.027,dn_grit)
        dn_landing_rail(.069,mid)
        # Slab behind the opening ends at y=0. Put posts on the deck, clear of the flights.
        dn_landing_rail(-.077,hi)
        dn_sea_run(-.9,True,lo,rise)
        dn_sea_run(.9,False,mid,rise)
        dn_bend(1.74,mid+1.01,-1)
        if j:
            dn_bend(5.94,lo+1.01,1)
        for k in (-1,1):
            box(k*1.757,.872,mid,.026,1.738,.111,dark)
            u=1.666*k
            rod((u,1.74,mid+1.01),(u,1.463,mid+1.01),.024,steel)
            rod((u,1.463,mid+1.01),(k*1.773,1.463,mid+1.01),.024,steel)
            h=lo if k<0 else hi
            rod((u,5.94,h+1.01),(k*1.773,5.94,h+1.01),.024,steel)
    # Only the final storey has an exposed return with no ascending flight.
    h=DN_SZ[-1]
    for t in (1.01,.164):
        rod((-1.77,6.011,h+t),(.119,6.011,h+t),.024 if t>1 else .012,steel)
    rod((.119,5.94,h+1.01),(.119,6.011,h+1.01),.024,steel)
    for i,x in enumerate(np.linspace(-1.694,.119,19)):
        cyl(x,6.011,h,.018 if i%6==0 else .009,1.01,steel)
    rod((-.119,5.94,DN_SZ[0]+1.01),(-.119,5.94,DN_SZ[0]+.254),.024,steel)
