"""Refit the trunks, GN flower sites and understorey in the same garden frame."""
from math import cos, sin, radians, pi, tau
from mathutils import Matrix, Vector, Quaternion

# Two bloom waves on the larger crowns. Reuse the old scatter holders,
# never their point positions or their old parent transforms.
GROVE_SECOND = {18:1, 27:2, 28:5, 33:7, 37:8, 38:10, 39:12, 40:19, 51:43, 54:45}
GROVE_BINDINGS = {28:(.105,.455,4.7,.14), 30:(.14,.48,4.6,2.31), 31:(.12,.395,3.8,1.29)}
GROVE_WINDOWS = {
    "White": (.015,.146), "WhiteLate": (.055,.186),
    "Pink": (.067,.211), "PinkLate": (.103,.246),
    "Litter": (.093,.268), "Violets": (.017,.43),
}


def grove_rows():
    yield from GROVE_INNER
    for evidence, group in GROVE_EDGE:
        for n, habit, h, r, t, az, bias in group:
            angle = radians(az)
            yield (n,habit,h,r,r*(.93+.11*cos(angle)),t,
                   bias*cos(angle),bias*sin(angle),az,evidence)


def grove_name(n):
    if n <= 54:
        return "醉花樱 · %s %02d 主干" % ("早樱" if n <= 40 else "海棠",n)
    base, offset = ("外缘乔木",55) if n < 130 else ("南缘疏枝树",130)
    return "醉花樱 · "+base+(".%03d"%(n-offset) if n>offset else "")


def grove_window(ob, role):
    lo,hi = GROVE_WINDOWS[role]
    ob["HHUC_grove"] = role
    for channel in ("hide_render","hide_viewport"):
        d = ob.driver_add(channel).driver
        d.type = "SCRIPTED"
        v = d.variables.new()
        v.name = "s"
        v.type = "SINGLE_PROP"
        v.targets[0].id = bpy.data.objects["HHUC · 环境控制"]
        v.targets[0].data_path = '["季节"]'
        d.expression = f"s < {lo} or s >= {hi}"


