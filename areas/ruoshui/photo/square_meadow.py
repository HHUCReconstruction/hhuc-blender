"""Low planting around the Ruoshui lawn. Local coordinates are north/west of the flag, in metres."""
from math import sin, cos, tau
from random import Random

import bpy
from mathutils import Vector, Matrix

# Ground studies 15, 18 and 21 face NE across the same October colony.
# These are local patches, not mapped individual flowers or botanical identifications.
RS_HERB_PALETTE = {
    # Woody plants share the same masked-petal shader and season control.
    "R": ("c22b55","e74e7e","f787a0","ffbfd2","fff7eb","ede6d4","f4c564","952440"),
    "W": ("7054a0","9174b8","b09bd4","d0bdeb","ebe0fa","fff2dc","706c39"),
    "F": ("244322","345928","46732c","58813b","7c9341","8eaa52"),
    "S": ("932e24","b74330","de6844","d5824d"),
    "I": ("e7e5ca","f7f2dc","d1ca88","97994a"),
    "A": ("e1def4", "b7b3e5", "f6f3f6", "c0abda", "d99715", "f3c537", "945797", "51802e"),
    "V": ("8d70c3", "b69adc", "6451a1", "efe5e7", "537130"),
    "H": ("c0b782", "d3c99b", "7e8d3f"),
    "T": ("cee0aa", "f4efde", "76974c"),
    "P": ("a68cc7", "816298", "cbabd9", "566939"),
    "G": ("46652c", "59813c", "749442", "38602a", "65883a", "8c9e4a"),
    "B": ("53672d", "355023", "284623", "856e47", "6e563c", "a79268"),
}
RS_HERB_CURVES = {
    "R": "min((v+.46)*9,(.055-v)*11)",
    "W": "min((v-.025)*12,(.37-v)*11)",
    "F": "min((v-.015)*5,(2.69-s)*4)",
    "S": "min((v+.035)*8,(.63-v)*6)",
    "I": "min((v-.24)*13,(.61-v)*11)",
    "A": "min((s-1.91)*8,(2.58-s)*6)",
    "V": "min((v+.12)*9,(.47-v)*6)",
    "H": "min((v+.08)*10,(.82-v)*5)",
    "T": "min((s-.46)*5,(1.41-s)*5)",
    "P": "min((s-1.34)*4,(2.33-s)*6)",
    "G": "min((v+.18)*6,(2.79-v)*5)",
}


def rs_herb_finish(role):
    label = "若水草花 · " + role
    if label in bpy.data.materials:
        return bpy.data.materials[label]
    mat = bpy.data.materials.new(label)
    mat.use_nodes = True
    node = mat.node_tree.nodes.get("Principled BSDF")
    raw = bytes.fromhex(RS_HERB_PALETTE[role[0]][int(role[1])])
    mat.diffuse_color = (*[(v/255.)**2.2 for v in raw],1)
    node.inputs["Base Color"].default_value = mat.diffuse_color
    node.inputs["Roughness"].default_value = .78
    node.inputs["Specular IOR Level"].default_value = .17
    mat["rs_meadow"] = role
    if role[0] != "B":
        drive = node.inputs["Alpha"].driver_add("default_value").driver
        drive.type = "SCRIPTED"
        var = drive.variables.new()
        var.name = "s"
        var.type = "SINGLE_PROP"
        var.targets[0].id = bpy.data.objects["HHUC · 环境控制"]
        var.targets[0].data_path = '["季节"]'
        expr = RS_HERB_CURVES[role[0]].replace("v","(s if s<3 else s-4)")
        drive.expression = "max(0,min(1," + expr + "))"
    return mat


