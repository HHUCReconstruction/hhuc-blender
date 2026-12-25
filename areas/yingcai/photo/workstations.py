"""Mirrored blue partitions in Yingcai 2F. Local +Y points into each bay.

Only the positions confirmed in the sketch are repeated. N5/N6 are the
only readable labels in 215. Never derive occupancy from partition IDs.
"""


class YingcaiWorkrooms:
    def __init__(self, area):
        self.area, self.a, self.w = area, area.a, area.w

    def panel(self, length, count, labels=()):
        a, w = self.a, self.w
        step = length / count
        for i in range(count):
            u = (i+.5)*step
            box(u,0,.062,step-.019,.033,1.276,self.area.cobalt)
            if i<len(labels) and labels[i]:
                a.caption(labels[i],u-step*.31,-.018,1.27,.093,.049,a.white)
            box(u,-.034,.869,.09,.031,.079,a.paint)
            for dx in (-.019,.019):
                box(u+dx,-.051,.907,.006,.004,.019,a.dark)
        for i in range(count+1):
            box(i*step,0,.039,.021,.043,1.322,w.silver)
        for z in (.045,.521,1.338):
            box(length/2,0,z,length,.044,.022,w.silver)

    def stool(self,u,v,j):
        global T
        old=T
        T=old @ pose(u,v,0,.115*cos(5*j+v))
        m=(self.area.honey if j%4 else self.a.paint)
        box(0,0,.407,.334,.325,.032,m)
        for x in (-.133,.133):
            for y in (-.13,.13):
                box(x,y,.003,.029,.029,.404,m)
                box(x,y,.002,.03,.03,.019,self.w.plinth)
            box(x,0,.131,.026,.257,.025,m)
            box(0,x,.191,.256,.025,.023,m)
            box(0,x,.352,.283,.024,.05,m)
        T=old

    def side(self,span,labels,depth=.54,drawers=True):
        # A continuous laminate top with individual pedestals, a recessed
        # drawer line and a low shelf. No books, PCs or loose ornaments.
        n=len(labels)
        self.panel(span,n,labels)
        top=YingcaiECLab.desk
        box(span/2,-depth/2-.021,.715,span-.019,depth,.034,top)
        box(span/2,-depth-.021,.718,span-.016,.007,.028,self.a.paint)
        box(span/2,-.052,.114,span-.039,.019,.607,self.a.paint)
        box(span/2,-.19,.108,span-.04,.312,.025,top)
        for j in range(n+1):
            x=.024+j*(span-.048)/n
            box(x,-depth*.5-.021,.012,.025,depth-.022,.705,self.a.paint)
            box(x,-depth*.5-.02,.006,.03,depth-.01,.034,self.w.plinth)
        if drawers:
            for j in range(n):
                u=(j+.5)*span/n
                box(u,-.294,.602,span/n-.038,.431,.111,top)
                box(u,-.511,.604,span/n-.039,.018,.105,self.a.paint)
                box(u,-.523,.674,.148,.008,.014,self.w.jamb)

    def bay(self, x, y, span, right, label, depth=2.58):
        global T
        old=T
        # Centre-facing gap between two short metal-capped ends.
        base=self.a.origin @ pose(x,y,self.area.f,pi/2)
        marks=tuple(label+str(j) if label and label!='N' else '' for j in
                    ((9,8,7,6) if right else (6,7,8,9)))
        if label=='N':
            marks=('N6','','','')
        T=base
        self.side(span,marks)
        T=base @ pose(span,-depth,0,pi)
        self.side(span,('','','',''))
        T=base @ (pose(span,0,0,-pi/2) if right else pose(0,-depth,0,pi/2))
        self.panel(depth,2,('','N5') if label=='N' else ())
        box(depth/2,-.267,.715,depth-1.129,.489,.034,YingcaiECLab.desk)
        for u in (.587,depth-.587):
            box(u,-.267,.012,.024,.471,.704,self.a.paint)
        for upper in (True,False):
            v=0 if upper else -depth+.57
            T=base @ (pose(0,v-.57,0,pi/2) if right else pose(span,v,0,-pi/2))
            self.panel(.57,1)
        T=base
        n=3 if span>3.7 else 2
        for j in range(n):
            u=.81+j*(span-1.62)/(n-1)
            for r in (0,1):
                self.stool(u+.045*sin(j),(-.815 if not r else -depth+.82)+.053*cos(2*j+r),j+2*r)
        if label=='N':
            for u in (.439,1.382):
                box(u,-.03,1.36,.422,.019,.486,self.a.white)
                box(u,-.043,1.786,.407,.006,.055,self.a.blue)
                for j in range(9):
                    box(u,-.042,1.409+j*.037,.29-.021*(j%3),.008,.005,self.w.grey)
        T=old

    def studio_ring(self, rear, y, span, right, halves):
        """One continuous perimeter, with one mouth on the centre aisle.

        The two halves are assignments on the same desks. The space between
        them must remain open. Only the near and far edges get long screens.
        """
        global T
        old=T
        base=self.a.origin @ pose(rear,y,self.area.f,pi/2)
        depth=self.detail.width
        lip=.56
        near,far=halves or ("","")
        ids=(9,8,7,6) if right else (6,7,8,9)
        T=base
        self.side(span,tuple(far+str(j) if far else "" for j in ids))
        T=base @ pose(span,-depth,0,pi)
        self.side(span,tuple(near+str(j) if near else "" for j in reversed(ids)))

        def return_top(start,stop,count):
            # Return desks meet the edges of the two long tops, so there is
            # no second desktop below the corners or across the opening.
            width=stop-start
            mid=(start+stop)/2
            box(mid,-.291,.715,width,.54,.034,YingcaiECLab.desk)
            box(mid,-.562,.718,width,.006,.028,self.a.paint)
            box(mid,-.053,.116,width,.018,.598,self.a.paint)
            box(mid,-.178,.108,width,.305,.025,YingcaiECLab.desk)
            for i in range(count+1):
                u=start+.019+i*(width-.038)/count
                box(u,-.288,.012,.026,.509,.703,self.a.paint)
                box(u,-.288,.005,.029,.517,.026,self.w.plinth)
            for j in range(count):
                u=start+(j+.5)*width/count
                box(u,-.507,.604,width/count-.052,.022,.102,self.a.paint)
                box(u,-.522,.675,.148,.009,.012,self.w.jamb)

        # The outside desktop closes the U. The short aisle screens cap
        # the existing long tops and leave a clear 1.04 m entrance.
        T=base @ (pose(span,0,0,-pi/2) if right else pose(0,-depth,0,pi/2))
        self.panel(depth,2)
        return_top(.565,depth-.565,1)
        for start in (0,depth-lip):
            T=base @ (pose(0,-start-lip,0,pi/2) if right else pose(span,-start,0,-pi/2))
            self.panel(lip,1)
        T=base
        # Stools tuck under the drawer edges, away from the pedestal sides.
        for i,offset in enumerate((1.55,2.71,3.78)):
            u=span-offset if right else offset
            for j,v in enumerate((-.58,.58-depth)):
                self.stool(u+.023*sin(i+j),v+.011*cos(2*i+j),i+2*j)
        # F/E share one presidium sign. No cards or invented seat IDs at the rear.
        if halves:
            self.detail.nameplate(near,.36 if right else span-.36,-depth)
            if halves!='FE':
                self.detail.nameplate(far,0 if right else span,-lip+.25,-pi/2 if right else pi/2)
        T=old

    def drapes(self,span,draw,base=.907,top=2.844):
        # Single pleated fabric surface, leaving the glazed gaps open.
        rod((0,0,top),(span,0,top),.018,self.w.brass,12)
        for x0,x1 in draw:
            verts=[]
            n=round((x1-x0)*47)
            for j in range(n+1):
                u=j/n
                x=x0+(x1-x0)*u
                z=base+.023*sin(7*x)
                for k in range(5):
                    f=k/4
                    verts.append((x+.043*sin(pi*f)*sin(x*4),
                                  .038*sin(39*x+.21*f)+.012*sin(71*x)-.028*sin(pi*f),
                                  z+(top-z-.022-.028*sin(pi*u)**2)*f))
            build(verts,[(p,p+5,p+6,p+1) for p in range(n*5) if p%5!=4],self.area.curtain)
            for x in np.linspace(x0,x1,max(2,round((x1-x0)/.15))):
                box(x,0,top-.055,.016,.043,.074,self.w.brass)

    def cooling(self,x,y,angle):
        global T
        old=T
        a,w=self.a,self.w
        T=a.origin @ pose(x,y,self.area.f,angle)
        box(0,0,.012,.456,.411,1.792,a.paint)
        box(0,-.211,1.494,.406,.017,.273,w.jamb)
        for i in range(8):
            box(0,-.225,1.506+i*.032,.387,.017,.014,w.silver)
        box(0,-.213,1.273,.145,.017,.091,w.grey)
        for j in range(7):
            box(0,-.207,.121+.033*j,.369,.007,.008,w.silver)
        T=old

    def build(self,south):
        global T
        a,area=self.a,self.area
        if not south:
            self.detail=YingcaiStudioDetail(a,self.w)
        middle,span=(4.68,3.125) if south else (14.918,4.404)
        start,end=(.405,8.994) if south else (9.142,20.692)
        T=a.origin @ pose(0,0,area.f)
        base=T
        if not south:
            for i,pair in enumerate(self.detail.rings):
                for right,halves in enumerate(pair):
                    rear=self.detail.first_face-self.detail.pitch*i-self.detail.width
                    self.studio_ring(rear,middle+(1.041 if right else -1.041-span),
                                     span,right,halves)
        # Ceiling fixtures follow the original beam grid in both rooms.
        for i in range(4):
            x=-8.802-2.375*i if south else -10.45-2.25*i
            for right in (False,True):
                if south:
                    label='N' if i==0 and not right else ''
                    self.bay(x,middle+(1.041 if right else -1.041-span),span,right,label,2.12)
                a.fixture(x+(1.06 if south else 1.08),middle+(1 if right else -1)*(span*.5+1.027),area.h-.028)
        # Two square columns with a completely passable lane on either side.
        for x in ((-8.93,-13.68) if south else (-10.495,-14.995)):
            box(x,middle,0,.357,.354,area.h-.021,a.plaster)
            box(x,middle,.003,.375,.372,.129,a.trim)
            box(x,(start+end)/2,area.h-.484,.283,end-start,.479,a.plaster)
        for x in ((-6.496,-11.307,-16.058) if south else (-8.20,-12.745,-17.32)):
            box(x,(start+end)/2,area.h-.309,.205,end-start,.298,a.plaster)
        box(-11.332 if south else -12.13,middle,area.h-.458,10.015 if south else 10.89,.243,.439,a.plaster)
        if south:
            T=base @ pose(-16.157,.447,0,pi/2)
            self.drapes(3.83,((.02,.73),(2.91,3.79)),.561,2.449)
            T=base
        else:
            T=base @ pose(-17.418,9.227,0,pi/2)
            self.drapes(8.46,((.03,2.39),(2.43,4.85),(5.12,6.56),(7.06,8.37)),.924,2.702)
            T=base @ pose(-17.416,20.492)
            self.drapes(10.67,((.042,1.763),(3.48,4.77),(5.18,6.23),(8.62,9.53),
                               (9.82,10.56)))
            T=base
            box(-12.745,20.492,0,.34,.383,area.h-.022,a.plaster)
            self.cooling(-17.074,14.345,pi/2)
            self.cooling(-7.115,20.227,0)
            T=base @ pose(-13.311,11.933)
            area.certificates(6.645)
            T=base @ pose(-6.762,19.713,0,-pi/2)
            self.side(3.359,('','',''),.672,False)
            top=T
            self.detail.bench()
            for u in (0,3.359):
                T=top @ (pose(0,-.721,0,pi/2) if not u else pose(u,0,0,-pi/2))
                self.panel(.721,1)
            T=base @ pose(-6.761,15.39,0,-pi/2)
            box(1.566,-.36,.711,3.134,.671,.043,YingcaiECLab.desk)
            for u in (.04,1.558,3.096):
                box(u,-.36,0,.036,.634,.713,a.paint)
            for j in range(5):
                box(.72+j*.405,-.16,.76,.019,.29,.627,area.honey)
            for j in range(3):
                box(1.53,-.161,.761+j*.312,1.64,.295,.018,area.honey)
            T=base @ pose(-7.566,18.616,0,pi/2)
            area.chair(0,0)
            T=base
            a.fixture(-7.77,10.53,area.h-.028)
            a.fixture(-7.654,17.98,area.h-.028)
        # Large area lights represent the banks of linear fittings.
        for i,x in enumerate(((-8.22,-11.28,-14.195) if south else (-8.45,-12.11,-15.79))):
            name=('大创基地' if south else '科协工作室')+('入口','中部','窗前')[i]
            # No part of the 215 light should reach through the plaza wall.
            width=3.24 if south and i==0 else 3.846
            a.light(name,x,middle,area.l.t-.739,width,span*1.64,
                    172 if south else 206,246 if south else 302).data.color=(.889,.949,1.)
        T=a.origin
