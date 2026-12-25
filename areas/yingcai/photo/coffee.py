"""Yingcai 2F. Walk west out of EC, then turn left into the coffee room.

The exterior windows retain their original position. Room spans, the opening sizes
and furniture spacing are estimated. The sidelight faces the corridor.
"""
class YingcaiCoffee:
    cane='英才内装 · 黑褐藤编'
    glint='英才内装 · 藤条亮边'
    camel='英才内装 · 驼色绒面'
    wood_top='英才内装 · 咖啡屋清漆浅木桌面'
    black_frame='英才内装 · 咖啡屋黑漆桌腿'
    ink='英才内装 · 咖啡墙贴'
    charcoal='英才内装 · 茶色玻璃台面'
    def __init__(self,area):
        self.a,self.w,self.l,self.area=area.a,area.w,area.l,area
        # East wall is on the left when entering. All furnishings below
        # use their physical dimensions, including the circular table.
        self.base=self.a.origin @ pose(YingcaiNorthRooms.ec_wall-.07,19.34,self.l.f,pi)
        self.h=self.l.h-.028
        grain(self.cane,'171614','352e29',.46,75,.00021)
        mat(self.glint,'484039',.368)
        p=grain(self.camel,'825125','b17e47',.76,57,.00011)
        p.inputs['Sheen Weight'].default_value=.29
        # The same jamb and reveal define the sill and the desk below it.
        r=YingcaiNorthRooms
        self.sill=(r.coffee_door+.53,r.ec_wall-.21)
        mat(self.black_frame,'212224',.405,.24)
        p=mat(self.wood_top,'cb9e68',.355,.0)
        p.inputs['Coat Weight'].default_value=.285
        p.inputs['Coat Roughness'].default_value=.225
        uv=node('TexCoord',-1450,60).outputs['UV']
        scale=node('VectorMath',-1240,85)
        scale.operation='MULTIPLY'
        scale.inputs[1].default_value=(3.5,102.,1.)
        link(uv,scale.inputs[0])
        grainline=noise(scale.outputs[0],1,-924,140,3.5)
        link(ramp(grainline,'b88c59','e1bd88',lo=.20,hi=.82),p.inputs['Base Color'])
        bump(p,grainline,.000061,.23)
        mat(self.ink,'482628',.66)
        mat(self.charcoal,'302827',.16,.21)

    def timber(self,x,y,angle,opened,*,far_hinge=False):
        global T
        a,l,w=self.a,self.l,self.w
        T=a.origin @ pose(x,y,l.f,angle)
        for i in (-1,1):
            box(i*.494,0,0,.073,.184,2.205,l.wood)
        box(0,0,2.134,.993,.188,.071,l.wood)
        box(0,0,2.205,1.061,.14,l.h-2.205,a.plaster)
        # Hinged away from the walking line, parked along the jamb.
        hinge=.454 if (angle==pi or far_hinge) and opened else -.454
        T=T @ pose(hinge,0,0,pi/2 if opened else 0)
        box(.454,0,.012,.906,.052,2.121,l.wood)
        for side in (-1,1):
            frame(.455,side*.028,.149,.754,1.843,.023,.014,l.wood)
            box(.821,side*.033,.863,.053,.019,.203,w.silver)
            rod((.821,side*.039,1),(.821,side*.092,1),.016,w.silver)
            rod((.821,side*.092,1),(.712,side*.092,1),.015,w.silver)
        T=a.origin @ pose(0,0,l.f)

    def passage(self):
        global T
        a,w,l=self.a,self.w,self.l
        T=a.origin @ pose(0,0,l.f)
        # The window-side exit is distinct from both entrance doors.
        # From here the outer ribbon windows are on the walker's right.
        r=YingcaiNorthRooms
        # Keep the open leaf along the outside sill, clear of the sidelight.
        self.timber(r.ec_wall,20.049,pi/2,True,far_hinge=True)
        self.timber(r.coffee_door,19.41,pi,True)
        self.timber(r.office_door,19.41,pi,False)
        self.timber(r.meeting_wall,20.049,pi/2,True)
        for x0,x1 in ((r.meeting_wall+.07,r.office_door-.53),
                      (r.office_door+.53,r.coffee_wall-.07),
                      (r.coffee_wall+.07,r.coffee_door-.53),
                      (r.ec_wall-.21,r.ec_wall-.07)):
            w.wall(x0,x1,19.41,0,self.h)
        box(r.coffee_wall,17.091,0,.14,4.632,self.h,a.plaster)
        box(r.coffee_wall,14.799,0,2*r.side_pitch,.142,self.h,a.plaster)
        box(12.746,15.695,0,.087,10.02,self.h,a.plaster)
        box(r.meeting_wall,20.68,0,.14,.203,self.h,a.plaster)
        # Unbroken EC partition from the lift return up to the timber door.
        # There is no glazing between the laboratory and the coffee room.
        for y0,y1 in ((11.983,19.519),(20.579,20.764)):
            box(r.ec_wall,(y0+y1)/2,0,.14,y1-y0,self.h,a.plaster)
        # From the corridor facing south this light is left of the door.
        # The opening shares the door head and clears the varnished top.
        x0,x1=self.sill
        mid=(x0+x1)/2
        width=x1-x0
        w.wall(x0,x1,19.41,0,.869)
        box(mid,19.41,2.205,width,.16,self.h-2.205,a.plaster)
        box(mid,19.394,.869,width,.222,.035,a.paint)
        frame(mid,19.409,.904,width,1.301,.035,.104,w.silver)
        frame(mid,19.408,.939,width-.07,1.231,.022,.047,w.jamb)
        w.pane(mid,19.41,.96,width-.112,1.189)
        box(mid,19.38,1.873,width-.1,.046,.028,w.jamb)
        for x in (r.office_door,r.coffee_mid):
            a.fixture(x,20.071,self.h-.019)
        a.light('EC窗廊',r.coffee_wall,20.071,l.f+self.h-.188,4.94,.36,62,118).data.color=(.904,.95,1.)
        # The office has a distinct enclosed shell. Its contents are unknown.
        box(r.office_door,14.908,.012,r.side_width,.067,.109,a.trim)
        T=a.origin
        ob=flush('英才科协 · EC窗边木门与咖啡屋外廊')
        ob['办公室及咖啡屋净宽']=r.side_pitch-.14
        ob['内窗']='咖啡屋门旁朝北开向窗廊，EC 一侧为实墙。'
        ob['二室净深']=4.46
        ob['走向']='进 EC 面向北窗，左墙木门向西通到外廊，右侧是外墙窗，左侧依次为咖啡屋、办公室。直行通会议室后门。位置关系由校友确认，门宽、门扇开启方向和分隔推定。'

    @staticmethod
    def strip(points,r,m,segments=7):
        for p,q in zip(points,points[1:]):
            rod(p,q,r,m,segments)

    def window_table(self):
        global T
        l,r=self.sill
        T=self.a.origin @ pose((l+r)/2,19.097,self.l.f)
        w,d=r-l-.030,.417
        # A thin clear finish over a continuous board. The perimeter has
        # 9 mm corner radii and a small eased edge above and below.
        rings=[]
        for z,inset in ((.734,.0025),(.7365,0),(.7595,0),(.762,.0025)):
            ring=[]
            for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
                for i in range(5):
                    t=k*pi/2+i*pi/8
                    ring.append((sx*(w/2-.009)+(.009-inset)*cos(t),
                                 sy*(d/2-.009)+(.009-inset)*sin(t),z))
            rings.append(ring)
        for cap in (rings[0][::-1],rings[-1]):
            build(cap,[tuple(range(20))],self.wood_top,[(x+w/2,y+d/2) for x,y,z in cap])
        for a,b in zip(rings,rings[1:]):
            build(a+b,[(i,(i+1)%20,(i+1)%20+20,i+20) for i in range(20)],self.wood_top)
        # Four black square legs, inset aprons, and thin protective feet.
        dx,dy=w/2-.055,d/2-.048
        for x in (-dx,dx):
            for y in (-dy,dy):
                box(x,y,0,.032,.032,.009,self.black_frame)
                box(x,y,.009,.030,.030,.725,self.black_frame)
            box(x,0,.695,.021,2*dy-.03,.039,self.black_frame)
        for y in (-dy,dy):
            box(0,y,.695,2*dx-.03,.021,.039,self.black_frame)

    def woven(self):
        global T
        a=self.a
        self.window_table()
        hub=a.origin @ pose(3.98,18.045,self.l.f,pi)
        T=hub
        # Round, low-profile basket table. Separate woven top, rim and shelf.
        cyl(0,0,.465,.397,.038,self.cane,56)
        cyl(0,0,.147,.294,.029,self.cane,48)
        for z,r in ((.148,.296),(.178,.294),(.43,.368),(.456,.39),(.49,.399)):
            self.strip([(r*cos(t),r*sin(t),z) for t in np.linspace(0,tau,49)],.008,self.glint)
        for i in range(48):
            u=tau*i/48
            rod((.285*cos(u),.285*sin(u),.169),(.381*cos(u+.13),.381*sin(u+.13),.466),.0055,self.cane,6)
        for i in range(4):
            u=i*pi/2
            rod((.325*cos(u),.325*sin(u),.006),(.294*cos(u),.294*sin(u),.466),.023,self.cane)
        for j in range(-23,24):
            x=j*.0163
            y=sqrt(.391**2-x*x)
            rod((x,-y,.505),(x,y,.505),.005,self.glint,6)
            rod((-y,x,.506),(y,x,.506),.0055,self.cane,6)
        for i in range(4):
            # Concave basket backs face the table. Flatten the lip at the arms.
            T=hub @ pose(0,0,0,pi/4+i*pi/2) @ pose(0,.692)
            for sx in (-1,1):
                for sy in (-1,1):
                    rod((sx*.205,sy*.189,.007),(sx*.159,sy*.16,.403),.015,a.dark)
                rod((sx*.195,-.172,.398),(sx*.245,-.1,.624),.014,self.cane)
            cyl(0,0,.384,.235,.042,self.cane,40)
            for j in range(-12,13):
                x=.017*j
                y=sqrt(.228**2-x*x)
                rod((x,-y,.426),(x,y,.426),.006,self.glint,6)
                rod((-y,x,.427),(y,x,.427),.005,self.cane,6)
            def seat(t,v,off=0):
                r=.222+v*.045+off
                return (r*sin(t),r*cos(t)-.005,.406+v*(.255+.204*cos(t)))
            ts=np.linspace(-1.935,1.935,41)
            for j,t in enumerate(ts):
                rod(seat(t,0),seat(t,1),.0062,self.cane,6)
            for j in range(23):
                v=j/22
                pts=[seat(t,v,.004*(-1)**(k+j)) for k,t in enumerate(ts)]
                self.strip(pts,.012 if j in (0,22) else .0056,
                           self.glint if j%4==1 else self.cane,6)
        T=a.origin
        ob=flush('英才科协 · 咖啡屋四把藤椅、矮圆藤桌与黄桌')
        ob['数量']='四把黑色藤椅，一张矮圆藤桌，一张浅木清漆面黑腿长桌'
        ob['依据']='浅木清漆桌面与朝走廊的内窗台近等长，四条黑腿。藤条编法、桌椅尺寸和间距推定。'

    def sofa(self,x,y,angle,n):
        global T
        T=self.base @ pose(x,y,0,angle)
        def math_squircle(v):
            return copysign(abs(v)**.675,v)
        # Upholstered shell over a recessed dark foot and cream plinth.
        for j in range(n):
            u=(j-(n-1)/2)*.786
            for dx in (-.273,.273):
                for dy in (-.216,.216):
                    cyl(u+dx,dy,0,.042,.097,self.a.dark,12)
            for rings,material in (
                    (((.334,.308,.071),(.369,.337,.093),(.379,.34,.252),(.367,.329,.285)),self.w.cream),
                    (((.357,.329,.265),(.391,.357,.304),(.391,.36,.368),(.368,.345,.413),
                      (.238,.211,.439),(.093,.09,.441)),self.camel)):
                pts=[(u+rx*math_squircle(cos(t)),ry*math_squircle(sin(t))-.023,z) for rx,ry,z in rings for t in np.linspace(0,tau,32,endpoint=False)]
                faces=[tuple(reversed(range(32))),tuple(range(len(pts)-32,len(pts)))]
                for i in range(len(rings)-1):
                    for k in range(32):
                        a=32*i+k
                        b=32*i+(k+1)%32
                        faces.append((a,b,b+32,a+32))
                build(pts,faces,material)
        # Continuous wrap with a scalloped crest and radiused upholstered edge.
        path=[]
        for k in range(57):
            u=k/56
            t=(u-.5)*3.97
            x=.391*sin(t)+(n-1)*.393*max(-1,min(1,t*1.62))
            y=.341*cos(t)
            z=.479+.391*max(0,cos(.78*t))**.78-.084*(n-1)*exp(-t*t*9)
            path.append((x,y,z))
        pts=[]
        for k,(x,y,z) in enumerate(path):
            p,q=path[max(k-1,0)],path[min(k+1,56)]
            dx,dy=Vector((p[1]-q[1],q[0]-p[0])).normalized()
            for d,zz in ((.04,.222),(.061,z-.09),(.045,z-.02),(.012,z),(-.04,z-.012),
                         (-.065,z-.052),(-.082,.362),(-.044,.232)):
                pts.append((x+d*dx,y+d*dy,zz))
        faces=[(i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k) for i in range(56) for k in range(8)]
        faces.extend((tuple(reversed(range(8))),tuple(range(448,456))))
        build(pts,faces,self.camel)
        T=self.base

    def mural(self):
        global T
        a,w=self.a,self.w
        from pathlib import Path

        # Image-generated transparent transfers, based on the two supplied
        # views. Keep their unprinted areas clear of paint and reflections.
        def transfer(asset,label):
            name='英才内装 · '+label
            p=mat(name,'ffffff',.73)
            img=bpy.data.images.load(str(Path(__file__).parent/'refs'/asset),check_existing=True)
            img.alpha_mode='STRAIGHT'
            if not img.packed_file:
                img.pack()
            tex=node('TexImage',-520,265)
            tex.image=img
            tex.extension='CLIP'
            link(tex.outputs['Color'],p.inputs['Base Color'])
            link(tex.outputs['Alpha'],p.inputs['Alpha'])
            M[name]['HHUC_wall_transfer']=asset
            return name

        def sheet(a,b,bottom,top,material,left=0.,right=1.):
            build([(*a,bottom),(*b,bottom),(*b,top),(*a,top)],[(0,1,2,3)],material,
                  [(left,0),(right,0),(right,1),(left,1)])

        # Artwork coordinates are relative to the office partition.
        T=a.origin @ pose(YingcaiNorthRooms.coffee_wall,0,self.l.f)
        dream=transfer('yingcai-dream.png','创梦字与飞鸟墙贴')
        tree=transfer('yingcai-tree.png','双树干与空相框墙贴')
        # One continuous UV run. The end of the cord and the last bird
        # wrap onto the sofa wall. The other decal begins beyond them.
        corner=(3.166,14.874)
        sheet((3.166,17.138),corner,.385,2.902,tree,0.,.845)
        sheet(corner,(2.784,14.874),.385,2.902,tree,.845,1.)
        sheet((2.783,14.874),(.685,14.874),1.064,2.735,dream)
        # Physical surface conduit and recessed cover, outside the lettering.
        self.strip([(3.16,14.891,3.02),(.672,14.891,3.02),
                    (.672,14.891,1.985)],.009,a.paint)
        box(.672,14.902,1.553,.153,.058,.441,w.cream)
        for z in (1.601,1.793):
            box(.672,14.935,z,.124,.012,.119,self.area.honey)
            for j in range(5):
                box(.672,14.943,z+.021+j*.018,.088,.002,.004,self.ink)
        # Freestanding white frames beside the mural have blank
        # mounts. No photos, campus prints or synthetic people are inserted.
        for i,(y,z) in enumerate(((17.27,2.20),(17.56,2.09),(17.32,1.94),
                                  (17.67,1.82),(17.43,1.62),(17.72,1.41))):
            width=.185 if i!=4 else .263
            box(3.153,y,z,width*.125,width,width*.772,a.paint)
            box(3.138,y,z+.012,.012,width-.024,width*.772-.024,a.white)
        T=self.base

    def lounge(self):
        global T
        a,w=self.a,self.w
        T=self.base
        self.sofa(1.55,4.034,0,2)
        self.sofa(.48,3.205,1.24,1)
        self.sofa(2.62,3.205,-1.24,1)
        # Tall carved side stands, low dark glazed coffee table, shelf and counter.
        for x in (.316,2.784):
            box(x,4.046,1.014,.342,.328,.04,a.oak)
            for dx in (-.133,.133):
                for dy in (-.124,.124):
                    box(x+dx,4.046+dy,0,.032,.032,1.021,a.oak)
                box(x+dx,4.046,.879,.032,.249,.071,a.oak)
            for i in range(7):
                box(x-.113+i*.038,3.914,.905,.014,.014,.113,a.oak)
        for x in (1.013,2.087):
            for y in (2.798,3.278):
                box(x,y,.006,.036,.035,.394,w.jamb)
        box(1.55,3.038,.105,1.093,.501,.024,a.oak)
        box(1.55,3.038,.399,1.197,.585,.035,self.charcoal)
        for x in (.047,.417):
            box(x,2.357,0,.024,.552,.948,a.paint)
        for z in (.05,.359,.659,.916):
            box(.233,2.357,z,.371,.554,.03,a.paint)
        # The counter and its rounded end share a single top face. Keep it
        # behind the south-east cane chair, clear of its woven back.
        end=[(1.032+.189*cos(t),2.351+.189*sin(t)) for t in np.linspace(-pi/2,pi/2,25)]
        poly([(.034,2.162),*end,(.034,2.540)],.956,.035,self.charcoal)
        cyl(.962,2.351,0,.049,.961,w.silver,24)
        cyl(.962,2.351,.006,.182,.027,w.silver,32)
        cyl(.962,2.351,.662,.227,.024,a.paint,32)
        # Beam, exposed clips and fluorescent tube above each seating group.
        box(1.55,2.19,self.h-.258,3.099,.241,.257,a.plaster)
        for x in (.114,2.986):
            box(x,2.231,self.h-.18,.226,4.46,.18,a.plaster)
        for y in (1.057,3.257):
            box(1.55,y,self.h-.071,1.306,.097,.066,a.paint)
            rod((.933,y,self.h-.086),(2.167,y,self.h-.086),.021,YingcaiECLab.tube,14)
            for x in (.918,2.182):
                box(x,y,self.h-.105,.034,.071,.056,w.silver)
            rod((2.194,y,self.h-.037),(2.875,y,self.h-.037),.011,a.paint,8)
        for x in (.037,3.063):
            rod((x,.084,3.021),(x,4.398,3.021),.014,a.paint)
            for j in range(6):
                box(x,.282+.662*j,2.993,.076,.022,.055,w.cream)
        a.light('咖啡屋日光管',YingcaiNorthRooms.coffee_mid,17.15,self.l.f+self.h-.337,1.91,2.926,116,188).data.color=(.919,.95,1.)
        self.mural()
        T=a.origin
        ob=flush('英才科协 · 咖啡屋创梦墙、弧背沙发、吧台与灯管')
        ob['依据']='实拍引导生成正墙创梦与侧墙双树干墙贴，照片绳绕过墙角，所有相框留空。'

    def build(self):
        self.passage()
        self.woven()
        self.lounge()
