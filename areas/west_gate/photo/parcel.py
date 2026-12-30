"""West gate parcel counter, gym-side car park. Door opens east to the lane."""
from random import Random


def west_parcel():
    global T,collection
    collection=s.objects["西门 · 传达窗、平顶雨棚和方柱"].users_collection[0]
    # Pano 57 establishes the hedge opening and the road. The later 2022
    # orientation photograph gives the shallow gable and open steel front.
    base=W@pose(-223.86,27.31,0,pi/2)
    T=base
    rng=Random(218219)
    metal="西门 · 银灰铝板"
    sheet="沿墙矮房 · 灰色压型板"
    edge="深灰包边"
    blue="海苑 · 湖蓝字"
    white="为学导视 · 亚克力白"
    concrete="沿墙场地 · 旧混凝土"
    shelf="英才内装 · EC米灰铁皮柜"
    box(0,4.195,-.111,7.88,8.51,.224,concrete)
    for side in (-1,1):
        box(side*3.853,4.17,.107,.112,8.32,3.158,sheet)
        box(side*2.841,.032,.111,2.104,.108,3.145,metal)
        box(side*2.841,-.036,.113,2.105,.043,.172,"工训 · 青灰墙裙")
        for i in range(8):
            y=.051+1.17*i
            box(side*3.781,y,.106,.076,.091,3.194,edge)
        for x in (1.83,3.838):
            box(side*x,-.034,.102,.085,.148,3.218,edge)
        for x in (2.35,2.927,3.503):
            box(side*x,-.029,.254,.015,.019,2.976,"工训 · 铝合金")
        for x in (2.264,3.358):
            box(side*x,-.035,2.356,1.12,.028,.032,edge)
        box(side*1.754,.016,.11,.084,.145,2.666,metal)
        box(side*1.7,.013,.11,.024,.11,2.642,edge)
        # Galvanised sheets, lapped ridge and folded eaves.
        T=base@pose(0,0,3.69)@Matrix.Rotation(side*.111,4,"Y")
        box(side*2.055,4.093,-.059,4.14,8.905,.066,sheet)
        for j in range(22):
            box(side*(j+.5)*.188,4.094,.004,.024,8.893,.023,metal)
        box(side*2.052,-.343,-.079,4.135,.046,.103,edge)
        T=base
        for y in (.01,8.314):
            build([(0,y,3.234),(side*3.91,y,3.234),(0,y,3.681)],[(0,1,2) if side>0 else (2,1,0)],metal)
    box(0,4.093,3.684,.16,8.931,.044,metal)
    box(0,8.307,.11,7.702,.12,3.146,sheet)
    box(0,.018,2.702,3.672,.142,.566,edge)
    for j in range(5):box(0,.059,2.616+.042*j,3.488,.103,.036,metal)
    box(0,-.083,2.792,3.645,.098,.596,metal)
    box(0,-.135,2.811,3.605,.012,.556,blue)
    pts=[(-1.575,2.835),(-1.338,3.324),(.551,3.324),(.338,2.835)]
    build([(x,-.143,z) for x,z in pts],[(3,2,1,0)],white)
    survey_caption("CAI",base@pose(-.989,-.148,3.145),.314,.125,"英才内装 · 湖蓝搪印",.002)
    survey_caption("NIAO",base@pose(-.923,-.148,3.003),.45,.122,"英才内装 · 湖蓝搪印",.002)
    survey_caption("菜鸟驿站",base@pose(-.264,-.148,3.011),.705,.149,"英才内装 · 湖蓝搪印",.002)
    box(0,-.17,3.388,.073,.31,.049,edge)
    box(0,-.32,3.348,.249,.104,.074,edge)
    box(0,-.327,3.344,.221,.081,.008,white)
    # Recessed work counter, perforated aisles and grouped parcels. Keep
    # the through aisle free and omit all shipping labels and personal data.
    for row in (-2.978,2.978):
        for bay in range(4):
            cy=1.41+1.72*bay
            for x in (row-.36,row+.36):
                for y in (cy-.835,cy+.835):
                    box(x,y,.109,.033,.033,2.181,edge)
            for j in range(5):
                z=.245+j*.465
                box(row,cy,z,.765,1.683,.032,shelf)
                if j==4:continue
                for t in range(4):
                    if rng.random()<.23:continue
                    h=rng.uniform(.133,.337)
                    y=cy+(t-1.5)*.408
                    box(row,y,z+.034,rng.uniform(.377,.618),.362,h,rng.choice(("为学 · 浅榉木桌椅","英才内装 · 驼色绒面","公寓 · 浅驼粉刷")))
                    box(row,y,z+.034+h,.127,.072,.0015,"英才内装 · EC纸页")
    for z in (.341,.864,1.368,1.873,2.346):box(0,7.626,z,5.164,.62,.033,shelf)
    for x in (-2.525,-1.262,0,1.262,2.525):box(x,7.334,.108,.034,.042,2.25,edge)
    box(-1.206,.732,.106,1.012,.669,.833,blue)
    box(-1.206,.729,.938,1.076,.705,.037,"工训 · 铝合金")
    # Low concrete apron drains onto the existing lane at the same elevation.
    build([(x,y,z) for y,z in ((-4.572,.0385),(.037,.1135)) for x in (-1.75,1.75)]
          +[(x,y,-.087) for y in (-4.572,.037) for x in (-1.75,1.75)],
          [(0,1,3,2),(4,6,7,5),(0,4,5,1),(1,5,7,3),(3,7,6,2),(2,6,4,0)],concrete)
    box(-.12,-3.392,.055,.454,.234,.009,edge)
    for j in range(12):box(-.322+j*.037,-3.392,.064,.014,.206,.008,"拉丝不锈钢")
    for side in (-1,1):
        box(side*3.295,-2.135,-.09,3.048,4.15,.185,"园景实材 · 院内腐殖土")
        for j in range(5):
            box(side*1.776,-.485-j*.837,-.081,.104,.825,.228,"校道 · 路缘石")
        for j in range(4):
            box(side*(2.15+j*.769),-4.207,-.078,.755,.104,.225,"校道 · 路缘石")
        for j in range(113):
            sr_scrub(side*rng.uniform(1.924,4.642),rng.uniform(-4.039,-3.07),.066,rng.uniform(.44,.63),rng)
        for j in range(55):
            sr_scrub(side*rng.uniform(1.913,2.664),rng.uniform(-3.11,-.344),.059,rng.uniform(.45,.64),rng)
        for x in (2.312,3.832):
            for y in (-4.336,-4.588):
                box(side*x,y,.037,.031,.031,.799,edge)
        box(side*3.073,-4.466,.82,1.598,.317,.044,edge)
        for j in range(5):
            box(side*3.073,-4.601+j*.069,.861,1.597,.035,.011,"工训 · 铝合金")
    name="西门 · 文体馆西侧菜鸟驿站"
    ob=survey_batch(name,"物联网工程学院 2022 入学攻略图 16、全景 57。校友确认进西门右转靠围墙，沿路位置、进深与货架配置推定。",floor_space=W)
    ob["入口点"]=[-223.86,27.31,.114]
    SR_EDITS.add(name)
    # Reuse the local trees. No trunks in the parcel aisle or through the roof.
    for name,x,y,scale in [("东区 · 乔木.138",-221.94,30.48,.52),
                            ("林带 · 补冠.233",-226.05,34.39,.73),
                            ("林带 · 补冠.232",-228.9,34.11,.73),
                            ("林带 · 补冠.236",-222.78,24.19,.51),
                            ("林带 · 补冠.234",-228.09,21.36,.73),
                            ("林带 · 补冠.235",-225.95,20.73,.71)]:
        sr_move(name,x,y,-.035,scale)
    T=W


west_parcel()
