"""North half-landings. Interior photo looking north and panorama 94.

The projecting shell is retained. Its old five evenly spaced windows crossed
the intermediate slabs, so the glazing is now set out from each landing.
"""
class YingcaiNorthStair:
    x=48.595
    y=9.02
    arc_y=14.13
    r=1.879
    step=.293
    wall='英才内装 · 北梯粉刷'
    iron='英才内装 · 北梯蓝黑钢栏'
    grip='英才内装 · 北梯深棕扁扶手'
    finish='英才内装 · 北梯红褐水磨石'
    edging='英才内装 · 北梯浅灰砂浆'
    nosing='英才内装 · 北梯铜压条'
    dome='英才内装 · 北梯乳白圆灯'
    outer='英才 | 冷白竖条面砖 · V6'

    def __init__(self,a):
        self.a=a
        grain(self.wall,'d6d2c3','f2efe4',.85,3.5,.00061)
        grain(self.edging,'767574','9d9991',.66,29,.00043)
        grain(self.finish,'805946','bd9580',.45,45,.00037)
        mat(self.iron,'252e3d',.41,.53)
        p=mat(self.grip,'362527',.32,.18)
        p.inputs['Coat Weight'].default_value=.19
        mat(self.nosing,'907155',.31,.76)
        p=mat(self.dome,'e7e4d9',.4)
        p.inputs['Emission Color'].default_value=(1.,.943,.841,1.)
        a.timer(p.inputs['Emission Strength'],'default_value',.065,3.65)

    def remove_grid(self):
        ob=s.objects['北侧梯间 · L形屋面、悬空圆头与内退方窗']
        xf=self.a.origin.inverted() @ ob.matrix_world
        bm=bmesh.new()
        bm.from_mesh(ob.data)
        # Only detached pieces in the old flat opening. The nearby tiled
        # sides, neighbouring 3-light window and L-shaped roof stay in place.
        pool=set(bm.verts)
        discard=[]
        panes=0
        while pool:
            pending=[pool.pop()]
            part=set()
            while pending:
                v=pending.pop()
                if v in part:
                    continue
                part.add(v)
                pending.extend(e.other_vert(v) for e in v.link_edges)
            pool.difference_update(part)
            pts=np.array([tuple(xf@v.co) for v in part])
            if (np.max(abs(pts[:,0]-self.x))<.675 and pts[:,1].min()>15.74
                    and pts[:,2].min()>2.26 and pts[:,2].max()<22.55):
                discard.extend(part)
                panes+=sum(bool(ob.data.materials[p.material_index].get('HHUC_window'))
                           for p in {p for v in part for p in v.link_faces})
        assert panes==10,('north stair glazing',panes)
        bmesh.ops.delete(bm,geom=discard,context='VERTS')
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
        ob['梯窗']='五组半层窗已移至英才北梯，与半层平台共同放样。'

    def arc(self,lo,hi,z,h,inner,outer,material):
        if hi<=lo or h<=0:
            return
        n=max(3,round((hi-lo)*34))
        # Matching angular intervals keep both faces free of gaps.
        pts=[]
        for u in np.linspace(lo,hi,n+1):
            for rad,dz in ((inner,0),(outer,0),(outer,h),(inner,h)):
                pts.append((self.x+rad*cos(u),self.arc_y+rad*sin(u),z+dz))
        faces=[(0,1,2,3),tuple(range(n*4+3,n*4-1,-1))]
        for j in range(0,4*n,4):
            for i in range(4):
                a,b=j+i,j+(i+1)%4
                faces.append((a,a+4,b+4,b))
        build(pts,faces,material)

    def sash(self,mid):
        global T
        x=self.x
        bottom=mid+1.032
        top=bottom+1.994
        split=bottom+1.515
        # Two fixed upper lights and an outward-opening lower pair.
        y=16.052
        frame(x,y,bottom,1.078,1.994,.042,.084,self.iron)
        box(x,y,split,1.028,.078,.044,self.iron)
        box(x,y,split+.044,.039,.071,top-split-.082,self.iron)
        for side in (-1,1):
            self.a.west_stair.pane(x+side*.258,y,split+.043,.484,top-split-.083)
            # The photo shows plaster right up to the steel sash. Keep
            # facade tiles outside and let the curved inner wall form
            # the edge of the opening, without an applied trim strip.
            box(x+side*.604,16.025,bottom,.130,.116,1.994,self.wall)
            box(x+side*.604,16.128,bottom,.130,.090,1.994,self.outer)
            T=self.a.origin @ pose(x+side*.495,y,bottom+.038,-side*radians(9 if side==1 else 13))
            frame(-side*.245,0,.003,.489,1.474,.028,.041,self.iron)
            self.a.west_stair.pane(-side*.245,0,.031,.434,1.42)
            box(-side*.466,-.037,.598,.015,.048,.119,self.iron)
            for zz in (.183,1.197):
                cyl(0,0,zz,.012,.083,self.a.metal,10)
            T=self.a.origin
        # Follow the arc at the head and sill. A rectangular slab here
        # would stick out into the stairwell and cast a false ledge shadow.
        reveal=[(x+u,self.arc_y+sqrt(self.r**2-u*u)+.001)
                for u in np.linspace(-.539,.539,25)]
        reveal.extend([(x+.539,16.096),(x-.539,16.096)])
        for z in (bottom,top-.002):
            poly(reveal,z,.002,self.wall)
        box(x,16.157,bottom-.068,1.17,.133,.039,self.edging)

    def lamp(self,soffit):
        x,y=self.x,14.635
        cyl(x,y,soffit-.046,.189,.049,self.a.paint,40)
        cyl(x,y,soffit-.056,.181,.013,self.edging,40)
        rings=[(.172,0),(.17,.029),(.152,.058),(.118,.081),(.073,.095),(.027,.101)]
        pts=[(x+r*cos(u),y+r*sin(u),soffit-.055-z)
             for r,z in rings for u in np.linspace(0,tau,40,endpoint=False)]
        faces=[]
        for k in range(len(rings)-1):
            for i in range(40):
                a,b=40*k+i,40*k+(i+1)%40
                faces.append((a,a+40,b+40,b))
        faces.append(tuple(reversed(range(len(pts)-40,len(pts)))))
        build(pts,faces,self.dome)
        lamp=self.a.light('北梯吸顶灯',x,y,soffit-.176,.333,.333,13,48)
        lamp.data.color=(1.,.957,.898)

    def landing(self,mid,above):
        a=self.a
        x=self.x
        r=self.r
        c=self.arc_y
        edge=acos(.539/r)
        a.rect(x-1.902,x+1.902,11.95,c,mid-.177,.177,a.tile)
        poly([(x+1.916*cos(v),c+1.916*sin(v)) for v in np.linspace(0,pi,65)],
             mid-.177,.177,a.tile)
        # Interior arc and a continuous grey cement skirting return.
        for lo,hi in ((0,edge),(pi-edge,pi)):
            self.arc(lo,hi,mid,above-mid,r,1.927,self.wall)
        for z,h in ((mid,1.032),(mid+3.026,above-mid-3.026)):
            self.arc(edge-.003,pi-edge+.003,z,h,r,1.936,self.wall)
            self.arc(1.228,pi-1.228,z,h,1.925,2.091,self.outer)
        self.arc(0,pi,mid,.14,r-.018,r+.007,self.edging)
        self.sash(mid)
        ceiling=above-.18
        a.rect(x-1.9,x+1.9,11.95,c,ceiling-.019,.019,self.wall)
        poly([(x+1.902*cos(v),c+1.902*sin(v)) for v in np.linspace(0,pi,64)],
             ceiling-.019,.019,self.wall)
        box(x,c-.076,ceiling-.207,3.78,.164,.198,self.wall)
        box(x,11.973,ceiling-.159,3.79,.136,.153,self.wall)
        self.arc(0,pi,ceiling-.042,.026,r-.024,r+.008,self.a.plaster)
        self.lamp(ceiling-.019)
        for sgn in (-1,1):
            box(x+sgn*1.869,13.04,mid,.032,2.185,.141,self.edging)
        # Narrow traces of runoff confined to the sill, not every wall.
        for i,dx in enumerate((-.487,-.46,-.352,-.20,.126,.194,.226,.402,.45)):
            u=acos(dx/r)
            rad=r-.0018
            w=.002+.0017*(i%3)
            z=mid+1.012
            h=.18+.101*((i*5)%7)
            build([(x+dx+d,c+rad*sin(u),z-b) for d,b in
                   ((-w,0),(0,h),(w,.43*h),(w,0))],[(0,1,2,3)],self.a.dado)

    @staticmethod
    def slant(x,y0,y1,z0,z1,w,h,m):
        pts=[(y0,z0),(y1,z1),(y1,z1-h),(y0,z0-h)]
        faces=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
        build([(u,y,z) for u in (x-w/2,x+w/2) for y,z in pts],
              faces if y1>y0 else [f[::-1] for f in faces],m)

    def rail(self,x,y0,y1,z0,z1):
        # Square vertical pickets with ferrules on alternate rods. The
        # photograph shows a sloping concrete curb and no horizontal tubes.
        self.slant(x,y0,y1,z0+.082,z1+.082,.125,.241,self.edging)
        self.slant(x,y0,y1,z0+.991,z1+.991,.082,.067,self.grip)
        self.slant(x,y0,y1,z0+.925,z1+.925,.052,.022,self.iron)
        for j,u in enumerate(np.linspace(.017,.983,21)):
            y=y0+(y1-y0)*u
            z=z0+(z1-z0)*u
            box(x,y,z+.075,.019,.018,.837,self.iron)
            if j%2==0:
                box(x,y,z+.371,.033,.031,.238,self.iron)
                for v in (.364,.603):
                    box(x,y,z+v,.037,.035,.011,self.iron)

    def flight(self,f,t,k):
        mid=(f+t)/2
        rise=(t-f)/22
        x=self.x
        for leg in (0,1):
            d=1-2*leg
            xx=x+d*.966
            start,end,z=(9.02,11.95,f) if not leg else (11.95,9.02,mid)
            self.slant(xx,start,end,z-.003,z+10*rise-.003,1.822,.232,self.wall)
            self.slant(x+d*1.863,start,end,z+rise+.149,z+11*rise+.149,.043,.37,self.edging)
            for j in range(11):
                y=start+d*j*self.step
                top=z+(j+1)*rise
                if j<10:
                    box(xx,y+d*.1465,top-rise-.025,1.82,.293,rise+.025,self.a.tile)
                    box(xx,y+d*.1465,top-.009,1.39,.292,.011,self.finish)
                box(xx,y,top-rise-.011,1.823,.022,rise+.008,self.edging)
                box(xx,y-d*.013,top-rise+.002,1.39,.009,rise-.005,self.finish)
                box(xx,y+d*.01,top-.012,1.402,.052,.016,self.nosing)
                for offset in (.004,.016,.028):
                    box(xx,y+d*offset,top+.004,1.395,.005,.002,self.iron)
                for off in (-.577,.577):
                    cyl(xx+off,y+d*.009,top+.004,.005,.002,self.a.metal,8)
            self.rail(x+d*.122,start,end,z+rise,z+11*rise)
        # The grip levels out at the turn before climbing the next flight.
        for y,z in ((11.95,mid),(9.02,t)):
            if y==9.02 and k==4:
                continue
            up=rise if y==11.95 else (self.a.floors[k+2]-t)/22
            near=x+(.122 if y==11.95 else -.122)
            far=2*x-near
            box(x,y,z+.924,.324,.083,.067,self.grip)
            box(far,y,z+.924,.082,.083,up+.067,self.grip)
        obj=flush(f'英才北梯 · {k+1}至{k+2}层双跑')
        obj['踏步数']=22
        obj['层间高差']=t-f
        obj['依据']='北梯实拍，面向北窗右上左返。开窗角度、踏步数、标高和各层重复为推定。'

    def build(self):
        self.remove_grid()
        a=self.a
        x=self.x
        floors=a.floors[:-1]
        mids=[(f+t)/2 for f,t in zip(floors,floors[1:])]
        self.arc(1.228,pi-1.228,2.27,mids[0]-2.27,1.91,2.091,self.outer)
        self.arc(1.228,pi-1.228,mids[-1]+3.64,a.floors[-1]-mids[-1]-3.64,1.91,2.091,self.outer)
        for k,(f,t) in enumerate(zip(floors,floors[1:])):
            self.landing(mids[k],mids[k+1] if k<4 else mids[k]+3.64)
            self.flight(f,t,k)
        for sign in (-1,1):
            box(x+sign*1.966,11.575,.54,.175,5.11,21.805,self.wall)
        a.rect(x-1.94,x+1.94,9.02,14.13,.356,.184,a.tile)
        box(x-.94,9.092,.54,1.879,.13,2.47,self.wall)
        box(x-.94,9.013,.54,1.879,.034,.139,self.edging)
        for j,u in enumerate(np.linspace(.12,1.848,15)):
            box(x+u,8.981,18.90,.019,.019,.99,self.iron)
            if j%2==0:
                box(x+u,8.981,19.288,.031,.033,.24,self.iron)
        box(x+.978,8.981,19.864,1.836,.082,.067,self.grip)
        box(x+.978,8.981,18.90,1.836,.116,.084,self.edging)
        a.rect(x-1.938,x+1.938,9.02,14.13,22.343,.041,self.wall)
        flush('英才楼梯 · 两侧梯墙与内廊收口')
