"""Inferred ground-floor hall behind the double doors at the end of the west passage."""
component("survey_detail")
group("85 | 体育馆 · 门厅、双跑大台阶和广场")
GH = W @ pose(-183.05,9.8,0,pi) @ pose(9.14,16.39,.504)
GH_REF = "2020 级新秀风采大赛初赛，推文 KKDTeitdU5-xF_4Q-GVF5A。校友确认在一楼；西廊位置、房间尺寸及非画面区陈设均为推定。"
GH_DARK = "多功能厅 · 黑色烤漆"
GH_RIM = "多功能厅 · 地面深咖花岗石"
GH_MAT = "多功能厅 · 象牙白抛光砖"
GH_FOAM = "多功能厅 · 暖砂吸声面"
GH_BRASS = "多功能厅 · 香槟金护柱"
GH_SKIRT = "多功能厅 · 拉丝舞台围边"
GH_GRILL = "多功能厅 · 黑格栅"
GH_CHROME = "多功能厅 · 电镀椅管"
GH_SLAT = "多功能厅 · 蜜色竖木条"
GH_METAL = "多功能厅 · 灯架铝管"
GH_TILE = "多功能厅 · 镜球切片"
GH_SEAT = "多功能厅 · 绛红椅面"
GH_INK = "多功能厅 · 炭黑幕边"
GH_CURTAIN = "多功能厅 · 哑白投影幕"
GH_SLIP = "多功能厅 · 浅灰砖缝"
GH_RED = "多功能厅 · 石榴红高桌"
GH_BLUE = "多功能厅 · 靛蓝高桌"
GH_COPPER = "多功能厅 · 铜色包脚"
GH_WOOD = "门厅 · 胡桃木"
GH_WHITE = "窗内 · 灰白粉刷"
GH_PORT = "文体馆内 · 深栗色窄门套"
GH_NIGHT = "文体馆内 · 门扇暗玻璃"
# Material coordinates follow real metres. Use a wide colour variation only
# on the metal grain. Smooth glazed surfaces vary mostly in reflected light.
def gh_surface(name,lo,hi,rough,metal,scale,detail,depth,variation,coat=0.):
    p=mat(name,lo,rough,metal)
    xyz=node("TexCoord",-1520,50).outputs["Object"]
    vec=node("VectorMath",-1300,90)
    vec.operation="MULTIPLY"
    vec.inputs[1].default_value=scale
    link(xyz,vec.inputs[0])
    streak=noise(vec.outputs[0],1,-980,295,3)
    pore=noise(xyz,detail,-980,-300,2)
    wash=noise(xyz,1.88,-990,-22,4)
    link(ramp(streak,lo,hi,-590,345,.25,.75),p.inputs["Base Color"])
    # Low-contrast wiping marks, with much finer irregularities in the polish.
    mix=node("MixRGB",-625,-90)
    mix.inputs[0].default_value=.29
    link(wash,mix.inputs[1])
    link(pore,mix.inputs[2])
    remap=node("MapRange",-345,48)
    for key,value in (("From Min",.27),("From Max",.73),("To Min",rough-variation),
                      ("To Max",rough+variation)):
        remap.inputs[key].default_value=value
    link(mix.outputs[0],remap.inputs[0])
    link(remap.outputs[0],p.inputs["Roughness"])
    bump(p,pore,depth,.29)
    if coat:
        p.inputs["Coat Weight"].default_value=coat
        p.inputs["Coat Roughness"].default_value=rough*.74
    if metal>.5:
        anis=p.inputs.get("Anisotropic IOR Level") or p.inputs.get("Anisotropic")
        if anis is not None:
            anis.default_value=.31
    return p


for name,tone,r,m in (
        (GH_DARK,'232326',.5,.31),(GH_SLIP,'696964',.78,0),
        (GH_GRILL,'18191d',.67,.12),(GH_CHROME,'d1d4d8',.155,.966),
        (GH_METAL,'b6b8bc',.286,.81),(GH_TILE,'d8dde4',.074,.987),
        (GH_INK,'16171a',.71,0),(GH_CURTAIN,'d9d9cc',.86,0),
        (GH_COPPER,'835640',.36,.57)):
    mat(name,tone,r,m)
