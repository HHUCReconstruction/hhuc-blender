"""scLeft and VID_20210110_141921. Seated reader with a dipped head,
an open book and crossed ankles. The seat and reverse depths are estimates.
"""


def reader_portrait(a):
    def face(x,t,z,u,c):
        def mound(h,k,w,r):
            return np.exp(-((x-h)/w)**2-((t-k)/r)**2)
        z += (12*mound(562,203,9,19)+9*mound(562,213,12,6)+3.8*mound(562,231,17,5)
              -4*mound(538,183,15,6)-4*mound(589,183,15,6)+3*mound(560,242,17,5))*stone_fade(c*4)
        return x,t,z
    a.loft([(51,530,578,3,28),(101,479,634,17,85),(148,491,625,20,88),
            (174,502,615,16,87),(197,508,609,11,84),(216,515,600,8,79),
            (234,531,584,19,58),(248,547,572,29,39),(251,555,565,33,16)],
           308,.73,sculpt=face,strength=.97)
    a.loft([(132,509,582,-47,46),(205,508,598,-49,61),(242,505,598,-58,66),
            (277,490,617,-70,73),(340,502,610,-70,84)],132,1.42)
    # Bobbed hair. The rear edge falls below the fringe. Long locks go around
    # the crown and continue past the visible frontal hairline.
    def fringe(x,t,z,u,c):
        v = stone_fade((t-93)/75)
        top = stone_fade((t-24)/80)
        phase = np.arctan2(u,c)
        sweep = phase-.22*np.sin((t-29)*.022)+.015*np.sin(phase*16+t*.02)
        fold = (2.3*np.cos(29*sweep)+1.2*np.sin(46*sweep)+.93*np.cos(65*sweep+.03*t))*top
        z += c*fold
        x += u*fold
        t += v*(20*(1-stone_fade((c-.29)/.51))+3.8*np.cos(12*sweep)+2.1*np.sin(23*sweep))
        return x,t,z
    a.loft([(24,536,580,8,23),(30,513,605,7,47),(42,491,624,5,67),
            (65,465,645,3,93),(89,451,655,0,111),(118,445,660,-2,123),
            (136,448,657,1,122),(151,455,651,4,118),(160,469,638,4,115),
            (166,486,622,4,109),(169,506,611,2,100)],360,.86,sculpt=fringe,strength=.8)


def reader_blouse(a):
    def bodice(x,t,z,u,c):
        z += stone_fade(c*4)*(np.exp(-((x-487)/53)**2)+np.exp(-((x-610)/52)**2))*16*np.exp(-((t-380)/53)**2)
        return x,t,z
    a.loft([(217,502,609,-87,56),(233,476,624,-87,88),(267,403,692,-94,108),
            (302,400,704,-92,114),(381,415,685,-82,121),(442,425,670,-86,115),
            (501,416,672,-86,108),(520,415,670,-84,110),(530,448,644,-85,94)],
           308,1.38,shape=.87,flutes=1.8,sculpt=bodice,shirt=True)
    for levels in [
            [(209,506,512,-36,10),(232,486,509,-19,33),(266,474,519,-3,39),
             (302,464,537,16,30),(309,463,487,30,16)],
            [(215,599,604,-41,11),(233,601,621,-18,33),(270,587,634,-2,41),
             (302,573,642,19,28),(308,620,641,31,12)]]:
        a.loft(levels,92,1,shape=.87,strength=.6)
    for x,t in [(552,351),(549,414),(546,512)]:
        a.button(x,t,6.1)
    for side in (-1,1):
        def sleeve(x,t,z,u,c):
            # Hem on the outer side sits higher than on the inside.
            return x,t-(x-549)*side*.235*stone_fade((t-318)/80)+31*stone_fade((t-318)/80),z
        def mirror(rows):
            return rows if side<0 else [(k,1095-r,1095-l,m,d) for k,l,r,m,d in rows]
        a.loft(mirror([(265,401,417,-100,16),(281,386,418,-95,35),(332,365,433,-90,48),
                       (378,358,440,-82,53),(382,355,441,-81,56),(402,352,440,-77,56),
                       (404,354,437,-76,53)]),132,1.35,sculpt=sleeve,flutes=.77)
        a.loft(mirror([(379,370,424,-81,39),(406,365,432,-70,45),(452,358,427,-46,45),
                       (485,351,425,-15,50),(510,352,421,4,46),(531,365,407,14,32),
                       (536,376,395,19,16)]),130,1.29)
        # Forearms point toward the viewer. Their section is normal to that
        # direction so the inner wrist remains continuous from the side.
        def sx(x):
            return x if side<0 else 1092-x
        a.cord([(sx(388),495,-4),(sx(387),501,39),(sx(394),497,103),
                (sx(407),482,155),(sx(427),468,201)],[37,37,35,29,24],68,21,.58)
        a.oval((sx(438),467,211),(33,35,27),84,.6)
        for j,(x1,y1,x2,y2) in enumerate([(408,456,467,444),(411,472,486,454),
                                          (416,485,478,468),(426,495,465,482)]):
            a.cord([(sx(x1+8),y1,219),(sx(x1+3),y1-1,235),(sx(x1+19),y1-4,248),
                    (sx(x2-8),y2+2,253),(sx(x2),y2,250)],
                   [10-j*.45,9.4-j*.45,8.8-j*.42,7.5-j*.32,4.5-j*.28],28,8,.24)
        a.cord([(sx(420),457,211),(sx(430),441,203),(sx(449),434,199),
                (sx(457),436,201)],[11,10,8,4],24,7,.25)


