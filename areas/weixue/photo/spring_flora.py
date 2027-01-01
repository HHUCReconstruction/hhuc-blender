"""Winter plums, the two Weixue wisterias and the clipped shrubs by the inscribed stone.
Existing trellis sections keep their survey transforms. The climber by the
blue walkway has an independent root and mesh. No photo projections or shared shrub edits.
"""
from math import cos, sin, tau
from mathutils import Matrix, Vector
import bpy
import numpy as np

# Previous orchard placeholders. One blue-tagged white clump, two pink crowns
# towards the street and the darker opposite bank. Root locations are fitted
# to the bend rather than individual stem measurements.
SPRING_PLUMS = (
    ("tree_small_02.168",3.53,1.68,.59,"左岸 · 疏红"),
    ("tree_small_02.169",3.96,1.91,.74,"左岸 · 深红"),
    ("tree_small_02.031",3.32,1.53,.57,"左岸 · 后丛"),
    ("tree_small_02.170",3.47,1.95,.88,"右岸 · 路口"),
    ("宿舍 · 乔木.473",3.77,2.14,.96,"右岸 · 矮灯后"),
    ("tree_small_02.109",3.28,2.05,1.0,"右岸 · 白梅"),
    ("绿篱 · 修剪灌木.373",3.18,1.82,1.0,"求是路 · 为学楼对面红梅"),
)


