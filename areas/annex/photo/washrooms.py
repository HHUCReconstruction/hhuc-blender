"""Ball court junction, looking east. Pano 41, DJI_0080/0082 and north door close-up."""
component("survey_detail")
component("garden_flora")
from random import Random

SR_EDITS = set()
SR_ALIASES = {}
SR_STONE = "工训 · 灰麻石踏步"
SR_WALL = "礼堂 · 灰白真石漆"
SR_TRIM = "工训 · 乳白粉刷"
SR_AL = "工训 · 铝合金"
SR_INOX = "拉丝不锈钢"
SR_DARK = "东区 · 灰黑铝板"
SR_BASE = "工训 · 青灰墙裙"
SR_FROST = "为学 · 窗下磨砂玻璃"
SR_GLASS = "门厅 · 无色夹胶"
SR_TURF = "若水广场 · 夏草"
SR_SOIL = "园景实材 · 院内腐殖土"
SR_IRON = "花廊 · 青黑铁格"
SR_CEMENT = "沿墙场地 · 旧混凝土"
SR_LANE = "校道与楼群外缘"
SR_ROAD = "北区 · 窄路、泳池周界、后勤院车位和排水"
SR_KERB = "校道 · 路缘石"
SR_STUDY = "全景 41，水塔航拍 DJI_0080、0082，浴室北门实拍。洗衣房用途由校友确认，品牌字被遮挡。窗宽、台阶尺寸及内衬推定。"


def sr_finish(old, title, ref, bevel=0):
    global T, collection
    collection = s.objects[old].users_collection[0]
    ob = survey_batch(old, ref, bevel, True, W)
    if old != title:
        ob.name = title
        ob.data.name = title
        SR_ALIASES[title] = old
    SR_EDITS.add(title)
    T = W
    return ob


def sr_panel(a, b, bottom, top, m=SR_WALL, thick=.24):
    if b-a > .001 and top-bottom > .001:
        box((a+b)/2, thick/2, bottom, b-a, thick, top-bottom, m)


def sr_bay(a, b, z, top, w, sill, lintel, m, glass, count, transom=0, thick=.24):
    # Keep all reveals open. The glass sits inside the masonry, never on its face.
    mid = (a+b)/2
    sr_panel(a, mid-w/2, z, top, m, thick)
    sr_panel(mid+w/2, b, z, top, m, thick)
    sr_panel(mid-w/2, mid+w/2, z, sill, m, thick)
    sr_panel(mid-w/2, mid+w/2, lintel, top, m, thick)
    band(mid,.115,sill,w,lintel-sill,count,SR_AL,glass,transom,.07,.039)
    box(mid,.07,sill-.047,w+.13,.267,.05,SR_TRIM)
    for side in (-1,1):
        box(mid+side*(w/2-.026),.098,sill,.042,.094,lintel-sill,SR_AL)


def sr_pipe(x, height, y=-.111):
    cyl(x,y,.133,.053,height-.133,SR_TRIM,14)
    for z in np.arange(.38,height-.04,1.637):
        cyl(x,y,z,.061,.065,SR_AL,14)
        box(x,y/2,z+.009,.041,-y,.039,SR_AL)


def sr_ac(x,z,rows=1):
    h = rows*.59+.085
    x0 = x-.123
    box(x,-.282,z,.865,.367,h,SR_TRIM)
    for side in (-1,1):
        p = x+side*.319
        box(p,-.26,z-.036,.035,.523,.043,SR_AL)
        rod((p,-.428,z-.027),(p,-.028,z-.314),.016,SR_AL,6)
    for j in range(rows):
        cz=z+.336+j*.59
        rod((x0,-.465,cz),(x0,-.473,cz),.258,SR_DARK,28)
        for k in range(6):
            r=.041+k*.04
            for l in range(18):
                def pt(q):
                    return (x0+r*cos(q*pi/9),-.481,cz+r*sin(q*pi/9))
                rod(pt(l),pt(l+1),.004,SR_AL,5)
        for l in range(6):
            a=l*pi/3
            rod((x0,-.484,cz),(x0+.25*cos(a),-.484,cz+.25*sin(a)),.005,SR_AL,5)
        for i in range(12):
            box(x+.288,-.468,cz-.193+i*.034,.149,.009,.010,SR_BASE)
    for k in range(2):
        p=(x+.419,-.223,z+.129*k+.085)
        for i in range(1,10):
            q=(x+.43+.303*sin(i*pi/10),-.224+.232*i/9,z+.122*k+.086-.125*sin(i*pi/4))
            rod(p,q,.017,SR_TRIM if k else SR_DARK,7)
            p=q


