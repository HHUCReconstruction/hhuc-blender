"""Weixue skyline repeated at every half landing by request."""
def wx_landing_art(height,label):
    # Local +Y looks through the real opening toward the outside. The half
    # landing, tile course, window and graphic share a single elevation datum.
    z=height/2
    w=2.084
    sill=z+1.297
    head=sill+.968
    window=label=='商院北梯 1'
    if window:
        wx_wall(0,3.4,4.58,0,6.985,wx_coat,[(1.7-w/2,1.7+w/2,sill,head)],.108)
    box(1.7,4.507,z,3.29,.041,.948,wx_skirt)
    box(1.7,4.486,z+.948,3.29,.054,.024,'为学 | 灰白石材')
    for x in (.061,3.339):
        box(x,3.8,z,.041,1.47,.948,wx_skirt)
    if window:
        frame(1.7,4.576,sill,w,head-sill,.041,.061,wx_al)
        frame(1.7,4.512,sill-.026,w+.065,head-sill+.055,.032,.061,'白漆')
        box(1.7,4.49,sill-.047,w+.094,.177,.047,'为学 | 灰白石材')
        for j in range(2):
            xx=1.7+(j-.5)*(.5*w-.053)
            yy=4.545+.026*j
            frame(xx,yy,sill+.042,.5*w-.032,head-sill-.081,.023,.028,wx_al)
            box(xx,yy,sill+.066,.5*w-.079,.009,head-sill-.132,'现场 · 为学 窗玻璃 | 3')
        box(1.69,4.52,sill+.065,.019,.029,head-sill-.13,wx_trim)
        box(1.675,4.502,sill+.39,.012,.031,.113,wx_steel)
    # Hand traced in the 490 px-wide reference. Placed clear of the wall
    # and behind the sill lip. Profile x runs left to right in the photograph.
    blue='为学 · 剪影靛蓝'
    if blue not in M:mat(blue,'112c51',.48)
    ivory='为学 | 暖白粉刷'
    pitch=3.254/490
    def px(x):return 1.7+(x-245)*pitch
    def pz(y):return z+.985+(286-y)*pitch
    def line(a,b,c,d,r=1.1,paint=blue,offset=0):
        rod((px(a),4.519-offset,pz(b)),(px(c),4.519-offset,pz(d)),r*pitch,paint,8)
    def rectangle(a,b,c,d,paint=blue):
        face=4.517 if paint==blue else 4.509
        box(px((a+c)*.5),face,pz(d),(c-a)*pitch,.006,(d-b)*pitch,paint)
    # The relative building heights, gate void, serrated lecture hall,
    # central spire and sloping window banks are separate relief pieces.
    outline=[(0,285),(0,265),(10,265),(10,275),(15,275),(15,280),(29,280),(29,278),
        (40,278),(44,280),(48,280),(48,274),(55,270),(61,270),(63,263),(94,257),
        (100,265),(101,271),(106,273),(127,273),(135,269),(153,269),(149,273),
        (169,274),(176,281),(182,281),(184,271),(188,271),(191,278),(198,274),
        (205,274),(209,276),(216,266),(220,267),(216,273),(221,275),(223,281),
        (228,275),(231,277),(234,268),(238,266),(240,279),(241,267),(262,263),
        (263,257),(268,255),(270,247),(272,256),(277,258),(279,265),(292,265),
        (296,270),(300,270),(300,262),(320,265),(320,273),(335,273),(335,260),
        (344,260),(344,266),(363,266),(369,263),(381,263),(381,270),(388,269),
        (388,260),(394,260),(394,268),(408,266),(415,265),(415,261),(422,261),
        (425,267),(435,267),(444,265),(469,261),(476,265),(477,259),(482,256),
        (486,254),(489,254),(489,285)]
    # Triangulate both faces, without fanning across concave roof profiles.
    from mathutils.geometry import tessellate_polygon
    polyline=[Vector((px(a),pz(b),0)) for a,b in outline]
    # Positive X/Z winding points toward the viewer (-Y). Cycles shows
    # both sides, the solid UE material culls a reversed front.
    if sum(a.x*b.y-b.x*a.y for a,b in zip(polyline,polyline[1:]+polyline[:1]))<0:polyline.reverse()
    tris=tessellate_polygon([polyline])
    assert all((polyline[b]-polyline[a]).cross(polyline[c]-polyline[a]).z>=0 for a,b,c in tris)
    pts=[(p.x,y,p.y) for y in (4.515,4.5265) for p in polyline]
    n=len(polyline)
    fs=[tuple(q) for q in tris]+[tuple(i+n for i in reversed(q)) for q in tris]
    fs.extend((i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n))
    build(pts,fs,blue)
    for a,b,c,d in [(2,267,5,280),(7,267,9,280),(68,267,86,272),(145,276,148,278),
                    (271,271,289,274),(342,263,344,272),(390,263,392,275)]:
        rectangle(a,b,c,d,ivory)
    line(71,272,62,284,2.,ivory,.012)
    for a,b,cols,rows in ((116,278,6,1),(253,277,5,1),(301,267,5,4),(322,275,3,2),
                           (398,269,4,1),(416,265,2,3),(437,270,8,3),(470,269,3,3)):
        for j in range(cols):
            for k in range(rows):
                u=a+3.85*j
                v=b+k*3.18-.17*j
                rectangle(u,v,u+2.04,v+1.27,ivory)
    line(270,257,270,243,.61)
    line(295,260,321,263,.8)
    for x in (12,46,183,226,478,484):
        line(x,282,x,274,.75)
    ob=flush('为学转角 · 校园建筑剪影 · '+label)
    ob['位置依据']='用户指定各转角沿用。仅商院北梯试配原照片的双扇窗，位置推定。'
    ob['参考']='手描校门、塔楼、教学楼群和局部窗格。'
