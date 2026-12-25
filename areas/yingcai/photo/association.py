"""A215 and the student association. Positions follow the 2F sketch.
Fixtures are repeated only where the owner confirmed similar blue workplaces.
"""


class YingcaiAssociation:
    cobalt='英才内装 · 科协钴蓝布屏'
    curtain='英才内装 · 水蓝窗帘'
    honey='英才内装 · 橙黄曲木'
    gold='英才内装 · 奖杯镀金'
    warm='英才内装 · 奖状底纸'

    def __init__(self,l):
        self.l,self.a,self.w=l,l.a,l.w
        self.f,self.h=l.f,l.h
        grain(self.cobalt,'194dad','3665d3',.79,68,.00017)
        grain(self.curtain,'86abc9','c3d8eb',.89,39,.00021)
        grain(self.honey,'a65e23','e6ac56',.43,13,.00011)
        mat(self.gold,'ce9945',.215,.88)
        mat(self.warm,'ebe0b5',.72)

    def chair(self,u,v):
        YCEntry.waiting_chair(self.a,u,v)

    def inside_door(self,x,y,angle,studio):
        global T
        old=T
        T=self.a.origin @ pose(x,y,self.f,angle)
        wood=self.l.wood
        a,w=self.a,self.w
        for side in (-1,1):
            box(side*.699,0,0,.076,.183,2.538,wood)
            w.pane(side*.328,0,2.22,.619,.243)
        for z in (2.144,2.462):
            box(0,0,z,1.414,.165,.077,wood)
        box(0,0,2.22,.046,.108,.244,wood)
        box(0,0,2.539,1.483,.139,self.h-2.539,a.plaster)
        base=T
        for side in (-1,1):
            # Open one leaf of the signed door and both to the meeting room.
            swing=0 if studio and side>0 else -side*pi/2
            T=base @ pose(side*.659,0,0,swing)
            c=-side*.328
            box(c,0,.016,.655,.054,2.129,wood)
            for d in (-1,1):
                frame(c,d*.031,.184,.529,1.797,.026,.019,wood)
                box(-side*.588,d*.034,.869,.057,.017,.234,w.silver)
                rod((-side*.588,d*.042,1.021),(-side*.588,d*.092,1.021),.019,w.silver,9)
                rod((-side*.588,d*.092,1.021),(-side*.471,d*.092,1.021),.016,w.silver,9)
            if side==1 and studio:
                box(c,-.033,1.401,.369,.009,.289,a.white)
                box(c,-.039,1.423,.367,.004,.024,a.blue)
                a.caption('科技攀登',c,-.04,1.621,.257,.054,a.blue)
                a.caption('计划工作室',c,-.04,1.533,.293,.052,a.blue)
        T=base
        YCEntry.reader(a,w,-.897,-.093,1.245,not studio)
        T=old

    def hall(self):
        global T
        a,l,w=self.a,self.l,self.w
        base=a.origin @ pose(0,0,self.f)
        # Facing west: studio straight ahead, meeting room on the side.
        west=YCEntry.studio_wall
        T=base @ pose(west,10.466,0,pi/2)
        w.wall(-1.397,-.742,0,0,self.h)
        w.wall(.742,1.39,0,0,self.h)
        T=base
        # Retain the full rectangular meeting room. The photo shows its
        # wood door just beyond the right end of the blue wall lettering.
        meeting=YingcaiNorthRooms.meeting_door
        for left,right in ((west,meeting-.742),(meeting+.742,5.69)):
            w.wall(left,right,11.85,0,self.h)
            box((left+right)/2,11.766,.144,right-left-.005,.010,self.h-.15,YCEntry.paint)
        self.inside_door(west,10.466,pi/2,True)
        self.inside_door(meeting,11.85,0,False)
        a.rect(west+.08,5.62,9.103,11.764,.0014,.0015,YCEntry.floor)
        for xx in np.arange(west+.84,5.57,.88):
            box(xx,10.436,.003,.0025,2.64,.00065,w.plinth)
        # Use the finished face of the return and the meeting jamb.
        YCEntry.lettering(a,west+.08,meeting-.742,11.761)
        self.chair(-4.027,11.415)
        T=base @ pose(YCEntry.gate+2.12,9.143,0,pi)
        for x in (.419,-.384):
            self.chair(x,-.386)
            YCEntry.poster(a,w,x)
        T=base
        box(5.69,10.436,0,.14,2.82,self.h,a.plaster)
        for u in (west+.16,-3.44,-.45,2.54,5.53):
            box(u,10.44,3.066,.295,2.747,.376,a.plaster)
        for u in (-4.935,-1.945,1.045,4.035):
            for y in (9.338,11.493):
                box(u,y,3.066,2.695,.497,.376,a.plaster)
            box(u,10.412,3.242,2.692,1.693,.182,a.plaster)
            cyl(u,10.416,3.156,.142,.089,a.lid,32)
            for x in (-1.113,0,1.113):
                for y in (9.33,11.51):
                    cyl(u+x,y,3.052,.059,.015,w.silver,20)
                    cyl(u+x,y,3.048,.044,.006,a.lid,20)
        a.light('科协前厅灯',-.45,10.413,self.f+2.989,11.16,.627,62,127).data.color=(.938,.969,1.)
        T=a.origin @ pose(5.617,10.422,self.f,-pi/2)
        box(0,-.249,0,1.86,.461,.762,a.paint)
        box(0,-.249,.762,1.88,.487,.024,w.silver)
        w.pane(0,-.477,.786,1.842,.339)
        box(0,-.25,1.124,1.88,.486,.019,w.silver)
        for i in range(5):
            u=-.746+i*.373
            box(u,-.19,1.143,.351,.054,.237,w.wine)
            box(u,-.222,1.166,.314,.012,.196,self.gold)
            box(u,-.23,1.284,.205,.005,.017,w.wine)
        for u in (-.44,.44):
            frame(u,-.023,1.655,.52,.361,.024,.037,w.silver)
            box(u,-.017,1.674,.482,.022,.312,self.warm)
        T=a.origin
        ob=flush('英才科协 · 学术交流中心、等候椅与两侧木门')
        ob['墙字']='物联网工程学院 · 学术交流中心'
        ob['字形依据']='P1010707 开头及 3.6 至 4.1 秒。深蓝烤漆，两端各约一个半字宽，比例与颜色为推定。'

    def entrance215(self):
        global T
        a,l,w=self.a,self.l,self.w
        # Keep the partition endpoints and the workstation aisle fixed.
        # The open half of the door leads to the south side of that aisle.
        y=YCEntry.door215
        T=a.origin @ pose(-6.22,y,self.f,pi/2)
        w.wall(.337-y,-.758,0,0,self.h)
        w.wall(.758,9.025-y,0,0,self.h)
        box(0,-.148,.007,1.515,.304,.002,YCEntry.heel)
        box(0,0,2.645,1.516,.158,self.h-2.645,a.plaster)
        for side in (-1,1):
            box(side*.721,0,0,.081,.174,2.651,l.blue)
        for z in (2.109,2.582):
            box(0,0,z,1.412,.183,.071,l.blue)
        for u in np.linspace(-.661,.661,18):
            for d in (-1,1):
                width=min(.225,.676-u*d)
                rod((u,d*.006,2.18),(u+d*width,d*.006,2.18+width*1.78),.005,w.jamb,6)
        base=T
        for side in (-1,1):
            T=base @ pose(.678*side,0,0,-side*(pi/2 if side>0 else .095))
            u=-.338*side
            box(u,0,.016,.673,.058,2.093,l.blue)
            frame(u,-.032,1.019,.477,.722,.021,.016,l.blue)
            for du in (-.127,.127):
                frame(u+du,-.032,.137,.194,.738,.021,.017,l.blue)
            box(-side*.588,-.041,.857,.066,.021,.226,w.brass)
            rod((-side*.588,-.081,1.),(-side*.461,-.081,1.),.016,w.brass)
            if side>0:
                box(u,-.046,1.396,.178,.003,.25,a.white)
                a.caption('随手关门',u,-.048,1.531,.133,.031,w.jamb,depth=.0006)
        T=base
        pts=[(.068*cos(u),-.096,2.144+.027*sin(u)) for u in np.linspace(0,tau,30,endpoint=False)]
        build(pts,[tuple(range(30))],w.brass)
        a.caption('215',0,-.097,2.144,.079,.029,a.dark)
        # STC is fixed to the projecting face of the white pier. The grey
        # skirting wraps both cheeks, meeting the adjacent wall plinth.
        u=YCEntry.pier215-y
        depth=YCEntry.projection215
        box(u,-.08-depth/2,0,YCEntry.pier_width,depth,self.h,a.plaster)
        box(u,-.096-depth/2,0,YCEntry.pier_width+.02,depth,.141,w.plinth)
        T=base @ pose(u-1.074,-depth,0)
        box(1.074,-.092,2.168,.602,.024,.435,YCEntry.zinc)
        frame(1.074,-.106,2.177,.584,.417,.004,.004,YCEntry.border)
        YCEntry.mark(a,'STC联合',1.074,-.1045,2.39,.41,.048,YCEntry.pen)
        YCEntry.mark(a,'联合实验室',1.074,-.1045,2.331,.204,.04,YCEntry.pen)
        a.caption('STC micro',.893,-.105,2.536,.171,.035,YCEntry.pen,depth=.001)
        a.caption('宏晶科技',.893,-.105,2.498,.141,.027,YCEntry.pen,depth=.001)
        a.caption('河海大学',1.249,-.105,2.524,.179,.045,YCEntry.pen,depth=.001)
        a.caption('STC High Performance MCU Joint Laboratory',1.074,-.105,2.233,.485,.019,YCEntry.pen,depth=.001)
        T=base
        YCEntry.fin(a,w,-.913,-.081,0,'大学生创新实践3室','215',2.064)
        T=a.origin

    def certificates(self,width):
        global T
        old=T
        a,w=self.a,self.w
        T=old @ pose(width-.027,0,0,-pi/2)
        # The two runs in the video are separated by an unframed wall pier.
        for start,n in ((.299,7),(4.614,8)):
            for i in range(n):
                for j in range(5):
                    u,z=-start-.422*i,1.457+j*.296
                    box(u,0,z,.388,.031,.265,a.dark)
                    box(u,-.019,z+.014,.359,.009,.237,self.warm if (i+j)%4 else a.white)
                    box(u,-.025,z+.182,.119,.003,.011,w.wine)
                    for k in range(4):
                        box(u,-.025,z+.068+.022*k,.221-.012*(k%2),.003,.003,w.plinth)
                    rod((u+.099,-.025,z+.051),(u+.099,-.029,z+.051),.018,w.red,16)
        T=old

    def studio(self,south):
        global T
        a,w=self.a,self.w
        if south:
            self.entrance215()
        YingcaiWorkrooms(self).build(south)
        ob=flush('英才科协 · '+('215大创基地与蓝色工位' if south else '科技攀登计划工作室与证书墙'))
        ob['工位组数']=8 if south else sum(map(len,YingcaiStudioDetail.rings))
        if not south:
            ob['工位排数']=len(YingcaiStudioDetail.rings)
            ob['单回宽度米']=YingcaiStudioDetail.width
            ob['桌牌牌头']='信息学部物联网工程学院学生科协'
            ob['部门排布']='；'.join(YingcaiStudioDetail.rows)
            ob['电子工作台']='证书墙下，绿色防静电台垫、双目显微镜、焊台与烙铁架。设备型号、数量、走线和桌牌英文推定。'
        ob['说明']=('参照科协推定 215 两列各四组，只标近照中的 N5、N6。'
                  if south else '对照入门左侧实拍和 P1010707。从木门向里，左右各四个回形工位，开口朝中央通道。前两排共七块部门牌，第二排右侧为主席团整回，第三、四排不挂牌。')
        ob['推定']='尺寸、柱距、未拍全的编号、凳数和工位开口。'
        if south:
            ob['门牌']='215'
            ob['侧牌']='大学生创新实践3室'
            ob['定位']='面向 215 从左到右为蓝门、STC 牌、ESTA，同向朝东。南侧机电题字墙与北侧科协入口分列两侧。进深为推定。'

    def build(self):
        yingcai_join_return(self.a)
        self.hall()
        self.studio(False)
        self.studio(True)
        yingcai_meeting(self)
        YingcaiCoffee(self).build()
