"""Canteen fittings kept separate from the floor and furniture batches."""
def dn_ac(x,y,z):
    box(x,y,z-.041,.945,.945,.043,dn_top)
    box(x,y,z-.048,.782,.782,.015,slate)
    box(x,y,z-.06,.623,.623,.019,dn_top)
    for i in range(-8,9):
        box(x+i*.032,y,z-.063,.011,.502,.004,dn_strip)
    for k in (-1,1):
        box(x+k*.347,y,z-.058,.026,.65,.019,metal)
        box(x,y+k*.347,z-.058,.65,.026,.019,metal)


def dn_panel(x,y,z):
    box(x,y,z-.035,.586,.586,.037,alu)
    box(x,y,z-.039,.554,.554,.008,lamp10)
    for i in (-1,1):
        box(x+i*.093,y,z-.047,.013,.565,.014,metal)
    for j in range(-3,4):
        box(x,y+j*.072,z-.045,.56,.008,.01,alu)


def dn_fan(x,y,z,phase):
    cyl(x,y,z-.086,.084,.087,white)
    cyl(x,y,z-.545,.019,.48,white,8)
    cyl(x,y,z-.617,.114,.107,white)
    cyl(x,y,z-.64,.091,.025,metal)
    for k in range(3):
        a=phase+k*tau/3
        poly([(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
              for u,v in [(.06,-.03),(.653,-.087),(.687,-.07),(.68,.054),(.11,.039)]],z-.587,.019,white)


def dn_screen(x,y,z,width):
    box(x,y,z,width,.082,width*.57,dark)
    box(x,y-.043,z+.021,width-.038,.009,width*.57-.043,shadow)
    box(x+width*.411,y-.05,z+.008,.013,.008,.006,dn_green)


def dn_flag(anchor,width,angle=0):
    """Top of hoist, fly length and in-plane clockwise angle. All dimensions in metres."""
    x,y,z=anchor
    unit=width/30
    c,s=cos(abs(angle)),sin(abs(angle))
    mirror=-1 if angle<0 else 1
    def point(u,v,offset=0):
        # Slight fall at the fly end. Keep the canton flat so all five stars sit on the fabric.
        return (x+mirror*unit*(c*u-s*v),y+offset+.0009*max(0,u-15)*sin(.32*(u-15)),
                z-unit*(s*u+c*v+.0037*max(0,u-15)**2))
    verts9=[point(u,v) for u in (0,15,18,21,24,27,30) for v in (0,20)]
    faces9=[(i,i+1,i+3,i+2) for i in range(0,12,2)]
    build(verts9,faces9,"旗帜")
    build(verts9,[f[::-1] for f in faces9],"旗帜")
    for u,v,r in ((5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)):
        start=-pi/2 if r==3 else atan2(5-v,5-u)
        for side in (-1,1):
            pts=[point(u,v,side*.0012)]
            for i in range(10):
                a=start-i*pi/5
                d=r*(.381966 if i%2 else 1)
                pts.append(point(u+d*cos(a),v+d*sin(a),side*.0012))
            fs=[(0,i+1,(i+1)%10+1) for i in range(10)]
            build(pts,fs if side*mirror<0 else [f[::-1] for f in fs],"河苑 · 轮架黄漆")


def dn_pole(u,second):
    # The white staff rises towards the left from the transom, not from the sill.
    a=(u,.19,1.375)
    b=(u-.192,.052,1.628)
    box(u,.196,1.34,.048,.046,.059,steel0)
    rod(a,b,.005,white,8)
    globe(*b,.009,brass)
    dn_flag((b[0]+.006,b[1]-.006,b[2]-.008),.183 if second else .239,-.65)


def dn_menu(u,j):
    # Portrait menus on individual brackets. Blank rules stand in for illegible items and prices.
    box(u,.096,2.188,.049,.246,.146,steel0)
    box(u,-.026,1.823,.353,.055,.515,dark)
    box(u,-.056,1.836,.333,.008,.489,dn_top)
    box(u,-.061,2.246,.204,.002,.018,dn_red)
    for r in range(9):
        for k in (-1,1):
            a=u+k*.079
            b=2.195-.04*r
            box(a-.019,-.061,b,.063+.011*((r+j+k)%4),.002,.008,slate)
            box(a+.051,-.061,b,.024,.002,.007,dn_join)


def dn_vendor(xf,second):
    global T
    T=xf
    # Keep both ends on the measured return walls. Window count between the two
    # views is estimated. The second floor has numbered screens through at least 11.
    width=27.2
    pitch=width/12
    box(0,.54,0,width,1.066,.875,dn_top)
    box(0,.486,.875,width+.06,1.24,.067,steel)
    box(0,2.03,0,width,.12,3.63,dn_paint)
    box(0,.494,2.342,width,.79,1.27,dn_top)
    box(0,.103,2.28,width,.18,.068,steel)
    for j in range(12):
        u=(j-5.5)*pitch
        box(u,.252,1.36,pitch-.019,.016,.917,dn_glass)
        box(u,.239,1.345,pitch-.003,.051,.049,steel)
        box(u+pitch/2,.244,.941,.045,.066,1.4,steel)
        box(u,.396,1.74,pitch-.05,.36,.034,steel)
        box(u,.342,2.167,pitch-.022,.26,.153,alu)
        for i in range(-2,3):
            box(u+i*.399,.597,.955,.352,.467,.075,steel)
            box(u+i*.399,.597,1.03,.32,.433,.004,slate)
        if second:
            dn_screen(u,.038,2.08,.643)
            dn_print(T,u,-.017,2.104,.602,.317,"feature",5 if j%3 else 2)
            box(u,.092,1.858,.204,.049,.206,dn_green)
            dn_label(str(j+1),T@pose(u,.058,1.961),.071 if j<9 else .122,.119,dn_top,.003)
        elif j<10:
            dn_menu(u,j)
            box(u+pitch/2,-1.92,.001,.026,3.43,.0016,dn_gold)
        else:
            dn_screen(u,.012,2.028,.529)
        if j<10 or second:
            dn_pole(u+pitch/2,second)
        for side in (-1,1):
            a=u+side*.56
            box(a,.148,1.185,.052,.122,.204,steel0)
            box(a,.073,1.096,.187,.111,.162,dark)
            box(a,.014,1.145,.149,.012,.064,dn_green)
        for k in (1,2,3):
            box(u,-k*1.066,.002,.465,.116,.002,"食堂 · 排队贴")
            for i in (-1,1):
                box(u+i*.071,-k*1.066,.004,.052,.06,.001,dn_top)
        box(u,.184,2.305,pitch-.022,.243,.017,lamp10)
        box(u+pitch/2,.001,.023,.003,.019,.841,dn_strip)
    if second:
        for i in range(6):
            a=(i-2.5)*2*pitch
            box(a,.079,2.456,2*pitch-.011,.045,.903,"英才内装 · 咖啡屋清漆浅木桌面")
            if i>=3:
                key,row=(("upper",6),("upper",7),("feature",0))[i-3]
                dn_print(T,a,.046,2.482,2.071,.838,key,row)
        # Two fabric flags above the queue flank the last few windows in panorama 89.
        for a in (pitch*.21,pitch*4.44):
            rod((a,-.822,3.552),(a,-.092,3.552),.008,steel,8)
            T=xf@pose(a,-.822,3.551,pi/2)
            dn_flag((.73,0,0),1.08,pi/2)
            T=xf
    else:
        # 2022-10-14 from the wonton end, then the reverse 2023 panorama at the return.
        # The last two images show dish artwork only, with the names omitted.
        for j,(key,row) in enumerate([("riverline",j) for j in range(8)]+
                                     [("feature",3),("lightboxes",5)]):
            dn_box_art((j-5.5)*pitch,.022,2.369,pitch-.004,.976,key,row)
        a=5*pitch
        box(a,.045,2.36,2*pitch,.11,.976,dn_red)
        dn_print(T,a,-.019,2.371,2.31,.948,"heyuan",1)
        for side in (-1,1):
            dn_print(T,a+side*1.12,.199,1.401,2.21,.716,"heyuan",2)


def dn_lantern(x,y,z):
    cyl(x,y,z-.06,.005,.06,red0,6)
    for j in range(6):
        a,b=[-.5*pi+k*pi/6 for k in (j,j+1)]
        rod((x,y,z-.14+.083*sin(a)),(x,y,z-.14+.083*sin(b)),
            .093*cos(a)+.01,"旗帜",12,.093*cos(b)+.01)
    cyl(x,y,z-.231,.033,.018,brass,10)
    cyl(x,y,z-.317,.009,.089,"旗帜",8)