class SpringPlant(RuoshuiPatch):
    def __init__(self,seed):
        super().__init__(0,0,seed)
        self.count=0

    def place(self,ob,frame,label,refs):
        # frame maps this plant's metre coordinates into Blender world space.
        mesh=ob.data if not ob.data.vertices else bpy.data.meshes.new("花木 · "+label)
        mesh.name="花木 · "+label
        mesh.from_pydata(self.vertices,[],self.faces)
        mesh.transform(ob.matrix_world.inverted() @ frame)
        for role in self.slots:
            mesh.materials.append(rs_herb_finish(role))
        mesh.polygons.foreach_set("material_index",self.ids)
        mesh.update()
        assert all(p.area>0 for p in mesh.polygons),label
        ob.data=mesh
        for slot in ob.material_slots:
            slot.link="DATA"
        ob["花木部位"],ob["植被依据"],ob["花序或花朵数"] = label,refs,self.count
        return ob.name

    def blade(self,p,ang,length,width,lift,slot,droop=.32):
        # Rounded lamina with a shallow central fold and a swept pointed tip.
        axis=self.ray(ang)
        lateral=self.up.cross(axis)*width
        pts=[p]
        for f,span in ((.24,.67),(.57,1.),(.82,.62)):
            mid=p+axis*(length*f)+self.up*(f*lift-length*droop*f*f)
            pts.extend([mid-lateral*span,mid+self.up*width*span*.29,mid+lateral*span])
        pts.append(p+axis*length+self.up*(lift-length*droop))
        self.piece(pts,[(0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),
                        (4,7,8,5),(5,8,9,6),(7,10,8),(8,10,9)],slot)

    def cane(self,p,q,radius,tip):
        axis=(q-p).normalized()
        a=axis.orthogonal().normalized()
        b=axis.cross(a)
        n=8 if radius>.026 else 5
        ring=[a*cos(tau*j/n)+b*sin(tau*j/n) for j in range(n)]
        # Uneven cambium and a slight bend break the straight, faceted forks.
        offset=(a*sin(p.y*7)+b*cos(q.x*5))*(q-p).length*.049
        mid=p.lerp(q,.54)+offset
        pts=[c+v*r for c,r in ((p-axis*radius*.28,radius),(mid,.55*(radius+tip)),(q,tip)) for v in ring]
        self.piece(pts,[(l+j,l+(j+1)%n,l+(j+1)%n+n,l+j+n) for l in (0,n) for j in range(n)],
                   "B4" if radius>.009 else "B3")

    def blossom(self,p,a,size,white,full):
        self.count+=1
        rnd=self.rng.uniform
        direction=(self.ray(a)+self.up*rnd(-.4,1.12)).normalized()
        x=direction.orthogonal().normalized()
        y=direction.cross(x)
        core=p+direction*.003
        tint=self.rng.choice(["R4","R4","R5"] if white else ["R0","R1","R1","R2"])
        if rnd(0,1)<.19:
            self.bud(p,direction,size*.38,size*.72,"R5" if white else "R7",tint,4)
            return
        for j in range(10 if full else 5):
            angle=a+j*tau/5+(.63 if j>=5 else 0)
            radial=x*cos(angle)+y*sin(angle)
            side=direction.cross(radial)*size*.47
            m=core+radial*size*(.48 if j>=5 else .66)+direction*size*.21
            end=m+radial*size*.32+direction*size*(.41 if j>=5 else rnd(-.07,.18))
            self.piece([core,m-side,m+side,end-side*.66,end+side*.66,end+radial*size*.14],
                       [(0,1,2),(1,3,4,2),(3,5,4)],tint if j<5 else ("R4" if white else "R3"))
        self.bud(core,direction,size*.17,size*.39,"R6",sides=4)

    def plum(self,h,r,density,white,close):
        rand=self.rng.uniform
        tilt=self.ray(rand(0,tau))*rand(.09,.28)
        for j in range(8):
            a=2.4*j+rand(-.25,.25)
            side=self.ray(a)
            reach=r*rand(.32,.72)
            p=side*rand(.018,.151)-self.up*.055
            joint=side*(reach*.39)+self.up*h*rand(.2,.31)
            end=side*reach+self.up*h*rand(.43,.69)+tilt
            self.cane(p,joint,.061,.043)
            self.cane(joint,end,.043,.023)
            for k in range(5):
                s=joint.lerp(end,.34+k*.164)
                axis=self.ray(a+rand(-1.19,1.19))
                t=s+axis*rand(.26,.47)*r+self.up*rand(.15,.29)*h
                mid=s.lerp(t,.46)+self.ray(a-1.38)*rand(-.14,.14)
                self.cane(s,mid,.023,.014)
                self.cane(mid,t,.014,.006)
                for l in range(6):
                    b=a+l*2.4+rand(-.35,.35)
                    start=mid.lerp(t,l*.2)
                    tip=start+self.ray(b)*rand(.14,.39)*r+self.up*rand(.07,.22)*h
                    elbow=start.lerp(tip,.56)+self.ray(b+1.57)*rand(-.078,.078)
                    self.cane(start,elbow,.007,.0044)
                    self.cane(elbow,tip,.0044,.0016)
                    for f in range(14):
                        pos=(f+rand(.15,.94))/14
                        origin=start.lerp(elbow,2*pos) if pos<.5 else elbow.lerp(tip,2*pos-1)
                        angle=f*2.4+b
                        if rand(0,1)<density:
                            self.blossom(origin,angle,rand(.016,.025),white,close or (not white and f%5==0))
                        self.blade(origin,angle,rand(.054,.101),rand(.017,.033),rand(.018,.068),
                                   "F"+str(self.rng.randrange(6)))
                        if f%2:
                            self.blade(origin,angle+2.82,.09,.021,.025,"F"+str(self.rng.randrange(5)))

    def raceme(self,p,a,scale=1.):
        """One hanging spray, with the upper flowers open and a pointed bud tip."""
        self.count+=1
        rand=self.rng.uniform
        length=rand(.25,.485)*scale
        curve=self.ray(a)*rand(.02,.1)
        def at(t):
            return p+curve*t*(2.-t)-self.up*length*t
        for i in range(4):
            self.stem(at(i*.25),at((i+1)*.25),.0019,"W6")
        n=round(26+length*35)
        # A single inflorescence has a dominant hue. The back of the banner
        # catches the sun while the keel below it remains violet.
        shade=self.rng.choice((0,0,1,1,1,2))
        girth=rand(.032,.044)*(.86+.14*scale)
        for i in range(n):
            t=(i+rand(.08,.78))/n
            axis=self.ray(a+2.4*i+rand(-.26,.26))
            base=at(t)
            radius=girth*(1.-.34*t-.34*t*t)*rand(.88,1.11)
            if t>.83:
                tip=base+axis*radius*.95-self.up*radius*.87
                side=self.up.cross(axis)*radius*.44
                self.piece([base,tip-side,tip+side,tip+axis*radius*.48,tip-self.up*radius],
                           [(0,1,3),(0,3,2),(1,4,3),(2,3,4)],"W1")
                continue
            q=base+(axis*.78-self.up*.33)*radius
            side=self.up.cross(axis)*radius
            self.piece([base,q-side*.12,q+side*.12],[(0,1,2)],"W6")
            upper=q+(axis*.69+self.up*.49)*radius
            lip=upper+axis*(radius*.21)+self.up*(radius*.21)
            lower=q+(axis*.54-self.up*.68)*radius
            tone="W"+str(min(4,shade+self.rng.choice((1,2,2,2,3))))
            self.piece([q,upper-side*.82,upper+side*.82,lip-side*.56,lip+side*.56,
                        lip+axis*radius*.11],
                       [(0,1,3,5),(0,5,4,2),(3,4,5)],tone)
            self.piece([q-side*.66,q+side*.66,lower-side*.52,lower+side*.52,
                        lower+axis*radius*.36-self.up*radius*.24],
                       [(0,2,4),(0,4,1),(1,4,3)],"W"+str(shade))
            self.piece([q+axis*.005,q+side*.42,upper*.43+q*.57+axis*.005],[(0,1,2)],"W5")

    def compound(self,p,a):
        u=self.rng.uniform
        tip=p+self.ray(a)*u(.18,.287)-self.up*u(.05,.165)
        self.stem(p,tip,.0018,"F1")
        shade=self.rng.randrange(5)
        for i in range(5):
            for sign in (-1,1):
                self.blade(p.lerp(tip,.19+i*.172),a+sign*u(.99,1.53),u(.055,.089),u(.016,.027),
                           u(-.025,.047),"F"+str(shade+(i%2)))
        self.blade(tip,a,.093,.022,.026,"F"+str(shade+1))

    def vine(self,p,a,edge):
        # G555: the flower curtain extends *above* the edge beams. New shoots
        # form uneven hummocks over the top, with long bare whips arcing out.
        rand=self.rng.uniform
        outward=self.ray(a)
        cross=self.up.cross(outward)
        shoulder=p+outward*rand(.16,.35)+self.up*rand(.07,.18)+cross*rand(-.11,.11)
        self.cane(p,shoulder,.021,.012)
        for j in range(7):
            direction=self.ray(a+rand(-1.29,1.29))
            start=shoulder if j%2 else p
            trailing=edge and j<4
            lift=rand(.12,.31) if trailing else rand(.19,.48)
            drop=rand(.47,.82) if trailing else rand(.08,.39)
            throw=rand(.48,1.04)
            bend=rand(-.23,.23)
            def arc(t):
                rise=lift*sin(t*2.64)-drop*t*t*t
                return (start+direction*(throw*t*(1.49-.49*t))+
                        cross*(bend*sin(4.3*t))+self.up*rise)
            path=[arc(i/12) for i in range(13)]
            for i in range(12):
                self.stem(path[i],path[i+1],.009-.00061*i,"B4")
            for n in (1,2,4,5,7,9,10,12):
                self.compound(path[n],a+2.4*n)
            # Buds form on lateral spurs. Spread their origins along the
            # runner, outside the leaf layer rather than deep under it.
            for n in (2,5,8,10,12) if edge else (3,6,9,12):
                direction_angle=a+j+n*2.4+rand(-.42,.42)
                twig=path[n]+self.ray(direction_angle)*rand(.08,.225)+self.up*rand(.025,.15)
                self.stem(path[n],twig,.0031,"B3")
                self.raceme(twig,direction_angle,rand(.89,1.17) if trailing else rand(.66,.97))
            if j==4 or (j==1 and not edge):
                # Light, unflowered leaders visible against the sky.
                last=path[5]
                for i in range(1,10):
                    f=i/9
                    tip=path[5]+direction*(f*.85)+cross*(.13*sin(6*f))+self.up*(f*(1.66-1.51*f))
                    self.stem(last,tip,.0042-.00035*i,"B3")
                    if i in (3,6,8):
                        self.compound(tip,a+i)
                    last=tip

    def bridge_vine(self):
        # G576, 9 April. A fan of woody stems rises from the bed beside
        # the straight bridge. One arch crests the rail, a second sprays
        # down beside the pier, and a lower skirt spreads into the bed.
        rand=self.rng.uniform
        for i,(x,y,h,width,rise) in enumerate((
            (-.14,-.22,5.83,.61,.42),(.12,.17,5.14,.54,.18),
            (.09,-.61,4.18,.63,.24),(.48,-.14,3.51,.55,.22),
            (.84,.20,1.98,.91,.33),(1.03,1.02,1.58,.84,.29),
        )):
            # Train the mature vines on one another. No posts in the deck.
            base=Vector((rand(-.12,.12),rand(-.18,.18),-.08))
            arm=Vector((x,y,h))
            prev=base
            for j in range(1,18):
                t=j/17
                angle=i*2.4+t*8.2
                pt=base.lerp(arm,t)+self.ray(angle)*(.12*sin(t*3.14))
                self.cane(prev,pt,.048-j*.0019,.046-j*.0019)
                prev=pt
            for k in range(12):
                ang=k*2.4+rand(-.34,.34)
                spread=self.ray(ang)*rand(.38,1.)*width
                if i<4:
                    spread.x=max(-.32,spread.x)
                drop=rand(.38,1.07) if i<4 else rand(.22,.64)
                start=arm
                for j in range(1,10):
                    t=j/9
                    end=arm+spread*t*(1.75-.75*t)+self.up*(rise*sin(t*3.05)-drop*t*t)
                    self.stem(start,end,.011-.00097*j,"B4")
                    if j%2:
                        self.compound(end,ang+j*2.4)
                    if j in (3,6,8,9) or (i in (0,2) and j==5):
                        self.raceme(end,ang+j*2.4,rand(.86,1.07))
                    start=end

    def clipped(self,rx,ry,h):
        # Spring ground film: copper tips over a darker evergreen ball. The
        # occasional white corymbs are a phenology estimate, not a June photo.
        rand=self.rng.uniform
        center=self.up*h*.46
        for j in range(14):
            self.cane(-self.up*.045,center+self.ray(j*2.4)*.22,.033,.016)
        for j in range(820):
            a=2.39996*j
            z=rand(-.56,1.)
            radial=(1-z*z)**.5
            axis=Vector((cos(a)*radial,sin(a)*radial,z))
            q=center+Vector((rx*axis.x,ry*axis.y,h*.5*z))*rand(.85,1.01)
            base=center+self.ray(round(j%14)*2.4)*.22
            self.stem(base,q,.004,"B4")
            for k in range(12):
                origin=q.lerp(base,k*.022)
                self.blade(origin,a+2.4*k,rand(.068,.136),rand(.021,.037),rand(.012,.085),
                           self.rng.choice(("B0","B1","B2")))
            if z>-.2 and rand(0,1)<.42:
                for k in range(5):
                    self.blade(q,a+2.4*k,rand(.086,.12),.018,rand(.064,.143),
                               self.rng.choice(("S0","S0","S1","S2","S3")))
            if z>.12 and j%20==0:
                self.count+=1
                head=q+axis*.08+self.up*.131
                self.stem(q,head,.002,"I3")
                for k in range(43):
                    top=head+self.ray(k*2.4)*(.063*(k/43)**.5)+self.up*rand(.004,.028)
                    self.stem(head,top,.0007,"I3")
                    self.bud(top,self.up,rand(.0035,.0065),.004,self.rng.choice(("I0","I1")),"I2",5)