def reader_book(a):
    # Each leaf extends from the spine, over the arch and down to the corner.
    # The spine is pitched towards the reader. Page stacks are separated by a
    # shallow groove and contained between thicker covers.
    a.slot = "book"
    for side in (-1,1):
        for j in range(8):
            half = 1.42 if j in (0,7) else .89
            theta = np.arange(48)*tau/48
            y = np.sign(np.sin(theta))*abs(np.sin(theta))**.34
            z = np.sign(np.cos(theta))*abs(np.cos(theta))**.34
            rings = []
            for k in np.linspace(0,1,66):
                edge = 108 if j in (0,7) else 104-.32*j
                rise = 12.2*(1-np.exp(-k*7))+2.4*np.sin(k*pi)
                lean = 2.24*j
                rings.append(np.stack([545+side*(k*edge-1)-side*(y+1)*k*3,
                    458+33*y-rise-lean*.87+z*half*.78,
                    206-36*y+2.5*np.cos(k*pi)-lean*.68+z*half*.69],axis=1))
            a.grid(rings,.07)
    a.cord([(545,489,173),(545,471,194),(545,452,218),(545,426,243)],
           [10,11,11,10],44,12,.14)
    a.slot = "body"


def reader_seat(a):
    def stone(x,t,z,u,c):
        weight = stone_fade((1174-t)/28)
        ridge = stone_rock(x,t,z)
        z += c*stone_fade((t-1034)/113)*stone_fade((1168-t)/30)*57
        return x+u*ridge*weight,t,z+c*ridge*weight
    a.loft([(526,705,780,-82,80),(540,678,798,-79,114),(563,652,810,-81,132),
            (625,405,814,-98,170),(694,347,826,-71,202),(752,294,847,-35,241),
            (814,266,852,-34,247),(880,266,844,-41,237),(951,273,820,-43,235),
            (1041,244,841,-31,246),(1111,229,864,-24,278),(1154,219,869,-26,289),
            (1174,228,855,-27,289)],580,1.48,shape=.68,sculpt=stone,strength=1.38)
    # The skirt flows horizontally across her lap, then drops over the rock.
    def hem(x,t,z,u,c):
        slope = stone_fade((t-540)/207)
        front = stone_fade((c+.08)/.9)
        bell = np.exp(-((x-545)/133)**4)
        fall = (125*bell+18*np.cos((x-487)*.024)+12*np.cos(.051*x))
        underside = stone_fade((t-810)/20)
        t = t-slope*front*fall+18*slope*np.cos(7*np.arctan2(u,c))*(1-bell)
        t += (704-t)*underside
        # Lift the cloth over the paired knees on the same continuous surface.
        for knee in (492,602):
            bulge = np.exp(-((x-knee)/59)**2-((t-641)/41)**2)
            z += 31*bulge*front*(1-underside)
        return x,t,z
    a.loft([(512,435,654,-73,111),(529,417,665,-64,121),(569,396,688,-37,164),
            (608,375,707,7,212),(642,369,726,38,235),(682,339,763,50,248),
            (735,294,837,48,267),(784,269,848,48,260),(810,270,833,42,245),
            (815,280,820,40,230),(823,313,793,21,190),(830,379,736,-20,125)],410,1.22,shape=.8,flutes=4.5,sculpt=hem,strength=1.06)
    for levels in [
            [(647,476,515,271,23),(656,462,528,279,53),(673,449,539,294,64),(708,438,550,311,64),
             (734,442,551,310,63),(774,462,551,300,55),(837,465,572,293,54),
             (904,493,586,283,49),(964,528,597,270,42),(1008,549,616,268,36),
             (1055,565,629,271,32)],
            [(648,577,620,267,26),(657,566,631,278,54),(675,558,644,291,62),(713,551,655,299,62),
             (754,552,643,282,55),(817,543,637,245,55),(860,526,625,221,49),
             (939,511,582,214,41),(1029,486,549,211,36)]]:
        a.loft(levels,179,1.39,strength=.78)
    for x,t,z,k in [(521,1095,210,-1),(595,1119,273,1)]:
        a.loft([(t-116,x-19,x+11,z,22),(t-99,x-29,x+28,z,38),
                (t-67,x-35+k*6,x+36+k*6,z+10,48),(t-34,x-40+k*12,x+41+k*12,z+35,67),
                (t-20,x-42+k*14,x+42+k*14,z+40,74),(t-10,x-41+k*15,x+41+k*15,z+38,74),
                (t-2,x-27+k*16,x+29+k*16,z+52,50),(t,x-5+k*16,x+6+k*16,z+55,17)],
               126,1.22,shape=.86,skew=.14*k,strength=.51)


