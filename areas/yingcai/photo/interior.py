"""North wing circulation. All positions here use the local facade axes.

West flights run east-west, with court windows on the south and doors on the
north. The precise shaft position, dimensions and room divisions are estimates.
"""
class YingcaiInterior:
    origin = W @ pose(95.85,-9.925)
    court_glazing_x = -.619  # Fixed glazing of the two courtyard portals
    floors = (.54,4.34,7.98,11.62,15.26,18.90,22.54)
    plaster = '英才内装 · 暖白粉刷'
    dado = '英才内装 · 浅灰墙裙'
    tile = '英才内装 · 米灰水磨石'
    trim = '英才内装 · 灰黑磨边'
    panel = '英才内装 · 涂装木门'
    metal = '英才内装 · 拉丝铝'
    oak = '英才内装 · 胡桃木'
    lid = '英才内装 · 格栅灯罩'
    clear = '英才 | 门厅净玻'
    paint = '英才内装 · 暖白钢板'
    dark = '英才内装 · 枪灰烤漆'
    white = '英才内装 · 白色印字'
    blue = '英才内装 · 导视蓝'
    green = '英才内装 · 疏散绿'

    def __init__(self):
        global T, collection
        self.saved = T,collection
        self.start = len(s.objects)
        T = self.origin
        collection = s.objects['广场北门 · 独立挑窗与凹入门洞'].users_collection[0]
        self.group = collection
        for key,a,b,rough,freq,depth in (
            (self.plaster,'dedad0','f5f2e9',.84,4,.00032),
            (self.dado,'b5b4a9','d4d1c2',.54,5,.00023),
            (self.tile,'9a9992','cbc9c0',.42,68,.00052),
            (self.trim,'44494a','70726c',.46,42,.00037)):
            p=grain(key,a,b,rough,freq,depth)
            if key==self.tile:
                # Small exposed chips in a honed, grey terrazzo binder.
                uv=node('TexCoord',-1480,-710).outputs['Object']
                chips=node('TexVoronoi',-1190,-730)
                chips.voronoi_dimensions='3D'
                chips.inputs['Scale'].default_value=99
                link(uv,chips.inputs['Vector'])
                base=ramp(noise(uv,147,-1210,-1090,2),'736e67','dedcd4',-635,-870,.347,.65)
                speck=ramp(chips.outputs['Distance'],'827e77','ffffff',-610,-569,.15,.37)
                link(mult(base,speck,.47,-302,-674),p.inputs['Base Color'])
                p.inputs['Roughness'].default_value=.48
        for key,c,r,m in ((self.metal,'abaeac',.33,.81),(self.paint,'dfdfd7',.43,.18),
                (self.blue,'215788',.38,.12),(self.white,'efeee4',.47,0),
                (self.green,'197453',.44,.02),(self.dark,'35383a',.39,.53)):
            mat(key,c,r,m)
        for key,a,b in ((self.oak,'452316','84462b'),(self.panel,'775039','b6805e')):
            p = mat(key,b,.37)
            v = node('TexCoord',-1540,-240)
            grain_dir = node('VectorMath',-1260,-200)
            grain_dir.operation = 'MULTIPLY'
            grain_dir.inputs[1].default_value = (1.3,52,8) if key==self.oak else (33,33,1.7)
            link(v.outputs['Object'],grain_dir.inputs[0])
            n = noise(grain_dir.outputs[0],1,-970,-100,4)
            link(ramp(n,a,b,-650,0,.20,.78),p.inputs['Base Color'])
            bump(p,n,.00018,.24)
            p.inputs['Coat Weight'].default_value = .12
            p.inputs['Coat Roughness'].default_value = .31
        p = mat(self.lid,'eeede3',.48)
        p.inputs['Emission Color'].default_value=(1,.942,.833,1)
        self.timer(p.inputs['Emission Strength'],'default_value',1.32,1.57)
        self.count=0
        YCEntry.finishes()
        self.west_stair=YingcaiWestStair(self)

    @staticmethod
    def timer(owner,path,day,night):
        d=owner.driver_add(path).driver
        v=d.variables.new()
        v.type='SINGLE_PROP'
        v.name='h'
        v.targets[0].id=s.objects['HHUC · 环境控制']
        v.targets[0].data_path='["当地时间"]'
        d.expression=f'{day}+({night-day})*min(1,max(0,abs(h-12)-5.5))'

    def light(self,title,x,y,z,w,d,day,night):
        self.count+=1
        label=f'英才室内 · {title} {self.count:02}'
        data=bpy.data.lights.new(label,'AREA')
        data.shape='RECTANGLE'
        data.size,data.size_y=w,d
        data.color=(1.,.944,.865)
        self.timer(data,'energy',day,night)
        lamp=bpy.data.objects.new(label,data)
        self.group.objects.link(lamp)
        lamp.matrix_world=self.origin @ pose(x,y,z)
        lamp['灯组']='英才楼 · 室内照明'
        lamp['依据']='按空间尺度配光，功率和开灯时刻为推定'
        return lamp

    def caption(self,text,x,y,z,w,h,material,side=1,contours=None,depth=.003):
        # Font outlines in the same batched mesh as each plate.
        cu=bpy.data.curves.new('室内标牌排版','CURVE' if contours else 'FONT')
        if contours:
            cu.dimensions='2D'
            cu.fill_mode='BOTH'
            for shape in contours:
                for path in shape:
                    points=[(u,-v) for u,v in path]
                    if points[-1]==points[0]:
                        points.pop()
                    if len(points)<3:
                        continue
                    spline=cu.splines.new('POLY')
                    spline.points.add(len(points)-1)
                    for pt,(u,v) in zip(spline.points,points):
                        pt.co=(u,v,0,1)
                    spline.use_cyclic_u=True
        else:
            cu.body=text
            cu.font=next(f for f in bpy.data.fonts if f.name.startswith('SimHei'))
        cu.resolution_u=4
        cu.extrude=.016
        obj=bpy.data.objects.new('排字',cu)
        tmp=bpy.data.scenes.new('门牌字形')
        tmp.collection.objects.link(obj)
        with bpy.context.temp_override(scene=tmp,view_layer=tmp.view_layers[0]):
            graph=bpy.context.evaluated_depsgraph_get()
            me=bpy.data.meshes.new_from_object(obj.evaluated_get(graph),depsgraph=graph)
        pts=np.array([tuple(v.co) for v in me.vertices])
        pts=(pts-pts.min(0))/np.ptp(pts,axis=0)-.5
        build([(x+side*a*w,y-side*(c+.5)*depth,z+b*h) for a,b,c in pts],
              [tuple(p.vertices) for p in me.polygons],material)
        bpy.data.objects.remove(obj,do_unlink=True)
        bpy.data.curves.remove(cu)
        bpy.data.meshes.remove(me)
        bpy.data.scenes.remove(tmp)

    def rect(self,x0,x1,y0,y1,z,h,m):
        assert x1>x0 and y1>y0 and h>0
        box((x0+x1)/2,(y0+y1)/2,z,x1-x0,y1-y0,h,m)

    def fixture(self,x,y,z):
        box(x,y,z-.052,1.23,.316,.052,self.paint)
        for sign in (-1,1):
            box(x,y+sign*.139,z-.085,1.23,.025,.038,self.metal)
            rod((x-.56,y+sign*.067,z-.078),(x+.56,y+sign*.067,z-.078),.021,self.lid,10)
        for u in (-.59,.59):
            box(x+u,y,z-.104,.042,.27,.052,self.paint)

    def wall(self,x0,x1,y,f,h):
        if x1-x0<.005:
            return
        for low,high,d,m in ((0,.112,.169,self.trim),(.112,1.07,.155,self.dado),
                             (1.07,1.092,.162,self.metal),(1.092,h,.14,self.plaster)):
            box((x0+x1)/2,y,f+low,x1-x0,d,high-low,m)

    def doorway(self,x,y,f,h,side,width,ajar):
        # True openings with a glazed transom. Keep all swings inside the bay.
        for q in (-1,1):
            box(x+width*q/2,y,f,.073,.198,2.417,self.panel)
            box(x+width*q/2,y-side*.11,f,.088,.024,2.428,self.oak)
        box(x,y,f+2.372,width,.199,.067,self.panel)
        box(x,y,f+2.078,width,.126,.057,self.panel)
        build([(x+a,y,f+b) for a,b in ((-.5*width,2.135),(.5*width,2.135),
              (.5*width,2.372),(-.5*width,2.372))],[(0,1,2,3)],self.clear)
        box(x,y,f+2.44,width,.14,h-2.44,self.plaster)
        box(x,y,f+.004,width,.193,.008,self.trim)
        global T
        old=T
        T=old @ pose(x-side*(width/2-.046),y,f,pi-.18 if ajar else pi/2)
        length=width-.093
        # Door local Y runs toward the lock. Rotate a closed leaf toward +X.
        mid=-side*length*.5
        box(0,mid,.018,.051,length,1.197,self.panel)
        box(0,mid,1.868,.051,length,.202,self.panel)
        for q in (-1,1):
            box(0,mid+q*(length-.136)/2,1.215,.051,.136,.653,self.panel)
        a,b=mid-length*.5+.133,mid+length*.5-.133
        build([(0,a,1.215),(0,b,1.215),(0,b,1.868),(0,a,1.868)],
              [(0,1,2,3)],self.clear)
        v=-side*(length-.10)
        rod((-.073,v,1.022),(.073,v,1.022),.024,self.metal)
        for q in (-1,1):
            box(q*.069,v+side*.058,1.013,.021,.146,.021,self.metal)
            box(q*.027,v,.906,.006,.047,.161,self.metal)
            box(q*.027,mid,.084,.005,length-.008,.146,self.oak)
            for z in (1.213,1.864):
                box(q*.026,mid,z,.016,length-.253,.024,self.oak)
        T=old
        box(x+side*(width/2+.20),y-side*.082,f+1.3,.077,.024,.094,self.paint)
        box(x+side*(width/2+.20),y-side*.098,f+1.32,.044,.012,.053,self.white)

    def floors_and_rooms(self):
        for k,(f,upper) in enumerate(zip(self.floors,self.floors[1:])):
            h=upper-f-.185
            west=4.24 if k>=2 else .22
            # Floor openings are full rectangles between the two landings.
            for a,b,c,d in ((west,74.12,6.49,9.02),(west,4.24,.28,6.49),
                    (11.47,53.,.28,6.49),(53.,74.12,-1.118,6.49),
                    (west,46.625,9.02,15.266),(50.565,74.12,9.02,15.266)):
                if a==b:
                    continue
                self.rect(a,b,c,d,f-.184,.184,self.tile)
                self.rect(a,b,c,d,f+h-.014,.014,self.plaster)
            for y in (6.65,8.867):
                box((west+74.12)/2,y,f+.001,74.12-west,.057,.003,self.trim)
            for x in np.arange(west+.6,74,.912):
                box(x,7.755,f+.001,.005,2.14,.001,self.dado)
            if k and k!=1:
                box(west,7.755,f,.168,2.66,h,self.plaster)
            for y0,y1 in ((.28,6.49),(9.02,15.266)):
                if k!=1:
                    box(west,(y0+y1)/2,f,.16,y1-y0,h,self.plaster)
            # Bays follow the north ribbon windows and the south court windows.
            south=[(west,4.24),(11.47,15.13),(15.13,22.7),(22.7,30.28),
                   (30.28,37.85),(37.85,45.41),(45.41,53.),(53.,60.12),(60.12,67.24),(67.24,74.09)]
            north=[(west,7.81),(7.81,15.58),(15.58,23.35),(23.35,31.12),(31.12,38.89),
                   (38.89,46.625),(50.565,53.07),(53.07,60.12),(60.12,67.24),(67.24,74.09)]
            for side,y,ranges in ((-1,6.49,south),(1,9.02,north)):
                for i,(a,b) in enumerate(ranges):
                    if a==b:
                        continue
                    if k==1 and side==-1 and i==0:
                        # East side of the solid return beside the west stair.
                        box(b,3.386,f,.141,6.208,h,self.plaster)
                        continue
                    if k==1 and side==-1 and a==45.41:
                        # The enclosed bridge meets the corridor opposite the north stair.
                        self.wall(a,46.21,y,f,h)
                        self.wall(48.74,b,y,f,h)
                        box(47.475,y,f+2.754,2.53,.17,h-2.754,self.plaster)
                        box(b,(y+.282)/2,f,.141,y-.282,h,self.plaster)
                        continue
                    if k==1 and side==1 and i<2:
                        # The recessed lift replaces the first two generic bays.
                        continue
                    end=15.248 if side==1 else (-1.098 if a>=53 else .282)
                    if b<74:
                        box(b,(y+end)/2,f,.141,abs(end-y),h,self.plaster)
                    if (k==0 and side==1 and a==38.89):
                        self.wall(a,41.54,y,f,h)
                        self.wall(44.01,b,y,f,h)
                        continue
                    if b-a<2.6 or (k>=2 and i==0 and side==-1):
                        self.wall(a,b,y,f,h)
                        continue
                    w=1.022
                    x=a+1.223 if side==1 else b-1.276
                    self.wall(a,x-w/2,y,f,h)
                    self.wall(x+w/2,b,y,f,h)
                    self.doorway(x,y,f,h,side,w,(i*3+k+side)%7==0)
            for x in (6.03,13.62,21.28,28.95,36.53,44.08,51.78,59.57,67.12,72.63):
                box(x,7.755,f+h-.226,.228,2.39,.226,self.plaster)
                self.fixture(x-.98,7.755,f+h-.014)
            for x in (10.25,24.2,38.2,52.2,66.10):
                day=22 if k==1 and x==10.25 else 91
                lamp_z=f+2.705 if k==1 and x in (24.2,38.2) else f+h-.25
                self.light('走廊灯',x,7.755,lamp_z,8.1,.68,day,124)
            box(48.595,8.852,f+2.413,3.91,.184,h-2.413,self.plaster)
            box(48.595,8.749,f+2.56,.549,.037,.216,self.green)
            self.caption(str(k+1)+'F',48.595,8.728,f+2.669,.244,.139,self.white)
            ob=flush('英才北翼 · '+str(k+1)+'F 走廊与门窗')
            ob['依据']='门位与房间分隔按窗跨推定。楼层标高沿用航拍立面。'
            ob['楼面']=f
        # Dogleg from the west lobby into the first-floor corridor.
        self.rect(-5.71,-.033,4.472,9.36,.355,.185,self.tile)
        self.rect(-.033,.22,4.472,6.49,.355,.185,self.tile)
        box(.065,5.51,.54,.152,2.045,2.84,self.plaster)
        self.rect(-.033,.22,6.49,9.02,.355,.185,self.tile)
        self.rect(-5.71,.22,4.36,9.36,3.362,.046,self.plaster)
        box(-5.65,6.865,.54,.134,5.01,2.83,self.plaster)
        box(-2.73,9.195,.54,5.93,.168,2.84,self.plaster)
        self.wall(-5.64,-4.91,4.412,.54,2.84)
        self.wall(-2.42,.24,4.412,.54,2.84)
        self.fixture(-3.62,6.31,3.36)
        self.light('门厅转角',-3.38,6.7,3.19,2.1,2.63,64,81)
        flush('英才门厅 · 西门至首层内廊')

    def stairs(self):
        self.west_stair.build()
        YingcaiNorthStair(self).build()


yc_inside=YingcaiInterior()
yc_inside.floors_and_rooms()
yc_inside.stairs()
