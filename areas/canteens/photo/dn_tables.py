"""Five different dining sets. Units in metres, dimensions estimated from the window and tile grids."""
def dn_profile(x,y,z,width,section,material):
    # Extrude a closed seat/back section along the long edge of the board.
    p=list(section)
    if sum(a*d-b*c for (a,b),(c,d) in zip(p,p[1:]+p[:1]))<0:
        p.reverse()
    n=len(p)
    build([(x+i*width/2,y+v,z+w) for i in (-1,1) for v,w in p],
          [tuple(reversed(range(n))),tuple(range(n,n*2))]+
          [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],material)


def dn_tube(x,y,z,points,r,material,n=7):
    # Swept metal pipe. Shared rings keep the curved chair supports smooth.
    profile=[]
    for i,(v,h) in enumerate(points):
        a,b=points[max(0,i-1)],points[min(len(points)-1,i+1)]
        phi=atan2(b[1]-a[1],b[0]-a[0])
        for j in range(n):
            t=tau*j/n
            profile.append((x+r*cos(t),y+v+r*sin(t)*sin(phi),z+h-r*sin(t)*cos(phi)))
    build(profile,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)
                   for i in range(len(points)-1) for j in range(n)],material)


def dn_top_stickers(w,d,z):
    # The hygiene notice and seat labels are flat print, clear of the table edge.
    box(-w*.29,-d*.29,z,.251,.151,.0013,"食堂 · 桌贴蓝")
    box(-w*.29,-d*.289,z+.0013,.211,.095,.0006,dn_top)
    box(-w*.29,-d*.261,z+.002,.155,.019,.0005,"食堂 · 排队贴")
    for side in (-1,1):
        box(w*.263*side,d*.322,z,.074,.068,.0015,"食堂 · 排队贴")
        box(w*.263*side,d*.322,z+.0015,.055,.048,.0004,dn_top)


