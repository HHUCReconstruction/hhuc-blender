"""The 2018 refit supplies details missing from the later panoramas, never tenant names."""
dn_orange="海苑 · 橙棕软包"
dn_olive="河苑 · 橄榄绿卡座"
dn_ruby="河苑 · 红橙曲背"
dn_oak="英才内装 · 咖啡屋清漆浅木桌面"
for name9,c9,r9 in [(dn_orange,"c97748",.49),(dn_olive,"818447",.54),(dn_ruby,"c64733",.37)]:
    mat(name9,c9,r9)


def dn_chair(xf,finish):
    """Curved upholstered back, back posts and splayed legs. The sitter faces -Y."""
    global T
    T=xf
    for sx in (-1,1):
        for sy in (-1,1):
            rod((sx*.208,sy*.215,.009),(sx*.176,sy*.159,.444),.014,seal,10,.019)
            cyl(sx*.208,sy*.215,0,.017,.013,seal,10)
        rod((sx*.175,.159,.388),(sx*.234,.147,.765),.015,seal)
        box(sx*.174,0,.39,.024,.336,.032,steel0)
    # Rounded seat with a narrow piping line.
    for z,r,h in [(.412,.228,.051),(.463,.219,.009)]:
        poly([(r*cos(t),r*.919*sin(t)) for t in np.linspace(0,tau,28,endpoint=False)],z,h,finish)
    p=[(r*sin(t),r*cos(t)-.041) for r,k in ((.285,1),(.244,-1))
       for t in np.linspace(-k*1.206,k*1.206,21)]
    poly(p,.636,.166,finish)


def dn_cafe(xf,curved):
    global T
    T=xf
    if curved:
        box(0,0,.719,.732,1.179,.037,rwood)
        box(0,0,.004,.487,.762,.027,steel0)
        box(0,0,.031,.117,.191,.682,steel0)
        box(0,0,.675,.435,.826,.044,steel0)
        for side in (-1,1):
            for i in (-1,1):
                dn_chair(xf@pose(side*.613,i*.302,0,-side*pi/2),dn_orange)
    else:
        cyl(0,0,.721,.483,.029,dn_oak,48)
        for i in range(4):
            t=i*pi/2+.21
            T=xf
            rod((.366*sin(t),.366*cos(t),0),(.163*sin(t),.163*cos(t),.722),.013,steel0)
            dn_chair(xf@pose(.749*sin(t),.749*cos(t),0,-t),seal)


def dn_sofa(xf):
    global T
    T=xf
    box(0,0,.712,1.244,.745,.039,dn_oak)
    for side in (-1,1):
        for j in (-1,1):
            box(side*.514,j*.285,0,.042,.042,.715,steel0)
        box(side*.514,0,.674,.042,.609,.041,steel0)
        box(0,side*.285,.674,1.068,.042,.041,steel0)
        box(0,side*.907,0,1.405,.05,1.108,wood)
        box(0,side*.656,.018,1.393,.481,.364,wood)
        box(0,side*.637,.381,1.365,.469,.082,dn_olive)
        dn_profile(0,0,0,1.37,[(side*y,h) for y,h in
                   [(.705,.46),(.876,.46),(.876,1.073),(.789,1.073),(.755,1.05)]],dn_olive)


def dn_wire_lamp(xf):
    global T
    T=xf
    cyl(0,0,3.029,.008,1.047,steel0,8)
    cyl(0,0,3.022,.048,.078,steel0,12)
    for j in range(5):
        a,b=[-.5*pi+k*pi/5 for k in (j,j+1)]
        rod((0,0,2.906+.139*sin(a)),(0,0,2.906+.139*sin(b)),
            .112*cos(a)+.006,lamp10,14,.112*cos(b)+.006)
    for k in range(10):
        path=[(.192*sin(t)*cos(k*pi/5+.56*t),.192*sin(t)*sin(k*pi/5+.56*t),
               2.906+.192*cos(t)) for t in np.linspace(.198,2.937,8)]
        for p,q in zip(path,path[1:]):rod(p,q,.005,steel0,5)
    for h,r in ((2.724,.046),(2.906,.192),(3.088,.046)):
        pts=[(r*cos(t),r*sin(t),h) for t in np.linspace(0,tau,17)]
        for p,q in zip(pts,pts[1:]):rod(p,q,.005,steel0,5)


