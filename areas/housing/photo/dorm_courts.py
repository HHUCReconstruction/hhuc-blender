"""The two gated courts share a public lane. Ground-floor grilles form part of the perimeter."""
from math import atan2, hypot

component("survey_detail")
T = W
group("129 | 院落 · 门柱、铁艺、门卫室与宣传栏")
DC_IRON = "公寓 · 黑漆铁艺"
DC_BASE = "公寓 · 勒脚"
DC_STONE = "公寓 · 灰白水刷石"
DC_PIER = "公寓 · 管理室"
DC_BLUE = "宿舍门房 · 浅蓝彩钢"
grain(DC_BLUE,"427fa4","81b8ce",.49,7,.00011).inputs["Metallic"].default_value=.34


def dc_post(x):
    box(x,0,.054,.371,.399,2.061,DC_PIER)
    box(x,0,.052,.391,.419,.405,DC_BASE)
    for z in (.804,1.275,1.746,2.096):
        box(x,0,z,.376,.406,.012,DC_BASE)
    box(x,0,2.111,.462,.471,.108,DC_STONE)
    box(x,0,2.219,.423,.432,.037,DC_PIER)


def dc_panel(a,b,gate=False):
    if b-a<.05:
        return
    mid = (a+b)/2
    if not gate:
        box(mid,0,.048,b-a,.249,.366,DC_BASE)
        box(mid,0,.411,b-a,.269,.044,DC_STONE)
    foot = .192 if gate else .447
    for z in (foot,foot+.213,1.621,1.819,1.935):
        box(mid,0,z,b-a,.059,.042,DC_IRON)
    n = max(2,round((b-a)/.19))
    pitch=(b-a)/n
    for j in range(n):
        u=a+pitch*(j+.5)
        box(u,0,foot,.024,.033,1.974-foot,DC_IRON)
        rod((u,0,1.966),(u,0,2.075),.056,DC_IRON,4,.004)
        for k in (-1,1):
            rod((u,0,1.951),(u+.059*k,0,2.005),.014,DC_IRON,4,.003)
        if j+1<n:
            for z in (foot+.122,1.741):
                # Bent flat iron loop, with an open centre even at close range.
                cx=u+pitch/2
                path=[]
                for t in range(8):
                    co,si=cos(t*pi/4),sin(t*pi/4)
                    for depth in (-.012,.012):
                        for radius in (pitch*.47,pitch*.47-.015):
                            path.append((cx+co*radius,depth,z+si*radius))
                fs=[]
                for i in range(0,32,4):
                    for l,r in ((0,1),(1,3),(3,2),(2,0)):
                        fs.append((i+l,(i+4)%32+l,(i+4)%32+r,i+r))
                build(path,fs,DC_IRON)


def dc_run(start,finish,posts=(True,True)):
    global T
    x,y=start
    dx,dy=finish[0]-x,finish[1]-y
    length=hypot(dx,dy)
    T=W@pose(x,y,0,atan2(dy,dx))
    bays=max(1,ceil(length/4.54))
    for j in range(bays+1):
        if (j==0 and not posts[0]) or (j==bays and not posts[1]):
            continue
        dc_post(j*length/bays)
    for j in range(bays):
        a=j*length/bays+(.182 if j or posts[0] else 0)
        b=(j+1)*length/bays-(.182 if j+1<bays or posts[1] else 0)
        dc_panel(a,b)
    T=W


def dc_gate(x,y,angle,opened=False):
    global T
    base=W@pose(x,y,0,angle)
    for side in (-1,1):
        T=base@pose(side*2.024,0,0,side*pi/2 if opened else 0)
        a,b=sorted((0,-side*2.016))
        dc_panel(a,b,True)
        for u in (a,b):
            box(u,0,.175,.053,.064,1.806,DC_IRON)
        for z in (.398,1.654):
            cyl(0,0,z,.053,.125,DC_IRON,8)
    T=W


