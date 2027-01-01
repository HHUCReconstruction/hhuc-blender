dn_store()
for level,z9 in enumerate(DN_RZ):
    label9="河苑 · "+("二楼" if level else "一楼")
    cz=z9+(3.587 if level else 3.571)
    T=DN_R
    # L-shaped public hall surrounds the enclosed preparation wing.
    dn_rect(-45.61,-13.25,13.48,13.72,z9,3.6,dn_paint)
    dn_rect(-45.67,-40.47,12.196 if not level else 11.66,13.49,z9,3.6,dn_paint)
    dn_vendor(DN_R@pose(-27,11.49,z9),level)
    if not level:
        dn_wonton(DN_R@pose(-40.67,9.959,z9,pi/2))
    T=DN_R
    dn_rect(-13.47,-13.25,11.48,39.36 if level else 34.4,z9,3.59,dn_paint)
    if not level:
        dn_rect(-13.36,-7.80,34.27,34.48,z9,3.59,dn_paint)
    if not level:
        box(-13.206,12.522,z9+2.36,.096,2.101,.976,dn_red)
        dn_print(DN_R@pose(-13.151,12.522,z9,pi/2),0,0,2.371,2.083,.948,"heyuan",1)
        dn_print(DN_R@pose(-13.131,12.522,z9,pi/2),0,0,1.38,2.046,.883,"heyuan",2)
        for v9 in np.arange(11.78,13.55,.524):
            box(-13.207,v9,z9+.96,.055,.483,1.389,dn_glass)
            box(-13.162,v9+.239,z9+.96,.046,.045,1.39,steel)
        box(-13.058,12.525,z9+.893,.475,2.098,.068,steel)
    for x9,y9 in [(-39,7.61),(-31.8,7.61),(-24.6,7.61),(-17.4,7.61),(-6.73,9.21)]:
        box(x9,7.61 if x9!=-6.73 else 9.21,z9,.536,.525,3.61,dn_paint)
        box(x9,7.61 if x9!=-6.73 else 9.21,z9,.552,.542,1.26,dn_top)
        box(x9,7.61 if x9!=-6.73 else 9.21,z9,.572,.565,.107,dn_join)
        if not level and x9==-6.73:
            for i9 in range(4):
                T=DN_R@pose(x9,y9,z9,i9*pi/2)
                box(0,-.277,0,.554,.014,1.539,dn_top)
                box(0,-.285,0,.002,.003,1.528,dn_strip)
                for j9 in range(1,6):box(0,-.285,j9*.287,.554,.003,.002,dn_strip)
                if i9 in (2,3):
                    box(0,-.283,1.519,.49,.021,.982,dn_green)
                    dn_print(T,0,-.296,1.543,.454,.931,"heyuan",4)
                else:plane(0,-.29,1.514,.432,.712,"实拍 · notice")
            T=DN_R
        else:
            plane(x9,y9-.283,z9+1.141,.38,.735,"实拍 · notice")
        if x9 in (-31.8,-17.4):dn_screen(x9,7.241,z9+2.211,1.02)
    for y9 in (15.7,22.97,30.24):
        if level and y9>22.7:continue
        px9=-9.624 if not level and y9==15.7 else -8.475
        box(px9,y9,z9,.52,.52,3.6,dn_paint)
        box(px9,y9,z9,.536,.536,1.2,dn_top)
        if not level:
            box(px9,y9-.272,z9+1.663,.248,.012,.161,"食堂 · 排队贴")
            box(px9,y9-.28,z9+1.684,.201,.008,.12,dn_top)
    # Flush 600 mm ceiling runners stop at the open stair voids.
    for xx in np.arange(-45.6,-.1,.6):
        ends=[(0,22.61 if level and xx>-13.25 else 34.3)]
        for l,r,bot,top in dn_holes if level==0 else []:
            if l<xx<r:ends=[(0,bot),(top,34.3)]
        for a,b in ends:box(xx,(a+b)/2,cz-.008,.009,b-a,.01,dn_strip)
    for yy in np.arange(.6,39.3 if level else 34.3,.6):
        if level and yy>22.61:continue
        ends=[(-46,0)]
        for l,r,bot,top in dn_holes if level==0 else []:
            if bot<yy<top:ends=[(-46,l),(r,0)]
        for a,b in ends:box((a+b)/2,yy,cz-.008,b-a,.009,.01,dn_strip)
    for x9 in np.arange(-44.1,-.5,3.6):
        for y9 in np.arange(1.5,39 if level else 34,3.6):
            if x9<-13 and y9>11.6 or level and y9>22.61:continue
            if not level and (any(l-.7<x9<r+.7 and bot-.75<y9<top+.75 for l,r,bot,top in dn_holes)
                              or y9-x9<10):continue
            dn_panel(x9,y9,cz)
    for x9,y9 in [(-41.7,3.3),(-34.5,3.3),(-27.3,3.3),(-20.1,3.3),(-5.1,15.9),(-5.1,23.1),(-5.1,30.3)]:
        if level and y9>22:continue
        dn_ac(x9,y9,cz)
        dn_fan(x9+2.13,y9+1.86,cz,abs(x9)*.7)
    if level:
        # Rows cross the long window wall. Catenary rails carry alternating pendants and lanterns.
        for x9 in (-43.17,-38.34,-33.51,-28.68,-23.85,-19.02,-14.19):
            for dx9 in (-.048,.048):
                box(x9+dx9,3.914,cz-.143,.016,6.832,.021,seal)
            for j9 in range(9):
                y9=.634+j9*.819
                box(x9,y9,cz-.142,.117,.017,.019,seal)
                if j9%2:
                    dn_lantern(x9,y9,cz-.142)
                    continue
                cyl(x9,y9,cz-.502,.005,.369,seal,7)
                cyl(x9,y9,cz-.536,.035,.063,seal,12)
                rod((x9,y9,cz-.664),(x9,y9,cz-.531),.107,seal,18,.042)
                cyl(x9,y9,cz-.691,.106,.028,seal,18)
                cyl(x9,y9,cz-.694,.092,.006,lamp10,18)
        for x9 in (-37.87,-23.78,-16.731):
            for j9 in range(6):
                for dx9 in (-.161,.161):
                    box(x9+dx9,6.718+.492*j9,z9,.022,.024,2.138,steel0)
            for k9 in range(6):
                hh=z9+.078+.408*k9
                box(x9,7.948,hh,.337,2.489,.022,steel0)
                if k9==5:continue
                for j9 in range(5):
                    yy=6.964+.492*j9
                    if (k9+j9*2)%6==0:
                        box(x9,yy,hh+.023,.315,.461,.383,"英才内装 · 咖啡屋清漆浅木桌面")
                    elif (j9+k9)%3==0:
                        rod((x9,yy,hh+.021),(x9,yy,hh+.144),.068,white,10,.093)
                        for t9 in np.arange(0,tau,.72):
                            rod((x9,yy,hh+.117),(x9+.148*cos(t9),yy+.158*sin(t9),hh+.275+.072*sin(4*t9)),.043,dn_green,5,.003)
                    elif (j9+k9)%3==1:
                        for n9 in range(6):
                            box(x9,yy-.186+n9*.056,hh+.022,.226,.052,.229+.041*(n9%3),dn_stock[n9])
    if not level:
        for x9,y9,rot9 in [(-12.416,6.947,0),(-6.947,12.416,-pi/2)]:
            T=DN_R@pose(x9,y9,z9,rot9)
            box(0,0,.001,.717,.128,.002,"食堂 · 排队贴")
            for j9 in (-1,1):box(.082*j9,0,.003,.067,.074,.001,dn_top)
        T=DN_R
    dn_batch(label9+"档口、柱网与方格吊顶",.0018,"全景及 P1045028、P1045042。一楼西端千里香馄饨见 2022-10-14，宽度估算。未辨识的店名留空。")
    seats9=[(x,y,z9,0) for x in [-44,-41.76,-39.52,-37.28,-33.15,-30.91,-28.67,-26.43,-22.77,-20.53,-18.29,-16.05,-14.19]
            for y in [1.32,3.55,5.77] if not (y>5 and level and abs(x+39)<1.3)]
    seats9.extend((x,y,z9,pi/2) for x in (-2.03,-4.36,-6.66,-10.32)
                  for y in (14.63,16.97,19.31,21.65,24.64,26.98,29.32,31.66)
                  if not (not level and (y<16.9 or y<24.42 and x>-8 or y<27 and x>-6.5 or y>28 and x>-7.8)) and not (level and y>15))
    if not level:
        seats9.extend((x,14.556,z9,pi/2) for x in (-12.006,-9.822))
    dn_seats(DN_R,seats9,"bench" if level else "yellow",label9+("蓝色连体长凳桌" if level else "黄色弯板连桌"))
    for i,(x,y) in enumerate([(x,y) for x in (-42,-35,-28,-21,-14,-7) for y in (3.75,9.22)]
                             +[(x,y) for x in (-4.3,-10.45) for y in (16.1,22.15,29.88)]):
        lounge=level and y>22
        if lounge:y+=5.53
        dn_light(f"河苑{level+1}层 {i:02d}",DN_R,x,y,cz-(.39 if lounge else .17),
                 452 if lounge else 203 if y<7 else 267,437,4.34)
