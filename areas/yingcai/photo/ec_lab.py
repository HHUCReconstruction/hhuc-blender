"""A217-2. Furniture uses local coordinates so the room can be re-aligned.

In the sketch north points to the right. Facing north from the two entry
doors, the coffee passage opens WEST on the left, directly beside the window.
"""


class YingcaiECLab:
    board='英才内装 · EC浅灰隔板'
    desk='英才内装 · EC灰白台面'
    file='英才内装 · EC米灰铁皮柜'
    paper='英才内装 · EC纸页'
    teal='英才内装 · EC海报浅蓝'
    tube='英才内装 · EC日光管'

    def __init__(self,lobby):
        self.l=lobby
        self.a,self.w=lobby.a,lobby.w
        self.base=self.a.origin @ pose(0,0,lobby.f)
        for name,c,d,r,depth in (
                (self.board,'aaa8ab','c7c5c5',.74,.000105),
                (self.desk,'c9c7c1','e6e4dc',.49,.000038),
                (self.file,'a89e8b','c5baa3',.51,.000078),
                (self.paper,'e3e0d6','f9f8f3',.85,.00005),
                (self.teal,'8bcbdf','b2d9e6',.58,.000045)):
            p=grain(name,c,d,r,6,depth)
            uv=node('TexCoord',-1230,-580).outputs['Object']
            rough=node('MapRange',-420,-510)
            rough.inputs[3].default_value=r-.069
            rough.inputs[4].default_value=r+.073
            link(noise(uv,19,-840,-510,4),rough.inputs[0])
            link(rough.outputs[0],p.inputs['Roughness'])
            p.inputs['Specular IOR Level'].default_value=.31
        p=mat(self.tube,'f7faff',.33)
        p.inputs['Emission Color'].default_value=(.84,.914,1.,1.)
        self.a.timer(p.inputs['Emission Strength'],'default_value',3.7,5.9)

    def poster(self,x,y,z,angle):
        global T
        old=T
        T=old @ pose(x,y,z,angle)
        a=self.a
        box(0,0,0,.637,.015,.854,self.paper)
        box(0,-.009,.715,.609,.006,.114,a.blue)
        box(0,-.009,.636,.609,.006,.079,self.teal)
        a.caption('物联网工程学院',-.062,-.013,.772,.397,.046,a.white)
        for i in range(16):
            box(-.018*(i%3),-.01,.233+i*.024,.535-.036*(i%3),.004,.005,self.w.grey)
        for j,m in enumerate((a.blue,self.teal,a.paint)):
            box(0,-.01,.052+.054*j,.612,.004,.055,m)
        T=old

    def socket(self,x,y):
        box(x,y,.829,.084,.029,.087,self.a.paint)
        for u,z in ((-.012,.893),(.012,.893),(0,.872),(-.013,.853),(.013,.853)):
            box(x+u,y-.015,z,.004,.003,.009,self.a.dark)

    # One partition spans two seats. The three drawer faces and the legacy
    # paper Z stickers are deliberately independent from the seat count.
    rows=((14.08,2),(17.07,2),(20.328,1))
    pitch=YingcaiNorthRooms.desk_pitch
    first=YingcaiNorthRooms.ec_end-3*pitch
    labels={(0,0):('','Z29','Z30'),(0,1):('Z31','Z32',''),
            (1,0):('','Z11','Z12'),(1,1):('Z13','Z14','Z15'),(1,2):('Z16','','')}
    mesh='英才内装 · EC黑网布'
    maple='英才内装 · EC榉木方凳'
    rail='英才内装 · EC暖灰封边'

    def seat(self,x,idx):
        global T
        a=self.a
        old=T
        spin=idx in (2,4,10,11,12,15,21)
        pale=idx in (2,10,15)
        T=old @ pose(x,-(.843 if spin else .715)+.046*sin(idx*5.64),0,.18*sin(idx*1.44))
        if not spin:
            m=(self.maple,self.file,a.paint,self.maple)[idx%4]
            # Rounded laminated edge, recessed apron and square leg stretchers.
            box(0,0,.417,.322,.303,.024,m)
            for dx in (-.131,.131):
                for dy in (-.122,.122):
                    box(dx,dy,.007,.029,.029,.411,m)
                    box(dx,dy,0,.031,.031,.01,a.dark)
                box(dx,0,.119,.021,.242,.024,m)
                box(dx,0,.355,.022,.243,.066,m)
                box(0,dx*.91,.164,.256,.019,.021,m)
                box(0,dx*.91,.356,.257,.019,.06,m)
        else:
            trim=a.paint if pale else a.dark
            cloth=self.mesh
            for j in range(5):
                u=tau*j/5
                x,y=.263*cos(u),.263*sin(u)
                rod((0,0,.136),(x,y,.078),.021,trim,10,.013)
                cyl(x,y,.044,.009,.038,trim,8)
                rod((x-.023*sin(u),y+.023*cos(u),.028),(x+.023*sin(u),y-.023*cos(u),.028),.028,a.dark,14)
            cyl(0,0,.073,.042,.251,trim,16)
            cyl(0,0,.311,.022,.124,a.metal,16)
            # Lofted cushion and flexible mesh back, framed by curved side rails.
            def rounded(t):
                return copysign(abs(t)**.48,t)
            pts=[]
            for z,rx,ry in ((.392,.194,.18),(.411,.228,.21),(.45,.231,.214),(.479,.201,.178),(.487,.11,.095)):
                pts.extend((rx*rounded(cos(t)),ry*rounded(sin(t)),z) for t in np.linspace(0,tau,28,endpoint=False))
            fs=[(28*j+k,28*j+(k+1)%28,28*(j+1)+(k+1)%28,28*(j+1)+k) for j in range(4) for k in range(28)]
            build(pts,fs+[tuple(range(112,140)),tuple(reversed(range(28)))],cloth)
            levels=((.448,-.183,.164),(.561,-.19,.187),(.681,-.161,.198),(.812,-.226,.207),(.973,-.268,.204),(1.011,-.264,.182))
            def pt(q,u):
                z,y,r=q
                return (u*r,y+.041*u*u,z-.023*u*u)
            pts=[pt(q,u) for q in levels for u in np.linspace(-1,1,15)]
            build(pts,[(15*j+k,15*j+k+1,15*j+k+16,15*j+k+15) for j in range(5) for k in range(14)],cloth)
            for d in (-1,1):
                for q,r in zip(levels,levels[1:]):
                    rod(pt(q,d),pt(r,d),.015,trim,10)
                rod((d*.191,-.134,.432),(d*.244,-.092,.64),.017,trim,10)
                rod((d*.244,-.157,.647),(d*.244,.091,.647),.022,trim,12)
            rod(pt(levels[-1],-1),pt(levels[-1],1),.015,trim,12)
        T=old

    def divider(self,x):
        # The side cheeks in the second photo rise in an S-curve towards the rail.
        outline=[(-.473,.751),(-.473,.801),(-.466,.842),(-.45,.88),(-.424,.918),
                 (-.389,.955),(-.306,1.022),(-.254,1.077),(-.214,1.142),
                 (-.171,1.255),(-.147,1.303),(-.117,1.337),(-.08,1.358),(-.024,1.36),(-.024,.751)]
        n=len(outline)
        pts=[(x+d,y,z) for d in (-.009,.009) for y,z in outline]
        fs=[tuple(range(n)),tuple(reversed(range(n,2*n)))]
        fs.extend((j,n+j,n+(j+1)%n,(j+1)%n) for j in range(n))
        build(pts,fs,self.file)
        for (y,z),(v,t) in zip(outline,outline[1:-1]):
            rod((x,y,z),(x,v,t),.0096,self.rail,9)

    def workstation(self,x,y,row,bay,back):
        global T
        a=self.a
        T=self.a.origin @ pose(x,y,self.l.f,pi if back else 0)
        span=self.pitch-.003
        if not back:
            box(0,0,.144,span,.041,1.236,self.board)
            box(0,0,1.38,span,.044,.012,self.rail)
        box(0,-.315,.716,span,.59,.032,self.desk)
        rod((-span/2,-.61,.732),(span/2,-.61,.732),.016,self.desk,16)
        for d in (-1,1):
            box(d*(span/2-.012),-.307,.012,.023,.571,.705,self.file)
            box(d*(span/2-.012),-.307,.002,.023,.547,.026,self.a.trim)
            if d<0 or bay==(0 if back else 2):
                self.divider(d*(span/2-.011))
            self.socket((span/2-.132)*d,-.036)
        for i in range(3):
            u=(i-1)*span/3
            box(u,-.321,.599,span/3-.005,.501,.115,self.file)
            box(u,-.591,.602,span/3-.006,.031,.11,self.file)
            box(u,-.604,.712,span/3-.009,.004,.002,a.trim)
        marks=self.labels.get((row,bay),()) if not back else ()
        if row==0 and back and bay==1:
            marks=('Z22','','Z24')
        for j,no in enumerate(marks):
            if no:
                u=(j-1)*(span/2-.052)
                box(u,-.022,1.327,.065,.002,.043,self.paper)
                a.caption(no,u,-.023,1.348,.039,.015,a.dark)
        for j in range(2):
            self.seat((j-.5)*self.pitch/2,row*12+6*back+2*bay+j)

    def cabinet(self,x,y,w,h):
        box(x,y,.016,w,.414,h-.016,self.file)
        for i in range(3):
            z=.041+i*(h-.046)/3
            box(x,y-.216,z,w-.018,.019,(h-.063)/3,self.file)
            box(x,y-.233,z+.137,.116,.015,.011,self.w.silver)
        box(x,y,h,w+.012,.439,.024,self.desk)

    def wall_items(self):
        global T
        a=self.a
        T=self.base
        # Low cabinets stop short of the timber door. Leave the west aisle clear.
        r=YingcaiNorthRooms
        T=self.base @ pose(r.ec_left+.23,12.41,0,pi/2)
        for j in range(5):
            self.cabinet(.51+j*.927,0,.916,1.199 if j==4 else .766)
        self.poster(4.322,.219,1.47,0)
        T=self.base @ pose(12.45,12.018,0,-pi/2)
        self.cabinet(.42,0,.808,1.83)
        T=self.base
        x,y=6.835,20.48
        box(x,y,.026,.47,.253,1.716,self.desk)
        box(x,y-.128,1.481,.399,.026,.224,a.dark)
        for j in range(6):
            box(x,y-.145,1.495+j*.037,.394,.033,.011,self.file)
        box(x,y-.133,1.237,.071,.022,.097,self.w.silver)
        box(x,y-.147,1.281,.038,.006,.021,a.lid)
        for sign in (-1,1):
            box(x+sign*.221,y-.12,.048,.026,.039,1.678,self.file)
        # Three exposed panes to the left of the blue notice in the frontal
        # photograph. The inner lining stops at a mullion, behind the facade.
        box(11.424,20.704,.963,2.568,.111,1.792,a.plaster)
        box((r.ec_left+8.052)/2,20.704,.963,8.052-r.ec_left,.111,1.792,a.plaster)
        self.poster(11.503,20.637,1.649,0)
        rod((8.009,20.57,2.781),(10.192,20.57,2.781),.016,self.w.silver,12)
        for u in (8.082,10.119):
            rod((u,20.57,2.781),(u,20.742,2.781),.013,self.w.silver,10)
        # Flush skirtings and tiled terrazzo, with conduit following the beam return.
        box(12.687,15.63,0,.027,9.79,.099,a.trim)
        box(r.ec_left+.017,15.808,0,.026,7.412,.099,a.trim)
        for j in range(13):
            box(r.ec_mid,12.256+.67*j,.0006,r.ec_width-.016,.003,.0008,a.trim)
        for j in range(11):
            box(5.45+.669*j,16.407,.0005,.003,8.519,.0008,a.trim)
        for y in (13.12,16.018,18.906):
            box(12.613,y,0,.17,.405,self.l.h-.023,a.plaster)
        line=[(12.67,10.91,2.776)]
        for y in (13.12,16.018,18.906):
            line.extend(((12.67,y-.243,2.78),(12.506,y-.227,2.782),(12.506,y+.229,2.78),(12.67,y+.247,2.777)))
        line.append((12.67,20.589,2.776))
        for p,q in zip(line,line[1:]):
            rod(p,q,.014,a.paint,10)
        for j in range(13):
            y=11.03+.74*j
            if min(abs(y-q) for q in (13.12,16.018,18.906))>.25:
                box(12.666,y,2.75,.052,.017,.054,a.paint)

    def ceiling(self):
        global T
        a,h=self.a,self.l.h
        T=self.base
        r=YingcaiNorthRooms
        for y in (12.156,15.33,18.541):
            box(r.ec_mid,y,h-.297,r.ec_width-.009,.234,.276,a.plaster)
        for i,y in enumerate((13.59,16.81,19.436)):
            for u in (r.ec_mid-1.84,r.ec_mid+1.84):
                box(u,y,h-.072,1.283,.084,.049,a.paint)
                rod((u-.601,y,h-.089),(u+.601,y,h-.089),.018,self.tube,16)
                for d in (-1,1):
                    box(u+.613*d,y,h-.111,.028,.057,.062,self.w.silver)
            if i<2:
                a.light('EC日光管',r.ec_mid,y,self.l.f+h-.134,5.14,.23,91,126).data.color=(.862,.919,1.)

    def build(self):
        global T
        a=self.a
        p=grain(self.mesh,'1e2124','35393a',.85,180,.00018)
        p.inputs['Sheen Weight'].default_value=.25
        grain(self.maple,'aa6831','d69f57',.48,17,.00017)
        mat(self.rail,'b7b4a8',.46,.31)
        self.ceiling()
        self.wall_items()
        obj=flush('英才EC · 梁格、灯管、柜机和资料柜')
        obj['室内净宽米']=YingcaiNorthRooms.ec_width
        obj['依据']='桌宽及内墙位置按照片估算。工位正面及侧面实拍。柜机靠窗、左侧矮柜、梁边明管。未陈列个人物品。'
        for row,(y,sides) in enumerate(self.rows):
            for bay in range(3):
                for back in range(sides):
                    self.workstation(self.first+(bay+.5)*self.pitch,y,row,bay,back)
            ob=flush(f'英才EC · 第{row+1}排工位、隔板和方凳',.0013)
            ob['大格数']=3
            ob['每格宽度米']=self.pitch
            ob['整排长度米']=3*self.pitch
            ob['使用面数']=sides
            ob['座位数']=sides*6
            ob['说明']='每排三格，每面每格两人。仅靠窗第三排单面。座号贴仅依可辨处放置，桌面留空。'
        T=a.origin