gh_surface(GH_MAT,'c6c5ba','d6d5cb',.165,.012,(1.47,1.74,2),458,.000016,.099,.14)
gh_surface(GH_RIM,'161619','322d2d',.166,.04,(6,4,2),347,.000021,.082,.11)
gh_surface(GH_FOAM,'b6a887','c3b493',.85,0,(.91,.98,1.36),590,.000175,.09)
gh_surface(GH_SLAT,'76522c','b38d54',.43,.09,(133,133,4.4),285,.00016,.084)
gh_surface(GH_BRASS,'9d8456','bfa675',.347,.55,(13,13,189),376,.000046,.144,.08)
gh_surface(GH_SKIRT,'7c8079','a4a29d',.293,.765,(5,5,266),319,.000088,.14)
gh_surface(GH_SEAT,'662529','893637',.493,0,(18,16,16),715,.000115,.105)
gh_surface(GH_RED,'721722','941f25',.216,.074,(3,3,5),342,.000024,.084,.38)
gh_surface(GH_BLUE,'1b284f','293d74',.256,.065,(3,3,5),351,.000027,.084,.27)
GH_SCAR="多功能厅 · 旧银箔"
GH_PATINA="多功能厅 · 氧化暗斑"
GH_SOLDER="多功能厅 · 铜箔碎斑"
GH_FELT="多功能厅 · 灯笼绢骨"
GH_SHADE="多功能厅 · 灯格边缘"
GH_MID="多功能厅 · 灯格散光层"
GH_CHAIR="多功能厅 · 黑褐木椅"
mat(GH_SCAR,'e4e1cf',.36,.42)
mat(GH_PATINA,'584734',.54,.37)
mat(GH_SOLDER,'af8052',.43,.49)
mat(GH_FELT,'681d20',.62)
gh_surface(GH_CHAIR,'351f1d','50332c',.39,.02,(92,92,6),389,.000091,.125,.083)
GH_LAMP = "多功能厅 · 乳白筒灯"
GH_LENS = "多功能厅 · 舞台灯透镜"
GH_GREEN = "多功能厅 · 绿光舞台砖"
GH_GLASS = "多功能厅 · 舞台面磨砂玻璃"
GH_SILK = "多功能厅 · 红绸灯笼"
for name,tone,w in ((GH_LAMP,'fff4df',7.6),(GH_LENS,'d0daff',12.4),
                    (GH_GREEN,'5fda75',.88),
                    (GH_SHADE,'175027',.11),(GH_MID,'228639',.43),
                    (GH_GLASS,'12231a',.016),(GH_SILK,'7e1714',.061)):
    p = mat(name,tone,.195 if name!=GH_SILK else .66)
    p.inputs["Emission Color"].default_value=rgb(tone)
    p.inputs["Emission Strength"].default_value=w


def gh_batch(label, bevel=.0011):
    ob=survey_batch("文体馆一楼多功能厅 · "+label, GH_REF, bevel)
    ob["位置推定"]="从帆船门厅右转，西廊尽头双门。未确认门号。"


def gh_revolve(x,y,profile,material,steps=32):
    pts=[]
    for r,z in profile:
        for i in range(steps):
            a=i*tau/steps
            pts.append((x+r*cos(a),y+r*sin(a),z))
    faces=[]
    for j in range(len(profile)-1):
        for i in range(steps):
            a=j*steps+i
            b=j*steps+(i+1)%steps
            faces.append((a,b,b+steps,a+steps))
    build(pts,faces,material)


def gh_arc(r0,r1,a,b,z,material,curve=0):
    pts=[]
    n=max(16,round((b-a)*27))
    for j in range(n+1):
        t=j/n
        q=a+(b-a)*t
        for r in (r0,r1):
            v=r+curve*(t-.5)
            pts.append((v*cos(q),v*sin(q),z))
    build(pts,[(i,i+1,i+3,i+2) for i in range(0,2*n,2)],material)


# The room is cut behind the existing corridor. Patch the threshold without
# raising it. The second, closed pair remains in its original position.
T=GH
box(0,.039,-.19,16.62,16.482,.187,GH_SLIP)
for j in range(-10,11):
    for i in range(-10,11):
        a,b=max(-8.174,i*.8-.3978),min(8.174,i*.8+.3978)
        c,d=max(-8.20,j*.8-.3978),min(8.174,j*.8+.3978)
        box((a+b)*.5,(c+d)*.5,-.003,b-a,d-c,.003,GH_MAT)
