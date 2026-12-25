"""Only 2F. Layout confirmed in the 2023-06-20 and 2023-05-29 phone videos.

Looking north from the west stair: association to the left, recessed lift in
front, EC to the right. The open cross-corridor doors lead east, past EC.
"""
class YingcaiLiftLobby:
    ec_x=10.57
    inox='英才内装 · 电梯细拉丝'
    blue='英才内装 · EC蓝漆'
    wood='英才内装 · EC深色木门'
    ochre='英才内装 · 层牌赭黄'
    glow='英才内装 · 电梯红数码'
    led='英才内装 · 门禁绿灯'
    lime='英才内装 · 吊顶旧底灰'

    def __init__(self,west):
        self.w=west
        self.a=west.a
        self.f,self.t=self.a.floors[1:3]
        self.h=self.t-self.f-.184
        p=mat(self.inox,'a5a19a',.372,.81)
        (p.inputs.get('Anisotropic IOR Level') or p.inputs['Anisotropic']).default_value=.38
        grain(self.wood,'452223','744537',.4,11,.00018)
        mat(self.blue,'205482',.358,.34)
        mat(self.ochre,'c7914c',.47,.18)
        mat(self.lime,'c9c1b3',.91)
        for name,col in ((self.glow,'ed4330'),(self.led,'3cc475')):
            p=mat(name,col,.38)
            p.inputs['Emission Color'].default_value=rgb(col)
            p.inputs['Emission Strength'].default_value=2.1

    def lift(self):
        w,a,f=self.w,self.a,self.f
        x,y=7.61,10.26
        # Flush side returns at the corridor; stainless reveal set back inside.
        w.wall(6.13,x-.714,y,f,self.h)
        w.wall(x+.714,9.26,y,f,self.h)
        box(x,y,f+2.31,1.43,.16,self.h-2.31,a.plaster)
        for sign in (-1,1):
            box(x+sign*.638,y-.071,f,.162,.255,2.31,self.inox)
            box(x+sign*.279,y+.052,f+.018,.549,.049,2.115,self.inox)
            box(x+sign*.555,y+.026,f+.011,.013,.038,2.132,w.jamb)
            box(x+sign*.539,y+.02,f+.012,.009,.014,2.115,a.metal)
        box(x,y+.086,f,1.154,.026,2.158,a.dark)
        box(x,y-.069,f+2.13,1.439,.263,.186,self.inox)
        box(x,y-.089,f+.001,1.11,.34,.009,self.inox)
        for v in (y-.166,y-.129,y-.092):
            box(x,v,f+.009,1.109,.009,.002,a.dark)
        rod((x,y-.081,f+2.529),(x,y-.099,f+2.529),.119,self.ochre,40)
        a.caption('2F',x,y-.101,f+2.528,.131,.129,w.jamb)
        # Call plate, indicator, warning sticker and the blue-edged notice.
        u=x+.639
        box(u,y-.203,f+.951,.111,.018,.588,a.metal)
        box(u,y-.214,f+1.25,.076,.008,.247,a.dark)
        a.caption('2',u,y-.22,f+1.319,.039,.064,self.glow)
        for j in (-1,1):
            rod((u+.023*j,y-.222,f+1.435),(u,y-.222,f+1.413),.005,self.glow,8)
            rod((u,y-.216,f+1.073+.055*j),(u,y-.224,f+1.073+.055*j),.023,a.dark,16)
        box(u,y-.206,f+1.535,.109,.009,.154,self.ochre)
        a.caption('注意',u,y-.212,f+1.617,.081,.046,w.red)
        box(x+1.05,y-.096,f+1.17,.488,.025,1.02,a.white)
        for v in (1.195,2.082):
            box(x+1.05,y-.112,f+v,.484,.009,.081,a.blue)
        a.caption('电梯安全须知',x+1.05,y-.119,f+2.122,.401,.052,a.white)
        for j in range(15):
            box(x+1.042,y-.111,f+1.318+.049*j,.394-.021*(j%3),.006,.006,w.silver)
        # Corner conduit turns into the recess instead of passing through it.
        for i in range(4):
            d=.095+.029*i
            z=f+2.805+.038*i
            path=[(.33,9.02-d),(6.13+d,9.02-d),(6.13+d,y-d),(9.26-d,y-d),
                  (9.26-d,9.02-d),(13.03,9.02-d)]
            for (u,v),(u1,v1) in zip(path,path[1:]):
                rod((u,v,z),(u1,v1,z),.014 if i<3 else .008,a.paint if i!=2 else w.jamb,9)
        for u in np.arange(6.4,9.23,.58):
            box(u,y-.136,f+2.775,.019,.188,.024,a.metal)
        for u in (6.14,9.256):
            box(u,7.813,f+2.942,.276,2.683,self.h-2.942,a.plaster)
        # Local flaking in the video occurs on the beam soffit and the lid.
        rng=np.random.default_rng(62023)
        for j in range(19):
            u,v=rng.uniform(6.38,9.045),rng.uniform(6.69,8.85)
            z=f+self.h-.016
            if j%3==0:
                u,z=6.14,f+2.94
            outline=[]
            for angle in np.linspace(0,tau,25,endpoint=False):
                r=rng.uniform(.6,1.04)
                outline.append((u+r*(.102 if j%3==0 else .184)*cos(angle),v+.129*r*sin(angle)))
            poly(outline,z,.0024,self.lime)

    def signs(self):
        import json
        global T
        a,w,f=self.a,self.w,self.f
        yingcai_exchange_square(self)
        yingcai_base_walls(self)
        T=a.origin
        # Low extinguisher cupboard against the outside corner, above it a
        # double-sided projecting locator. Neither crosses the clear route.
        x,y=5.82,8.794
        box(x,y,f+.037,.421,.208,.537,w.red)
        box(x,y,f+.572,.442,.225,.036,w.red)
        box(x,y-.109,f+.086,.387,.014,.449,w.jamb)
        box(x,y-.12,f+.098,.368,.016,.423,w.red)
        box(x,y-.13,f+.342,.302,.006,.099,a.white)
        a.caption('灭火器箱',x,y-.134,f+.391,.248,.056,w.red)
        for side in (-1,1):
            box(x+side*.169,y,f+.008,.039,.162,.049,w.jamb)
            box(x+side*.211,y,f+.463,.014,.091,.035,a.metal)
        T=a.origin @ pose(6.035,8.839,f,pi/2)
        box(0,0,2.133,.238,.023,.241,w.red)
        for sd in (-1,1):
            a.caption('灭火器',0,-sd*.014,2.253,.191,.074,a.white,sd)
            box(0,-sd*.017,2.171,.149,.006,.009,a.white)
        T=a.origin
        # A217-1 has two projecting signs and a printed floor directory.
        # Their brackets and the access terminal are part of its door assembly.
        # Green evacuation markings are flush with the terrazzo.
        for u,sgn in ((4.09,1),(8.11,-1),(8.78,1),(15.38,-1)):
            v=7.61
            box(u,v,f+.0078,.616,.315,.0012,a.green)
            pts=[(-.24,-.042),(.051,-.042),(.051,-.095),(.232,0),(.051,.095),(.051,.042),(-.24,.042)]
            poly([(u+sgn*dx,v+dy) for dx,dy in pts],f+.0091,.001,a.white)

    def corridor(self):
        global T
        a,w,f=self.a,self.w,self.f
        a.rect(.31,15.58,6.49,9.02,f+.0045,.002,w.ochre)
        a.rect(6.2,9.19,9.02,10.188,f+.001,.0055,w.ochre)
        for u in np.arange(.757,15.58,.87):
            box(u,7.755,f+.0066,.004,2.523,.001,w.plinth)
        for v in (6.55,7.42,8.29):
            box(7.945,v,f+.0066,15.268,.004,.001,w.plinth)
        for u in (6.214,9.176):
            box(u,9.574,f,.024,1.116,.147,w.plinth)
        # Eastward grey double doors, both open towards the lift lobby.
        T=a.origin @ pose(14.31,7.755,f,-pi/2)
        for side in (-1,1):
            box(side*1.106,0,0,.313,.17,2.794,a.plaster)
            box(side*.934,0,.007,.062,.204,2.712,w.jamb)
            box(side*.902,-.464,.021,.059,.892,2.131,w.grey)
            box(side*.858,-.824,.924,.023,.058,.173,a.metal)
            rod((side*.83,-.838,1.022),(side*.83,-.705,1.022),.018,a.metal,10)
            w.pane(side*.466,0,2.239,.873,.396)
            rod((side*.73,-.061,2.182),(side*.875,-.375,2.148),.009,a.dark,9)
        box(0,0,2.165,1.917,.19,.074,w.jamb)
        box(0,0,2.634,1.928,.184,.078,w.jamb)
        box(0,0,2.239,.053,.126,.397,w.jamb)
        box(0,0,2.712,2.535,.169,self.h-2.712,a.plaster)
        box(0,0,.0066,1.864,.339,.0025,w.plinth)
        T=a.origin
        # Continuous suspended tile ceiling and luminous panels seen beyond.
        for u in (14.44,22.12,29.80,37.48):
            box(u+3.838,7.755,f+2.835,7.68,2.392,.045,a.paint)
        for u in np.arange(14.45,45.16,.61):
            box(u,7.755,f+2.82,.014,2.394,.016,a.metal)
        for v in (7.13,7.755,8.38):
            box(29.79,v,f+2.819,30.70,.013,.016,a.metal)
        for u in np.arange(15.97,45.08,4.88):
            box(u,7.755,f+2.788,.587,.581,.032,a.lid)
            for i in range(6):
                box(u-.265+i*.106,7.755,f+2.777,.009,.575,.016,a.metal)
        # Keep the emitting rectangle under the tubes, clear of the downstand.
        # A full-bay light intersects the beam and paints a false strip on it.
        a.light('蓝字墙前',-2.98,6.08,self.t-.34,1.12,.24,38,94)
        a.light('内廊吊顶灯',18.14,7.755,f+2.723,8.08,.54,54,97)

    def partitions(self):
        # The opening beside the AC belongs on the return at the north windows.
        # This earlier stretch backs the meeting room and has no doorway.
        box(9.26,10.54,self.f,.14,3.04,self.h,self.a.plaster)
        # Back of the lift is the south edge of the widened laboratory.
        wall=YingcaiNorthRooms.ec_wall+.07
        box((wall+9.26)/2,12.054,self.f,9.26-wall,.142,self.h,self.a.plaster)

    def build(self):
        self.partitions()
        self.lift()
        self.signs()
        self.corridor()
        ob=flush('英才电梯厅 · 二层电梯、蓝字墙与东向过道')
        ob['朝向']='西墙 215 门右为贴墙方柱，STC 牌在柱面，隔一段白墙后为 ESTA。南墙机电题字，北墙科协蓝门。南向窗廊长度按楼体推定。'
        ob['题字']='大学生创新创业实践基地 · ESTA；学生创新与创业训练基地 · 机电工程学院'
        ob['标志']='根据 20220402_104648 录像和 215 门口照片分别生图，沿透明轮廓生成 ESTA 和机电训练基地立体标志。'
        ob['依据']='20230620_112442 和 20230529_215026。电梯为闭合静态门，层高、退入深度及间距推定。'
        yingcai_ec_entry(self)
        YingcaiAssociation(self).build()
