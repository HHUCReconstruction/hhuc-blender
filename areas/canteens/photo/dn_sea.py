"""Haiyuan. The two stairs are reached from separate portals outside the curved dining hall."""
group(next(c.name for c in bpy.data.collections if c.name.startswith("92 |")))
T=DN_S
def dn_arc_cut(m,x,y,z,w,d,h):
    if m==ash and abs(x)>18 and d>9:return True
    if abs(x)<3.4 and y<-13.31:
        if m in (shadow,"厚德 · 中空玻璃") or (m in (metal,steel0) and z<3.84):return True
        if m==em and z<3.46:return True
        if m in (slate,steel0) and h>11:return True
    return False


dn_cut("海苑 · 二十八跨弧幕、环形台阶、拉杆和雨篷",DN_S,dn_arc_cut)
def dn_tower_cut(m,x,y,z,w,d,h):
    if -27.33<x<-22.45 and y<-10.28 and (z<.615 or 3.72<z<4.02):return True
    if m==tea and h>14 and y<4:return True
    if x<-23 and y<-10.13 and z<3.65 and m in (shadow,"厚德 · 中空玻璃",steel):return True
    if x>17 and x<22.56 and -4.99<y<-4.56:return True
    if -29.17<x<-26.99 and -10.35<y<-10.13 and (m.startswith("外窗") or m==alu):return True
    if m.startswith("窗内") and (x>17 and y<0 or x<-23 and y<-6):return True
    return False


dn_cut("海苑 · 塔楼、陶板格栅、开孔立面与屋面机组",DN_S,dn_tower_cut)
dn_open(0,-14.602,.596,5.882,2.658,2.181)
for k9 in (-1,1):
    a=k9*3.223
    box(k9*3.066,-14.594,.579,.219,.186,2.731,alu)
    box(k9*3.193,-14.256,.581,.11,.775,2.812,steel0)
    box(k9*2.61,-14.463,3.23,.04,.339,1.443,steel0)
    box(k9*2.45,-14.823,3.991,.043,.227,.406,steel0)
box(0,-14.412,3.406,6.496,.016,.64,em)
# The green operator sign is a separate line above the red campaign banner.
for j,ch in enumerate("扬子餐厅"):
    a=(j-1.5)*1.166+.46
    dn_label(ch,T@pose(a,-14.786,4.478),.685,.653,dn_top,.063)
    dn_label(ch,T@pose(a,-14.827,4.478),.638,.605,dn_green,.027)
rod((-2.534,-14.744,4.487),(-2.534,-14.798,4.487),.337,dn_top,48)
rod((-2.534,-14.798,4.487),(-2.534,-14.824,4.487),.311,dn_green,48)
build([(-2.754,-14.838,4.709),(-2.608,-14.838,4.255),(-2.36,-14.838,4.47),
       (-2.048,-14.838,4.391),(-2.03,-14.838,4.52),(-2.56,-14.838,4.719)],[(0,1,2,3,4,5)],"旗帜")
for a9 in np.linspace(-radians(54),radians(54),8):
    a,b=18.94*sin(a9),5.63-18.94*cos(a9)
    if abs(a)<3.45:continue
    cyl(a,b,.596,.343,4.111,dn_top,28)
    cyl(a,b,.596,.357,.164,steel,28)
