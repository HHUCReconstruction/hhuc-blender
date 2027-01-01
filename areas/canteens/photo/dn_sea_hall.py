group(next(c.name for c in bpy.data.collections if c.name.startswith("93 |")))


def dn_legacy(m,x,y,z,w,d,h):
    # Retain the original photographed menu bands, steel counters, ceiling and fan assemblies.
    local=z-z9
    if m.startswith('实拍 · menu'):return True
    # Panorama 09 shows round supports in the window row. Do not retain a second
    # set of square piers immediately in front of the new cylindrical columns.
    if level==1 and abs(y+11.083)<.04 and .57<w<.65 and .57<d<.65:return True
    if y<1.18 and local<1.051 and h<1.23:return True
    if abs(x)<.39 and y<2.44 and h>3.6:return True
    if abs(x)<.39 and y<2.44 and local<.43:return True
    if abs(x)<.7 and y>1.2 and y<2.61 and local<3.32:return True
    if y<-.8 and hypot(x,y-5.63)>19.71:return True
    # Multi-arm pendants must not share a centre line with a column.
    if local>2.9 and h<1 and max(w,d)<1.55 and any(
            hypot(x-a,y-b)<.83 for a,b in dn_pillars) and m in (dark,metal) and level==1:return True
    return False


for level,z9 in enumerate(DN_SZ):
    dn_pillars=[(a,b) for a in (-14.941,-9.97,-4.982,4.982,9.97,14.94)
                for b in (1.99,-6.912,-11.083) if hypot(a,b-5.63)<19.11 and not (level==1 and b<-10)]
    dn_cut(f"海苑 · {level+1} 层餐区、档口与吊顶",DN_S,dn_legacy)
    T=DN_S
    # New wearing surface sits 8 mm above the old structural floor. The continuous dark
    # strip marks the counter queue. Both strips stop short of the glazing.
    dn_edge=[(19.792*sin(a),5.63-19.792*cos(a)) for a in np.linspace(-radians(66),radians(66),29)]
    poly([(-18.22,5.926)]+dn_edge+[(18.22,5.926)],z9-.0074,.0074,dn_tile)
    for b,width in [(.989,35.984),(-7.905,28.253)]:
        box(0,b,z9+.0005,width,.112,.002,slate)
    for a in (-12.41,-2.474,2.474,12.41):
        low=5.63-sqrt(19.585**2-a*a)
        box(a,(low+.904)/2,z9+.001,.084,.904-low,.002,slate)
    for a in (-12.45,-7.46,-2.47,2.47,7.46,12.45):
        dn_ac(a,-4.824,z9+4.092)
    for a,b in dn_pillars:
        if b<0 and level==0:
            plane(a,b-.313,z9+1.189,.406,.711,"实拍 · notice")
        for ht in (.77,1.51,2.25,2.99,3.73):
            box(a,b,z9+ht,.599,.609,.003,dn_strip)
    if level==1:
        for a in np.arange(-11.94,12.1,.391):
            h=z9+3.669+.074*cos(a*1.25)
            box(a,-6.23,h,.187,.005,.133,"旗帜")
            rod((a,-6.23,h+.132),(a+.391,-6.23,z9+3.801+.074*cos((a+.391)*1.25)),.004,steel0,5)
    if level==0:
        for a in (-14.941,-9.97,-4.982,0,4.982,9.97,14.941):
            low=5.63-sqrt(19.86**2-a*a)+.624
            for b in np.arange(low+.4,3.811,2.216):
                cyl(a,b,z9+3.865,.046,.026,lamp10,12)
    dn_batch("海苑 · "+str(level+1)+"楼抛光砖、嵌机和柱缝",0,"地坪、嵌机和瓷砖柱面参照 09、12 及旧三楼全景。",DN_S)
    dn_counters(level,z9)
    # End bays remain open at the upper landings.
    # Diffuse practical light at the curved glazing and the serving line.
    for i9,(xx,yy) in enumerate([(-13.5,-3.74),(-7.55,-8.41),(0,-10.72),(7.55,-8.41),(13.5,-3.74),
                                 (-11.18,2.71),(0,2.71),(11.18,2.71)]):
        dn_light(f"海苑{level+1}层 {i9:02d}",DN_S,xx,yy,z9+3.784,
                 253 if i9<5 else 172,318 if i9<5 else 236,4.14 if i9<5 else 3.1)
    seats9=[]
    for a in (-16.14,-13.67,-11.22,-8.74,-6.24,-3.75,-1.415,1.415,3.75,6.24,8.74,11.22,13.67,16.14):
        for b in (-1.456,-4.15,-6.847,-9.538,-12.23):
            if hypot(abs(a)+.912,b-1.103-5.63)>19.19:continue
            if (abs(a)<2 and b<-8) or (abs(a)>15 and b>-3):continue
            if any(abs(a-x)<1.107 and abs(b-y)<1.428 for x,y in dn_pillars):continue
            if level==1 and hypot(a,b-5.63)>15.56:continue
            seats9.append((a,b,z9,0))
    dn_seats(DN_S,seats9,("mint","round","wood")[level],
             "海苑 · "+("一层三弯管绿椅桌","二层四圆凳连桌","三层玻璃面木桌和软垫椅")[level])
