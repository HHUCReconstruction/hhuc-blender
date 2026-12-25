"""West stair, local +X east, +Y north. See the 2022 association photographs.

The two doors are distinct. The 2F approach and the orientation are known.
Coordinates, landing depth and repetition on other levels are inferred.
"""


class YingcaiWestStair:
    ochre='英才内装 · 黄褐水磨石'
    plinth='英才内装 · 灰水泥踢脚'
    wine='英才内装 · 酒红扶手'
    silver='英才内装 · 灰银栏杆'
    grey='英才内装 · 防火门灰漆'
    jamb='英才内装 · 深灰门框'
    navy='英才内装 · 藏青铁门'
    cream='英才内装 · 米黄柜机'
    red='英才内装 · 消防标贴'
    brass='英才内装 · 黄铜五金'
    x0,x1=6.85,9.78
    door_x=7.61
    north=3.94
    run=.293

    def __init__(self,a):
        self.a=a
        for name,col,r,m in (
                (self.wine,'532129',.248,.09),(self.silver,'999995',.36,.59),
                (self.grey,'767479',.47,.23),(self.jamb,'49474a',.39,.38),
                (self.navy,'1e2b40',.33,.43),(self.cream,'cdad78',.45,.08),
                (self.red,'ad2724',.43,0),(self.brass,'b09155',.31,.73)):
            p=mat(name,col,r,m)
            if name==self.wine:
                p.inputs['Coat Weight'].default_value=.31
                p.inputs['Coat Roughness'].default_value=.21
        grain(self.plinth,'948e88','afa9a6',.6,12,.00028)
        p=mat(self.ochre,'b89370',.437)
        v=node('TexCoord',-1470,30).outputs['Object']
        stone=noise(v,4,-1150,450,4)
        grit=noise(v,168,-1150,80,2)
        chips=ramp(grit,'574532','f9f0df',-810,20,.31,.47)
        link(mult(ramp(stone,'b68f70','d9b994',-820,390),chips,.81),p.inputs[0])
        bump(p,grit,.00024,.26)

    def cap(self,path):
        # An extruded, rolled rectangular grip with mitred turns. Keep the
        # whole return in one continuous skin, even where the slope changes.
        points=[Vector(p) for p in path]
        sections=[]
        for i,p in enumerate(points):
            v=points[min(i+1,len(points)-1)]-points[max(i-1,0)]
            n=Vector((-v.y,v.x,0)).normalized()
            sections.extend(tuple(p+n*dx+Vector((0,0,dz))) for dx,dz in
                ((-.037,-.032),(.037,-.032),(.044,-.025),(.044,.023),
                 (.036,.032),(-.036,.032),(-.044,.023),(-.044,-.025)))
        polygons=[tuple(reversed(range(8))),tuple(range(len(sections)-8,len(sections)))]
        for j in range(0,len(sections)-8,8):
            for i in range(8):
                a,b=j+i,j+(i+1)%8
                polygons.append((a,b,b+8,a+8))
        build(sections,polygons,self.wine)

    def guard(self,x0,x1,y,z):
        span=x1-x0
        for x in np.linspace(x0,x1,round(span/.137)+1):
            box(x,y,z-.018,.017,.019,.964,self.silver)
        for h in (.108,.648):
            box((x0+x1)/2,y,z+h,span,.015,.037,self.silver)
        self.cap([(x0,y,z+.953),(x1,y,z+.953)])

    def flight(self,k,f,t):
        a=self.a
        mid=(f+t)/2
        rise=(t-f)/22
        # Up on the window side towards the east, back west along the north edge.
        a.rect(self.x1,11.47,.315,self.north,mid-.183,.183,self.ochre)
        a.rect(self.x1,11.47,.315,self.north,mid-.199,.016,a.plaster)
        for leg in range(2):
            y=1.238 if not leg else 3.042
            start,d,z=(self.x0,1,f) if not leg else (self.x1,-1,mid)
            end=start+d*10*self.run
            profile=[(start,z-.003),(end,z+10*rise-.003),
                     (end,z+10*rise-.224),(start,z-.224)]
            faces=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
            build([(x,yy,zz) for yy in (y-.874,y+.874) for x,zz in profile],
                  faces if d<0 else [face[::-1] for face in faces],a.plaster)
            for j in range(11):
                x=start+d*j*self.run
                top=z+(j+1)*rise
                if j<10:
                    box(x+d*self.run*.5,y,top-rise-.026,self.run,1.746,rise+.026,self.ochre)
                    for offset in (.035,.057):
                        box(x+d*offset,y,top,.009,1.70,.0017,self.plinth)
                box(x,y,top-rise-.018,.021,1.745,rise-.003,self.plinth)
                box(x,y,top-.022,.032,1.746,.022,self.ochre)
            for edge in (-.811,.811):
                yy=y+edge
                for j in range(21):
                    x=start+d*(j*self.run/2+.026)
                    bottom=z+(j//2+1)*rise
                    height=.94+(j%2)*rise/2
                    box(x,yy,bottom-.012,.019,.018,height,self.silver)
                for extra in (.17,.648):
                    rod((start+d*.026,yy,z+rise+extra),
                        (end+d*.026,yy,z+11*rise+extra),.014,self.silver,8)
                self.cap([(start+d*.026,yy,z+rise+.953),(end+d*.026,yy,z+11*rise+.953)])
        # Round the grip over the centre well on both landings.
        self.cap([(self.x1+.026+.106*cos(u),2.14+.091*sin(u),
                   mid+.953+rise*(u/pi+.5)) for u in np.linspace(-pi/2,pi/2,11)]
                 +[(self.x1-.026,2.231,mid+rise+.953)])
        if k<4:
            next_rise=(a.floors[k+2]-t)/22
            self.cap([(self.x0-.026-.102*cos(u),2.14-.091*sin(u),
                       t+.953+next_rise*(u/pi+.5)) for u in np.linspace(-pi/2,pi/2,11)]
                     +[(self.x0+.026,2.049,t+next_rise+.953)])
        ceiling=(t+a.floors[k+2])/2-.20 if k<4 else a.floors[-1]-.20
        a.fixture(10.59,2.11,ceiling)
        a.light('半层平台',10.59,2.11,ceiling-.15,1.18,.43,34,61)
        ob=flush('英才西梯 · '+str(k+1)+'至'+str(k+2)+'层双跑')
        ob['依据']='东西向，南侧采光，北向出门。上下跑次序、平台尺寸和踏步数推定。'
        ob['层间高差']=t-f
        ob['踏步数']=22

    def landing(self,k,f,t):
        a=self.a
        x=self.x0
        # L-shaped storey slabs; the opening also spans the half-landing.
        for left,right,bottom,top in ((4.24,x,.28,self.north),(4.24,11.47,self.north,6.49)):
            a.rect(left,right,bottom,top,f-.171,.171,self.ochre)
            a.rect(left,right,bottom,top,t-.198,.026,a.plaster)
            for u in np.arange(4.24+.87,right,.87):
                box(u,(bottom+top)/2,f+.0002,.004,top-bottom,.0013,self.plinth)
            for v in np.arange(.46,top,.87):
                if v>bottom:
                    box((left+right)/2,v,f+.0003,right-left,.004,.0015,self.plinth)
        if not k:
            a.rect(x,11.47,.28,self.north,f-.171,.171,self.ochre)
            # Close off low headroom underneath the rising stair.
            box(x+.038,3.03,f,.076,1.81,2.36,a.plaster)
            box(9.16,self.north-.041,f,4.62,.082,1.82,a.plaster)
        else:
            self.guard(x-.026,11.396,4.030,f)
            self.cap([(x-.026-.095*cos(u),3.9415+.0885*sin(u),f+.953)
                      for u in np.linspace(-pi/2,pi/2,11)])
            box(x-.115,3.941,f-.025,.018,.019,.965,self.silver)
        if k==5:
            a.rect(x,11.47,.28,self.north,t-.198,.026,a.plaster)
            global T
            T=a.origin @ pose(x-.04,.36,0,pi/2)
            self.guard(.025,1.872,0,f)
            T=a.origin
        # The stair window is part of the real courtyard facade. Leave it clear.
        for u in (4.329,11.382):
            box(u,3.39,f,.023,6.11,.135,self.plinth)
        sill=f+(.97 if k else .512)
        head=t-(.89 if k else .855)
        box(7.84,.365,f,7.08,.042,sill-f,a.plaster)
        box(7.84,.365,head,7.08,.042,t-head,a.plaster)
        box(7.569,.365,sill,.376,.042,head-sill,a.plaster)
        for lo,hi in ((4.32,7.385),(7.76,11.38)):
            box((lo+hi)/2,.378,sill-.042,hi-lo,.165,.042,self.plinth)
        box(7.84,.367,f,7.04,.031,.135,self.plinth)
        # The landing and stair are separate circuits from the main corridor.
        a.fixture(6.095,4.92,t-.198)
        lamp=a.light('西梯门前',6.095,4.92,t-.351,1.53,.49,36,74)
        lamp.data.color=(.875,.937,1.)

    def wall(self,x0,x1,y,f,h):
        if x1<=x0:
            return
        box((x0+x1)/2,y,f,x1-x0,.16,h,self.a.plaster)
        box((x0+x1)/2,y,f,x1-x0,.192,.141,self.plinth)

    def pane(self,x,y,z,w,h):
        build([(x+dx,y,z+dz) for dx,dz in ((-w/2,0),(w/2,0),(w/2,h),(-w/2,h))],
              [(0,1,2,3)],self.a.clear)

    def fire_door(self,k,f,t):
        global T
        a=self.a
        x,y=self.door_x,6.49
        h=t-f-.171
        for l,r in ((4.24,x-.805),(x+.805,11.47)):
            self.wall(l,r,y,f,h)
        box(x,y,f+2.642,1.61,.16,h-2.642,a.plaster)
        for side in (-1,1):
            box(x+side*.771,y,f,.068,.194,2.65,self.jamb)
            self.pane(x+side*.377,y,f+2.251,.722,.329)
        box(x,y,f+2.183,1.545,.19,.068,self.jamb)
        box(x,y,f+2.579,1.566,.19,.071,self.jamb)
        box(x,y,f+2.251,.042,.107,.329,self.jamb)
        for side in (-1,1):
            # Each leaf sits clear of the opening, swinging towards the stair.
            T=a.origin @ pose(x+side*.738,y-.116,f,-side*radians(7 if side==-1 else 10))
            c=side*.366
            box(c,0,.018,.729,.053,1.414,self.grey)
            box(c,0,1.824,.729,.053,.349,self.grey)
            for q in (-1,1):
                box(c+q*.282,0,1.432,.165,.053,.392,self.grey)
                frame(c,q*.029,1.418,.435,.42,.016,.014,self.jamb)
            self.pane(c,0,1.432,.399,.392)
            for z in (.168,1.044,1.956):
                cyl(0,.009,z,.012,.111,self.brass,10)
            for q in (-1,1):
                box(side*.652,q*.031,.848,.047,.013,.173,a.metal)
                for v in (.882,.98):
                    rod((side*.65,q*.034,v),(side*.65,q*.082,v),.014,a.metal,10)
                rod((side*.65,q*.082,.98),(side*.54,q*.082,.98),.011,a.metal,12)
            if side<0 and k==1:
                box(c,-.03,1.857,.315,.008,.222,self.red)
                a.caption('常闭式防火门',c,-.035,2.015,.263,.043,a.white)
                for offset in (-.093,0,.093):
                    for radius,yy,m in ((.036,-.036,a.white),(.029,-.038,self.red)):
                        rod((c+offset,yy,1.932),(c+offset,yy-.002,1.932),radius,m,18)
                    rod((c+offset-.025,-.041,1.958),(c+offset+.025,-.041,1.906),.004,a.white,6)
            T=a.origin

    def cabinet(self,f):
        a=self.a
        x,y=11.036,6.156
        box(x,y,f,.495,.368,.074,self.jamb)
        box(x,y,f+.058,.524,.419,1.697,self.cream)
        box(x,y-.211,f+.099,.483,.021,.918,self.cream)
        box(x,y-.219,f+1.015,.488,.014,.009,self.jamb)
        box(x,y-.217,f+1.463,.455,.018,.248,self.jamb)
        for i in range(6):
            box(x,y-.234,f+1.477+.041*i,.439,.033,.009,self.brass)
        for dx in (-.094,.02,.122):
            box(x+dx,y-.224,f+1.276,.092,.012,.057,self.jamb)
        box(x+.137,y-.221,f+1.36,.068,.009,.089,a.paint)
        for j in range(9):
            box(x+.264,y-.064,f+.108+.014*j,.004,.178,.006,self.jamb)
        box(x+.265,y-.052,f+1.026,.007,.102,.05,self.jamb)

    def association(self,f,t):
        # Turn left at the lift and continue towards the blue lettering.
        a=self.a
        x,y=YCEntry.gate,YCEntry.gate_wall
        h=t-f-.184
        self.wall(YCEntry.studio_wall,x-.775,y,f,h)
        self.wall(x+.775,6.13,y,f,h)
        # The east bay has the EC reader and an inner door. The grey
        # transverse doors belong to the long corridor, not the laboratory.
        self.wall(9.26,YingcaiLiftLobby.ec_x-.716,y,f,h)
        self.wall(YingcaiLiftLobby.ec_x+.716,15.58,y,f,h)
        box(15.58,12.134,f,.14,6.228,h,a.plaster)
        box(6.13,9.678,f,.14,1.316,h,a.plaster)
        box(x,y,f+2.81,1.55,.16,h-2.81,a.plaster)
        YCEntry.front(a,self,x,y,f)
        a.light('科协门内',x,10.46,t-.539,1.52,.39,19,48)

    def build(self):
        a=self.a
        for k,(f,t) in enumerate(zip(a.floors,a.floors[1:])):
            self.landing(k,f,t)
            self.fire_door(k,f,t)
            if k==1:
                self.cabinet(f)
                self.association(f,t)
            box(11.47,3.386,f,.145,6.23,t-f-.17,a.plaster)
            ob=flush(f'英才西梯 · {k+1}F 平台与北门')
            ob['依据']='二层参考2022入学攻略和2023年6月20日视频。科协在电梯左侧。其他楼层门型、饰面沿用二层推定。'
            if k==1:
                ob['门牌']='A217-1'
                ob['位置']='北侧蓝门朝向 215 前的广场，门轴在电梯厅直角墙西侧，间距按照片推定。'
                ob['侧牌']='大学生创新实践1室、学生科学技术协会'
                ob['基地牌']='物联网工程学院 · 科技攀登计划基地、英才计划基地'
            if k<5:
                self.flight(k,f,t)
        YingcaiLiftLobby(self).build()