def wisteria_apply(world):
    objs=bpy.context.scene.objects
    result=[]
    frame=world @ Matrix.Translation((34.02,-3.69,0)) @ Matrix.Rotation(.204,4,'Z')
    canopy=SpringPlant(20230404)
    ref="2023-04-04 5847eedec8c7355210，天井1、2、6及1C风景，花量按春照估计"
    # The earlier 28 shrub tufts and 47 edge tufts must not persist as
    # evergreen globes through the winter. Retain their original anchors.
    for edge,prefix,count in ((False,"为学 · 绿篱 ·",28),(True,"为学 · shrub",47)):
        parts=[]
        for ob in objs:
            if not ob.name.startswith(prefix):
                continue
            pos=frame.inverted() @ ob.matrix_world.translation
            if abs(pos.x)<2.53 and abs(pos.y)<2.14 and 2.41<pos.z<3.13:
                parts.append(ob.name)
        assert len(parts)==count,(prefix,len(parts))
        for i,name in enumerate(sorted(parts)):
            # Space the flowering wood around all four sides. The old
            # randomly placed shrub origins left several bare beam ends.
            if edge:
                side,step=divmod(i,12)
                outward=canopy.ray(side*tau/4)
                along=canopy.up.cross(outward)
                f=(step+canopy.rng.uniform(.22,.78))/(11 if side==3 else 12)
                depth,span=(2.48,2.17) if side%2==0 else (2.30,2.31)
                p=outward*(depth+canopy.rng.uniform(-.04,.16))+along*((2*f-1)*span)
                angle=side*tau/4+canopy.rng.uniform(-.28,.28)
            else:
                p=Vector(((i%7-3)*.68,(i//7-1.5)*1.07,0.))
                p+=Vector((canopy.rng.uniform(-.24,.24),canopy.rng.uniform(-.31,.31),0.))
                angle=np.arctan2(p.y,p.x)
            # The two taller shoulders and lower centre are visible from
            # the lawn. Keep winter stems attached to the trellis.
            crown=.5+.23*sin(p.y*2.13)+.27*cos(p.x*1.84+p.y*.72)
            p.z=3.30+(.37 if edge else .72)*crown+canopy.rng.uniform(-.026,.08)
            a=Vector((1.78 if p.x>0 else -1.78,1.426 if p.y>0 else -1.426,3.24))
            mid=a.lerp(p,.48)+Vector((.071,-.04,.157))
            canopy.cane(a,mid,.031,.023)
            canopy.cane(mid,p,.023,.014)
            plant=SpringPlant(404+i+100*edge)
            plant.vine(p,angle,edge)
            label="紫藤 %s%02d"%("垂缘" if edge else "架顶",i+1)
            result.append(plant.place(objs[name],frame,label,ref))
    result.append(canopy.place(objs["藤架 · 垂枝与叶片"],frame,"紫藤 主蔓",ref))

    # G576 looks across the west bridge from the classroom side. The
    # projection of the second bay ends at y=-6.47. The bed, not the
    # parapet, carries the separate plant. Its root is hidden in the photo.
    site=world @ Matrix.Translation((-19.42,-6.31,0.))
    plant=SpringPlant(20230409)
    plant.bridge_vine()
    label="为学楼 · 西连廊外紫藤"
    obj=bpy.data.objects.new(label,bpy.data.meshes.new(label))
    objs["藤架 · 垂枝与叶片"].users_collection[0].objects.link(obj)
    obj.matrix_world=site
    result.append(plant.place(obj,site,"紫藤 蓝面连廊",
                  "2023-04-09 a924a0377a71bee068，蓝面连廊近侧。按挑台和栏板估位，根部遮挡。"))
    bpy.context.view_layer.update()
    return result


def spring_apply(world):
    objs=bpy.context.scene.objects
    result=[]
    for i,(name,h,r,density,site) in enumerate(SPRING_PLUMS):
        obj=objs[name]
        x,y,z=world.inverted() @ obj.matrix_world.translation
        close=site.startswith("求是路")
        if close:
            assert abs(x-71.74)<.03 and abs(y-51.8)<.03
        else:
            assert 184<x<193 and 72<y<84
        plant=SpringPlant(5022+i*29)
        plant.plum(h,r,density,"白梅" in site,close)
        # All seven are rooted in the planting bed, including the plum behind
        # the raised pavement opposite Weixue. Sink the root ends into soil.
        frame=world @ Matrix.Translation((x,y,.01))
        ref="2023-02-24 每一次绽放都值得被记录 00:01–09，根位推定" if close else (
            "2022-02-22 梅花尽头有书山 00:03–40，红砖路两侧，丛数与间距推定")
        result.append(plant.place(obj,frame,"梅花 / "+site,ref))

    result.extend(wisteria_apply(world))

    for i in range(4):
        obj=objs["若水园路 · 门径球灌"+(".%03d"%i if i else "")]
        plant=SpringPlant(400+i)
        plant.clipped((.77,.88,.86,.79)[i],(.71,.75,.79,.76)[i],(1.04,1.12,1.11,1.04)[i])
        frame=world @ Matrix.Translation(world.inverted() @ obj.matrix_world.translation)
        result.append(plant.place(obj,frame,"红梢球灌 %02d"%(i+1),
                      "春日河海-常州 00:30–34 题名石、修剪球灌。红叶石楠及白花物候推定，未见近景花序。"))
    bpy.context.view_layer.update()
    return result


spring_edits = spring_apply(W)
