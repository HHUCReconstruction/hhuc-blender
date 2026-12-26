"""Heyuan west twin arches. Local +X points south, the pool is behind the observer."""
def dn_west_portal():
    global T
    # The old 15 m cycle shelter crossed both arches and the approach steps.
    # Keep the southern bay only, clear of the door and the window beside it.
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
    front=DN_R@pose(-46,9.779,0,-pi/2)
    T=front
    # Keep the existing paired vaulted canopies, but divide the old full-width door
    # into a green signed entrance and one fixed two-light window.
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
    band(1.198,.119,1.454,1.644,1.938,2,alu,dn_glass,0,.059,.039)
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
        plane(x,-.044,1.311,.236,.317,"实拍 · notice")
    T=front
    box(-1.144,.098,.535,1.886,.71,.139,dn_stair)
    for side in (-1,1):
        box(side*2.812,-.005,.055,.878,.012,1.399,foot)
    for u in (-1.833,-1.49,-.801,-.457):
        box(u,-.005,2.666,.059,.023,.046,steel0)
    # A low square blue stool, open hand holes and four tapered legs.
    box(-.171,-.517,.829,.33,.281,.04,dn_crate)
    for i in (-1,1):
        box(-.171,-.517+i*.116,.756,.287,.021,.077,dn_crate)
        for j in (-1,1):
            rod((-.171+i*.146,-.517+j*.125,.538),(-.171+i*.118,-.517+j*.104,.842),
                .028,dn_crate,4,.023)
    T=DN_R
    # Return beyond the entire north leaf, not across its opening.
    # The neighbouring yellow-seat room starts on the pier between bays.
    dn_rect(-38.875,-38.725,.236,12.183,.674,3.57,dn_paint)
    dn_rect(-38.892,-38.875,.243,12.053,.674,1.147,dn_top)
    dn_rect(-45.772,-38.768,12.067,12.188,.674,3.567,dn_paint)
    dn_batch("河苑 · 民族餐厅西拱门与内隔墙",.0018,
             "校友确认西面拱门。绿底白字、双扇门、右侧固定窗与蓝凳按西侧照片。内墙进深推定。")
    for x in (-44.527,-42.326,-40.156):
        for y in (1.356,3.54,5.724,7.908):
            dn_set(DN_R@pose(x,y,.674),"bench")
    tables=dn_batch("河苑 · 民族餐厅白桌与蓝色连凳",.003,
             "白桌与蓝凳按校友指定的二楼式样。三列四排为推定，不作实测桌数。")
    tables["餐桌组数"]=12
    tables["每桌座位"]=4


dn_west_portal()
