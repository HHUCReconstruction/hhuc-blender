"""The two arches are on the north end of the road-facing east elevation (24/02)."""
def dn_pool_shelter():
    global T
    # Keep the surveyed southern bicycle bay on the pool side, independent of the entrance.
    dn_cut("河苑 · 外楼梯、车棚、屋顶风机及管道",DN_R,
           lambda m,x,y,z,w,d,h: x<-46.06 and .1<y<16.2 and z<3.31)
    dn_cut("河苑 · 入口道路、公告栏、落叶与单车",DN_R,
           lambda m,x,y,z,w,d,h: -49.5<x<-47.22 and 5.92<y<13.6 and z<1.37)
    T=DN_R
    for yi in (.51,3.11,5.71):
        rod((-50.337,yi,.092),(-50.337,yi,2.685),.042,white)
        rod((-50.337,yi,2.64),(-46.21,yi,3.211),.043,white)
        rod((-50.337,yi,1.817),(-48.24,yi,2.966),.027,white)
    panel=[(-50.49,.401,2.671),(-46.21,.401,3.264),
           (-46.21,5.823,3.264),(-50.49,5.823,2.671)]
    build(panel+[(x,y,z-.024) for x,y,z in panel],[(0,1,2,3),(7,6,5,4),
          (0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],frost)
    dn_batch("河苑 · 西墙自行车棚",.0018,"保留泳池侧短车棚，西墙按相邻开间补为窗。")


def dn_north_gate_portal():
    global T
    # Local +X is north. Facing the entrance, the signed door is on the
    # left and the fixed window on the right. The west window bay stays intact.
    front=DN_R@pose(0,35.672,0,pi/2)
    T=front
    for l,r in ((-2.371,-2.08),(-.209,.376),(2.02,2.371)):
        dn_rect(l,r,0,.032,.075,4.89,yellow)
        dn_rect(l,r,.032,.235,.075,4.89,dn_paint)
        dn_rect(l,r,-.009,0,.075,1.379,foot)
        dn_rect(l,r,.235,.25,.674,.78,dn_top)
    for l,r in ((-2.08,-.209),(.376,2.02)):
        dn_rect(l,r,0,.033,3.392,1.573,yellow)
        dn_rect(l,r,.033,.235,3.392,1.573,dn_paint)
    dn_rect(.376,2.02,0,.235,.069,1.385,foot)
    dn_rect(.376,2.02,.235,.25,.674,.78,dn_top)
    band(1.198,.119,1.454,1.644,1.938,2,alu,dn_glass,.75,.059,.039)
    box(1.198,.121,1.427,1.679,.263,.027,dn_top)
    box(-1.144,.069,2.715,1.876,.081,.682,metal)
    dn_print(front,-1.144,.024,2.773,1.823,.599,"minzu",0)
    box(-1.144,.052,2.634,1.865,.123,.114,steel)
    for side in (-1,1):
        box(-1.144+.912*side,.079,.542,.05,.082,2.099,steel)
        T=front@pose(-1.144+side*.891,.069,.681,-side*1.314)
        x=-side*.446
        band(x,0,0,.892,1.95,1,steel,dn_glass,0,.061,.031)
        box(x,0,.001,.89,.064,.103,steel)
        for face in (-1,1):
            box(x,face*.036,.979,.887,.009,.126,dn_green)
            box(x,face*.043,1.084,.887,.005,.009,dn_top)
            cyl(x*1.804,face*.081,.619,.014,.82,steel,9)
            for h in (.686,1.37):box(x*1.804,face*.061,h,.023,.062,.022,steel)

    T=front
    box(-1.144,.121,.535,1.886,.247,.139,dn_stair)
    for side in (-1,1):
        box(side*2.998,-.005,.055,1.253,.012,1.399,foot)
    for u in (-1.833,-1.49,-.801,-.457):
        box(u,-.005,2.666,.059,.023,.046,steel0)
    # Three even rises from the raised pavement to the terrazzo finished floor.
    for i in range(3):
        y0=-1.986+.33*i
        top=.229+(.674-.229)*(i+1)/3
        box(0,y0+.165,.222,5.72,.330,top-.222,stone)
        box(0,y0+.006,top-.028,5.731,.026,.024,dn_stair)
        for j in range(-3,4):
            box(j*.815,y0-.005,.230 if not i else top-.147,.003,.013,.139,curb)
    box(0,-.499,.22,5.72,.994,.454,stone)
    # Two angled poster stands seen in both editions of the panorama.
    for u,index in ((-2.50,4),(.47,5)):
        T=front@pose(u,-.644,.674)@Matrix.Rotation(-.118,4,'X')
        box(0,0,0,.775,.052,1.405,steel0)
        box(0,-.029,.283,.73,.012,1.097,dn_top)
        dn_print(T,0,-.038,1.011,.704,.334,"heyuan",index)
        dn_print(T,0,-.038,.674,.705,.316,"feature",2 if index==4 else 3)
        dn_print(T,0,-.038,.318,.705,.328,"feature",5)
        for side in (-1,1):
            box(side*.373,-.036,.025,.026,.038,1.38,steel)
            box(side*.354,.013,-.014,.033,.413,.033,steel)
    # The existing service strip along the north wall remains outside this room.
    T=DN_R
    for x0,x1,y0,y1 in [(-7.80,-7.65,28.1,37.94),(-7.65,-.24,28.1,28.24),
                         (-7.65,-.24,37.80,37.94)]:
        dn_rect(x0,x1,y0,y1,.674,3.57,dn_paint)
    dn_rect(-7.65,-7.635,28.24,37.8,.674,1.147,dn_top)
    dn_rect(-7.65,-.24,28.24,28.253,.674,1.147,dn_top)
    dn_rect(-7.65,-.24,37.787,37.80,.674,1.147,dn_top)
    # Continue the grid over the former service strip.
    for xx in np.arange(-7.2,-.15,.6):
        box(xx,36.045,4.237,.009,3.49,.01,dn_strip)
    for yy in np.arange(34.8,37.8,.60):
        box(-3.94,yy,4.237,7.37,.009,.01,dn_strip)
    for xx in (-6.30,-2.70):
        dn_panel(xx,35.70,4.245)
    dn_batch("河苑 · 民族餐厅东拱门与内隔墙",.0018,
             "北门全景 24、02。求是路西侧、河苑东墙最北跨。西墙无入口。门扇开启角度、展板画面和隔墙进深推定。")
    # Keep a clear aisle on the axis of the door, between rows 3 and 4.
    for x in (-1.53,-3.91,-6.29):
        for y in (29.31,31.18,33.05,36.36):
            dn_set(DN_R@pose(x,y,.674),"bench")
    tables=dn_batch("河苑 · 民族餐厅白桌与蓝色连凳",.003,
             "校友确认北门侧入口及蓝凳白桌。三列四排为推定，非实测桌数。")
    tables["餐桌组数"]=12
    tables["每桌座位"]=4


dn_pool_shelter()
dn_north_gate_portal()