for i in (-1,1):
    box((8.241 if i<0 else 7.729)*i,.039,0,.138,16.482,4.54,GH_FOAM)
    box((8.155 if i<0 else 7.643)*i,.039,0,.034,16.482,.119,GH_WOOD)
    for j in range(13):
        box((8.171 if i<0 else 7.659)*i,(j-6)*1.22,.12,.003,.005,4.25,GH_SLAT)
box(0,8.221,0,16.481,.118,4.54,GH_FOAM)
box(0,8.15,0,16.339,.026,.116,GH_WOOD)
for a,b in ((-8.244,.835),(2.545,5.95),(7.63,8.244)):
    box((a+b)/2,-8.025,0,b-a,.13,4.54,GH_FOAM)
    box((a+b)/2,-7.942,0,b-a,.036,.116,GH_WOOD)
box(0,-8.108,2.396,16.46,.296,2.141,GH_FOAM)
box(-5.847,-8.174,0,4.875,.187,2.402,GH_FOAM)
for x,w in ((1.69,1.71),(6.79,1.68)):
    for k in (-1,1):
        box(x+k*(w/2-.023),-8.106,0,.046,.318,2.399,GH_PORT)
    box(x,-8.106,2.347,w,.318,.052,GH_PORT)
    box(x,-8.267,-.041,w,.13,.041,GH_MAT)
# The other pair opens onto the same corridor. Continue the handles
# and tall narrow vision panels on the room side of its closed leaves.
for k in (-1,1):
    box(1.69+k*.405,-8.245,.59,.145,.006,1.535,GH_NIGHT)
    cyl(1.69+k*.09,-8.194,.849,.014,.308,GH_CHROME,9)
    for z in (.874,1.13):
        rod((1.69+k*.09,-8.194,z),(1.69+k*.09,-8.257,z),.01,GH_CHROME,9)
# One leaf on either jamb, opened inwards. Thin wood trim and wired-glass slits.
for hand in (-1,1):
    T=GH @ pose(6.79+hand*.789,-8.189,0,-hand*1.48)
    u=-hand*.392
    box(u,0,.012,.781,.044,2.329,GH_WOOD)
    for side in (-1,1):
        box(u,side*.024,.608,.139,.007,1.525,GH_NIGHT)
        box(u,side*.024,.19,.771,.007,.012,GH_CHROME)
        x=-hand*.696
        cyl(x,side*.081,.828,.013,.331,GH_CHROME,12)
        for h in (.86,1.12):
            rod((x,side*.082,h),(x,side*.021,h),.011,GH_CHROME,9)
T=GH
# Black stone inlay on the square grid: one closed ring and two opposed,
# tapering pairs of arcs. Preserve the pale ground at the centre.
gh_arc(3.966,4.107,0,tau,.002,GH_RIM)
for hand in (0,pi):
    for r,w,da,slope in ((2.837,.336,.16,.27),(1.237,.216,.055,-.095)):
        pts=[]
        for j in range(89):
            t=j/88
            q=hand+da+t*(pi-.16)
            v=r+slope*(t-.5)
            for rad in (v,v+(.0008+w*sin(pi*t)**.82)):
                pts.append((rad*cos(q),rad*sin(q),.0025))
        build(pts,[(i,i+1,i+3,i+2) for i in range(0,176,2)],GH_RIM)
# Open-cell black ceiling beyond the round white lighting raft.
box(0,.07,4.492,16.46,16.32,.055,GH_GRILL)
for j in range(-27,28):
    box(j*.298,0,4.292,.011,16.26,.077,GH_GRILL)
    box(0,j*.298,4.291,16.29,.011,.077,GH_GRILL)
gh_revolve(0,0,[(3.16,4.45),(3.16,4.068),(5.61,4.068),(5.61,4.205),(5.52,4.231)],GH_WHITE,144)
gh_revolve(0,0,[(3.158,4.126),(3.158,4.074),(3.231,4.074)],GH_METAL,144)
for i in range(18):
    x,y=(4.952*f(tau*(i+.5)/18) for f in (cos,sin))
    cyl(x,y,4.043,.091,.026,GH_CHROME,16)
    cyl(x,y,4.038,.067,.008,GH_LAMP,16)