# West: continue the two pre-existing short lengths without overlaying the old metalwork.
# The lane between No.9 and No.10 stays outside. At the No.10/11 cross lane a pair of
# iron leaves occupies the cut in the plinth. It can be seen behind the sentry box in 53.
dc_run((183.36,177.104),(183.36,181.349))
dc_gate(183.36,183.581,pi/2)
dc_run((183.36,185.813),(183.36,211.24))
dc_run((183.36,211.24),(236.373,211.24),(False,True))
dc_run((240.837,211.24),(245.65,211.24),(True,False))
dc_gate(238.605,211.24,0,True)
# The two blocks fronting the lane have barred lower balconies, not a second run of iron
# across their faces. Short turns tie the guardhouses into the end walls.
for x,u,y in ((183.36,187.19,157.024),(231.941,231.864,157.319),
              (245.058,245.09,157.319),(301.55,300.27,157.319)):
    if abs(x-u)>1:
        dc_run((x,y),(u,y),(False,True))
        dc_run((u,y),(u,160.34),(False,False))
    else:
        dc_run((x,y),(u,160.34),(False,False))
dc_run((301.55,157.319),(301.55,211.24))
dc_run((301.55,211.24),(300.64,211.24),(False,False))
ob=survey_batch("公寓北院 · 十、十一、十四、十五号楼院界", "全景 53、54、87，女生大院门口及 DJI_0118。树冠下的连续段与北侧门扇开合推定")
ob["院界推定"]="北口保留通道，东缘在支路内侧。沿楼体处由首层防护栏围合。"

# South: the two north-facing wings on each block reach the public lane.
# Each panel terminates on the return wall, clear of its windows and end door.
dc_run((183.49,143.163),(186.559,143.163),(True,False))
dc_run((183.49,127.713),(186.569,127.713),(False,True))
dc_run((186.569,127.713),(186.569,128.87),(False,False))
for a,b in ((199.70,218.49),(257.53,286.87)):
    dc_run((a,145.43),(b,145.43),(False,False))
dc_run((301.54,145.43),(299.67,145.43),(True,False))
dc_run((301.54,145.43),(301.54,127.72),(False,True))
dc_run((301.54,127.72),(299.67,127.72),(False,True))
dc_run((299.67,127.72),(299.67,128.98),(False,False))
dc_run((231.76,128.88),(231.76,126.61),(False,True))
dc_run((231.76,126.61),(244.75,126.61),(False,True))
dc_run((244.75,126.61),(244.75,128.98),(False,False))
ob=survey_batch("公寓南院 · 十二、十六号楼后翼及园侧收口", "全景 50、52、女生大院门口和 DJI_0118 起幅。南面首层密栏、楼间铁栏。树后转角和后翼内凹段长度推定")
ob["公用道路"]="保留中间东西向校道、南侧园路和两道相向的正门"
# Both booths have a shallow light blue ribbed roof and a small shade over the glazing.
for x,y,angle in ((238.605,157.319,0),(238.605,145.423,pi)):
    T=W@pose(x,y,0,angle)
    box(-4.175,1.82,3.162,3.207,3.502,.048,DC_BLUE)
    for i in range(17):
        box(-5.72+i*.193,1.82,3.21,.034,3.496,.022,DC_BLUE)
    T=T@pose(-2.311,1.741,2.566)@Matrix.Rotation(.309,4,"Y")
    box(0,0,0,.943,3.093,.039,DC_BLUE)
    for i in range(16):
        box(0,-1.45+i*.193,.039,.941,.026,.015,DC_BLUE)
survey_batch("公寓 · 两座管理站浅蓝屋面与窗篷","DJI_0118 起幅及 2023 年 6 月 3 日航拍。屋脊和檐口尺寸推定",.002)
T=W

# DJI_0118, looking down between the booths. The historic planting cluster
# was centred on the asphalt east of the junction. Keep its spacing on the
# north verge, between the kerb and the return of the eastern gatepost.
dc_local = W.inverted()
dc_offset = W.to_3x3() @ Vector((.46, 4.02, 0))
for dc_ob in s.objects:
    if dc_ob.name.startswith("组团 · 灌木"):
        dc_x, dc_y, _ = dc_local @ dc_ob.matrix_world.translation
        if 241.28 < dc_x < 243.92 and 149.14 < dc_y < 151.17:
            dc_ob.location += dc_offset