class RuoshuiPatch:
    def __init__(self, n, w, seed):
        self.origin = (n,w)
        self.rng = Random(seed)
        self.vertices, self.faces, self.ids = [], [], []
        self.slots = {}
        self.up = Vector((0,0,1))
        self.centres = []

    def piece(self, points, indices, colour):
        base = len(self.vertices)
        self.vertices.extend(points)
        self.faces.extend(tuple(i+base for i in f) for f in indices)
        self.ids.extend([self.slots.setdefault(colour,len(self.slots))]*len(indices))

    def ray(self, angle):
        return Vector((cos(angle),sin(angle),0))

    def stem(self, p, q, r, slot):
        axis = (q-p).normalized()
        a = axis.orthogonal().normalized()*r
        b = axis.cross(a)
        ring = [cos(i*tau/4)*a+sin(i*tau/4)*b for i in range(4)]
        self.piece([p+u for u in ring]+[q+.8*u for u in ring],
                   [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],slot)

    def bud(self, p, normal, r, h, slot, top=None, sides=6):
        a = normal.orthogonal().normalized()*r
        b = normal.cross(a)
        ring = [cos(i*tau/sides)*a+sin(i*tau/sides)*b for i in range(sides)]
        self.piece([p+u for u in ring]+[p+h*normal*.7+u*.81 for u in ring],
                   [(j,(j+1)%sides,(j+1)%sides+sides,j+sides) for j in range(sides)],slot)
        self.piece([p+h*normal*.7+u*.81 for u in ring]+[p+h*normal],
                   [(j,(j+1)%sides,sides) for j in range(sides)],top or slot)

    def blade(self, p, ang, length, width, lift, slot, droop=.32):
        d = self.ray(ang)*length
        side = self.up.cross(d.normalized())*width
        m = p+.48*d+self.up*lift*.72
        tip = p+d+self.up*(lift-droop*length)
        self.piece([p,m-side,m+.28*width*self.up,m+side,tip],
                   [(0,1,2),(0,2,3),(1,4,2),(2,4,3)],slot)

    def rosette(self, p):
        r = self.rng.uniform
        for j in range(self.rng.randint(4,8)):
            self.blade(p, j*2.4+r(-.4,.4), r(.017,.043), r(.003,.007),
                       r(.026,.066), 'G'+str(self.rng.randrange(5)))

    def tuft(self,p):
        u = self.rng.uniform
        for j in range(4):
            self.blade(p,u(0,tau),u(.006,.023),u(.0008,.0019),u(.03,.071),
                       self.rng.choice(('G0','G2','G3','G4','G5')))

    def turf(self, bounds, count):
        # Keep an independent stream for short blades so flower positions are invariant.
        rng = Random(8199 + int(self.origin[1]*100))
        low,high,left,right = bounds
        for _ in range(count):
            x,y = rng.uniform(low,high),rng.uniform(left,right)
            margin = min(x-low,high-x,y-left,right-y)
            if margin < rng.uniform(0,.48):
                continue
            p = Vector((x,y,-.005))
            a = rng.uniform(0,tau)
            size = .93+.16*sin(7*x-3*y)+.09*sin(13*x+11*y)
            # Mixed green and straw tips, with a cut height that varies across the swath.
            for j in range(3):
                side = self.ray(a+j*2.1)*rng.uniform(.001,.00225)
                root = p+side*rng.uniform(-2.,2.)
                tip = root+self.up*size*rng.uniform(.029,.062)+self.ray(a+j*2.1+1.56)*rng.uniform(.005,.019)
                mid = root.lerp(tip,.57)+self.up*.004
                self.piece([root-side,root+side,mid+.67*side,mid-.67*side,tip],
                           [(0,1,2,3),(3,2,4)],rng.choice(('G0','G0','G1','G2','G3','G3','G4','G5')))

    def floret(self,p,violet=False):
        R = self.rng.uniform
        self.centres.append((p.x,p.y))
        a = R(0,tau)
        h = R(.059,.105) if violet else R(.071,.137)
        q = p+self.up*h+self.ray(a)*R(.007,.026)
        m = p.lerp(q,.62)+self.ray(a+1.35)*.005
        stem = 'V4' if violet else 'A7'
        self.stem(p,m,.0011,stem)
        self.stem(m,q,.00084,stem)
        for j in range(3):
            self.blade(p.lerp(m,.36+.27*j),a+j*2.4,R(.012,.029),.0038,R(.01,.028),stem)
        normal = (self.up+self.ray(a)*R(.06,.72)).normalized()
        if self.rng.random()<.14:
            self.bud(q,normal,.0031,.007,stem,'V2' if violet else 'A6')
            return
        if violet:
            normal = (self.ray(a)+self.up*R(.17,.74)).normalized()
        u = self.up.cross(normal).normalized()
        v = normal.cross(u)
        radius = R(.009,.0135) if violet else R(.012,.019)
        core = radius*(.15 if violet else .306)
        self.bud(q,normal,core,core*1.04,'V2' if violet else 'A4','V3' if violet else 'A5',9)
        count = 5 if violet else self.rng.randint(13,19)
        tint = self.rng.choice(('V0','V1','V2') if violet else ('A0','A0','A1','A2','A3'))
        for j in range(count):
            ang = (j+.75)*tau/count+R(-.04,.04)
            d = cos(ang)*u+sin(ang)*v
            side = normal.cross(d)*(radius*R(.29,.43) if violet else R(.00126,.00206))
            end = q+d*(radius*R(.86,1.12))+normal*R(-.004,.003)
            mid = q.lerp(end,.68)+normal*R(.0007,.002)
            start = q+d*core*.58+normal*core*.39
            self.piece([start,mid-side,mid+side,end-side*.58,end+side*.58,end+d*.0011],
                       [(0,1,2),(1,3,4,2),(3,5,4)],tint)
        if not violet:
            for j in range(9):
                self.bud(q+normal*(core*.76)+(cos(j*2.4)*u+sin(j*2.4)*v)*core*.59,
                         normal,.00055,R(.0009,.00185),'A5' if j%3 else 'A4',sides=3)

    def finish(self,world,title,refs):
        mesh = bpy.data.meshes.new(title+" · 叶丛")
        mesh.from_pydata(self.vertices,[],self.faces)
        for k in self.slots:
            mesh.materials.append(rs_herb_finish(k))
        mesh.polygons.foreach_set("material_index",self.ids)
        mesh.update()
        assert not mesh.validate(),title
        ob = bpy.data.objects.new(title,mesh)
        bpy.context.scene.objects["草坪 · 交替汀步 · 环园路"].users_collection[0].objects.link(ob)
        n,w = self.origin
        ob.matrix_world = world @ Matrix.Translation((159-w,63+n,0)) @ Matrix.Rotation(tau/4,4,'Z')
        ob['影像索引'] = refs
        ob['定位依据'] = '按地标估计分布范围，株数、花期和边缘为推定'
        ob['花茎数'] = len(self.centres)
        return ob.name


