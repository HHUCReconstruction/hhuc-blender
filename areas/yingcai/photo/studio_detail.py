"""Yingcai 2F student association. Details local to the blue partitions.

The atlas follows the alumni seating sketch row by row, from the wood door.
The instruments are representative equipment based on P1010707 and the
still of the bench. Dimensions in metres. No equipment or signs in 215.
"""


class YingcaiStudioDetail:
    # Each pair faces the same aisle. Leave both rows by the windows unmarked.
    rings=(('AB','HG'),('CD','FE'),(None,None),(None,None))
    rows=('第一排左 总务部 / 创新实践部','第一排右 电子技术部 / 竞赛服务部',
          '第二排左 宣传部 / 软件技术部','第二排右 主席团（整回）',
          '第三排 无部门牌','第四排 无部门牌')
    # Keep the door-side screen, rear screen and the structural grid fixed.
    first_face=-8.29
    last_face=-17.20
    gap=.09
    pitch=(first_face-last_face+gap)/len(rings)
    width=pitch-gap
    paper='英才内装 · 科协星空部门桌牌'
    edge='英才内装 · 亚克力切边'
    pad='英才内装 · 深绿防静电台垫'
    shell='英才内装 · 焊台黑砂漆'
    cord='英才内装 · 烙铁硅胶线'
    ivory='英才内装 · 显微镜象牙白烤漆'
    steel='英才内装 · 镀铬立柱与焊锡'
    lens='英才内装 · 显微镜镀膜镜片'
    copper='英才内装 · 烙铁铜套'

    def __init__(self,a,w):
        from pathlib import Path
        self.a,self.w=a,w
        p=mat(self.paper,'ffffff',.56)
        img=bpy.data.images.load(str(Path(__file__).parent/'refs'/'yingcai-departments.jpg'),
                                 check_existing=True)
        if not img.packed_file:
            img.pack()
        tex=node('TexImage',-415,156)
        tex.image=img
        link(tex.outputs['Color'],p.inputs['Base Color'])
        mat(self.edge,'c1c8ca',.21,.34)
        grain(self.pad,'21483e','385d51',.72,196,.000081)
        grain(self.shell,'1b1e22','35383b',.42,275,.000032)
        mat(self.cord,'1b1c22',.59)
        mat(self.ivory,'e2e2dc',.31,.12)
        mat(self.steel,'bdc3ca',.244,.87)
        mat(self.lens,'102437',.105,.36)
        mat(self.copper,'b77b41',.31,.74)

    def nameplate(self,label,u,v,angle=0):
        global T
        old=T
        T=old @ pose(u,v,1.360,angle)
        # Thick, transparent slotted base. The 44 mm cap supports it.
        self.case(0,0,0,.274,.043,.031,.003,self.a.clear)
        for y in (-.019,.019):
            for z in (.001,.029):
                rod((-.134,y,z),(.134,y,z),.00095,self.edge,8)
        for x in (-.133,.133):
            box(x,0,.001,.0013,.038,.029,self.edge)
        for y in (-.010,-.003):
            box(0,y,.029,.265,.0025,.005,self.edge)
        T=T @ pose(0,-.0065,.031) @ Matrix.Rotation(-.186,4,'X')
        box(0,.001,0,.264,.004,.133,self.a.clear)
        for x in (-.131,.131):
            box(x,.0005,0,.002,.0049,.133,self.edge)
        box(0,.0005,.131,.26,.0049,.002,self.edge)
        # Under the acrylic rim, the printed face has a gloss overcoat.
        idx='AHBGCFD'.index(label)
        left=(idx%2)*.5+.002
        high=1-(idx//2)*.25-.002
        right,low=left+.496,high-.246
        build([(-.128,-.0015,.002),(.128,-.0015,.002),
               (.128,-.0015,.130),(-.128,-.0015,.130)],[(0,1,2,3)],self.paper,
              [(left,low),(right,low),(right,high),(left,high)])
        T=old

    @staticmethod
    def case(x,y,z,w,d,h,r,m):
        # Moulded radius corners, narrow machined bevels at the two caps.
        b=min(.0017,r*.45,h*.25)
        pts=[]
        for level,inset in ((z,b),(z+b,0),(z+h-b,0),(z+h,b)):
            for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
                for j in range(4):
                    t=k*pi/2+j*pi/6
                    pts.append((x+sx*(w/2-r)+(r-inset)*cos(t),
                                y+sy*(d/2-r)+(r-inset)*sin(t),level))
        sides=[(k*16+j,k*16+(j+1)%16,(k+1)*16+(j+1)%16,(k+1)*16+j)
               for k in range(3) for j in range(16)]
        build(pts,[tuple(reversed(range(16))),*sides,tuple(range(48,64))],m)

    @staticmethod
    def tube(points,r,m,n=7):
        # Parallel transport keeps the section of a flexible lead continuous.
        path=[Vector(p) for p in points]
        verts=[]
        side=None
        for j,c in enumerate(path):
            t=(path[min(j+1,len(path)-1)]-path[max(j-1,0)]).normalized()
            side=(side-t*side.dot(t)).normalized() if side is not None else t.orthogonal().normalized()
            up=t.cross(side)
            for k in range(n):
                v=k*tau/n
                verts.append(tuple(c+r*(cos(v)*side+sin(v)*up)))
        build(verts,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k)
                     for i in range(len(path)-1) for k in range(n)],m)

    def wire(self,*control):
        # Catmull-Rom spline through the plug, strain relief and resting points.
        pts=[Vector(p) for p in (control[0],*control,control[-1])]
        path=[]
        for a,b,c,d in zip(pts,pts[1:],pts[2:],pts[3:]):
            for j in range(7):
                t=j/7
                v=.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                path.append((v.x,v.y,max(.0027,v.z)))
        self.tube(path+[control[-1]],.00245,self.cord)

    def microscope(self):
        global T
        old=T
        # Die-cast base, circular stage, clips and a stainless focus column.
        self.case(0,0,0,.242,.309,.028,.022,self.ivory)
        self.case(0,.008,.028,.225,.278,.009,.016,self.ivory)
        cyl(0,-.052,.037,.054,.004,self.shell,40)
        cyl(0,-.052,.041,.049,.002,self.ivory,40)
        for j in (-1,1):
            cyl(j*.071,-.007,.037,.007,.009,self.steel)
            rod((j*.071,-.007,.045),(j*.041,-.070,.045),.0021,self.steel)
        cyl(0,.102,.037,.034,.028,self.shell)
        cyl(0,.102,.065,.014,.317,self.steel,28)
        cyl(0,.102,.382,.015,.005,self.ivory)
        cyl(0,.102,.196,.028,.023,self.shell)
        self.case(0,.09,.22,.081,.084,.101,.015,self.ivory)
        self.case(0,.023,.229,.064,.14,.042,.013,self.ivory)
        for sgn in (-1,1):
            def knob(x1,x2,r,m):
                rod((sgn*x1,.091,.265),(sgn*x2,.091,.265),r,m,28)
            knob(.038,.049,.017,self.steel)
            knob(.049,.071,.03,self.shell)
            knob(.071,.073,.022,self.cord)
            for j in range(22):
                t=j*tau/22
                y,z=.091+.03*cos(t),.265+.03*sin(t)
                rod((sgn*.051,y,z),(sgn*.069,y,z),.0013,self.cord,5)
        # Objective, red index ring, lower illuminator and paired inclined oculars.
        for z,r,h,m in ((.145,.058,.021,self.shell),(.166,.055,.005,self.w.red),
                        (.171,.041,.04,self.shell),(.211,.047,.012,self.steel),
                        (.223,.056,.047,self.ivory),(.27,.05,.016,self.shell)):
            cyl(0,-.052,z,r,h,m,36)
        rod((0,-.052,.281),(0,-.071,.331),.047,self.ivory,28,.057)
        for sgn in (-1,1):
            axis=Vector((sgn*.078,-.753,.655)).normalized()
            p=Vector((sgn*.025,-.079,.314))
            for low,high,r,m in ((0,.047,.027,self.ivory),(.047,.056,.024,self.steel),
                                 (.056,.101,.019,self.shell),(.101,.113,.022,self.cord),
                                 (.113,.127,.018,self.shell),(.127,.134,.022,self.cord),
                                 (.134,.135,.014,self.lens)):
                rod(p+low*axis,p+high*axis,r,m,20)
        self.wire((.049,-.052,.155),(.072,-.033,.172),(.088,.075,.213),
                  (.092,.135,.096),(.151,.144,.011),(.245,.155,.003),(.364,.217,.004))
        T=old

    def reel(self,x,y):
        for z,h,r,m in ((0,.004,.034,self.shell),(.004,.047,.028,self.steel),
                        (.051,.004,.034,self.shell),(.055,.001,.026,self.ivory),
                        (.056,.0009,.011,self.cord)):
            cyl(x,y,z,r,h,m,24)
        for j in range(8):
            cyl(x,y,.006+j*.0056,.0286,.0012,self.steel,24)
        self.tube([(x+.028,y,.025),(x+.041,y-.026,.016),
                   (x+.066,y-.033,.002),(x+.087,y-.071,.001)],.0008,self.steel,6)

    def solder(self,j):
        global T
        old=T
        # Benchtop controller with folded steel lid, display, switch, knurled
        # dial, vents and a front cable socket. No imagined brand marks.
        for x in (-.066,.066):
            for y in (-.077,.077):
                cyl(x,y,0,.01,.009,self.cord,10)
        self.case(0,0,.009,.178,.214,.104,.008,self.shell)
        self.case(0,-.106,.014,.169,.012,.093,.005,self.cord)
        box(-.026,-.113,.065,.094,.005,.031,self.lens)
        for k in range(3):
            x=-.055+.025*k
            for z in (.07,.081,.092):
                box(x,-.116,z,.012,.001,.0016,self.w.wine)
            for dx in (-.007,.007):
                for z in (.072,.083):
                    box(x+dx,-.116,z,.0015,.001,.007,self.w.wine)
        box(-.058,-.117,.028,.025,.014,.022,self.w.red)
        for r,y1,y2,m in ((.026,-.113,-.115,self.steel),(.021,-.115,-.134,self.shell),
                          (.017,-.134,-.135,self.cord)):
            rod((.049,y1,.068),(.049,y2,.068),r,m,24)
        rod((.049,-.136,.068),(.041,-.136,.082),.0014,self.ivory)
        for k in range(12):
            t=(-.18+k*.125)*pi
            x,z=.049+.031*cos(t),.068+.031*sin(t)
            box(x,-.113,z,.0014,.0018,.003,self.ivory)
        for k in range(11):
            box(0,.007+k*.007,.113,.116,.003,.0007,self.cord)
        rod((-.009,-.112,.039),(-.009,-.13,.039),.011,self.steel,14)
        rod((-.009,-.13,.039),(-.009,-.162,.039),.007,self.cord,12,.004)
        # Stand, sponge well, steel spiral and a removable iron resting in it.
        x=.217
        self.case(x,-.038,0,.103,.195,.016,.009,self.shell)
        box(x,-.092,.016,.084,.066,.004,self.steel)
        box(x,-.092,.020,.075,.055,.007,self.copper)
        p=Vector((x,.026,.032))
        axis=Vector((0,-.78,.626)).normalized()
        up=Vector((0,axis.z,-axis.y))
        for offset in (-.026,.026):
            rod((x+offset,.035,.015),p+axis*.094+Vector((offset,0,0)),.004,self.steel)
        helix=[]
        for k in range(109):
            t=k/108
            r=.015+.012*t
            helix.append(p+axis*(.108*t)+r*(Vector((1,0,0))*cos(tau*9*t)+up*sin(tau*9*t)))
        self.tube(helix,.0024,self.steel,7)
        for l,h,r,m in ((.004,.021,.002,self.copper),(.021,.105,.004,self.steel),
                        (.105,.123,.008,self.copper),(.123,.131,.016,self.cord),
                        (.131,.211,.012,self.shell),(.211,.225,.01,self.cord),
                        (.225,.25,.005,self.cord)):
            rod(p+l*axis,p+h*axis,r,m,14)
        self.wire(tuple(p+.25*axis),(.223,-.201,.215),(.268,-.253,.167),
                  (.288,-.311,.029),(.227,-.348,.005),(.122,-.349,.003),
                  (.015,-.289,.003),(-.014,-.22,.018),(-.009,-.162,.039))
        # Lead to the nearest rear outlet, clear of the instruments.
        self.wire((-.059,.107,.04),(-.082,.134,.027),(-.093,.154,.009),
                  (-.06,.173,.004),(.012,.179,.011),(.05,.182,.071),
                  (.051,.174,.15),(.049,.194,.156))
        box(.049,.201,.156,.032,.025,.032,self.cord)
        T=old

    def bench(self):
        global T
        old=T
        T=base=old @ pose(0,0,.749)
        self.case(1.679,-.36,0,3.30,.632,.003,.009,self.pad)
        for j,x in enumerate((.511,1.631,2.75)):
            T=base @ pose(x,-.253,.003)
            self.solder(j)
        T=base @ pose(2.178,-.335,.003,-.134)
        self.microscope()
        T=base @ pose(0,0,.003)
        self.reel(1.929,-.422)
        self.reel(.874,-.345)
        # A single pair of flush cutters and flat steel tweezers.
        for k in (-1,1):
            rod((1.408,-.395,.009),(1.298,-.404+k*.032,.009),.008,self.a.blue,10,.012)
            rod((1.408,-.395,.009),(1.449,-.395+k*.004,.009),.007,self.steel,10,.002)
            rod((2.395,-.561,.003),(2.51,-.522+k*.009,.003),.003,self.steel,8,.001)
        cyl(1.408,-.395,.003,.009,.014,self.steel,12)
        T=old
