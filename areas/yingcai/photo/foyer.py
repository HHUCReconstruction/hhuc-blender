"""West entrance hall, looking from the glass doors towards the court.
Column grid and openings come from the original facade survey. Decorative
dimensions and the contents of illegible displays are approximations.
"""


class YingcaiFoyer:
    marble='英才内装 · 大厅雅白石'
    border='英才内装 · 大厅深绿拼石'
    brass='英才内装 · 大厅黄铜'
    wood='英才内装 · 红木漆'
    red='英才内装 · 朱红帆'
    china='英才内装 · 瓷瓶白釉'
    landscape='英才内装 · 山水瓷釉'
    goldmap='英才内装 · 地球仪金色地图'
    painting='英才内装 · 迎客松画芯'

    def __init__(self,a):
        import json
        from pathlib import Path
        self.a=a
        self.refs=Path(__file__).parent/'refs'
        self.crest=json.loads((official_dir/'crest.json').read_text('utf8'))
        self.school=json.loads((official_dir/'paths.json').read_text('utf8'))
        for key,low,high,mid,rough in (
                (self.marble,'b9b6af','eeeae4','ddd9d0',.29),
                (self.border,'182a28','505957','32413c',.31)):
            p=grain(key,low,high,rough,3.4,.00006)
            tc=node('TexCoord',-1430,-650).outputs['Object']
            vein=noise(tc,3.8,-1180,-760,6)
            colour=ramp(vein,low,high,-870,-710,.27,.72)
            thread=ramp(vein,'737172','ffffff',-870,-950,.46,.50)
            last=thread.node.color_ramp.elements.new(.423)
            last.color=rgb('ffffff')
            link(mult(colour,thread,.33),p.inputs['Base Color'])
            M[key].diffuse_color=rgb(mid)
        for key,color,rough,metal in ((self.brass,'d4a855',.278,.77),(self.wood,'55261d',.31,0),
                (self.red,'9c3024',.48,.04),(self.china,'e5e5dc',.19,0)):
            p=mat(key,color,rough,metal)
            p.inputs['Coat Weight'].default_value=.28
            p.inputs['Coat Roughness'].default_value=.215
        for key,file,r,m in ((self.goldmap,'globe',.285,.58),(self.painting,'welcome',.64,0),
                             (self.landscape,'welcome',.24,0)):
            p=mat(key,'faf6ec',r,m)
            tex=node('TexImage',-760,0)
            tex.image=bpy.data.images.load(str(self.refs/f'yingcai-{file}.png'),check_existing=True)
            if not tex.image.packed_file:
                tex.image.pack()
            M[key]['HHUC_lobby_art']=True
            color=tex.outputs[0]
            if key==self.landscape:
                # Low-saturation mountain detail on the porcelain body.
                color=ramp(color,'173831','ecf0e8',-360,100,.04,.77)
                p.inputs['Coat Weight'].default_value=.31
            link(color,p.inputs[0])

    def hall(self):
        global T
        a=self.a
        T=a.origin
        floor='英才内装 · 门厅灰麻水磨石'
        p=mat(floor,'959391',.301)
        tc=node('TexCoord',-1230,-810).outputs['Object']
        chip=node('TexVoronoi',-940,-630)
        chip.inputs['Scale'].default_value=111
        link(tc,chip.inputs['Vector'])
        grit=noise(tc,205,-950,-955,2)
        mix=ramp(chip.outputs['Color'],'4f4d49','dedad5',-620,-630,.213,.804)
        link(mult(mix,ramp(grit,'625e59','ffffff',-610,-966,.36,.67),.48),p.inputs[0])
        bump(p,grit,.00016,.21)
        box(-9.27,-3.036,.54,17.63,14.88,.004,floor)
        # Continue the fixed glazing line up to the north corridor. Behind
        # the jamb the existing court pier ends at x=-.392, then the north
        # wing wall takes over at x=.14. Keep both structural backs in place.
        a.rect(a.court_glazing_x,-.392,-.374,.28,.54,2.831,a.plaster)
        a.rect(a.court_glazing_x,.14,.28,4.342,.54,2.831,a.plaster)
        for y in (-5.59,-.46):
            box(-9.245,y,.544,17.61,.214,.002,self.border)
        for x in (-17.70,-16.99,-16.27,-15.64,-8.62,-1.29):
            box(x,-3.025,.544, .151,4.913,.002,self.border)
        for x in (-15.64,-8.62,-1.29):
            for y in (-.46,-5.59,-10.33,4.083):
                box(x,y,.544,.47,.47,2.588,self.marble)
                for z,w,h in ((3.107,.515,.052),(3.159,.57,.039),(3.198,.635,.06)):
                    box(x,y,z,w,w,h,a.plaster)
                for z in (1.319,2.079,2.839):
                    box(x,y,z,.471,.471,.002,a.dado)
        # Close the joint between the recessed entrance soffit and the hall.
        box(-16.577,-1.721,3.338,.444,12.63,.069,a.plaster)
        # Coffers wrap the existing lights, retaining the surveyed ceiling height.
        for y in (-.46,-5.59,-10.33,4.083):
            for w,h in ((.71,.06),(.56,.11),(.435,.161)):
                box(-9.18,y,3.371-h,16.45,w,h,a.plaster)
        for x in (-15.64,-8.62,-1.29):
            for w,h in ((.72,.061),(.561,.112),(.436,.16)):
                box(x,-3.11,3.371-h,w,14.51,h,a.plaster)
        for y in (-.46,-5.59,-10.33,4.083):
            for x in (-14.51,-12.12,-9.73,-7.49,-4.97,-2.44):
                cyl(x,y,3.189,.082,.022,a.metal,24)
                cyl(x,y,3.186,.066,.006,a.lid,24)
        for y in (-8.03,-3.44,1.57):
            for x in (-3.8,-8.1,-12.4,-16.2):
                box(x,y,3.286,.944,.466,.02,a.metal)
                box(x,y,3.279,.899,.428,.009,a.lid)
                for i in range(-4,5):
                    box(x+i*.096,y,3.266,.008,.43,.014,a.metal)
                for k in (-1,0,1):
                    box(x,y+.112*k,3.265,.91,.008,.014,a.metal)
        flush('英才大厅 · 石柱拼花地坪与藻井灯格',.001)
        mottos=('回归本分','回归常识','回归梦想','回归初心')
        for i,title in enumerate(mottos):
            T=a.origin@pose((-15.64,-8.62)[i//2]-.235,(-.46,-5.59)[i%2],0,-pi/2)
            for j,c in enumerate(title):
                z=2.598-j*.283
                if j>1:
                    box(0,-.005,z-.127,.252,.009,.254,a.dado)
                    frame(0,-.012,z-.128,.255,.256,.004,.005,a.trim)
                    for u,v in ((.119,.119),(.119,-.119),(.12,0),(0,.12)):
                        rod((-u,-.011,z-v),(u,-.011,z+v),.00096,a.trim,5)
                a.caption(c,0,-.014 if j>1 else -.002,z,.201,.204,YCEntry.hall_blue,depth=.014)
            obj=flush('英才大厅 · '+title)
            obj['题字']=title

    def displays(self):
        global T
        a=self.a
        # View from the west entrance. Keep the opening to the north wing clear.
        for x,y,theta in ((-10.919,3.876,0),(-10.919,-10.124,pi)):
            T=a.origin@pose(x,y,0,theta)
            box(0,0,.544,10.794,.137,2.82,a.plaster)
            box(0,-.081,.544,10.794,.04,.109,self.border)
            for j in range(-8,9):
                box(j*.61,-.07,.659,.003,.004,2.692,a.dado)
            for z in (1.27,1.88,2.49,3.1):
                box(0,-.07,z,10.785,.004,.003,a.dado)
            if theta:
                # The blue plaques opposite the college panel have silver
                # borders, corner fasteners and a blue university seal at left.
                # Only the names legible in the entrance photographs are set.
                for row,z in enumerate((2.39,1.866,1.342)):
                    for j in range(7):
                        x=(j-3)*1.176
                        box(x,-.094,z-.217,1.033,.043,.434,YCEntry.zinc)
                        box(x+.044,-.117,z-.164,.839,.005,.328,YCEntry.cyan)
                        box(x-.449,-.117,z-.216,.014,.006,.432,self.red)
                        for dx in (-.49,.49):
                            for dz in (-.193,.193):
                                rod((x+dx,-.115,z+dz),(x+dx,-.134,z+dz),.012,a.metal,10)
                        a.caption('',x-.408,-.121,z,.081,.081,a.blue,
                                  contours=self.crest,depth=.0012)
                        if row==2 and j==4:
                            a.caption('常州校区',x+.042,-.12,z+.055,.296,.061,a.white,depth=.001)
                            a.caption('工程训练中心',x+.042,-.12,z-.055,.464,.058,self.brass,depth=.001)
                        else:
                            a.caption('机电工程学院',x+.042,-.12,z,.453,.063,a.white,depth=.001)
                continue
            # 2022 lobby photos, blue panel beside the west entrance. The
            # official crest already contains both outlines of the blossom.
            box(-4.108,-.103,.651,2.201,.054,2.648,a.blue)
            a.caption('',-4.108,-.131,2.618,.492,.492,a.white,
                      contours=self.crest,depth=.0018)
            a.caption('机电工程学院',-4.108,-.131,2.266,.798,.111,a.white,depth=.0018)
            for j,line in enumerate(('COLLEGE OF MECHANICAL AND','ELECTRICAL ENGINEERING')):
                a.caption(line,-4.108,-.131,2.143-j*.073,.842-.014*j,.045,a.white,depth=.0015)
            for j,(cn,en) in enumerate((('学生中心','Student-Centered'),
                                        ('产出导向','Outcome-Based Education'),
                                        ('持续改进','Continuous Improvement'))):
                x=-4.108+(j-1)*.667
                a.caption(cn,x,-.131,1.779,.472,.094,a.white,depth=.0015)
                a.caption(en,x,-.131,1.701,.424,.023,a.white,depth=.0013)
            topics=('学院概况','学科建设','师资队伍','本科教学','科学研究','人才培养','国际交流','学生工作')
            for j,title in enumerate(topics):
                x=-2.408+j*.987
                box(x,-.094,1.414,.83,.042,1.188,YCEntry.zinc)
                box(x,-.116,1.433,.795,.01,1.151,a.white)
                frame(x,-.125,1.414,.83,1.188,.008,.011,a.metal)
                box(x-.224,-.124,2.5,.323,.005,.058,a.blue)
                a.caption(title,x,-.127,2.405,.391,.081,YCEntry.stripe,depth=.002)
                for ix in (-.383,.383):
                    for iz in (1.453,2.565):
                        rod((x+ix,-.12,iz),(x+ix,-.144,iz),.014,a.metal,10)
                for ix in (-1,1):
                    for row in range(2):
                        u=x+ix*.181
                        z=1.572+.382*row
                        box(u,-.124,z,.337,.003,.173,a.dado)
                        for k in range(5):
                            width=.294 if k<4 else .216
                            box(u-.144+width/2,-.125,z+.2+k*.022,width,.003,.006,a.trim)
                        # Abstract technical diagrams, no invented names or awards.
                        for k in range(6):
                            h=.04+.087*(.5+.5*sin(2.3*k+j+row*3+ix))
                            box(u+(k-2.5)*.048,-.128,z+.018,.03,.004,h,(a.blue,YCEntry.cyan)[k%2])
                box(x,-.125,1.485,.711,.005,.018,a.blue)
        # The floor directory sits on the narrow pier beside the painting.
        T=a.origin@pose(a.court_glazing_x-.0365,.738,0,-pi/2)@Matrix.Diagonal((.795,1,1,1))
        box(0,0,1.12,1.025,.073,1.702,a.white)
        frame(0,-.043,1.12,1.024,1.7,.028,.029,a.metal)
        box(0,-.042,2.488,.93,.012,.24,a.blue)
        a.caption('楼层索引',0,-.051,2.61,.584,.115,a.white)
        for i in range(6):
            z=1.298+i*.202
            box(0,-.041,z-.096,.899,.014,.174,a.dado)
            a.caption(str(i+1)+'F',-.313,-.05,z,.117,.088,YCEntry.stripe)
            box(.099,-.054,z-.028,.501,.005,.063,YCEntry.cyan if i%2 else self.brass)
        ob=flush('英才大厅 · 机电学院双语展墙与三排蓝匾')
        ob['校徽']='河海大学 · 官方轮廓'
        ob['展牌行列']=[3,7]
        ob['图文']='校徽及三组理念按西门厅照片复原。展板内文、各排数量和未拍清的蓝匾内容为示意。'
        T=a.origin@pose(-18.75,-1.72,0,-pi/2)
        for x in (-5.038,-3.21,.455,1.361,3.21,5.038):
            y=.352 if abs(x)>2 else .299
            a.caption('',x-.279,y,1.516,.086,.086,a.white,contours=self.crest,depth=.0013)
            a.caption('',x-.103,y,1.516,.208,.068,a.white,contours=self.school,depth=.0013)
            a.caption('机电工程学院',x+.174,y,1.515,.279,.043,a.white,depth=.0013)
        a.caption('视频监控区域',2.074,.064,1.838,.221,.034,a.white)
        box(2.067,.063,1.883,.107,.007,.046,a.white)
        rod((2.124,.064,1.907),(2.152,.064,1.907),.017,a.white,8,.026)
        rod((2.05,.063,1.897),(2.015,.063,1.865),.005,a.white)
        a.caption('',.404,.277,2.033,.111,.111,a.white,contours=self.crest)
        a.caption('机电工程学院',.404,.277,1.901,.364,.052,a.white)
        box(0,1.101,3.015,.377,.08,.154,a.green)
        a.caption('安全出口',0,1.145,3.09,.292,.077,a.white,side=-1)
        flush('英才大厅 · 门贴校徽、院名与入口标识')

    @staticmethod
    def surface(profile,material,steps=64,spin=0):
        """Revolve pairs of (radius, z, texture latitude), with split seam UVs."""
        for i in range(steps):
            def pt(j,row):
                r,z,v=row
                t=tau*j/steps+spin
                return (r*cos(t),r*sin(t),z),(j/steps,v)
            for a,b in zip(profile,profile[1:]):
                ring=[pt(i,a),pt(i+1,a),pt(i+1,b),pt(i,b)]
                if abs(a[0])<1.e-6: del ring[1]
                if abs(b[0])<1.e-6: del ring[2]
                pts,uv=zip(*ring)
                build(pts,[tuple(range(len(pts)))],material,uv)

    def globe(self):
        global T
        a=self.a
        place=a.origin@pose(-2.168,-.062,.546,-pi/2)
        T=place
        for z,w,h in ((0,.975,.073),(.073,.908,.041),(.114,.851,.026),(.667,.869,.047),(.714,.949,.092)):
            box(0,0,z,w,w*.84,h,self.wood)
        for x in (-.331,.331):
            for y in (-.268,.268):
                for z,h,r,r1 in ((.14,.063,.051,.045),(.203,.047,.045,.029),(.25,.328,.029,.039),
                                 (.578,.043,.043,.052),(.621,.046,.049,.049)):
                    rod((x,y,z),(x,y,z+h),r,self.wood,16,r1)
                for z in (.186,.231,.58,.633):
                    cyl(x,y,z,.049,.012,self.brass,24)
                for k in range(3):
                    def helix(t):
                        a=k*tau/3+tau*t
                        return (x+.033*cos(a),y+.033*sin(a),.252+t*.327)
                    for i in range(16):
                        rod(helix(i/16),helix((i+1)/16),.005,self.wood,6)
        for z,r,h,m in ((.808,.174,.032,self.brass),(.84,.115,.071,self.wood),(.911,.082,.043,self.brass)):
            cyl(0,0,z,r,h,m,32)
        box(0,-.401,.737,.377,.007,.049,self.brass)
        # One meridian follows the tilted spindle. The equatorial rail sits level.
        for plane in (0,1):
            def arc(t):
                return (.475*cos(t),0,1.418+.475*sin(t)) if plane else (.461*cos(t),.461*sin(t),1.418)
            for j in range(96):
                rod(arc(j*tau/96),arc((j+1)*tau/96),.011 if plane else .007,self.brass,8)
        T=place@pose(z=1.418)@Matrix.Rotation(-.349,4,'Y')
        for v in (-1,1):
            rod((0,0,.42*v),(0,0,.509*v),.018,self.brass,12)
        flush('英才大厅 · 地球仪绞柱木座与子午圈',.0015)
        self.surface([(.437*cos(t),.437*sin(t),.5+t/pi) for t in np.linspace(-pi/2,pi/2,57)],
                     self.goldmap,112,pi/2-1.76)
        obj=flush('英才大厅 · 金色地球仪')
        for p in obj.data.polygons: p.use_smooth=True
        obj['依据']='金色球体和木架见大厅实拍，球面地图为生成纹样。'

    def ship(self):
        global T
        a=self.a
        T=a.origin@pose(-2.192,-5.514,.546,-pi/2)
        for z,w,h in ((0,.881,.068),(.068,.822,.071),(.139,.741,.731),
                      (.87,.786,.037),(.907,.835,.05),(.957,.906,.062)):
            box(0,0,z,w,w*.683,h,self.wood)
        frame(0,-.256,.21,.578,.579,.013,.016,a.oak)
        box(0,-.313,.966,.49,.01,.047,self.brass)
        for x in (-.247,.247):
            box(x,0,1.018,.068,.241,.096,self.wood)
        # Model junk with upswept ends, three fully battened sails and stays.
        for j in range(18):
            def hull(i):
                t=i/9-1
                x=.524*t
                w=.141-.091*t**4
                z=1.095+.076*t*t
                return [(x,-w,z+.149),(x,-w*.57,z),(x,w*.57,z),(x,w,z+.149)]
            pts=hull(j)+hull(j+1)
            polys=[(i,i+4,(i+1)%4+4,(i+1)%4) for i in range(4)]
            if j==0: polys.append((0,1,2,3))
            if j==17: polys.append((7,6,5,4))
            build(pts,polys,self.wood)
            for k in (0,3):
                u,v=hull(j)[k],hull(j+1)[k]
                rod(u,v,.009,self.brass,8)
                rod(u,(u[0],u[1],u[2]+.051),.0038,self.wood,6)
                rod((u[0],u[1],u[2]+.051),(v[0],v[1],v[2]+.051),.005,self.wood,6)
        for x,h,w in ((-.329,.558,.288),(.006,.788,.383),(.341,.61,.272)):
            cyl(x,0,1.239,.012,h+.206,self.wood,12)
            def sail(k,j):
                u,v=k/6,j/8
                return (x+(u-.46)*w*(.94-.228*v+.176*sin(pi*v))-.047*v,
                        -.034-.055*sin(u*pi)-.018*sin(v*pi)+.06*(u-.5),
                        1.329+h*v+.059*u*v-.035*sin(pi*u))
            for j in range(9):
                for k in range(6):
                    u,v=sail(k,j),sail(k+1,j)
                    rod(u,v,.0054,self.wood,6)
                    if j<8:
                        q=[u,v,sail(k+1,j+1),sail(k,j+1)]
                        build(q+[(px,py+.003,pz) for px,py,pz in q],
                              [(0,1,2,3),(7,6,5,4)],self.red)
            tip=1.445+h
            build([(x,0,tip),(x-.144,-.016,tip-.036),(x,0,tip-.066)],[(0,1,2)],self.red)
            for side in (-1,1):
                rod((x,0,tip-.06),(x+.122*side,.132*side,1.272),.0027,self.brass,5)
        flush('英才大厅 · 三桅红帆船与木展台')

    def art(self):
        global T
        a=self.a
        # Seen from the west, the screen stands left of and behind the globe.
        # The 68 mm half-depth of the finials leaves 22 mm to the real wall.
        T=a.origin@pose(a.court_glazing_x-.09,2.528,.544,-pi/2)
        for side in (-1,1):
            x=side*1.228
            # Short heels and forward braces keep the skids clear of the wall.
            for dy in (-.393,.001):
                box(x,dy,0,.148,.122,.029,self.wood)
            box(x,-.198,.029,.151,.53,.067,self.wood)
            box(x,-.125,.096,.116,.376,.044,self.wood)
            box(x,0,.14,.094,.104,1.702,self.wood)
            rod((x,-.29,.108),(x,0,.427),.019,self.wood,10)
            for z in (.152,.387,1.738):
                box(x,0,z,.101,.111,.018,a.oak)
            box(x,0,1.837,.117,.136,.034,self.wood)
        # Panel, back, moulded lower apron and a separate openwork head rail.
        box(0,0,.232,2.39,.085,.198,self.wood)
        box(0,.015,.423,2.384,.045,1.313,self.wood)
        for z,w,h in ((.195,2.472,.047),(.416,2.467,.054),(1.712,2.492,.055),
                      (1.866,2.57,.043),(1.909,2.604,.023)):
            box(0,0,z,w,.102,h,self.wood)
        for i in range(-2,3):
            frame(i*.457,-.046,.254,.421,.141,.011,.012,a.oak)
        for i in range(-12,13):
            x=i*.093
            box(x,0,1.766,.013,.045,.1,self.wood)
            for side in (-1,1):
                box(x+.023*side,0,1.807,.033,.04,.012,self.wood)
                box(x+.039*side,0,1.787,.01,.04,.052,self.wood)
        for w,h,b,m,y in ((2.405,1.323,.039,self.wood,-.044),
                          (2.332,1.265,.008,self.brass,-.048),
                          (2.31,1.246,.016,a.oak,-.043)):
            frame(0,y,1.09-h/2,w,h,b,.026,m)
        # Preserve the aspect ratio of the generated painting. The front
        # faces the west entrance. The back is parallel to the north wing wall.
        box(0,-.019,.476,2.292,.026,1.228,self.china)
        build([(-1.091,-.034,.484),(1.091,-.034,.484),(1.091,-.034,1.696),(-1.091,-.034,1.696)],
              [(0,1,2,3)],self.painting,[(0,0),(1,0),(1,1),(0,1)])
        frame(0,.045,.455,2.32,1.274,.026,.022,a.oak)
        obj=flush('英才大厅 · 迎客松落地木屏',.0014)
        obj['依据']='按校友确认，地球仪左后方靠正面墙落地，画面朝西门，墙面与天井固定玻璃齐平。横档据实拍，木脚与具体尺寸推定。'
        obj['屏风净高']=1.932
        # The pair flanks the inner faces of the two doorway piers. Keep
        # both on the terrazzo, inside the entrance and clear of the glass.
        for y in (.536,-3.976):
            T=a.origin@pose(-16.799,y,.544)
            body=[(.143,0),(.163,.027),(.161,.113),(.183,.364),(.21,.593),(.233,.802),
                  (.228,.944),(.185,1.047),(.13,1.115),(.102,1.265),(.106,1.406),
                  (.119,1.498),(.157,1.56),(.152,1.575),(.133,1.566),(.093,1.46),(.082,1.22),(.0,1.2)]
            for j,(u,v) in enumerate(zip(body,body[1:])):
                painted=j in (2,3,4,5,6,7,9,10)
                tag=self.landscape if painted else self.china
                low,scale=(.113,1.021) if j<9 else (1.115,.438)
                self.surface([(r,z,.024+.74*(z-low)/scale) for r,z in (u,v)],tag,48,0)
            for r,z in ((.163,.037),(.161,.113),(.231,.952),(.131,1.114),(.156,1.56)):
                cyl(0,0,z,r+.002,.01,self.brass,48)
        obj=flush('英才大厅 · 西门两侧山水瓷瓶')
        obj['数量']=2
        obj['位置']='西门玻璃内侧，两根门柱各一只，瓶底齐水磨石地面。'
        for p in obj.data.polygons:
            if len(p.vertices)==4:p.use_smooth=True

    def build(self):
        global T,collection
        saved=T,collection
        collection=s.objects['英才西门 · 固定侧窗、半开玻璃门与防撞条'].users_collection[0]
        self.hall()
        self.displays()
        self.globe()
        self.ship()
        self.art()
        T,collection=saved


YingcaiFoyer(yc_inside).build()
