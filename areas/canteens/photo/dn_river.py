"""Heyuan. The round entrance piers terminate at the exterior skin. Interior jambs are square."""
dn_group_r=next(c.name for c in bpy.data.collections if c.name.startswith("91 |"))
group(dn_group_r)


def dn_river_cut(m,x,y,z,w,d,h):
    if m.startswith("窗内") or m=="河苑 · 芝麻黑门套":return True
    if z>5.5 and (abs(y)<.24 and -9.1<x<.15 or abs(x)<.24 and -.15<y<9.1):
        if m.startswith("外窗") or m in (fr,metal,alu):return True
    if m in (yellow,foot):return True
    if m in ("河苑 · 蓝檐",metal) and w>9 and d>9 and h<.6:return True
    # Work in the plane of the diagonal door to spare the flanking displays.
    a=(x+y)/sqrt(2)
    b=(y-x-9)/sqrt(2)
    if abs(b)<.4 and abs(a)<2.55 and .52<z<3.61 and m in (steel,shadow,"厚德 · 中空玻璃"):
        return True
    return False


dn_cut("河苑 · 斜入口、转角柱、双侧通窗和门前台阶",DN_R,dn_river_cut,True)
for suffix in ["南面双拱雨篷","东面成组侧窗","西侧双拱入口"]:
    dn_cut("河苑 · "+suffix,DN_R,lambda m,x,y,z,w,d,h:
           m.startswith(("窗内","外窗")) or
           (x<-45.75 and 7.41<y<12.16 and .61<z<3.02 and h<3 and m!=stone) or
           (m==alu and 1.4<z<7.65 and (min(w,d)<.13 and max(w,d)> .035) and h<2.01) or
           (m==metal and min(w,d)<.22 and max(w,d)>3.8 and h<.1) or (m in (shadow,"厚德 · 中空玻璃",steel) and z<3.4 and
           (abs(x+35.2)<2.5 and y>-.38 or abs(y-9.779)<2.5 and x<-45.9)),True)
T=DN_R
# A notched plan. The second-floor corner projects above the ground-floor porch.
dn_outline=[(-45.92,.08),(-9,.08),(-.08,9),(-.08,39.52),(-43.42,39.52),(-43.42,32.52),(-45.92,32.52)]
poly(dn_outline,.04,.634,dn_grit)
# The fascia stops at the diagonal door plane. Carrying it across the inside
# of the lobby would leave a dark blue beam down the middle of the ceiling.
for zz,hh,mm9 in [(3.936,.054,metal),(3.99,.462,"河苑 · 蓝檐")]:
    poly([(-9.02,-.056),(.047,-.056),(.047,9.025)],zz,hh,mm9)
T=DN_DOOR
box(0,.056,3.922,12.67,.223,.442,dn_paint)
T=DN_R
dn_rect(-46,0,0,32.6,9.17,.26,roof)
dn_rect(-43.5,0,32.6,39.6,9.17,.26,roof)
# Outside the glazed porch, the curved yellow skins stop at the straight wall.
for base9,cy9 in [(DN_R@pose(-8.99,0),.07),(DN_R@pose(0,9.07,0,pi/2),.06)]:
    T=base9
    for r9,bot9,top9,mt9 in [(1.036,.072,1.455,foot),(1.011,1.455,9.17,yellow)]:
        angle9=asin((.142-cy9)/r9)
        poly([(r9*cos(t9),cy9+r9*sin(t9)) for t9 in np.linspace(pi-angle9,tau+angle9,30)],
             bot9,top9-bot9,mt9)
    cyl(0,cy9,9.17,1.011,.753,yellow,48)
    box(0,.194,.071,2.035,.106,9.102,dn_paint)
    for z9 in DN_RZ:
        box(0,.254,z9,2.037,.018,1.2 if z9<1 else .605,dn_top)
        for k9 in range(-3,4):
            box(k9*.3,.264,z9,.002,.002,1.2 if z9<1 else .605,dn_strip)
        for k9 in range(1,5 if z9<1 else 3):
            box(0,.264,z9+.30*k9,2.038,.002,.002,dn_strip)
T=DN_R
# North kitchen openings, including the lower service doors, share the same reveal depth.
dn_cut("河苑 · 北侧厨房窗",DN_R,lambda m,x,y,z,w,d,h:
       m.startswith(("窗内","外窗")) or m in (alu,metal) and h<2.02,True)
T=DN_R@pose(0,39.6,0,pi)
for lower9 in (True,False):
    last9=0 if lower9 else 13.25
    z9,sill9,head9,top9=(.05,1.51,3.439,4.963) if lower9 else (4.963,5.735,7.593,9.17)
    for j9 in range(0 if lower9 else 2,6):
        mid9=(j9+.5)*43/6
        door9=lower9 and j9%2==0
        width9=1.034 if door9 else (43/6-.75)*.687
        l9,r9=mid9-width9/2,mid9+width9/2
        dn_rect(last9,l9,0,.24,z9,top9-z9,yellow)
        if not door9:
            dn_rect(l9,r9,0,.24,z9,sill9-z9,yellow)
            band(mid9,.119,sill9,width9,head9-sill9,6,alu,dn_glass,.736,.061,.04)
            box(mid9,.123,sill9-.035,width9+.034,.27,.035,dn_top)
        dn_rect(l9,r9,0,.24,2.761 if door9 else head9,top9-(2.761 if door9 else head9),yellow)
        last9=r9
    dn_rect(last9,43.5,0,.24,z9,top9-z9,yellow)