for side in (-1,1):
    for x in (-6.71,-3.18,0,3.18,6.71):
        box(x,side*6.55,4.25,.268,.268,.062,GH_METAL)
        box(x,side*6.55,4.242,.206,.206,.011,GH_LAMP)
    for y in (-3.72,0,3.72):
        box(side*6.9,y,4.245,.241,.241,.059,GH_LAMP)
    for x in (-5.14,5.14):
        box(x,side*6.48,4.242,.603,.593,.064,GH_INK)
        for n in range(9):
            box(x,side*6.48+(n-4)*.062,4.239,.583,.029,.014,GH_METAL)
gh_batch("地面旋纹、吸声墙、格栅与双门",.0006)

# Shallow bowed podium, black joints and polished segmented apron.
def gh_front(x):
    return 5.496+.891*(x/4.824)**2


for i in range(32):
    a,b=(x*.3015 for x in (i-16,i-15))
    c,d=gh_front(a),gh_front(b)
    poly([(a,c),(b,d),(b,8.14),(a,8.14)],0,.307,GH_DARK)
    for j in range(8):
        v,w=(j+.028)/8,(j+.972)/8
        pts=[(x,t+(8.14-t)*f,.316) for x,t,f in ((a+.004,c,v),(b-.004,d,v),(b-.004,d,w),(a+.004,c,w))]
        build(pts,[(0,1,2,3)],GH_GLASS)
        cx,cy=sum(x for x,y,z in pts)/4,sum(y for x,y,z in pts)/4
        # A light well underneath each glass square. The broad dark margin
        # and rounded, lighter core follow the stage close-ups.
        for layer,(radius,material) in enumerate(((.46,GH_SHADE),(.364,GH_MID),(.238,GH_GREEN))):
            rr=radius*(b-a)
            path=[(cx+rr*cos(n*tau/16),cy+rr*(w-v)*(8.14-(c+d)/2)/(b-a)*sin(n*tau/16),
                   .317+layer*.00071) for n in range(16)]
            build(path,[tuple(range(16))],material)
    rod((a,c,.308),(b,d,.308),.015,GH_CHROME,9)
    poly([(a,c-.018),(b-.002,d-.018),(b-.002,d),(a,c)],.013,.281,GH_SKIRT)
    if i%4==0:
        box(a,c-.019,.016,.009,.007,.271,GH_DARK)
    for z in (.069,.251):
        rod((a+.043,c-.019,z),(a+.043,c-.028,z),.009,GH_CHROME,8)
# Shallow dents and flecks on the reflective apron, not a flat painted plinth.
gh_wear=random.Random(1046)
for i in range(482):
    x=gh_wear.uniform(-4.79,4.79)
    z=gh_wear.uniform(.028,.276)
    w=gh_wear.uniform(.003,.026)
    h=gh_wear.uniform(.002,.011)
    pts=[]
    for j in range(5):
        u=x+w*cos(tau*j/5)
        pts.append((u,gh_front(u)-.0193,z+h*sin(tau*j/5)))
    build(pts,[tuple(range(5))],gh_wear.choice((GH_SCAR,GH_SOLDER,GH_PATINA)))
# Ribbed honey wood and the projecting lower weight of a roll-down screen.
box(0,8.085,.254,6.187,.132,3.554,GH_WOOD)
for j in range(144):
    box((j-71.5)*.0429,7.994,.317,.0343,.087,3.491,GH_SLAT)
box(0,7.889,.684,3.137,.023,2.331,GH_INK)
box(0,7.871,.735,3.05,.016,2.227,GH_CURTAIN)
rod((-1.596,7.863,.691),(1.596,7.863,.691),.022,GH_DARK,16)
box(0,7.886,3.012,3.342,.155,.121,GH_WHITE)
for side in (-1,1):
    for x in (3.677,6.304):
        px=side*x
        cyl(px,6.67,3.883,.006,.452,GH_DARK,7)
        gh_revolve(px,6.67,[(.039,3.432),(.174,3.457),(.241,3.529),(.269,3.653),
                          (.253,3.763),(.172,3.837),(.056,3.87)],GH_SILK,28)
        for j in range(24):
            ang=j*tau/24
            profile=[(.044,3.433),(.176,3.458),(.242,3.528),(.27,3.653),
                     (.254,3.763),(.173,3.837),(.058,3.871)]
            pts=[(px+r*cos(ang),6.67+r*sin(ang),z) for r,z in profile]
            for a,b in zip(pts,pts[1:]):
                rod(a,b,.0032,GH_FELT,5)
        cyl(px,6.67,3.407,.067,.047,GH_BRASS,12)
        cyl(px,6.67,3.84,.075,.043,GH_BRASS,12)
        cyl(px,6.67,3.306,.018,.105,GH_RED,8)
    for i in range(2):
        box(side*(4.92+i*.133),8.15,.237,.101,.029,.093,GH_WHITE)
        for dx in (-.014,.014):
            box(side*(4.92+i*.133)+dx,8.132,.276,.006,.008,.024,GH_DARK)