def west_reader():
    global T, collection
    collection = s.objects["西园 · 林间坐像轮廓推定"].users_collection[0]
    a = StoneStudy("reader",W@pose(-85.1,41.73,.464,1.89),.00155,561,1174)
    reader_portrait(a)
    reader_blouse(a)
    reader_book(a)
    reader_seat(a)
    a.carve(dict(body="西园 · 捧书坐像",book="西园 · 坐像手中摊开的书页"),M["西园 · 白石分区精雕"])
    tile, joint = "坐像 · 浅灰白釉条砖", "坐像 · 水泥勾缝"
    grain(tile,"a7ada9","e6e6df",.46,21,.00011)
    grain(joint,"666b67","97998d",.86,25,.00039)
    T = W@pose(-85.1,41.73,.108,1.89)
    for w,depth,z,h in [(1.631,1.327,0,.176),(1.483,1.18,.176,.18)]:
        box(0,0,z,w-.018,depth-.018,h-.01,joint)
        frame = T.copy()
        for j in range(4):
            T = frame@pose(0,0,0,j*pi/2)
            length,d = (w,depth) if j%2==0 else (depth-.026,w)
            num = round(length/.056)
            for k in range(num):
                x = ((k+.5)/num-.5)*length
                box(x,-d/2+.006,z+.0025,length/num-.0048,.012,h-.005,tile)
        T = frame
        n = round(w/.056)
        for j in range(7):
            for k in range(n):
                box(((k+.5)/n-.5)*w,(j-3)*(depth-.026)/7,z+h-.012,
                    w/n-.0045,(depth-.026)/7-.004,.012,tile)
    survey_batch("为学楼西 · 白砖两级台座","scLeft 和 2021 年 1 月冬季视频 · 两级条砖基座",.0014,True)
    T = W


west_reader()