group(dn_group_r)
T=DN_R@pose(0,0,DN_RZ[1])
box(-8.145,22.57,0,10.2,.152,3.587,dn_paint)
box(-8.145,22.483,0,10.2,.022,.79,dn_top)
dn_print(T,-8.145,22.487,.801,9.687,2.721,"murals",0)
box(-8.145,21.493,3.534,9.74,.039,.049,steel0)
for x9 in (-11.58,-9.29,-7,-4.71):
    cyl(x9,21.493,3.051,.008,.503,steel0,7)
    rod((x9,21.493,3.147),(x9,21.493,2.967),.057,seal,18,.125)
    cyl(x9,21.493,2.962,.111,.008,lamp10,18)
# Rails and individual wire loops on a mobile umbrella rack alongside the south stair.
T=DN_R@pose(-9.335,2.28,DN_RZ[1],pi/2)
for i in (-1,1):
    for j in (-1,1):
        cyl(i*.689,j*.163,.031,.014,1.176,steel,9)
        rod((i*.689-.019,j*.163,.046),(i*.689+.019,j*.163,.046),.046,seal)
    rod((i*.689,-.163,1.204),(i*.689,.163,1.204),.016,steel)
for h9 in (.11,.441,.769,1.094):
    box(0,0,h9,1.395,.34,.022,steel)
    for j in range(1,12):
        box(-.696+j*.116,0,h9+.02,.006,.322,.067,steel)
dn_batch("河苑 · 二楼称菜区鱼浪墙和雨具架",.002,
         "2018 年校区新闻中心图 2、6。画墙在卡座前，东翼隔断和伞架的精确位置为推定。")
for x9 in (-11.758,-9.864,-7.025,-5.085,-2.205):
    for y9 in (16.78,18.974,21.131):
        if x9>-3 and y9>21:continue
        dn_set(DN_R@pose(x9,y9,DN_RZ[1]),"yellow")
ids[:]=[dn_ruby if m==dn_gold else steel0 if m==dn_join else m for m in ids]
dn_batch("河苑 · 二楼称菜区红椅",.003,"全景 89 和 2018 图 6，桌排数量推定。")
# The small dining room has a separate polished finish and a plaster tray ceiling.
T=DN_R
dn_rect(-13.25,-.242,22.646,39.322,5.129,.009,dn_tile)
dn_batch("河苑 · 卡座区浅色抛光地砖",0,"改造图 7、8，抛光浅暖砖。",DN_R)
z9=5.138
for x9 in (-12.157,-9.823,-3.702,-1.452):
    for y9 in (25.885,28.145,30.405,32.665,34.925,37.185):
        if x9 in (-9.823,-3.702) and y9==34.925:continue
        dn_sofa(DN_R@pose(x9,y9,z9))
for x9 in (-7.682,-5.516):
    for y9 in (26.637,29.056,31.475):
        dn_cafe(DN_R@pose(x9,y9,z9),False)
for x9,y9 in ((-7.416,34.472),(-5.303,35.349),(-3.094,34.805),(-7.511,36.847),(-5.307,37.778)):
    dn_cafe(DN_R@pose(x9,y9,z9),False)
T=DN_R@pose(-13.198,32.95,z9,pi/2)
dn_screen(0,0,2.04,1.493)
T=DN_R@pose(0,0,z9)
for x9 in (-.306,-7.301):
    for y9 in (22.656,30.684):
        a9,b9=x9-5.891,x9
        c9,d9=y9,y9+8.028
        # Four vertical returns and two separate plaster levels retain a real shadow gap.
        for side9 in (-1,1):
            box((a9+b9)/2+side9*2.689,(c9+d9)/2,3.328,.514,8.028,.243,dn_paint)
            box((a9+b9)/2,(c9+d9)/2+side9*3.737,3.328,4.861,.554,.243,dn_paint)
            box((a9+b9)/2+side9*2.429,(c9+d9)/2,3.372,.014,6.923,.075,dn_strip)
            box((a9+b9)/2,(c9+d9)/2+side9*3.457,3.372,4.826,.014,.075,dn_strip)
            for yy9 in np.linspace(c9+.747,d9-.747,5):
                xx9=(a9+b9)/2+side9*2.695
                cyl(xx9,yy9,3.321,.072,.013,alu,20)
                cyl(xx9,yy9,3.318,.048,.007,lamp10,20)
        box((a9+b9)/2,(c9+d9)/2,3.476,4.878,6.937,.086,dn_paint)
        dn_ac((a9+b9)/2,(c9+d9)/2,3.473)
        for i9 in (-1,1):
            for j9 in (-1,1):
                xx9=(a9+b9)/2+1.401*i9
                yy9=(c9+d9)/2+2.275*j9
                box(xx9,yy9,3.457,.561,.561,.028,alu)
                box(xx9,yy9,3.451,.532,.532,.009,lamp10)
