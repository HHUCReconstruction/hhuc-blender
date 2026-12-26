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


def dn_vendor(xf,n,second):
    global T
    T=xf
    # Counter faces -Y. A lower pass-through opening is left under the sneeze guard.
    box(0,.54,0,n*1.36,1.066,.875,dn_top)
    box(0,.486,.875,n*1.36+.06,1.24,.067,steel)
    box(0,2.03,0,n*1.36,.12,3.63,dn_paint)
    box(0,.494,2.342,n*1.36,.79,1.27,dn_top)
    box(0,.103,2.28,n*1.36,.18,.068,steel)
    for j in range(n):
        u=(j-(n-1)*.5)*1.36
        box(u,.252,1.36,1.331,.016,.917,dn_glass)
        box(u,.239,1.345,1.357,.051,.049,steel)
        box(u-.67,.244,.941,.045,.066,1.4,steel)
        box(u,.396,1.74,1.31,.36,.034,steel)
        box(u,.342,2.167,1.338,.26,.153,alu)
        for i in (-1,0,1):
            box(u+i*.377,.597,.955,.352,.467,.075,steel)
            box(u+i*.377,.597,1.03,.32,.433,.004,slate)
        if not second or j%2==0:
            dn_screen(u,.038,2.08,.593)
            dn_print(T,u,-.017,2.104,.549,.291,"feature",5 if j%4==0 else 4)
            if second:
                box(u,.092,1.815,.204,.049,.206,dn_green)
                dn_label(str(j//2+1),T@pose(u,.058,1.913),.071 if j<18 else .122,.119,dn_top,.003)
        box(u+.43,-.05,.932,.033,.035,.257,steel0)
        box(u+.43,-.058,1.181,.167,.09,.128,dark)
        box(u+.43,-.105,1.225,.139,.012,.064,dn_green)
        for k in (1,2,3):
            box(u,-k*1.066,.002,.465,.116,.002,"食堂 · 排队贴")
            for i in (-1,1):
                box(u+i*.071,-k*1.066,.004,.052,.06,.001,dn_top)
    for i in range(n//4):
        a=(i+.5)*5.44-n*.68
        if i==n//4-1 and not second:
            box(a,.045,2.36,5.425,.11,.696,dn_red)
            dn_print(T,a+1.14,-.019,2.371,3.121,.672,"heyuan",1)
            dn_print(T,a-1.564,-.019,2.371,2.268,.672,"heyuan",2)
            for q9 in (-1,1):
                dn_print(T,a+q9*1.33,.199,1.401,2.58,.716,"heyuan",2)
        else:
            if second:
                box(a,.079,2.356,5.432,.045,.903,"英才内装 · 咖啡屋清漆浅木桌面")
                dn_print(T,a,.046,2.387,1.98,.838,
                         ("feature","heyuan","heyuan","feature","heyuan")[i],(1,4,5,0,4)[i])
            else:
                for k in (-1,1):
                    dn_print(T,a+k*1.342,.067,2.392,2.657,.762,
                             "heyuan" if (i+(k==1))%3==0 else "feature",
                             6 if (i+(k==1))%3==0 else 2+(i%2))
        box(a,.184,2.305,5.39,.243,.017,lamp10)
    for i in range(n+1):
        box((i-n/2)*1.36,.001,.023,.003,.019,.841,dn_strip)


def dn_lantern(x,y,z):
    cyl(x,y,z-.06,.005,.06,red0,6)
    for j in range(6):
        a,b=[-.5*pi+k*pi/6 for k in (j,j+1)]
        rod((x,y,z-.14+.083*sin(a)),(x,y,z-.14+.083*sin(b)),
            .093*cos(a)+.01,"旗帜",12,.093*cos(b)+.01)
    cyl(x,y,z-.231,.033,.018,brass,10)
    cyl(x,y,z-.317,.009,.089,"旗帜",8)