# Small XLR floor boxes at the flanks of the performance circle.
for k in (-1,1):
    cyl(k*3.42,-1.163,.002,.081,.004,GH_SKIRT,20)
    cyl(k*3.42,-1.163,.006,.048,.003,GH_DARK,20)
gh_batch("弧形灯光舞台、投影幕及木格栅",.0013)


def gh_pos(rad,a,z):
    return rad*cos(a),rad*sin(a),z


def gh_head(x,y,h,a):
    global T
    T=GH @ pose(x,y,h,a)
    box(0,0,-.092,.372,.273,.092,GH_DARK)
    cyl(0,0,-.004,.033,.154,GH_DARK,9)
    for k in (-1,1):
        box(k*.137,0,-.364,.048,.109,.286,GH_DARK)
        rod((k*.105,0,-.322),(k*.178,0,-.322),.06,GH_INK,12)
    T=T @ pose(0,0,-.316) @ Matrix.Rotation(.396,4,"X")
    cyl(0,0,-.145,.115,.258,GH_DARK,18)
    for j in range(3):
        cyl(0,0,.016+j*.027,.124,.014,GH_INK,18)
    cyl(0,0,-.162,.094,.02,GH_INK,20)
    cyl(0,0,-.167,.071,.009,GH_LENS,18)
    T=GH


# Silver triangulated lighting rig. Deep radial webs support three rings.
for i in range(30):
    a,b=tau*i/30,tau*(i+1)/30
    c=(a+b)*.5
    for r in (1.041,1.986,2.936):
        for h in (3.875,4.161):
            rod(gh_pos(r,a,h),gh_pos(r,b,h),.022,GH_METAL,7)
        for q in (a,b):
            rod(gh_pos(r,q,3.875),gh_pos(r,c,4.161),.013,GH_METAL,7)
    for inner,outer in ((.258,1.041),(1.041,1.986),(1.986,2.936)):
        rod(gh_pos(inner,a,3.875),gh_pos(outer,a,3.875),.019,GH_METAL,7)
        rod(gh_pos(inner,a,3.875),gh_pos(outer,b,4.161),.012,GH_METAL,7)
    if i%5==0:
        cyl(2.936*cos(a),2.936*sin(a),4.147,.022,.343,GH_METAL,9)
for i in range(16):
    a=tau*(i+.5)/16
    gh_head(*gh_pos(2.819,a,3.868),a+pi/2)
    if i%2:
        x,y,_=gh_pos(2.228,a,3.855)
        cyl(x,y,3.704,.144,.156,GH_INK,14)
        for j in range(7):
            cyl(x+.082*cos(j*tau/7),y+.082*sin(j*tau/7),3.699,.023,.007,GH_LENS,8)
# A mirrored globe with individual planar facets and dark grout.
cyl(0,0,3.59,.014,.847,GH_METAL,10)
cyl(0,0,3.715,.116,.154,GH_DARK,20)
for j in range(17):
    mid=pi*((j+.5)/17-.5)
    count=max(6,round(36*cos(mid)))
    for i in range(count):
        pts=[]
        for u,v in ((.024,.022),(.976,.022),(.976,.978),(.024,.978)):
            angle=pi*((j+v)/17-.5)
            pts.append(gh_pos(.229*cos(angle),tau*(i+u)/count,3.456+.229*sin(angle)))
        build(pts,[(0,1,2,3)],GH_TILE)