box(-6.749,30.682,3.328,1.112,16.057,.236,dn_paint)
box(-6.732,38.987,3.328,13.009,.554,.24,dn_paint)
for yy9 in (29.924,37.175):
    box(-.267,yy9,0,.041,.771,3.579,dn_paint)
dn_batch("河苑 · 彩绘墙后木壳卡座和圆桌",.003,
         "2018 图 7、8。双向高窗、白色回形吊顶、木壳绿软包、圆桌黑椅。开间和数量推定。")

group(next(c.name for c in bpy.data.collections if c.name.startswith("93 |")))
z9=DN_SZ[1]
for angle9 in DN_CAFE_ANGLES:
    a9=radians(angle9)
    dn_cafe(DN_S@pose(18.06*sin(a9),5.63-18.06*cos(a9),z9,a9),True)
T=DN_S@pose(0,0,z9)
for a9 in map(radians,DN_ARC_ANGLES):
    x9,y9=18.727*sin(a9),5.63-18.727*cos(a9)
    cyl(x9,y9,0,.357,4.094,dn_top,32)
    cyl(x9,y9,0,.371,.115,steel,32)
    for ht9 in (1.084,2.168,3.252):cyl(x9,y9,ht9,.359,.009,seal,32)
for angle9 in DN_SHADE_ANGLES:
    # Two pairs of dark shades between the round piers, pulled off the table footprints.
    a9=radians(angle9)
    T=DN_S@pose(18.096*sin(a9),5.63-18.096*cos(a9),0,a9)
    cyl(0,0,z9,.024,1.503,steel0)
    rod((0,0,z9+1.478),(0,.256,z9+1.637),.011,steel0)
    cyl(0,0,z9,.243,.038,dark)
    T=T@pose(0,0,z9+1.497)@Matrix.Rotation(-1.07,4,'X')
    cyl(0,0,-.11,.017,.451,steel0)
    for j in range(8):
        a9,b9=j*pi/4,(j+1)*pi/4
        p9=[(.497*cos(t),.497*sin(t),0) for t in (a9,b9)]
        build([(0,0,.301),*p9],[(0,1,2),(2,1,0)],seal)
        rod((0,0,.292),p9[0],.006,steel,6)
dn_batch("海苑 · 二楼弧窗橙椅和单柱方桌",.0035,
         "全景 09、2018 图 15、16。沿弧窗，桌数、伞位和圆柱间距为推定。")
def dn_arc_point(a,z):
    return (19.32*sin(a),5.63-19.32*cos(a),z)
T=DN_S@pose(0,0,z9)
angles9=np.linspace(-radians(62),radians(62),33)
for a9,b9 in zip(angles9,angles9[1:]):
    cyl(*dn_arc_point(a9,0),.019,1.077,steel,9)
    for ht9 in (.291,.544,.804,1.077):
        rod(dn_arc_point(a9,ht9),dn_arc_point(b9,ht9),.025 if ht9>1 else .013,steel,9)
cyl(*dn_arc_point(angles9[-1],0),.019,1.077,steel,9)
# The transom interrupts the glass above the line of handrails in the two panoramas.
for a9,b9 in zip(angles9,angles9[1:]):
    rod(dn_arc_point(a9,2.824),dn_arc_point(b9,2.824),.039,alu,8)
for a9 in np.linspace(-radians(58),radians(58),18):
    if -.692<a9<-.478:continue
    dn_wire_lamp(DN_S@pose(18.238*sin(a9),5.63-18.238*cos(a9),z9,a9))
dn_batch("海苑 · 弧窗横栏与黑笼吊灯",0,"全景 09 和 2018 年图 15、16。")
# White wall parallel to the lower flight. Preserve the threshold and tall south window.
T=DN_S@pose(-29.916,-6.285,0,pi/2)
box(0,.057,.596,6.978,.113,4.118,dn_paint)
dn_print(T,0,-.005,1.908,6.826,2.752,"murals",1)
dn_batch("海苑 · 一至二楼楼梯彩绘",0,"2018 年图 18 只确认一至二楼，西梯侧墙位置为推定。")