dn_batch("海苑 · 扬子餐厅绿字与弧幕入口",.002,"出口全景 08，绿色字和横幅分层安装。圆形红绿标识的轮廓按图近似。")
T=DN_S
# The west wing is recessed outside the arc. The entry on the east has a glazed return above.
dn_rect(-30.971,-18.175,-5.47,6.12,13.719,8.116,tea)
dn_rect(-30.961,-23.136,-10.14,-4.63,13.72,10.268,tea)
dn_rect(18.04,26.92,-4.56,6.07,13.72,.71,tea)
dn_rect(-30.96,-30.719,-10.14,6.10,.071,13.649,tea)
dn_rect(-30.96,-29.041,-10.14,-9.905,.073,13.646,tea)
dn_rect(-27.112,-26.568,-10.14,-9.905,.073,13.646,tea)
dn_rect(-23.19,-23.136,-10.14,-5.315,.073,13.646,tea)
dn_rect(-26.61,-23.14,-10.14,-9.905,3.49,10.234,tea)
dn_rect(-29.042,-27.112,-10.14,-9.905,13.59,.13,tea)
plane(-28.077,-10.049,.596,1.925,13.123,em)
plane(-28.077,-10.049,13.719,1.925,9.122,"外窗3")
for x9 in (-29.018,-27.135):box(x9,-10.063,.596,.046,.062,22.245,alu)
for z9 in np.arange(.736,22.82,1.471):box(-28.077,-10.064,z9,1.932,.061,.044,alu)
dn_rect(-29.042,-27.112,-10.14,-10.089,22.841,1.151,tea)
dn_rect(-23.17,-18.17,-5.47,-5.24,.076,13.65,tea)
# Separate concession above the west stair. The timber-coloured header sits below the glass canopy.
T=DN_S@pose(-24.87,-10.14,.596)
box(0,.018,2.296,3.51,.238,.599,tea)
box(0,-.023,2.22,3.44,.192,.141,steel)
for side9 in (-1,1):
    box(side9*1.661,.026,0,.117,.189,2.335,steel)
    box(side9*1.587,.064,0,.04,.102,2.212,dark)
    # Stacked glazed leaves sit against the jambs, clear of the walking line.
    for k9 in range(2):
        T=DN_S@pose(-24.87+side9*(1.559-.086*k9),-10.07,.596,-side9*1.545)
        band(-side9*.391,0,0,.782,2.202,1,steel,dn_glass,0,.051,.039)
        box(-side9*.391,0,.003,.773,.061,.131,steel)
        cyl(-side9*.696,-.079,.564,.015,.88,steel,10)
        for h9 in (.641,1.374):box(-side9*.696,-.04,h9,.024,.093,.022,steel)
T=DN_S@pose(-24.87,-10.14,.596)
for k9 in (-1,1):
    box(k9*1.984,.103,0,.542,.21,3.832,tea)
box(.001,-.066,2.491,4.409,.114,.982,"海苑 · 门头包边")
dn_print(T,.001,-.127,2.513,4.369,.939,"identity",0)
for i9 in (-1,1):
    box(i9*2.19,-.083,2.491,.025,.118,.979,metal)
    box(0,-.089,2.968+i9*.484,4.412,.096,.02,metal)
box(-1.949,-.032,1.492,.478,.046,.252,"食堂 · 桌贴蓝")
plane(1.951,-.037,1.267,.507,.69,"展板印刷 · notice")
for j9 in range(2):
    u=-3.854+j9*1.059
    for k9 in (-1,1):
        rod((u+k9*.479,-.973,0),(u+k9*.479,-.597,1.357),.016,steel)
        rod((u+k9*.479,-.222,0),(u+k9*.479,-.597,1.357),.016,steel)
    T=DN_S@pose(-24.87+u,-11.052,.824)@Matrix.Rotation(-.268,4,'X')
    box(0,.018,0,.986,.042,1.09,metal)
    plane(0,-.009,.022,.941,1.042,"展板印刷 · "+("board" if j9 else "notice"))
T=DN_S
for x9 in np.linspace(-27.91,-19.28,8):
    rod((x9,-10.11,4.389),(x9,-12.692,4.249),.054,metal,4)
    rod((x9,-10.131,4.09),(x9,-12.533,4.208),.034,metal,4)
for x9 in (-22.979,-20.513,-19.28):
    rod((x9,-5.351,4.692),(x9,-10.12,4.385),.077,metal,4)
    rod((x9,-5.375,6.762),(x9,-12.617,4.343),.026,steel)
for j9 in range(7):
    x9=-27.91+1.233*j9
    build([(x9+dx,y,z) for dx,y,z in ((0,-12.717,4.314),(1.232,-12.717,4.314),
           (1.232,-10.113,4.456),(0,-10.113,4.456))],[(0,1,2,3)],dn_glass)
box(-23.596,-12.719,4.234,8.739,.074,.114,alu)
# Each horizontal step meets the corresponding ring at its actual radius.
for j9 in range(3):
    r9=24.167-j9*.367
    y9=-12.754+j9*.365
    lo9=acos((5.63-y9)/r9)
    hi9=acos((5.63+5.49)/r9)
    arc9=[(-r9*sin(t),5.63-r9*cos(t)) for t in np.linspace(lo9,hi9,22)]
    poly([(-30.956,y9),*arc9,(-23.152,-5.49),(-23.152,-10.126),(-30.956,-10.126)],
         .107+.16*j9,.16 if j9<2 else .169,stone)
dn_rect(26.679,26.923,-4.56,6.06,.074,13.65,tea)
dn_rect(22.528,26.923,-4.56,-4.31,.074,13.649,tea)
dn_rect(22.46,22.652,-4.554,-3.434,.074,13.649,tea)
for h9 in (.91,5.16,9.51):
    band(22.995,-4.583,h9,.47,3.149,1,alu,em,.53,.05,.026)
    plane(22.995,-4.577,h9,.472,3.15,slate)