def sr_steps(x, w, reach, base, n=3, rise=.136):
    for k in range(n):
        dep=reach-.305*k
        box(x,-dep/2,base+k*rise,w,dep,rise-.024,SR_STONE)
        box(x,-dep/2-.007,base+(k+1)*rise-.024,w+.023,dep+.019,.024,"台阶 | 火烧花岗岩")
        for u in np.arange(x-w/2+.915,x+w/2,.915):
            box(u,-dep/2,base+(k+1)*rise,.003,dep,.001,SR_BASE)
    return base+n*rise


def sr_doors(x,w,z,h,light,th=0):
    # Brushed stainless header, side lights, swing leaves and offset handles.
    for side in (-1,1):
        box(x+side*(w/2-.047),.068,z,.093,.115,h,SR_INOX)
        box(x+side*w*.297,.089,z,.037,.073,h-.72,SR_AL)
        for k in (0,1):
            width=w*(.297 if not k else .203)-.016
            u=x+side*w*(.1485 if not k else .3985)
            box(u,.098,z+.028,width,.012,h-.771,light)
            box(u,.075,z+.008,width,.052,.036,SR_AL)
        u=x+side*.091
        for r in (.788,1.307):
            rod((u,.098,z+r),(u,-.022,z+r),.014,SR_INOX,10)
        cyl(u,-.022,z+.709,.016,.684,SR_INOX,12)
    box(x,.091,z+h-.73,w,.093,.107,SR_INOX)
    box(x,.108,z+h-.619,w-.16,.018,.57,"文体馆内 · 门扇暗玻璃")
    box(x,.075,z+h-.051,w,.111,.051,SR_INOX)
    box(x,.087,z,.015,.035,h-.73,SR_AL)
    if th:
        red="校门 · 红色警示"
        for sign,side,words in (("浴",-1,"一楼男浴"),("室",1,"二楼女浴")):
            a=x+side*.567
            for depth,sz,col in ((.081,.458,SR_TRIM),(.072,.427,red)):
                survey_caption(sign,T@pose(a,depth,z+h-.331),sz,sz,col,.005)
            for i,c in enumerate(words):
                survey_caption(c,T@pose(x+side*w*.394,.079,z+1.829-i*.302),.199,.231,"广场 · 浅粉花岗岩",.004)
        box(x-w*.336,.068,z+1.02,.733,.004,.048,red)