class GroveTree(SquareTree):
    def __init__(self, row):
        n,self.habit,h,self.rx,self.ry,t,dx,dy,a,self.evidence = row
        self.num = n
        leaf = {"W":"J","H":"B","L":"Q","D":"J","V":"Q"}.get(self.habit,self.habit)
        super().__init__((4000+n,"",0,0,leaf,h,(self.rx+self.ry)*.5,t,dy,-dx,a-90,""))
        self.plate = None

    def low_fork(self):
        """Short leader, spreading scaffolds and rising fans at their ends."""
        rnd, z, a, r, h = self.rng.uniform,self.up,self.angle,self.r,self.h
        pink = self.habit == "H"
        radius = (.031+.015*h+.006*r)*rnd(.89,1.12)
        stem = self.lean*.29 + self.axis(a)*rnd(.03,.13) + z*self.fork
        if self.plate:
            trunk = self.plate
            radii = [.187,.13,.112,.102,.091,.068,.042]
        else:
            trunk = [-z*.14, z*.057, stem*.47 + self.axis(a+1)*.04, stem,
                     stem+z*.087*h+self.axis(a)*.068, stem+z*.16*h+self.lean*.16]
            radii = [radius*k for k in (1.62,1.32,1.06,.94,.66,.42)]
        self.tube(trunk,radii,17)
        for i in range(7):
            ray = self.axis(a+i*tau/7+rnd(-.25,.25))
            self.tube([trunk[1]+z*.05,ray*radius*1.63+z*.018,ray*radius*rnd(2.5,4.2)-z*.11],
                      [radius*.53,radius*.36,.013],7)
        # Short, split horizontal lenticels, particularly visible on the ring.
        if self.habit in "WH":
            for i in range(int(59*self.fork)):
                j = self.rng.randrange(1,len(trunk)-1)
                u = rnd(.03,.96)
                p = trunk[j].lerp(trunk[j+1],u)
                rad = (1-u)*radii[j]+u*radii[j+1]
                az = rnd(0,tau)
                width = rnd(.07,.26)
                self.tube([p+self.axis(az+k*width)*rad*f+z*rnd(-.002,.002)
                           for k,f in ((-1,.93),(0,1.036),(1,.94))],[.0008,.0026,.0008],4)
        count = (4 if self.habit=="D" else 6) + int(r>1.85) + int(r>2.6) + self.rng.randrange(2)
        for j in range(count):
            theta = a+j*2.39996+rnd(-.23,.23)
            ray,side = self.axis(theta),self.axis(theta+pi*.5)
            inner = j%3==2
            start = trunk[3+j%(len(trunk)-3)]
            rise = (.70 if inner else rnd(.31,.61))*(h-start.z)
            reach = r*(rnd(.20,.42) if inner else rnd(.51,.76))
            end = self.lean+ray*reach+z*(start.z+rise)
            path = [start]
            for k in range(1,7):
                f = k/6
                curve = sin(f*pi)*(z*(.13 if pink else -.042)-ray*.09)
                path.append(start.lerp(end,f)+side*rnd(-.062,.062)*r+r*curve)
            self.tube(path,[radius*w for w in (.62,.55,.48,.39,.32,.22,.12)],9)
            for k in range(2,7):
                fan = theta+(-1)**k*rnd(.17,1.47)
                dv = self.axis(fan)*r*rnd(.16,.34)
                dv.z = (h-path[k].z)*rnd(.23,.5)
                if pink and k>3 and not inner:
                    dv.z -= .15*h
                self.twig(path[k],dv,radius*rnd(.19,.29),2)

    def pendants(self):
        # Long flexible shoots, bent under their own weight, on the south pair.
        ends = self.tip
        self.tip = []
        rnd = self.rng.uniform
        for row in ends[2::3]:
            at = Vector(row[:3])
            if (at-self.lean).xy.length < .41*self.r or self.rng.random() < .24:
                self.tip.append(row)
                continue
            ray = self.axis(rnd(0,tau))
            length = min(at.z-1.45,rnd(1.34,4.44))
            strand = [at]
            for k in range(1,9):
                f = k/8
                p = at+ray*(.23*sin(pi*f)+.02*sin(k*1.7))-self.up*(length*f)
                self.tip.append((*p,*(p-strand[-1]).normalized()))
                strand.append(p)
            self.tube(strand,[.012-.0012*k for k in range(9)],4)

    def binding(self):
        # V53, 15–29 s and G484. Cloth winds along the trunk, including
        # its changing radius and lean. The labelled 050 trunk is exposed.
        low,high,turns,phase = GROVE_BINDINGS[self.num]
        rings = np.asarray(self.xyz[:4*17]).reshape(4,17,3)
        heights = rings.mean(axis=1)[:,2]
        count = round(turns*34)
        for j in range(count+1):
            u = j/count
            az = phase+tau*turns*u
            k = (az/tau*17)%17
            ray = rings[:,int(k)]*(1-k%1)+rings[:,(int(k)+1)%17]*(k%1)
            for t in range(5):
                level = low+(high-low)*u+(t-2)*.024+.009*sin(az*2)
                seg = int(np.clip(np.searchsorted(heights,level)-1,0,2))
                v = (level-heights[seg])/(heights[seg+1]-heights[seg])
                point = (1-v)*ray[seg]+v*ray[seg+1]
                center = (1-v)*rings[seg].mean(axis=0)+v*rings[seg+1].mean(axis=0)
                bulge = .057+.010*sin(7*az)+.014*sin(3*az+t)+(.026 if t in (0,4) else .0)
                self.xyz.append(tuple(point+(point-center)*bulge))
                if j and t:
                    end = len(self.xyz)-1
                    self.faces.append((end-6,end-1,end,end-5))
                    self.ids.append(3)
                    self.uv.extend([((j-1)/34,(t-1)/4),(j/34,(t-1)/4),(j/34,t/4),((j-1)/34,t/4)])

    def grow(self, ob, world, frame):
        if self.num in (25,29):
            # Preserve the actual old trunk axis underneath the 063 / 050 plates.
            axes = (frame.inverted() @ ob.matrix_world).to_3x3()
            self.plate = [axes @ (sum((v.co for v in ob.data.vertices[k:k+17]),Vector())/17)
                          for k in range(0,119,17)]
        if self.num<=54 or self.fork<.93:
            self.low_fork()
        else:
            self.crown()
        if self.habit == "V":
            self.pendants()
        # Fit the three independent dimensions about the branch point.
        # Keep feet, trunk diameters and plate centre lines fixed.
        tips = np.asarray(self.tip)
        radii = np.ptp(tips[:,:2],axis=0)*.5
        reserve = .41 if self.habit in "WH" else .28
        factor = np.clip((np.array((self.rx,self.ry))-reserve)/radii,.54,1.54)
        anchor = self.plate[-1].z if self.plate else self.fork
        lift = (self.h-reserve-anchor)/max(.1,tips[:,2].max()-anchor)
        def fit(arr):
            f = np.clip((arr[:,2:3]-anchor)/(.29*self.h),0,1)
            arr[:,:2] += f*((arr[:,:2]-tuple(self.lean.xy))*(factor-1))
            arr[:,2] += np.maximum(0,arr[:,2]-anchor)*(lift-1)
        wood = np.array(self.xyz)
        fit(wood)
        fit(tips)
        self.xyz = wood.tolist()
        if self.habit in "WH":
            self.flowers = self.bloom_sites(tips)
        if self.habit == "D":
            tips = tips[::2]
        self.tip = tips.tolist()
        self.foliage()
        if self.num in GROVE_BINDINGS:
            self.binding()
        ob.matrix_world = frame
        self.install(ob,world,"醉花樱 · %03d %s 独立树冠"%(self.num,self.habit))
        if self.num in GROVE_BINDINGS:
            ob.data.materials.append(bpy.data.materials["晾晒 · 03"])
            ob["护带依据"] = "V53 G484 东弧蓝灰护带，缠绕范围估计"
        ob["醉花樱树位"] = self.num
        ob["树形记录"] = self.habit
        ob["影像索引"] = self.evidence
        ob["位置依据"] = "园内对位估计" if self.num<=54 else "外围分区推定"
        if "种植位置" in ob:
            ob["种植位置"] = list((world.inverted()@frame).translation.xy)
            ob["参照"] = self.evidence

    def bloom_sites(self,tips):
        rnd = self.rng.uniform
        pink = self.habit == "H"
        sites = []
        # Vary density by projected crown area. Each origin lies on the actual twig.
        target = int(min(1210,(173+216*self.r+25*self.r**2)*rnd(.92,1.06)))
        idx = list(range(len(tips)))
        self.rng.shuffle(idx)
        for j in range(target):
            p = tips[idx[j%len(idx)]]
            ray = Vector(p[3:])+self.axis(rnd(0,tau))*rnd(.21,.89)
            ray.z += rnd(-.61,.15) if pink else rnd(-.13,.58)
            orient = ray.to_track_quat("Z","Y") @ Quaternion(self.up,rnd(0,tau))
            scale = rnd(.61,.99)*min(1.,.46+self.r*.245)
            sites.append((tuple(p[:3]),tuple(orient.to_euler()),
                          (scale,scale*rnd(.88,1.14),scale*rnd(.8,1.11)),j%(5 if pink else 8)))
        return sites