T=DN_R
dn_rect(-13.25,0,39.36,39.6,4.963,.772,yellow)
dn_rect(-13.25,0,39.36,39.6,7.593,1.577,yellow)
for x1,x2 in ((-13.25,-12.88),(-6.92,-6.54),(-.58,0)):
    dn_rect(x1,x2,39.36,39.6,5.735,1.858,yellow)
    dn_rect(x1,x2,39.34,39.36,5.735,1.858,dn_paint)
for x9 in (-9.90,-3.56):
    T=DN_R@pose(x9,39.6,0,pi)
    band(0,.119,5.735,5.96,1.858,6,alu,dn_glass,.724,.061,.039)
    box(0,.145,5.699,5.998,.29,.036,dn_top)
T=DN_R
box(-6.73,39.34,5.129,13.02,.04,.571,dn_top)
box(-6.73,39.34,7.593,13.02,.04,1.12,dn_paint)
dn_rect(-43.5,-43.26,32.6,39.4,.05,9.12,yellow)
dn_rect(-46,-43.27,32.36,32.6,.05,9.12,yellow)
# The slab and the acoustic ceiling below it share the same two through-openings.
dn_holes=[(-13.37,-9.83,.32,6.26),(-6.26,-.32,9.83,13.37)]
def dn_lid(z,h,finish,openings):
    # Stop the slab and both ceilings inside the masonry. Coplanar vertical
    # edges used to show as grey bands over the twin arches in grazing views.
    xs=sorted({-45.92,-43.42,-.08}|{e for q in openings for e in q[:2]})
    for a,b in zip(xs,xs[1:]):
        first=.08
        for l,r,bot,top in openings:
            if a>=l and b<=r:
                dn_rect(a,b,first,bot,z,h,finish)
                first=top
        dn_rect(a,b,first,32.52 if b<=-43.42 else 39.52,z,h,finish)
dn_lid(4.891,.238,dn_grit,dn_holes)
dn_lid(4.245,.079,frost,dn_holes)
dn_lid(8.716,.075,frost,[])
# Close only the spandrels of the front corner, keeping the two long windows.
for T in [DN_R@pose(-9,0),DN_R@pose(0,0,0,pi/2)]:
    box(4.5,.012,4.436,9,.024,1.28,yellow)
    box(4.5,.119,4.436,9,.19,1.28,dn_paint)
    box(4.5,.012,8.439,9,.024,.744,yellow)
    box(4.5,.119,8.439,9,.19,.744,dn_paint)
    box(4.5,.224,5.129,9,.022,.587,dn_top)
    # Corner ribbons meet on the inside of the yellow arris. No projecting metal shelf.
    u9=4.433 if (DN_R.inverted()@T).translation.x<-1 else 4.567
    band(u9,.134,5.716,8.866,2.723,10,alu,dn_glass,.636,.061,.045)
    box(u9,.113,5.695,8.867,.218,.021,alu)
    box(u9,.233,8.439,8.88,.042,.277,dn_paint)
T=DN_DOOR
for k in (-1,1):
    box(k*4.37,.056,.594,3.932,.224,3.35,"河苑 · 芝麻黑门套")
    box(k*4.39,.183,.674,3.94,.028,3.2,dn_paint)
box(0,-.037,3.51,4.86,.04,.43,"河苑 · 芝麻黑门套")
# Dark glazed lobby doors with a clear fanlight and a recessed draft screen.
for side9 in (-1,1):
    box(side9*1.954,.014,.674,.922,.226,2.836,"河苑 · 芝麻黑门套")
    box(side9*1.505,.05,.674,.098,.176,2.84,steel)
    box(side9*1.677,1.004,.674,.235,1.724,3.573,dn_paint)
    box(side9*1.557,1.004,.674,.021,1.711,1.209,dn_top)
    box(side9*1.551,1.004,1.876,.024,1.716,.019,metal)
    for bot9,len9 in ((.674,1.224),(2.174,.757)):
        box(side9*1.055,.044,bot9,.796,.055,len9,"河苑 · 棕色门帘")
    for j9 in range(7):
        box(side9*(.73+j9*.111),.076,.679,.009,.018,2.228,seal)
    T=DN_DOOR@pose(side9*.648,.021,.674,-side9*1.418)
    band(-side9*.32,0,0,.64,2.256,1,steel,dn_glass,0,.056,.042)
    box(-side9*.539,.069,.706,.023,.027,.803,steel)
    T=DN_DOOR
    box(side9*1.055,.087,1.898,.776,.016,.276,dn_glass)
    box(side9*.784,.144,3.572,.352,.081,.148,dn_green)
    dn_label("安全出口",T@pose(side9*.784,.19,3.647,pi),.307,.069,lamp10)