dn_rect(22.46,22.652,-.705,5.966,.074,4.763,tea)
dn_rect(22.46,22.652,-3.44,-.69,3.577,1.33,tea)
# Outdoor steps continue under the screen to the right-hand stair entrance.
for j in range(3):
    dn_rect(18.08,22.59,-5.75+j*.354,-4.49,.107+j*.16,.16,stone)
dn_rect(18.047,22.594,-4.56,.199,.082,.514,stone)
T=DN_S@pose(22.49,-2.071,0,-pi/2)
dn_open(0,0,.596,2.719,2.969,1.773)
T=DN_S@pose(18.142,-1.306,0,pi/2)
dn_open(0,0,.596,3.242,2.988,1.926)
box(0,.022,3.583,3.228,.044,1.122,em)
T=DN_S
band(20.329,.218,.598,4.37,4.112,4,jade,em,.6,.083,.048)
band(20.358,-4.646,4.862,4.43,8.906,4,jade,em,0,.095,.045)
for h9 in np.arange(4.914,13.71,1.266):
    box(20.348,-4.694,h9,4.443,.071,.044,jade)
for k9 in (-1,1):
    box(18.155*k9,4.215,.588,.236,3.581,13.127,dn_paint)
    box(18.155*k9,1.352,.596,.219,2.139,4.112,dn_paint)
    box(18.155*k9,.093,3.632,.228,4.64,.996,dn_paint)
    for z9 in DN_SZ[1:]:
        box(k9*18.16,.102,z9+3.112,.235,4.653,.997,dn_paint)
        box(k9*18.16,-2.733,z9,.235,1.083,4.112,dn_paint)
for z9 in DN_SZ:
    # Vestibule floor plates, cut around the stair openings on both upper levels.
    if z9==DN_SZ[0]:
        dn_rect(-30.958,-23.141,-10.129,-5.467,.08,.516,dn_tile)
        dn_rect(-30.95,-18.31,-5.467,5.91,.08,.516,dn_tile)
        dn_rect(22.514,26.899,-4.554,5.91,.08,.516,dn_tile)
        dn_rect(18.31,22.514,.19,5.91,.08,.516,dn_tile)
    else:
        for a,b,c,d9 in [(-30.95,-29.85,-10.14,-3.88),(-29.85,-26.31,-10.14,-9.82),
                          (-26.31,-23.137,-10.14,-3.88),(-23.137,-18.31,-5.47,-3.88),
                          (-30.95,-18.31,-3.88,5.91),(18.31,26.904,-4.557,-1.07),
                          (18.31,22.88,-1.07,5.91),(26.42,26.904,-1.07,5.91),
                          (22.88,26.42,4.87,5.91)]:
            dn_rect(a,b,c,d9,z9-.262,.262,dn_tile)
    for side in (-1,1):
        box(18.191*side,-.45,z9-.264,.41,4.688,.264,dn_tile)
    if z9>1:
        box(18.196,-3.294,z9-.266,.38,2.548,.266,dn_tile)
    box(-18.17,-4.151,z9,.244,2.619,4.127,tea)
    box(-18.17,-2.518,z9,.244,.728,4.127,tea)
    if z9==DN_SZ[0]:
        dn_rect(-18.28,-18.024,-2.28,.42,z9,3.61,tea)
    for k9 in (-1,1):
        dn_light(f"{'东' if k9==1 else '西'}梯厅 {z9:.1f}",DN_S,24.57 if k9==1 else -25.04,
                 -2.464,z9+3.823,228,353,3.64)
dn_batch("海苑 · 东侧架空廊与西门竖窗",.002,"东、西两端的室外入口由校友在全景 08、11 上指出。",DN_S)
for side9,xf9 in [("西",DN_S@pose(-28.08,-9.82)),("东",DN_S@pose(24.65,4.87,0,pi))]:
    for i9 in (0,1):
        dn_flights(xf9,DN_SZ[i9],DN_SZ[i9+1],terminal=i9==1)
        dn_light(f"{side9}梯中间平台 {i9+1}",xf9,0,.957,DN_SZ[i9]+5.77,95,173,1.83)
    dn_batch("海苑 · "+side9+"梯一至三楼",.0025,"入口由校友确认。梯跑朝向、级数和中间休息平台按层高与长窗推定。")