# A compact projector and brackets on the rear side of the central grid.
box(0,-1.78,3.66,.51,.363,.189,GH_DARK)
cyl(0,-1.78,3.841,.031,.276,GH_METAL,10)
rod((-.107,-1.636,3.736),(-.107,-1.558,3.736),.058,GH_INK,12)
for side in (-1,1):
    for y in (-.14,-6.05):
        x=side*4.802
        cyl(x,y,0,.337,.131,GH_COPPER,48)
        for j in range(4):
            cyl(x,y,.132+j*1.046,.329,1.044,GH_BRASS,56)
            cyl(x,y,.128+j*1.046,.33,.004,GH_COPPER,56)
        T=GH @ pose(x,y,0,side*.315)
        box(-side*.268,.027,3.404,.364,.085,.077,GH_DARK)
        box(-side*.391,-.052,3.019,.39,.325,.616,GH_DARK)
        box(-side*.391,-.22,3.043,.357,.019,.571,GH_INK)
        for j in range(12):
            box(-side*.391,-.231,3.073+j*.042,.337,.003,.005,GH_DARK)
        box(-side*.391,-.234,3.082,.037,.005,.022,GH_METAL)
        T=GH
    for i in range(5):
        y=(i-2)*1.419
        gh_head(side*7.42,y,4.055,side*pi/2)
        box(side*7.518,y,4.038,.372,.085,.069,GH_METAL)
# Small metallic flecks in the column cladding and the stage wall.
gh_rand=random.Random(20201031)
for side in (-1,1):
    for y in (-.14,-6.05):
        for j in range(446):
            angle=gh_rand.uniform(0,tau)
            h=gh_rand.uniform(.18,4.011)
            r=gh_rand.uniform(.003,.023)
            pts=[]
            for a in (0,1.5,3.32,4.72):
                q=angle+r*cos(a)/.33
                pts.append((side*4.802+.3296*cos(q),y+.3296*sin(q),h+r*gh_rand.uniform(.45,1.16)*sin(a)))
            build(pts,[(0,1,2,3)],gh_rand.choice((GH_SKIRT,GH_SCAR,GH_PATINA,GH_SOLDER)))
    for j in range(327):
        x=side*gh_rand.uniform(1.645,3.036)
        z=gh_rand.uniform(.424,3.72)
        r=gh_rand.uniform(.005,.022)
        build([(x-r,7.949,z),(x,7.949,z-r),(x+r,7.949,z),(x,7.949,z+r)],[(0,1,2,3)],GH_SCAR if j%3 else GH_SOLDER)
# Five-point foil stars visible between the moving heads in the competition photos.
for i,angle in enumerate((.45,1.41,2.391,3.59,4.418,5.381)):
    x,y,_=gh_pos(2.482,angle,0)
    z=3.442+.087*cos(4*angle)
    cyl(x,y,z+.115,.0028,3.88-z-.115,GH_METAL,6)
    T=GH @ pose(x,y,z,.33*cos(3*angle))
    ring=[(r*cos(j*pi/5+pi/2),0,r*sin(j*pi/5+pi/2))
          for j in range(10) for r in [.146 if j%2==0 else .061]]
    for hand in (-1,1):
        for j in range(10):
            pts=[(0,hand*.038,0),ring[j],ring[(j+1)%10]]
            build(pts,[(0,1,2) if hand<0 else (0,2,1)],GH_RED if i%3==1 else GH_BRASS)
    T=GH
gh_batch("圆形灯架、镜球、柱挂音箱与摇头灯",.0009)