def sr_bath():
    global T, collection
    shell = "长廊 · 后楼内退高窗、窗台和内侧遮墙"
    front = "长廊 · 后楼北侧双排高窗与檐下分格"
    # The membrane hall faces south. Retain that face and both party walls.
    survey_remove(shell,W,lambda m,x,y,z,w,d,h: y>175.4 and w>40 and h>7.8)
    SR_EDITS.add(shell)
    collection=s.objects[front].users_collection[0]
    T=W@pose(2.684,175.719,0,pi)
    step=40.254/11
    centre=7*step
    for k in range(11):
        a,b=k*step,(k+1)*step
        if k not in (6,7):
            sr_panel(a,b,.047,.917,SR_BASE)
            for j in range(1,4):
                box((a+b)/2,-.002,.917-j*.216,step,.006,.006,"北区 · 阴角旧水泥")
            for j in range(8):
                box(a+j*step/8,-.002,.074,.005,.006,.84,"北区 · 阴角旧水泥")
            for bottom,top,sill in ((.917,3.95,1.991),(3.95,7.894,5.994)):
                sr_bay(a,b,bottom,top,2.926,sill,sill+.822,SR_WALL,SR_FROST,4)
            box((a+b)/2,.557,.17,step,.071,7.64,"窗内 · 浅灰帘" if k%3 else "窗内 · 暖灰墙裙")
        else:
            mid=(a+b)/2
            sr_bay(a,b,3.88,7.894,2.04,4.23,6.127,SR_TRIM,"外窗3",3,.526)
            for j in range(5):
                box(mid+(j-2)*.614,-.028,6.186,.039,.073,.718,SR_WALL)
            for side in (-1,1):
                for j in range(4):
                    box(mid+side*1.348,-.013,4.38+.398*j,.606,.058,.072,SR_TRIM)
        if k!=7:
            box(a,-.034,.061,.244,.168,7.55,SR_WALL)
    box(40.12,-.035,.061,.239,.166,7.55,SR_WALL)
    for i in range(32):
        def arch(j):
            a=pi*j/32
            return (centre+step*.96*cos(a),-.102,6.78+1.049*sin(a))
        rod(arch(i),arch(i+1),.056,SR_TRIM,9)
    box(centre,-.041,3.7,.49,.188,3.813,SR_WALL)
    box(centre,-.047,6.142,step*2,.131,.092,SR_TRIM)
    box(20.127,-.049,7.733,40.65,.338,.164,SR_TRIM)
    level=sr_steps(centre,7.514,1.989,.169)
    for u in (centre-step,centre,centre+step):
        box(u,.025,level,.326,.46,3.9-level,SR_TRIM)
    door=centre-step/2
    sr_doors(door,step-.326,level,3.219,SR_GLASS,True)
    for side in (-1,1):
        box(door+side*1.708,1.563,level,.137,3.344,3.281,SR_WALL)
    box(door,1.49,level-.09,3.435,3.347,.09,SR_STONE)
    box(door,3.07,level,3.55,.161,3.219,"窗内 · 暖灰墙裙")
    box(door,.051,3.786,step-.318,.249,.112,SR_TRIM)
    box(centre,-.653,3.892,7.768,1.813,.237,SR_TRIM)
    box(centre,-1.546,3.877,7.788,.059,.065,SR_WALL)
    cyl(door,-.862,3.818,.157,.075,SR_AL,30)
    cyl(door,-.862,3.805,.141,.018,"灯阵 · 奶黄玻璃",30)
    for a,b in [((door,-.86),(door+.803,-.86)),((door+.803,-.86),(door+.803,.05))]:
        rod((*a,3.876),(*b,3.876),.012,SR_BASE,7)
    stair=centre+step/2
    sr_bay(centre+.163,centre+step-.163,level,3.892,2.684,1.536,3.651,SR_TRIM,SR_GLASS,3,.745)
    for j in range(19):
        box(stair+(j-9)*.128,.247,1.551,.014,.017,1.553,SR_INOX)
    for j in range(12):
        box(stair-1.61+j*.277,1.06,level,.277,1.33,.167*(j+1),SR_STONE)
        cyl(stair-1.61+j*.277,.448,level+.167*(j+1),.015,.88,SR_INOX,8)
    rod((stair-1.61,.448,level+1.058),(stair+1.44,.448,level+2.893),.033,SR_INOX)
    for j in (2,5,6,8,10):
        sr_pipe(step*j+.166,7.816,-.143)
    for i,x in enumerate((9.1,12.18,14.88,17.371,19.72,20.84)):
        sr_ac(x,.751,2 if i in (1,5) else 1)
    sr_finish(front,"浴室 · 北门、磨砂窗带和楼梯间",SR_STUDY,.0014)

def sr_laundry():
    global T, collection
    tag="河苑西 · 南侧两层设备用房"
    collection=s.objects[tag].users_collection[0]
    # South elevation at the west end has two adjacent recessed openings.
    T=W@pose(-36.1465,189.592)
    w,d=28.831,9.754
    box(w/2,d/2,-.075,w,d,.17,SR_BASE)
    box(w/2,d/2,3.434,w,d,.147,SR_BASE)
    box(w/2,d/2,6.467,w+.197,d+.211,.136,"北区 · 炭灰压顶")
    for k in (0,1):
        box(w/2,.123+k*(d-.246),6.603,w,.246,.394,SR_WALL)
        box(w/2,.123+k*(d-.246),6.997,w+.07,.301,.055,SR_BASE)
        box(.12+k*(w-.24),d/2,.08,.24,d,6.914,SR_WALL)
        box(.12+k*(w-.24),d/2,.065,.267,d,.715,SR_BASE)
        box(.12+k*(w-.24),d/2,6.998,.307,d,.055,SR_BASE)
        box(.12+k*(w-.24),d/2,3.29,.267,d,.045,SR_BASE)
    for side in range(2):
        T=W@pose(-36.1465+w*side,189.592+d*side,0,pi*side)
        pitch=w/9
        for j in range(9):
            x=(j+.5)*pitch
            a,b=x-pitch/2,x+pitch/2
            sr_bay(a,b,3.58,6.467,2.261,5.079,6.072,SR_WALL,"外窗%d"%(1+j%5),3)
            if side or j not in (0,1,6):
                sr_panel(a,b,.08,.832,SR_BASE)
                sr_bay(a,b,.832,3.434,2.19,1.123 if side else .917,2.991,
                       SR_WALL,"外窗2" if side else "厚德 · 中空玻璃",3 if side else 2,.744)
                box(x,.812,.623,pitch,.057,2.735,"窗内 · 灰白粉刷" if side else "窗内 · 浅灰帘")
            else:
                level=sr_steps(x,pitch-.034,1.742,.147,3,.109)
                sr_panel(a,a+.215,.054,3.438,SR_TRIM)
                sr_panel(b-.215,b,.054,3.438,SR_TRIM)
                sr_panel(a+.215,b-.215,3.228,3.438,SR_TRIM)
                box(x,-.34,3.229,pitch,.972,.161,SR_WALL)
                box(x,.847,level-.063,pitch-.37,1.692,.063,SR_STONE)
                box(x,1.66,level,pitch-.37,.097,2.782,"窗内 · 暖灰墙裙")
                if j==1:
                    for i in range(21):
                        u=a+.239+i*(pitch-.478)/20
                        box(u,.111,level,.023,.044,2.514,SR_IRON)
                        if i<20:
                            for h in (.294,1.783):
                                rod((u,.084,level+h),(u+.136,.084,level+h+.235),.009,SR_AL,5)
                                rod((u,.084,level+h+.235),(u+.136,.084,level+h),.009,SR_AL,5)
                    box(x,.117,2.987,pitch-.363,.112,.241,SR_DARK)
                else:
                    sr_doors(x,pitch-.43,level,2.758,"厚德 · 中空玻璃")
            if j in (0,4,8):
                sr_pipe(a+.161 if j!=8 else b-.161,6.771)
            if j in (0,4,5,7):
                sr_ac(x-.712,4.161)
        box(w/2,-.041,6.327,w+.179,.326,.148,SR_WALL)
    T=W@pose(-36.1465,189.592)
    # Brand lettering is obscured by trees. Keep only the observed folded blue fascia.
    box(20.819,-.215,3.208,5.296,.445,1.024,"楼名 · 蓝色烤漆铝板")
    box(20.819,-.215,4.23,5.337,.456,.026,SR_AL)
    sr_finish(tag,"河苑西 · 洗衣房与临街双入口",SR_STUDY,.0018)


