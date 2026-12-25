"""A217-1 doorway. Pressed steel, enamelled fins and the sloped terminal.

The wall lettering, badge and institutional boards are outline geometry.
Coordinates in this module are relative to each opening, in metres.
"""


class YCEntry:
    door='英才内装 · 科协铁门蓝漆'
    raised='英才内装 · 门板磨边蓝漆'
    border='英才内装 · 拉丝铝框'
    zinc='英才内装 · 铭牌银底'
    paint='英才内装 · 科协墙粉'
    vinyl='英才内装 · 黑色软包'
    tube='英才内装 · 等候椅弯管'
    letters='英才内装 · 蓝色烤漆立体字'
    hall_blue='英才内装 · 学术交流中心深蓝烤漆'
    pen='英才内装 · 牌面墨字'
    stripe='英才内装 · 深蓝搪印'
    cyan='英才内装 · 湖蓝搪印'
    glass='英才内装 · 门禁黑玻'
    rubber='英才内装 · 门禁细砂壳'
    lcd='英才内装 · 门禁液晶背光'
    green='英才内装 · 指纹棱镜'
    heel='英才内装 · 门槛深麻石'
    floor='英才内装 · 前厅灰水磨石'
    ink_esta='英才内装 · ESTA 蓝色烤漆'
    ink_navy='英才内装 · 机电深蓝烤漆'
    ink_cobalt='英才内装 · 机电钴蓝烤漆'
    # North edge of the plaza. Offset west of the solid lift return.
    # Both stations are estimates, measured from the same building origin.
    gate=-2.60
    # 20220402 and the reverse view from A217-1. Dimensions inferred
    # from the door and STC plate, not a measured structural grid.
    door215=3.74
    pier215=door215+1.09
    projection215=.265
    south_return=door215-1.08
    # Centre the entire relief on the finished wall between the right
    # cheek of the STC pier and the inside corner at the association door.
    pier_width=.66
    gate_wall=9.02
    esta=((pier215+pier_width/2)+(gate_wall-.08))/2
    studio_wall=YingcaiNorthRooms.studio_wall

    @classmethod
    def finishes(cls):
        from pathlib import Path
        import json
        cls.profiles=yingcai_relief_assets(Path(__file__).parent/'refs')
        for name,colour in ((cls.ink_esta,'143784'),(cls.ink_navy,'101e55'),(cls.ink_cobalt,'174989')):
            enamel=mat(name,colour,.32,.10)
            enamel.inputs['Coat Weight'].default_value=.22
            enamel.inputs['Coat Roughness'].default_value=.24
        # P1010707, 00:01.1: the sunlit 心 remains distinctly blue.
        # Keep this enamel separate from the signs on the plaza return.
        enamel=mat(cls.hall_blue,'12267c',.285,.09)
        enamel.inputs['Coat Weight'].default_value=.29
        enamel.inputs['Coat Roughness'].default_value=.21
        cls.glyphs=json.loads((Path(__file__).parent/'refs/yingcai-association.json').read_text('utf8'))
        for name,low,high,r,scale,relief,metal,coat in (
                (cls.door,'153042','274558',.37,17,.00011,.19,.22),
                (cls.raised,'1f3946','365361',.326,26,.00009,.28,.24),
                (cls.border,'7c7f80','b6b9b1',.345,39,.000065,.79,.04),
                (cls.zinc,'ccc9bc','ece9dc',.39,14,.000045,.22,.16),
                (cls.paint,'c6c3b9','efede5',.84,2.9,.00036,0,0),
                (cls.vinyl,'111317','2c2a29',.445,41,.00026,0,.085),
                (cls.tube,'1b191b','343133',.30,56,.00008,.49,.23),
                (cls.heel,'41433d','767264',.41,112,.00032,.02,.06),
                (cls.floor,'666563','a7a59e',.375,88,.00028,0,.09)):
            p=grain(name,low,high,r,scale,relief)
            p.inputs['Metallic'].default_value=metal
            p.inputs['Coat Weight'].default_value=coat
            p.inputs['Coat Roughness'].default_value=.26
            coord=node('TexCoord',-1400,-600).outputs['Object']
            micro=noise(coord,128 if name!=cls.paint else 4.7,-1010,-620,3)
            remap=node('MapRange',-526,-583)
            remap.inputs[3].default_value=r-.115
            remap.inputs[4].default_value=min(1,r+.111)
            link(micro,remap.inputs[0])
            link(remap.outputs[0],p.inputs['Roughness'])
        for name,c,r,m in ((cls.letters,'101842',.215,.15),(cls.pen,'1d1b23',.57,0),
                           (cls.stripe,'334f88',.41,.09),(cls.cyan,'5397ce',.40,.08),
                           (cls.glass,'12181b',.15,.16),(cls.rubber,'262629',.62,.06)):
            p=mat(name,c,r,m)
            if name==cls.letters:
                p.inputs['Coat Weight'].default_value=.42
                p.inputs['Coat Roughness'].default_value=.16
        for name,c,lux in ((cls.lcd,'b0e3f2',1.32),(cls.green,'32df79',1.62)):
            p=mat(name,c,.22,.06)
            p.inputs['Emission Color'].default_value=rgb(c)
            p.inputs['Emission Strength'].default_value=lux

    @classmethod
    def mark(cls,a,text,x,y,z,w,h,m,thick=.0012):
        a.caption('',x,y,z,w,h,m,contours=[cls.glyphs[text]],depth=thick)

    @classmethod
    def lettering(cls,a,left,right,y):
        # P1010707 at 1.1 s and 3.6–4.1 s shows clear wall on both ends.
        # Allow roughly 1.5 characters at each end. Preserve the outlines,
        # both aspect ratios and the optical centre if the door moves again.
        x=(left+right)/2
        scale=min(1.,(right-left)*(2/3)/2.985)
        z=1.751
        cls.mark(a,'学术交流中心',x,y+.0004,z,2.985*scale,.459*scale,cls.hall_blue,.014)
        cls.mark(a,'学院墙字',x,y+.0004,z+.539*scale,1.392*scale,.171*scale,cls.hall_blue,.010)

    @staticmethod
    def pipe(pts,r,m,n=12):
        # Continuous round tube with tangent-aligned rings across bends.
        ps=[Vector(p) for p in pts]
        vv=[]
        for i,p in enumerate(ps):
            t=(ps[min(len(ps)-1,i+1)]-ps[max(0,i-1)]).normalized()
            u=t.orthogonal().normalized() if i==0 else (u-u.dot(t)*t).normalized()
            v=t.cross(u)
            vv.extend(tuple(p+r*(u*cos(j*tau/n)+v*sin(j*tau/n))) for j in range(n))
        faces=[(b+j,b+(j+1)%n,b+(j+1)%n+n,b+j+n)
               for b in range(0,len(vv)-n,n) for j in range(n)]
        build(vv,faces,m)

    @staticmethod
    def cushion(x,y,z,width,height,depth,m,seat=False):
        # Domed foam core, inset perimeter piping and rounded vinyl corners.
        n=40
        pts=[]
        def power(t): return copysign(abs(t)**.44,t)
        for scale,off in ((.64,-.51),(.925,-.47),(.987,-.29),(1.,0),(.97,.34),(.88,.47),(.53,.561),(.18,.545)):
            for t in np.linspace(0,tau,n,endpoint=False):
                u=.5*width*scale*power(cos(t))
                v=.5*height*scale*power(sin(t))
                d=off*depth
                pts.append((x+u,y+v,z+d) if seat else (x+u,y-d+.137*v-.033*(2*u/width)**2,z+v))
        faces=[(b+j,b+(j+1)%n,b+n+(j+1)%n,b+n+j) for b in range(0,len(pts)-n,n) for j in range(n)]
        faces.extend((tuple(range(n))[::-1],tuple(range(len(pts)-n,len(pts)))))
        build(pts,faces,m)
        YCEntry.pipe(pts[3*n:4*n]+[pts[3*n]],.0026,YCEntry.tube,7)

    @classmethod
    def waiting_chair(cls,a,u,v):
        for side in (-1,1):
            x=u+side*.224
            for sign in (-1,1):
                rod((x,v+sign*.215,.011),(x,v+sign*.177,.413),.0108,cls.tube,12)
                cyl(x,v+sign*.215,.002,.0145,.029,cls.rubber,12)
            line=[(x,v+.17,.397),(x,v-.127,.397)]
            line.extend((x,v-.127-.089*cos(q),.49+.093*sin(q)) for q in np.linspace(-pi/2,0,9))
            line.extend((x,v-.127-.089*cos(q),.55+.087*sin(q)) for q in np.linspace(0,pi/2,10))
            line.extend([(x,v+.127,.637),(x,v+.188,.618),(x,v+.209,.57),(x,v+.184,.405)])
            cls.pipe(line,.012,cls.tube)
            cls.pipe([(x,v-.119,.637),(x,v-.094,.645),(x,v+.109,.645),(x,v+.156,.628)],.018,cls.vinyl)
            rod((x,v+.177,.407),(u+side*.181,v+.249,.854),.012,cls.tube,12)
            rod((x,v+.215,.702),(u+side*.172,v+.215,.702),.009,a.metal,10)
        for q in (-.153,.155):
            rod((u-.224,v+q,.395),(u+.224,v+q,.395),.012,cls.tube,12)
        cls.cushion(u,v,.438,.433,.419,.065,cls.vinyl,True)
        cls.cushion(u,v+.217,.727,.424,.371,.064,cls.vinyl)
        rod((u,v+.183,.739),(u,v+.178,.739),.006,a.metal,12)

    @staticmethod
    def round_face(x,y,z,width,height,r,depth,m):
        pts=[]
        for a,b,q in ((1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)):
            for t in np.linspace(q*pi/2,(q+1)*pi/2,6):
                pts.append((x+a*(width*.5-r)+r*cos(t),z+b*(height*.5-r)+r*sin(t)))
        n=len(pts)
        build([(u,d,v) for d in (y,y+depth) for u,v in pts],
              [tuple(range(n)),tuple(reversed(range(n,n+n)))]+
              [(j,j+n,n+(j+1)%n,(j+1)%n) for j in range(n)],m)

    @classmethod
    def reader(cls,a,w,x,y,z,on=True):
        global T
        save=T
        # Wedge bracket: upper edge is closest to the wall. The keypad
        # and fingerprint lens point upwards, towards the approaching user.
        p=[(-.096,-.087),(0,-.087),(0,.086),(-.033,.086)]
        build([(x+dx,y+v,z+h) for dx in (-.115,.115) for v,h in p],
              [(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],cls.rubber)
        T=save @ pose(x,y-.066,z) @ Matrix.Rotation(-.35,4,'X')
        rr=cls.round_face
        rr(0,-.010,0,.262,.195,.014,.016,cls.rubber)
        rr(-.041,-.014,0,.169,.184,.009,.005,cls.glass)
        rr(.084,-.014,0,.078,.184,.007,.005,w.jamb)
        rr(-.042,-.016,.043,.138,.075,.004,.003,cls.tube)
        rr(-.042,-.018,.043,.127,.064,.002,.0025,cls.lcd if on else cls.glass)
        if on:
            a.caption('08:36',-.042,-.0183,.048,.067,.021,cls.stripe,depth=.00035)
            box(-.042,-.0184,.018,.122,.0006,.006,cls.cyan)
        for i in range(4):
            for j in range(3):
                xx=-.101+.022*i
                zz=-.011-.021*j
                rr(xx,-.0187,zz,.0185,.015,.0021,.0051,cls.rubber)
                a.caption(('123456789*0#')[j*4+i],xx,-.019,zz,.0054,.0071,w.silver,depth=.0004)
        for zz in (-.011,-.034,-.057):
            rr(.008,-.0188,zz,.027,.017,.003,.0049,cls.tube)
        rr(.084,-.019,.058,.024,.012,.005,.0053,cls.green)
        rr(.084,-.023,-.007,.059,.077,.009,.010,cls.glass)
        for side in (-1,1):
            box(.084+side*.024,-.028,-.034,.007,.016,.058,cls.rubber)
        rr(.084,-.025,-.017,.038,.030,.006,.003,cls.green if on else cls.glass)
        rr(.084,-.030,.012,.049,.023,.005,.009,cls.tube)
        for j in range(5):
            box(.084,-.0149,-.063+.004*j,.03,.002,.0013,cls.glass)
        T=save

    @classmethod
    def fin(cls,a,w,x,y,f,title,subtitle,top):
        global T
        old=T
        T=old @ pose(x,y,f+top,pi/2)
        box(-.009,0,-.076,.027,.092,.154,cls.zinc)
        for h in (-.059,.059):
            for sd in (-1,1):
                rod((-.018,sd*.032,h),(-.027,sd*.032,h),.005,cls.border,12)
        box(-.174,0,-.051,.316,.017,.112,cls.zinc)
        for sd in (-1,1):
            # Curved blue corner, silver lip and a name on both sides.
            T=old @ pose(x,y,f+top,pi/2)
            if sd==-1:
                T=T @ pose(-.348,0,0,pi)
            vv=[(-.332,-.010,-.05),(-.332,-.010,.052)]
            vv.extend((-.332+.312*t,-.010,.052+.010*sin(t*pi)-.013*t) for t in np.linspace(.04,1,21))
            vv.extend([(-.020,-.010,.033),(-.315,-.010,.031),(-.321,-.010,-.05)])
            build(vv,[tuple(reversed(range(len(vv))))],cls.stripe)
            box(-.174,-.010,-.026,.282,.002,.002,cls.border)
            a.caption(title,-.172,-.0103,.004,.264,.027,cls.pen,depth=.00075)
            a.caption(subtitle,-.172,-.0103,-.036,.216,.009,cls.stripe,depth=.00056)
        T=old

    @classmethod
    def directory(cls,a,w,x,y,f):
        global T
        old=T
        T=old @ pose(x,y,f)
        box(0,-.016,1.356,.954,.031,1.153,cls.zinc)
        box(0,-.033,1.392,.905,.005,1.083,a.white)
        yingcai_mount_relief(a,cls.profiles,'esta',-.339,-.037,2.403,.118,.046,.0012,cls.ink_esta)
        a.caption('物联网工程学院',.093,-.037,2.408,.518,.062,cls.stripe)
        for u,z,wd,ht,material,num,title in [
                (0,2.113,.826,.43,'c9dec4','A217-1','科技攀登计划基地'),
                (-.191,1.646,.444,.481,'ebc4a6','A215','大学生创新实践3室'),
                (.224,1.646,.375,.481,'d2deea','A217-2','大学生创新实践2室')]:
            m='英才内装 · 导览'+num
            mat(m,material,.66)
            box(u,-.038,z-ht/2,wd,.005,ht,m)
            frame(u,-.041,z-ht/2,wd,ht,.002,.0025,w.plinth)
            a.caption(num,u,-.042,z+.039,.124,.028,cls.pen,depth=.00076)
            a.caption(title,u,-.042,z-.024,min(wd-.035,.406),.035,cls.pen,depth=.00076)
        for dx in (-.444,.444):
            for z in (1.39,2.477):
                rod((dx,-.031,z),(dx,-.044,z),.009,cls.border,12)
        T=old

    @classmethod
    def poster(cls,a,w,x):
        # Slim stand-off acrylic panels with empty print mounts.
        frame(x,-.037,1.348,.529,.755,.012,.021,cls.border)
        box(x,-.037,1.355,.513,.016,.741,a.white)
        a.caption('物联网工程学院',x,-.046,2.026,.286,.036,cls.stripe,depth=.00064)
        for j in range(2):
            z=1.457+.252*j
            frame(x,-.046,z,.348,.224,.003,.002,cls.border)
        for xx in (-.237,.237):
            for z in (1.379,2.077):
                rod((x+xx,-.004,z),(x+xx,-.059,z),.008,cls.border,12)

    @classmethod
    def front(cls,a,w,x,y,f):
        global T
        save=T
        T=save @ pose(x,y,f)
        for side in (-1,1):
            u=side*.73
            box(u,0,.003,.093,.221,2.811,cls.door)
            box(u+side*.023,-.112,.012,.045,.009,2.717,cls.raised)
            for zz in (.19,1.038,1.893):
                cyl(side*.682,.038,zz,.012,.123,cls.border,14)
        for z in (2.168,2.732):
            box(0,0,z,1.477,.214,.082,cls.door)
        for u in np.linspace(-.659,.659,25):
            box(u,.015,2.25,.0105,.028,.482,cls.door)
        for z in (2.495,2.562):
            box(0,.006,z,1.422,.035,.014,cls.door)
        box(0,-.022,2.25,.041,.088,.482,cls.door)
        box(0,0,.001,1.46,.218,.010,cls.door)
        box(0,-.243,.0068,1.556,.271,.0021,cls.heel)
        base=T
        for side in (-1,1):
            # Both leaves swing into the foyer. Pressed fields on both faces.
            T=base @ pose(side*.653,.046,0,-side*radians(87.4))
            c=-side*.328
            box(c,0,.023,.653,.054,2.138,cls.door)
            for n in (-1,1):
                for dx in (-.127,.127):
                    frame(c+dx,n*.031,.151,.209,.674,.013,.014,cls.raised)
                    frame(c+dx,n*.029,.179,.164,.614,.008,.009,cls.raised)
                for inset in (0,.026):
                    half=.252-inset
                    path=[(c-half,n*.031,.938+inset),(c-half,n*.031,1.658)]
                    path.extend((c+half*cos(t),n*.031,1.658+(.214-inset)*sin(t))
                                for t in np.linspace(pi-.06,.06,24))
                    path.extend([(c+half,n*.031,1.658),(c+half,n*.031,.938+inset),path[0]])
                    cls.pipe(path,.007 if not inset else .0045,cls.raised,8)
                rod((c,n*.026,1.438),(c,n*.042,1.438),.023,w.brass,18)
                rod((c,n*.042,1.438),(c,n*.046,1.438),.013,cls.glass,16)
                h=-side*.592
                box(h,n*.034,.833,.045,.015,.233,w.brass)
                rod((h,n*.042,.99),(h,n*.105,.99),.014,cls.border,12)
                rod((h,n*.105,.99),(h+side*.114,n*.105,.99),.014,cls.border,12)
                rod((h,n*.042,.903),(h,n*.047,.903),.009,cls.glass,10)
        T=base
        for xrad,zrad,offset,m in ((.065,.033,.108,cls.pen),(.062,.031,.109,w.brass),
                                  (.058,.027,.110,cls.pen),(.056,.025,.111,w.cream)):
            pp=[(xrad*cos(t),-offset,2.209+zrad*sin(t)) for t in np.linspace(0,tau,52,endpoint=False)]
            build(pp,[tuple(range(len(pp)))],m)
        cls.mark(a,'A217-1',0,-.1113,2.209,.091,.0205,cls.pen,.00054)
        for j,title in enumerate(('英才计划基地','科技攀登计划基地')):
            z=1.656+j*.543
            box(1.205,-.085,z,.872,.012,.542,cls.zinc)
            box(1.205,-.092,z,.872,.002,.079,cls.cyan if j else cls.stripe)
            box(1.205,-.092,z+.451,.872,.002,.091,cls.stripe if not j else cls.cyan)
            cls.mark(a,'物联网工程学院',1.025,-.0913,z+.377,.417,.057,cls.pen)
            cls.mark(a,title,1.201,-.0913,z+.247,.732 if j else .595,.104,cls.pen)
        cls.reader(a,w,1.035,-.08,1.271)
        cls.fin(a,w,-.913,-.08,0,'大学生创新实践1室','A217-1',2.206)
        cls.fin(a,w,-.913,-.08,0,'学生科学技术协会','物联网工程学院',2.058)
        cls.directory(a,w,2.218,-.081,0)
        T=save



def yingcai_base_walls(l):
    """West wall shares the door plane. The south return carries the training sign."""
    global T
    import json
    a,w,f=l.a,l.w,l.f
    paths=json.loads((official_dir/'paths.json').read_text('utf8'))
    crest=json.loads((official_dir/'crest.json').read_text('utf8'))
    def header(x,z,faculty,lines,*,center=False):
        # caption() normalises the ink to its requested width. Include the
        # crest and both English lines in the bounds of the complete lockup.
        parts=[('',-.989,0,.346,.346,.013,crest),
               ('',-.427,.041,.674,.239,.013,paths),
               ('HOHAI UNIVERSITY',-.426,-.133,.69,.057,.008,None),
               (faculty,.357,.023,.703,.109,.011,None)]
        parts.extend((line,.358,-.083-j*.053,.705,.044,.007,None)
                     for j,line in enumerate(lines))
        if center:
            left=min(u-width/2 for _,u,_,width,*_ in parts)
            right=max(u+width/2 for _,u,_,width,*_ in parts)
            x-=(left+right)/2
        for text,u,v,width,height,depth,outline in parts:
            a.caption(text,x+u,-.002,z+v,width,height,a.blue,contours=outline,depth=depth)
    def arc(title,step,base,curvature,size,ink,serif=False):
        global T
        old=T
        for j,c in enumerate(title):
            if c==' ': continue
            u=(j-(len(title)-1)*.5)*step
            T=old @ pose(u,0,base-curvature*u*u) @ Matrix.Rotation(atan(2*curvature*u),4,'Y')
            if serif:
                YCEntry.mark(a,'弧'+c,0,-.002,0,size*.953,size,ink,.013)
            else:
                # Width is measured from ink bounds. Normalising an I or i to
                # an entire em turns it into a solid block at close range.
                iw=.90 if size>.1 else (.16 if c in 'Ii' else .49 if c in 'tr' else .71)
                a.caption(c,0,-.002,0,size*iw,size,ink,depth=.012 if size>.1 else .006)
        T=old
    # E-shaped spiral and STA share a stroke. Never substitute type for this mark.
    T=a.origin @ pose(-6.139,YCEntry.esta,f,pi/2)
    header(0,2.132,'物联网工程学院',('COLLEGE OF INTERNET OF','THINGS ENGINEERING'),center=True)
    arc('大学生创新创业实践基地',.219,1.707,.207,.200,a.blue,True)
    yingcai_mount_relief(a,YCEntry.profiles,'esta',0,-.002,1.206,.697,.271,.016,YCEntry.ink_esta)
    # The south return has its own photographed offset to the left.
    T=a.origin @ pose(-4.225,YCEntry.south_return+.081,f,pi)
    header(-.194,2.298,'机电工程学院',('COLLEGE OF MECHANICAL AND','ELECTRICAL ENGINEERING'))
    arc('学生创新与创业训练基地',.223,1.865,.248,.181,YCEntry.letters)
    arc('Innovation and Entrepreneurship Training',.0371,1.635,.261,.043,YCEntry.letters)
    for j,pair in enumerate(('扬志','崇实','笃学','敦行')):
        for i,ch in enumerate(pair):
            a.caption(ch,-.437+.172*j,-.003,1.274-i*.117,.076,.082,YCEntry.letters,depth=.01)
    # The cobalt and navy elements share a single source image.
    yingcai_mount_relief(a,YCEntry.profiles,'mechanical',.284,-.002,1.171,
                         .483,.454,.012,YCEntry.ink_navy,YCEntry.ink_cobalt)
    build([(u,-.011,z) for u,z in ((-1.871,1.111),(-1.745,1.195),(-1.69,1.195),(-1.791,1.125),
           (-1.517,1.125),(-1.517,1.097),(-1.791,1.097),(-1.69,1.027),(-1.745,1.027))],
          [tuple(reversed(range(9)))],YCEntry.letters)
    YCEntry.reader(a,w,1.799,-.002,1.235,False)
    for u in (1.924,):
        rod((u,-.012,1.142),(u,-.012,2.726),.0085,a.paint)
        rod((u,-.012,1.142),(1.78,-.012,1.142),.0085,a.paint)
    T=a.origin


def yingcai_exchange_square(l):
    # The two 2022 films face west. The 215 photo faces the south return.
    # Leave an actual passage at its left edge along the court windows.
    global T
    a,w,f=l.a,l.w,l.f
    h=l.h
    T=a.origin
    south=YCEntry.south_return
    w.wall(-6.22,-2.26,south,f,h)
    # The return follows the full width of the shaded room, right up to
    # the north passage. This corner is solid in the corrected 2F plan.
    # Single return per finish. The visible outside face must run to
    # the corner without the coplanar end cap of a second wall box.
    poly([(-.349,.27),(-.205,.27),(-.205,6.41),(4.24,6.41),
          (4.24,6.57),(-.349,6.57)],f,h,a.plaster)
    poly([(-.359,.27),(-.195,.27),(-.195,6.394),(4.24,6.394),
          (4.24,6.586),(-.359,6.586)],f,.141,w.plinth)
    for dz,high in ((0,.974),(2.745,h-2.745)):
        box(2.23,.361,f+dz,4.026,.069,high,a.plaster)
    for x in (1.04,3.14):
        a.fixture(x,1.93,f+h-.009)
    # Continue the court sill behind the south passage, with a solid parapet.
    box(-.236,-5.142,f,.204,10.874,.901,a.plaster)
    box(-.233,-5.142,f+.902,.239,10.874,.039,w.silver)
    box(-.236,-5.142,f+2.716,.204,10.874,h-2.716,a.plaster)
    # The window passage continues into the south wing. Its floor and
    # light grid meet the next bay in court_loop.py without a threshold.
    # Deep fascia and doorway rhythm at the right of the glazed passage.
    end=south+.009
    box(-2.301,(end-10.313)/2,f,.13,end+10.313,h,a.plaster)
    box(-2.292,(end-10.313)/2,f,.17,end+10.313,.141,w.plinth)
    for y in (south-1.467,-1.929,-6.48):
        box(-2.22,y,f,.055,1.111,2.407,w.jamb)
        box(-2.185,y,f+.009,.034,.998,2.123,YCEntry.door)
        box(-2.187,y,f+2.166,.033,1.007,.189,w.grey)
        rod((-2.158,y+.334,f+.957),(-2.078,y+.334,f+.957),.018,w.silver)
        rod((-2.078,y+.334,f+.957),(-2.078,y+.183,f+.957),.017,w.silver)
    # Recessed light panels on the same grid as the suspended tiles.
    box(-1.291,south+.004,f+2.863,1.987,.147,h-2.863,a.plaster)
    ceiling_end=south-.015
    mid=(ceiling_end-10.305)/2
    box(-1.289,mid,f+2.869,1.932,ceiling_end+10.305,.065,a.paint)
    for y in np.arange(-10.176,ceiling_end,.62):
        box(-1.286,y,f+2.857,1.938,.014,.012,a.metal)
    for x in (-1.61,-.994):
        box(x,mid,f+2.854,.015,ceiling_end+10.305,.017,a.metal)
    for y in (2.004,.144,-2.336,-4.816,-7.296,-9.776):
        box(-1.302,y,f+2.838,.579,.577,.018,a.lid)
    # Stone paving, two narrow dark inlays, and the structural beams.
    a.rect(-6.14,-.349,south+.08,6.49,f+.0045,.002,w.ochre)
    a.rect(-6.14,.31,6.49,9.02,f+.0045,.002,w.ochre)
    a.rect(-2.235,-.353,-10.201,south+.08,f+.0035,.0023,YCEntry.floor)
    for y in np.arange(3.35,9,.87):
        end=-.349 if y<6.49 else .281
        box((end-6.125)/2,y,f+.0066,end+6.125,.004,.0009,w.plinth)
    for x in np.arange(-5.87,-.35,.87):
        box(x,(south+.086+8.934)/2,f+.0066,.004,8.934-south-.086,.0009,w.plinth)
    box(-3.242,YCEntry.door215-.074,f+.0077,5.776,.088,.0009,a.trim)
    for x in (-4.567,-.518):
        box(x,(south+.095+8.913)/2,f+h-.363,.295,8.913-south-.095,.363,a.plaster)
    for y in (YCEntry.pier215,8.628):
        end=-.353 if y<6.49 else 4.066
        start=-6.14+(YCEntry.projection215 if y<6.49 else 0)
        box((end+start)/2,y,f+h-.308,end-start,.231,.307,a.plaster)
    for x in (-2.98,-1.015):
        a.fixture(x,6.08,f+h-.018)
    for x in (-5.94,-.531):
        if x< -5:
            for low,high in ((south+.085,YCEntry.pier215-YCEntry.pier_width/2),
                             (YCEntry.pier215+YCEntry.pier_width/2,8.928)):
                rod((x,low,f+h-.435),(x,high,f+h-.435),.016,a.paint)
        else:
            rod((x,south+.085,f+h-.435),(x,8.928,f+h-.435),.016,a.paint)
    T=a.origin