def rs_low_plants(world):
    made = []
    for violet, n, w, label, refs in (
        (False,-10.65,15.75,"十月浅紫菊状花","15 17 18 19 20 21 22 103"),
        (True,-8.30,21.40,"三月五瓣紫花","30 32")):
        bed = RuoshuiPatch(n,w,303 if violet else 1017)
        r = bed.rng.uniform
        # Gaps, uneven margins and satellite groups in the low reverse shots.
        clumps = [(-.54,-.38,.29,.29,58),(-.01,-.37,.42,.24,46),
                  (.48,-.21,.34,.23,30),(.66,.26,.29,.41,39),(.07,.46,.36,.19,32),
                  (-.54,.34,.3,.21,24),(-.89,.99,.27,.24,10),(.98,-.88,.25,.18,8)]
        if violet:
            clumps = [(-.7,.25,.47,.29,18),(-.21,-.32,.32,.29,9),(.58,.26,.43,.41,19),
                      (.95,-.86,.52,.4,21),(-1.3,-1.4,.51,.41,13)]
        for x,y,a,b,count in clumps:
            for _ in range(count):
                for trial in range(16):
                    t = r(0,tau)
                    u = r(.01,1.1)**.56
                    p = Vector((x+a*u*cos(t),y+b*u*sin(t),-.006))
                    if all((p.x-i)**2+(p.y-j)**2>.033**2 for i,j in bed.centres):
                        bed.rosette(p)
                        bed.floret(p,violet)
                        break
        # Short upright blades break up the transition to mown grass.
        for _ in range(3900):
            p = Vector((r(-1.72,1.72),r(-1.69,1.69),-.005))
            if p.length<r(.58,2.35):
                bed.tuft(p)
        bed.turf((-2.26,2.27,-2.22,2.23),48600)
        made.append(bed.finish(world,"若水草坪 · "+label,refs))

    bed = RuoshuiPatch(2.53,19.4,430)
    r = bed.rng.uniform
    for i in range(1750):
        p = Vector((r(-.81,1.36),r(-1.9,2.3),-.006))
        bed.tuft(p)
        if i%32:
            continue
        head = p+Vector((r(-.018,.018),r(-.014,.014),r(.069,.121)))
        bed.stem(p,head,.00065,'H2')
        bed.centres.append(p)
        for j in range(7):
            tip = head+bed.ray(2.4*j)*r(.002,.012)+bed.up*r(.003,.014)
            bed.stem(head,tip,.00039,'H0')
            bed.bud(tip,bed.up,.0014,.003,'H1',sides=4)
    bed.turf((-1.,1.83,-2.92,2.9),42000)
    made.append(bed.finish(world,"若水草坪 · 矮灯旁浅色草穗","42 43 44 49"))

    # The strip of low white heads is bounded by the curved deck and buried rock.
    bed = RuoshuiPatch(6.45,45.73,606)
    r = bed.rng.uniform
    solid = []
    for ob in bpy.context.scene.objects:
        if ob.name.startswith(("若水广场 · 原笔阴刻","若水广场 · 入土配石",
                               "若水旱喷 · 火烧石分块","椭圆广场 · 周圈","沿路红砖侧石","红砖园路 · ")):
            solid.append((ob,ob.matrix_world.inverted() @ world))
    for i in range(1100):
        p = Vector((r(-1.62,1.66),r(-.48,.29),-.006))
        top = Vector((159-45.73-p.y,63+6.45+p.x,1.98))
        if any(ob.ray_cast(m@(top+Vector(offset)),m.to_3x3()@(-bed.up),distance=2.)[0]
               for ob,m in solid for offset in ((0,0,0),(.013,0,0),(0,.012,0),(0,-.012,0))):
            continue
        bed.tuft(p)
        if i%15:
            continue
        head = p+bed.up*r(.047,.073)
        bed.stem(p,head,.00068,'T2')
        bed.centres.append(p)
        for j in range(8):
            point = head+bed.ray(j*2.4)*.0039+bed.up*r(-.002,.002)
            bed.bud(point,bed.up,.0023,.0034,'T0','T1',4)
    made.append(bed.finish(world,"若水草坪 · 题名石下白花","51 49"))

    # Match the actual islands and keep the seasonal spikes inside each tree well.
    bed = RuoshuiPatch(5.65,53.10,922)
    r = bed.rng.uniform
    for n,w,radius in ((5.65,53.10,1.03),(-3.65,55.55,1.21)):
        for j in range(34):
            p = Vector((n-5.65,w-53.1,-.006))+bed.ray(j*2.4)*r(.47,.78)*radius
            for l in range(9):
                dry = l<4
                bed.blade(p,l*2.4+j,r(.11,.205),r(.005,.013),
                          r(.075,.116) if dry else r(.24,.39),
                          "B"+str(bed.rng.randrange(3)+3*int(dry)),.28 if dry else .38)
            if j%2:
                continue
            direction = (bed.up+bed.ray(r(0,tau))*r(.03,.31)).normalized()
            head = p+direction*r(.39,.505)
            bed.centres.append(p)
            bed.stem(p,head,.0022,"P3")
            for l in range(38):
                neck = head-direction*(l*.0036)
                bud = neck+bed.ray(l*2.4)*r(.003,.009)
                bed.stem(neck,bud,.0011,"P3")
                bed.bud(bud,direction,r(.0034,.0052),r(.006,.009),
                        bed.rng.choice(("P0","P1")),"P2",5)
    made.append(bed.finish(world,"若水树池 · 紫穗与宿叶","14 P140 P141 P142"))
    bpy.context.view_layer.update()
    return made


rs_updated_herbs = rs_low_plants(W)
