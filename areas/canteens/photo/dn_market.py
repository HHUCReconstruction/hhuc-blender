"""One-floor shop and tray return. Position and handedness follow the main entrance panorama."""
dn_crate="食堂 · 收餐筐"
dn_bin="食堂 · 回收桶"
dn_pallet="河苑 · 轮架黄漆"
dn_sky="河苑 · 超市蓝墙"
dn_stock=(dn_red,dn_green,dn_pallet,dn_crate,dn_top,"食堂 · 排队贴",dn_top)


def dn_goods(x,y,z,n,pitch,seed,bottles=True):
    for k in range(n):
        u=x+(k-(n-1)/2)*pitch
        tag=(seed+k//3)%len(dn_stock)
        c=dn_stock[tag]
        h=.175+.021*((seed+k//3)%4)
        if bottles:
            body=dn_stock[(tag+3)%7] if tag%2 else "河苑 · 棕色门帘"
            r=min(.045,pitch*.412)
            cyl(u,y,z,r,h*.77,body,8)
            cyl(u,y,z+h*.18,r+.001,h*.432,c,8)
            rod((u,y,z+h*.77),(u,y,z+h*.926),r,body,8,r*.394)
            cyl(u,y,z+h*.926,r*.441,h*.105,c,8)
        else:
            box(u,y,z,pitch*.866,.104,h,c)
            box(u,y-.055,z+h*.757,pitch*.847,.007,h*.13,dn_top)
            box(u,y-.055,z+.008,pitch*.64,.009,.038,dn_stock[(tag+2)%7])


def dn_rack(x,y,w,levels,seed,wire=False):
    for i in (-1,1):
        for j in (-1,1):
            box(x+i*(w/2-.014),y+j*.198,0,.023,.022,levels*.323+.103,steel)
    for j in range(levels):
        h=.09+j*.323
        box(x,y,h,w,.424,.024,metal)
        box(x,y-.217,h,w,.021,.033,dn_top)
        box(x,y-.217,h+.102,w,.007,.009,steel)
        n=int(w/.137)
        dn_goods(x,y-.084,h+.027,n,(w-.071)/n,seed+j,not wire and j%2==0)
        if wire:
            for i in range(n*2):
                box(x-w/2+.043+i*w/(2*n),y-.217,h+.012,.006,.008,.094,steel)
        for k in (-1,0,1):
            box(x+k*w*.309,y-.232,h+.01,.082,.005,.037,dn_pallet)


def dn_cooler(x,y,c,seed):
    w=1.138
    box(x,y+.636,0,w,.086,2.147,c)
    for i in (-1,1):
        box(x+i*.544,y+.325,0,.05,.65,2.148,c)
        box(x+i*.528,y+.057,.197,.015,.014,1.72,lamp10)
    box(x,y+.324,0,w,.648,.21,c)
    box(x,y+.324,1.902,w,.648,.246,c)
    box(x,y-.006,1.934,1.042,.017,.188,lamp10)
    for i in range(5):
        box(x,y-.008,.044+.027*i,.971,.019,.01,dark)
    for j in range(5):
        h=.222+j*.333
        box(x,y+.342,h,1.068,.545,.022,dn_top)
        dn_goods(x,y+.141,h+.023,10,.101,seed+j)
    for i in (-1,1):
        a=x+i*.26
        plane(a,y-.012,.217,.514,1.673,dn_glass)
        frame(a,y-.018,.209,.515,1.693,.023,.037,seal)
        box(x+i*.052,y-.069,.81,.02,.032,.529,steel)
        for h in (.831,1.31):
            box(x+i*.052,y-.049,h,.018,.067,.018,steel)


def dn_cart(x,y,w,d):
    box(x,y,.127,w,d,.057,dn_pallet)
    for k in (-1,1):
        for j in (-1,1):
            u,v=x+k*(w/2-.073),y+j*(d/2-.078)
            rod((u-.025,v,.067),(u+.025,v,.067),.066,seal,12)
            box(u,v,.066,.028,.049,.068,steel)
        cyl(x+k*(w/2-.084),y+d*.414,.18,.016,.751,dark,9)
    rod((x-w/2+.084,y+d*.414,.93),(x+w/2-.084,y+d*.414,.93),.016,dark)


def dn_basket(x,y,z,w,d,h):
    box(x,y,z,w,d,.029,dn_crate)
    for k in (-1,1):
        box(x,y+k*(d/2-.013),z,w,.026,h,dn_crate)
        box(x+k*(w/2-.013),y,z,.026,d,h,dn_crate)
        for u in np.linspace(-.44,.44,6):
            box(x+w*u,y+k*d*.504,z,.019,.019,h,dn_crate)
        for hh in (.12,.87,1):
            box(x,y+k*d/2,z+hh*h-.022,w+.032,.031,.025,dn_crate)
            box(x+k*w/2,y,z+hh*h-.022,.031,d+.031,.025,dn_crate)


def dn_store():
    global T
    # Shop coordinate +X goes towards the flight. Leave the last 1.2 m clear.
    T=DN_R@pose(-5.81,16.65,.674,-pi/2)
    box(.01,4.116,0,6.321,.128,3.572,dn_sky)
    for k in (-1,1):
        box(k*3.145,2.072,0,.086,4.145,3.57,dn_paint)
        box(k*3.111,.045,0,.083,.105,2.431,steel)
    box(0,.045,2.383,6.329,.185,1.182,dn_green)
    dn_print(T,0,-.051,2.398,6.29,1.145,"identity",1)
    box(0,-.02,2.36,6.336,.146,.036,alu)
    for j in range(4):
        dn_rack(-2.264+j*1.518,3.781,1.474,5,j+1)
    for j in range(2):
        dn_rack(-.788+1.562*j,1.96,1.504,4,j+2)
    for j,c in enumerate([dn_green,dn_green,dn_crate,dn_red,dn_red]):
        dn_cooler(-2.491-1.187*j,.237 if not j else 1.107,c,2*j)
    # The bank of fridges continues down the wall beyond the shop fascia.
    box(-5.602,1.867,.001,4.856,.116,3.568,dn_paint)
    box(-.676,-.016,.047,2.218,.826,.823,dark)
    for i in range(9):
        box(-.676,-.442,.079+.089*i,2.204,.033,.044,metal)
    box(-.676,-.039,.865,2.3,.904,.051,steel)
    box(-.232,.056,.913,.392,.232,.082,seal)
    box(-.232,.062,.968,.052,.058,.29,dark)
    box(-.232,.009,1.184,.42,.091,.253,steel0)
    box(-.232,-.039,1.202,.386,.009,.218,shadow)
    dn_goods(-1.279,-.146,.918,7,.114,2,False)
    dn_rack(1.137,-.327,1.365,3,4,True)
    dn_rack(-1.567,.912,1.22,4,5)
    for j in range(2):
        x=-2.631-j*1.788
        box(x,-.659,.05,1.729,.763,.773,dn_crate)
        box(x,-.669,.81,1.753,.786,.044,dn_top)
        for k in (-1,1):
            box(x+k*.421,-.669,.854,.786,.69,.015,dn_glass)
            box(x+k*.421,-.92,.869,.207,.024,.022,steel)
        for k in range(7):box(x-.674,-1.047,.14+k*.039,.242,.014,.014,metal)
        dn_print(T,x+.144,-1.045,.156,1.314,.523,"heyuan",2)
    dn_cart(5.616,-.243,.787,.728)
    dn_basket(5.616,-.243,.186,.684,.628,.402)
    # Facing the outside doors, the blue crate appears on the left of the cabinet.
    T=DN_DOOR@pose(-2.406,3.348,.674,pi)
    box(0,0,.071,1.814,.784,.746,dn_top)
    box(0,0,.817,1.905,.855,.057,steel)
    box(0,.38,.872,1.881,.059,.116,steel)
    dn_print(T,0,-.396,.102,1.802,.69,"identity",2)
    for i in (-1,1):
        for j in (-1,1):
            cyl(i*.843,j*.335,0,.026,.084,dark,8)
            box(i*.908,j*.377,.061,.025,.043,.773,steel)
    dn_cart(-1.292,-.037,.689,.698)
    dn_basket(-1.292,-.037,.186,.605,.605,.553)
    dn_basket(.584,.044,.877,.541,.46,.241)
    x,y=.956,-.336
    for k in (-1,1):
        rod((x+k*.266-.042,y+.224,.109),(x+k*.266+.042,y+.224,.109),.109,seal,16)
    for h,w in [(.087,.482),(.154,.51),(.411,.557),(.715,.61),(.823,.625)]:
        box(x,y,h,w,w*.961,.112 if h>.708 else .066,dn_bin)
    for j in range(4):
        e=[(-.242,-.235),(.242,-.235),(.242,.235),(-.242,.235)]
        p,q=e[j-1],e[j]
        build([(x+i*t,y+k*t,h) for (i,k),t,h in [(p,1,.09),(q,1,.09),(q,1.286,.839),(p,1.286,.839)]],[(0,1,2,3)],dn_bin)
    box(x,y,.836,.671,.636,.067,seal)
    box(x,y,.901,.563,.524,.031,dark)
    box(x,y-.311,.878,.176,.078,.021,seal)
    dn_batch("河苑 · 收餐处、蓝筐与梯旁超市",.0017,
             "一楼门厅实拍。超市右侧开口，冰柜向左延伸。商品、货架数量、冷柜标贴及后墙进深推定。")