def sr_move(label,x,y,z,scale=1.):
    ob=s.objects[label]
    assert ob.data.users>=4 and not ob.parent
    ob.location=W@Vector((x,y,z))
    if scale!=1: ob.scale*=scale
    ob["树位复核"]="以地面实拍、屋面与树冠投影配准，避开出入口和路面。"


def sr_street():
    global T
    # The two staircases face one another. The street runs between the
    # stone gutters; the old south kerb was flush against the bath wall.
    def fix(bm,face,plate,trim):
        me=s.objects[SR_ROAD].data
        for v in bm.verts:
            p=v.co
            if -32.76<p.x<-10.40 and 181.60<p.y<181.78 and any(
                    me.materials[f.material_index].name in (SR_KERB,"草地 | 冷季草") for f in v.link_faces):
                p.y+=.881
        plate(-32.75,-10.41,181.624,182.505,.102)
        for a,b in [(-37.71,-27.76),(-18.118,2.859)]:
            plate(a,b,175.702,178.121,.135,SR_TURF,.048)
        plate(-27.76,-18.118,175.707,178.121,.169,SR_STONE,.042)
        for a,b in [(-37.71,-27.76),(-27.76,-18.118),(-18.118,2.859)]:
            for j in range(ceil(b-a)):
                x=a+j*(b-a)/ceil(b-a)
                plate(x,x+(b-a)/ceil(b-a)-.001,178.119,178.25,.171,SR_KERB,.067)
        # The pale paving turns into grass on either side of the landing.
        plate(-36.478,-29.262,184.538,189.594,.147,SR_STONE,.058)
        plate(-18.312,-12.287,184.538,189.593,.147,SR_STONE,.057)
        plate(-29.262,-18.312,184.54,189.583,.132,SR_TURF,.057)
        plate(-37.983,-36.478,184.54,189.583,.128,SR_TURF,.057)
    net_edit(SR_ROAD,fix)
    SR_EDITS.add(SR_ROAD)
    # The unbroken hedge in the old block screened both laundry entrances.
    for j,(x,y) in enumerate([(-36.32,176.625),(-34.76,176.58),(-33.21,176.58),
                             (-31.63,176.649),(-30.173,176.667),(-28.66,176.68),
                             (-25.64,187.743),(-24.08,187.73),(-22.51,187.74),
                             (-20.944,187.73),(-19.39,187.74),(-16.81,176.72),
                             (-15.222,176.72),(-13.606,176.719),(-11.06,188.45),(-9.43,188.45)]):
        label="沿路绿化 · 篱段.%03d"%(34+j)
        height=s.objects[label].dimensions.z
        sr_move(label,x,y,.119+height*.354,.805)
    sr_move("北区 · 行道树.543",-17.414,177.318,.061)
    T=W


sr_bath()
sr_laundry()
sr_street()