band(0,.049,2.99,2.965,.52,2,steel,dn_glass,0,.084,.049)
box(0,.062,2.929,3.018,.211,.078,steel)
box(0,.097,3.51,3.2,.141,.672,dn_paint)
box(-2.59,1.837,.674,1.969,.143,3.567,dn_paint)
box(-2.59,1.914,.674,1.969,.022,1.21,dn_top)
box(-2.59,1.926,1.874,1.969,.018,.02,metal)
box(-1.966,1.919,2.133,.453,.018,.677,dn_red)
for idx,(xf,start,length,count,door) in enumerate([
    (DN_R@pose(-46,0),0,36,5,1),(DN_R@pose(0,0,0,pi/2),10.297,29,4,-1),
    (DN_R@pose(-46,32.6,0,-pi/2),0,32.6,5,3)]):
    T=xf
    pitch=length/count
    for j in range(count):
        a=start+pitch*(j+.5)
        for k,(z,sill,height,top) in enumerate([(.04,1.51,1.929,4.963),(4.963,5.735,1.858,9.18)]):
            clear=(pitch-.75)*(.687 if idx==2 else 1)
            exit9=k==0 and j==door
            if exit9:clear=4.74
            for side in (-1,1):
                box(a+side*(pitch+clear)/4,.012,z,(pitch-clear)/2,.024,top-z,yellow)
                box(a+side*(pitch+clear)/4,.129,z,(pitch-clear)/2,.210,top-z,dn_paint)
            for s9 in (-1,1):
                box(a+s9*(pitch+clear)/4,.24,DN_RZ[k],(pitch-clear)/2,.013,3.572,dn_paint)
            if exit9 and idx==2:continue
            if exit9:
                dn_open(a,-.127,.54,4.71,2.592,1.83)
                box(a,.012,3.132,clear,.024,top-3.132,yellow)
                box(a,.128,3.132,clear,.208,top-3.132,dn_paint)
                box(a,-.086,.538,clear,.634,.136,dn_stair)
                continue
            band(a,.118,sill,clear,height,8 if idx<2 else 6,alu,dn_glass,.736,.064,.043)
            box(a,.012,z,clear,.024,sill-z,yellow)
            box(a,.129,z,clear,.21,sill-z,dn_paint)
            if k==0:box(a,-.005,.055,pitch,.012,1.399,foot)
            box(a,.012,sill+height,clear,.024,top-sill-height,yellow)
            box(a,.129,sill+height,clear,.21,top-sill-height,dn_paint)
            box(a,.248,DN_RZ[k],pitch,.028,sill-DN_RZ[k],dn_top)
            box(a,.243,sill+height,pitch,.026,top-sill-height,dn_paint)
            box(a,.14,sill-.035,clear,.289,.035,dn_top)
            for u in np.arange(a-pitch/2+.3,a+pitch/2,.3):
                box(u,.263,DN_RZ[k],.002,.002,sill-DN_RZ[k],dn_strip)
            for h9 in np.arange(DN_RZ[k]+.3,sill,.3):
                box(a,.263,h9,pitch,.002,.0025,dn_strip)
    if idx<2:
        box(36.5 if not idx else 9.65,.073,.07,1.01 if not idx else 1.32,.146,9.12,yellow)
        box(36.5 if not idx else 9.65,.195,.07,1.01 if not idx else 1.32,.098,9.12,dn_paint)
    if idx==1:
        box(39.44,.11,.07,.32,.22,9.12,yellow)
        box(39.44,.228,.07,.32,.016,9.12,dn_paint)
dn_batch("河苑 · 真窗墙裙与双梯洞口",0,"入口及一楼全景、89 二层、90 侧面。顶板与两条梯井分别开洞。",DN_R)
for n9,xf9,rev in [("南",DN_R@pose(-11.6,.32),1),("东",DN_R@pose(-.32,11.6,0,pi/2),-1)]:
    dn_flights(xf9,*DN_RZ,rev)
    T=xf9
    # White tiled returns under the rising second flight and a recessed service door.
    u9=rev*.898
    box(u9,2.179,.674,1.743,.137,2.184,dn_paint)
    box(u9,2.252,.674,1.735,.023,1.201,dn_top)
    box(u9,2.281,.675,.976,.053,2.025,dark)
    box(u9,2.312,.694,.88,.02,1.95,"河苑 · 棕色门帘")
    box(u9+.342,2.342,1.59,.117,.038,.025,steel)
    box(rev*1.735,1.205,.674,.079,2.334,1.971,dn_top)
    for side in (-1,1):
        box(side*1.776,3.14,4.17,.041,6.25,.959,dn_paint)
    box(0,.023,4.17,3.56,.044,.957,dn_paint)
    box(0,5.949,4.17,3.54,.029,.959,dn_paint)
    dn_batch("河苑 · "+n9+"侧折返梯与不锈钢竖栏",.003,"一楼原片可见两跑梯下部，转向与高差按外窗及外梯平台推定。")
T=DN_R