def dn_set(xf,style):
    """Origin at floor centre. Front and back seats face across the short dimension."""
    global T
    T=xf
    width,depth={"yellow":(1.32,.745),"bench":(1.28,.757),"mint":(1.36,.765),
                 "round":(1.30,.73),"wood":(1.46,.83)}[style]
    top=.757
    if style=="wood":
        box(0,0,.719,width,depth,.035,wood)
        box(0,0,.755,width-.012,depth-.012,.009,dn_glass)
        box(0,0,.754,width-.021,depth-.021,.0009,rwood)
        for side in (-1,1):
            box(0,side*(depth/2-.064),.604,width-.116,.038,.119,wood)
            box(side*(width/2-.064),0,.604,.038,depth-.12,.119,wood)
            for t in (-1,1):
                a,b=side*(width/2-.067),t*(depth/2-.067)
                box(a,b,0,.056,.056,.719,wood)
                for dz in (.11,.51,.565):
                    box(a,b,dz,.066,.066,.022,wood)
        box(0,0,.765,.17,.102,.092,dn_top)
        box(-.446,-.263,.764,.274,.145,.001,"食堂 · 桌贴蓝")
        box(-.446,-.263,.765,.228,.103,.001,dn_top)
        box(0,0,.857,.101,.012,.002,dark)
    else:
        # Rolled laminate front and rear edges; no over-thick slab below the white top.
        p=[(-depth/2+.013,-.031),(depth/2-.013,-.031)]
        for k in (1,-1):
            p.extend([(k*(depth/2-.013)+.013*cos(a),-.0155+.0155*sin(a))
                      for a in np.linspace(-pi/2 if k==1 else pi/2,pi/2 if k==1 else 1.5*pi,7)[1:-1]])
            if k==1:p.extend([(depth/2-.013,0),(-depth/2+.013,0)])
        dn_profile(0,0,top,width,p,dn_top)
        dn_top_stickers(width,depth,top)
    if style=="round":
        # Paired blue seats sit over transverse end bars. One central spine and two pedestals.
        box(0,0,.29,.062,1.33,.065,dn_join)
        for sign in (-1,1):
            box(0,sign*.225,.29,.069,.061,.439,dn_join)
            box(0,sign*.225,.685,1.095,.046,.041,dn_join)
            box(0,sign*.66,.353,.861,.063,.068,dn_join)
            for i in (-1,1):
                a,b=i*.39,sign*.66
                box(a,b,.012,.058,.062,.413,dn_join)
                box(a,b,0,.065,.07,.024,seal)
                for radius,h0,h1 in [(.153,.419,.022),(.168,.44,.019),(.157,.459,.006)]:
                    cyl(a,b,h0,radius,h1,nseat,24)
                # Raised rim and shallow concave centre.
                for j in range(24):
                    u,v=tau*j/24,tau*(j+1)/24
                    build([(a+r*cos(t),b+r*sin(t),h) for r,t,h in
                           [(.168,u,.459),(.168,v,.459),(.159,v,.474),(.159,u,.474),
                            (.146,u,.465),(.146,v,.465)]],[(0,1,2,3),(3,2,5,4)],nseat)
        return
    if style in ("yellow","bench","mint"):
        tube=steel0 if style=="mint" else dn_join
        for side in (-1,1):
            a=side*.483
            box(a,0,.68,.044,.626,.046,tube)
            box(0,side*.278,.687,1.02,.036,.039,tube)
            if style=="bench":
                box(a,0,.222,.047,1.359,.058,tube)
                for t in (-1,1):
                    box(a,t*.255,.242,.046,.047,.446,tube)
            elif style=="yellow":
                for t in (-1,1):
                    rod((a,0,.416),(a,t*.282,.691),.037,tube,4)
            else:
                box(a,0,.305,.05,1.322,.052,tube)
                rod((a,0,.324),(a,0,.689),.035,tube,4)
            if style=="yellow":
                box(a,0,.375,.046,1.417,.048,tube)
            for t in (-1,1):
                b=t*(.653 if style!="yellow" else .684)
                box(a,b,.012,.046,.046,.412,tube)
                box(a,b,0,.052,.052,.022,seal)
                if style=="mint":
                    box(a,b,.31,.042,.045,.121,tube)
            if style=="bench":
                box(0,side*.666,.423,1.263,.291,.026,dn_blue)
                box(0,side*.666,.391,1.068,.054,.032,tube)
            else:
                box(0,side*.66,.387,1.058,.043,.043,tube)
        if style=="bench":return
    for side in (-1,1):
        for i in (-1,1):
            a,b=i*(.35 if style=="wood" else .336),side*(.71 if style=="wood" else .654)
            if style=="yellow":
                # Bent one-piece seat. The little return radius is visible in the side view.
                arc=np.linspace(0,pi/2,8)
                path=[(-.19,.43)]+[(.127+.072*sin(t),.502-.072*cos(t)) for t in arc]+[(.238,.831)]
                inset=[(.222,.831)]+[(.127+.056*sin(t),.502-.056*cos(t)) for t in arc[::-1]]+[(-.19,.446)]
                dn_profile(a,b,0,.418,[(side*v,h) for v,h in path+inset],dn_gold)
            elif style=="mint":
                box(a,b,.43,.425,.379,.027,seat)
                dn_profile(a,b,0,.432,[(side*v,h) for v,h in
                    [(.185,.621),(.212,.619),(.248,.894),(.243,.912),(.22,.913),(.213,.897)]],seat)
                for u in (-.141,0,.141):
                    pts=[(side*(.138+.177*sin(t)),.569-.153*cos(t)) for t in np.linspace(0,2.76,12)]
                    dn_tube(a+u,b,0,pts,.0128,steel0,8)
            else:
                for k in (-1,1):
                    u=a+k*.204
                    box(u,b-side*.176,0,.036,.038,.45,wood)
                    box(u,b+side*.178,0,.036,.038,.453,wood)
                    box(u,b,.197,.021,.36,.027,wood)
                    dn_profile(u,b,0,.041,[(side*v,h) for v,h in
                        [(.155,.41),(.20,.41),(.228,.72),(.28,.977),(.234,.98),(.19,.72)]],wood)
                box(a,b,.389,.458,.434,.061,wood)
                box(a,b,.45,.439,.412,.035,rwood)
                # Open handhold above the upholstered panel, separate shaped crest.
                dn_profile(a,b,0,.394,[(side*v,h) for v,h in
                    [(.17,.512),(.209,.51),(.248,.827),(.206,.834)]],rwood)
                for hh in (.517,.829,.941):
                    box(a,b+side*(.182+(hh-.5)*.15),hh-.021,.428,.043,.049 if hh<.9 else .074,wood)


def dn_seats(base,layout,style,label):
    for x,y,z,angle in layout:
        dn_set(base@pose(x,y,z,angle),style)
    o=dn_batch(label,.0032,"全景与餐桌近照。桌板厚度、座间距及桌数按透视估算。")
    o["餐桌组数"]=len(layout)
    o["餐桌式样"]=style
    o["每桌座位"]=4