def gh_seat(x,y,a,folding=True):
    global T
    T=GH @ pose(x,y,0,a)
    if folding:
        for k in (-1,1):
            u=k*.214
            rod((u,-.24,.008),(u,.197,.445),.012,GH_CHROME,9)
            rod((u,.267,.008),(u,-.171,.427),.012,GH_CHROME,9)
            rod((u,.197,.445),(u,.282,.794),.011,GH_CHROME,9)
            rod((u,.282,.794),(u,.267,.825),.012,GH_CHROME,9)
            rod((u,-.19,.426),(u,.204,.423),.012,GH_CHROME,9)
            for v in (-.24,.267):
                cyl(u,v,0,.015,.022,GH_INK,8)
            rod((u-.019,.019,.24),(u+.019,.019,.24),.015,GH_DARK,7)
        for v,z in ((-.19,.424),(.191,.423),(.267,.824),(.264,.043)):
            rod((-.216,v,z),(.216,v,z),.012,GH_CHROME,10)
        box(0,-.003,.427,.411,.382,.032,GH_SEAT)
        for hand in (-1,1):
            # Return the curved chrome back into the seat pivot.
            points=[(hand*.216,.23-.39*sin(j*pi/24),.462+.297*cos(j*pi/24))
                    for j in range(13)]
            for u,v in zip(points,points[1:]):
                rod(u,v,.011,GH_CHROME,8)
            rod(points[0],(hand*.214,.274,.757),.011,GH_CHROME,9)
            rod(points[-1],(hand*.214,-.16,.417),.011,GH_CHROME,9)
        T=T @ pose(0,.245,.624) @ Matrix.Rotation(-.181,4,"X")
        box(0,0,0,.404,.031,.195,GH_SEAT)
    else:
        for k in (-1,1):
            box(k*.186,-.176,0,.039,.041,.424,GH_CHAIR)
            box(k*.186,.171,0,.039,.041,.861,GH_CHAIR)
            box(k*.186,0,.204,.025,.351,.022,GH_CHAIR)
        box(0,0,.408,.419,.394,.038,GH_CHAIR)
        box(0,.174,.789,.373,.038,.074,GH_CHAIR)
        for j in (-1,0,1):
            box(j*.094,.181,.445,.038,.019,.348,GH_CHAIR)
    T=GH


# Seven jury stations, fine tubular folding chairs. No event-specific name cards.
for j in range(7):
    x=(j-3)*1.18
    y=-4.784
    finish=GH_RED if j in (0,3,6) else GH_BLUE
    gh_revolve(x,y,[(.004,.009),(.243,.009),(.254,.022),(.233,.041),(.091,.067),
                (.042,.103),(.032,.141),(.032,.237)],GH_CHROME,36)
    gh_revolve(x,y,[(.042,.153),(.052,.249),(.071,.448),(.084,.526),
                (.095,.564),(.109,.592),
                (.131,.616),(.158,.638),(.201,.662),(.247,.682),(.297,.696),(.312,.705),(.321,.715),(.325,.742),
                (.323,.747),(.315,.757),(.289,.76),(.001,.76)],finish,64)
    cyl(x,y,.13,.035,.039,GH_CHROME,32)
    gh_seat(x+.049*cos(j*3),y-.548,pi+.057*sin(3*j))
for k in (-1,1):
    for j in range(9):
        gh_seat(k*7.243,-5.36+1.014*j,k*pi/2,False)
    for j in range(2):
        x=k*(5.653+j*1.284)
        box(x,7.514,.723,1.274,.669,.049,GH_WOOD)
        box(x,7.247,.578,1.318,.048,.149,GH_WOOD)
        for side in (-1,1):
            for v in (-.241,.241):
                box(x+side*.6,7.514+v,0,.058,.058,.726,GH_WOOD)
    for j in range(3):
        gh_seat(k*(5.654+.562*j),6.631,k*.083,False)
    for j in range(5):
        gh_seat(k*6.123,-3.731+1.021*j,k*(pi/2-.137))
gh_batch("红蓝单脚评委桌、折椅与沿墙木椅",.0032)

# Modest neutral perimeter lighting and cooler beams over the dance circle.
gh_lights=[]
def gh_light(x,y,z,w,span,hue):
    label="多功能厅 · 场灯 %02d"%(len(gh_lights)+1)
    survey_light(label,GH,(x,y,z),w,w,span,hue)
    light=s.objects[label]
    # The small sources in the photo reflect in the glazed floor, metal
    # furniture and mirror ball. Broad house-light proxies stay diffuse.
    light.visible_glossy=span<1.4
    if span<.7:
        light.data.spread=radians(75)
    gh_lights.append(label)


for k in (-1,1):
    for y in (-5.43, .03, 5.52):
        gh_light(k*5.819,y,3.965,36,2.95,(1,.889,.744))
    gh_light(k*1.833,6.613,3.971,34,1.26,(1,.942,.767))
    gh_light(k*1.932,-.428,3.287,108,.682,(.448,.496,1))
gh_light(0,-5.846,3.827,52,1.276,(1,.917,.827))
gh_light(0,2.03,3.18,87,1.054,(.54,.63,1))
T=W