def rebuild_grove(scene,world):
    base = world @ Matrix.Translation((272.21,12.85,0))
    source = base.inverted()
    bpy.context.view_layer.update()
    aliases, trunks, clusters, blooms = {}, [], [], {}
    for row in grove_rows():
        n,habit = row[:2]
        ob = scene.objects[grove_name(n)]
        pos = (source @ ob.matrix_world).translation
        x,y = GROVE_ROOTS.get(n,pos.xy)
        frame = base @ Matrix.Translation((x,y,.08))
        tree = GroveTree(row)
        tree.grow(ob,world,frame)
        if habit in "WH":
            blooms[n] = (frame,tree.flowers)
        elif n<=54:
            before = ob.name
            ob.name = "醉花樱 · %s %02d 主干"%({"E":"常绿","D":"疏枝","L":"早叶"}[habit],n)
            aliases[ob.name] = before
        trunks.append(ob.name)
        if n==30:
            macro = scene.objects["醉花樱 · 五瓣花、花丝和红褐萼筒"]
            root = max((p for p in tree.tip if 1.93<p[2]<4.36),key=lambda p:-p[0]+.14*p[1])
            macro.matrix_world = frame @ Matrix.Translation(root[:3]) @ Matrix.Rotation(-1.659,4,'Z')
            macro.data.name = "醉花樱 · 030 枝端花蕾与盛花"
            grove_window(macro,"White")
        if n%20==0:
            print("GROVE",n,flush=True)

    for slot in range(1,55):
        n = GROVE_SECOND.get(slot,slot)
        frame,sites = blooms[n]
        name = grove_name(slot).replace("主干","花序")
        ob = scene.objects[name]
        late = slot!=n
        if late:
            ob.name = grove_name(n).replace("主干","晚花序")
            aliases[ob.name] = name
        if n in GROVE_SECOND.values():
            cut = int(len(sites)*.68)
            sites = sites[cut:] if late else sites[:cut]
        ob.data = pointset(ob.name+" 节位", sites)
        ob.matrix_world = frame
        ob["花枝树位"] = n
        species = "早樱" if n<=40 else "海棠"
        counts = [bpy.data.objects["%s · 花枝 %02d盛花"%(species,k)]["花朵"]
                  for k in range(8 if n<=40 else 5)]
        ob["花朵数"] = sum(counts[p[3]] for p in sites)
        grove_window(ob,("White" if n<=40 else "Pink")+("Late" if late else ""))
        clusters.append(ob.name)
    petals = scene.objects["醉花樱 · 落花铺径"]
    violets = scene.objects["醉花樱 · 林下紫色小花"]
    violets.data.name = "醉花樱 · 东缘春季地被"
    grove_window(petals,"Litter")
    grove_window(violets,"Violets")
    bpy.context.view_layer.update()
    return trunks+[macro.name,violets.name],clusters+[petals.name],aliases


grove_meshes,grove_scatter,grove_aliases = rebuild_grove(s,W)
