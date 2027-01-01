"""Rooted Weixue trees. W is the surveyed campus frame, in metres.
Reuse the scanned bark, twig UVs and live phenology from square_trees.
"""
import bpy
import bmesh
import numpy as np
from math import sin, cos, radians, pi, tau
from mathutils import Vector


class WXTree(SquareTree):
    def __init__(self, row):
        number, habit, h, rx, ry, fork, east, north, azimuth = row
        super().__init__((number+1000, None, 0, 0, habit, h, (rx+ry)/2, fork,
                          north, -east, azimuth-90, None))
        self.number = number
        self.extent = (rx, ry)
        self.scaffolds = 0

    def twig(self, start, delta, width, layers):
        super().twig(start, delta, width, layers)
        if layers == 2:
            self.scaffolds += 1
            if self.scaffolds == 15:
                # End of the third large bough, before the next primary limb.
                self.split = (len(self.faces), len(self.tip))

    def section(self, obj, world, offset, label, evidence):
        self.xyz = np.asarray(self.xyz) + np.array(offset)
        self.install(obj, world, "为学独株 %03d · %s" % (self.number, label))
        obj["为学树号"] = self.number
        obj["冠形"] = self.kind
        obj["树体部位"] = label
        obj["树群依据"] = evidence

    def build(self, objects, world, evidence):
        self.crown()
        wood = len(self.faces)
        self.foliage()
        xyz = np.asarray(self.xyz)
        # Scale the connected skeleton and its sprays together. Keep the foot
        # centred in its well, including the whitewashed trunks on the east road.
        z = xyz[:,2]
        z[z > 0] *= self.h/z.max()
        z[z < 0] *= .052/-z.min()
        growth = np.clip((z-.22)/(self.h*.63), 0., 1.)[:,None]
        center = np.asarray(self.lean)[:2]*growth
        delta = xyz[:,:2]-center
        xyz[:,:2] = center+delta*(2*np.array(self.extent)/np.ptp(delta,axis=0))
        # On a close pair, reuse the secondary actor for upper branches only.
        # Keep whole faces (and both halves of each spray) on the same actor.
        if len(objects) == 1:
            self.xyz = xyz
            self.section(objects[0],world,(0,0,0),"整株",evidence)
            return
        faces = np.asarray(self.faces)
        ids = np.asarray(self.ids)
        uv = np.asarray(self.uv).reshape(-1,4,2)
        cut, tips = self.split
        end = wood + (len(faces)-wood)*tips//len(self.tip)
        ix = np.arange(len(faces))
        lower = (ix<cut) | ((ix>=wood) & (ix<end))
        for ob, mask, label in zip(objects,(lower,~lower),("主干与外枝","上部枝组")):
            used, remap = np.unique(faces[mask].ravel(),return_inverse=True)
            self.xyz, self.faces = xyz[used], remap.reshape(-1,4)
            self.ids, self.uv = ids[mask], uv[mask]
            offset = world.inverted().to_3x3() @ (objects[0].location-ob.location)
            self.section(ob,world,offset,label,evidence)


class WXIsland(WXTree):
    # Heights relative to the soil, lateral offsets in the view looking out
    # from the entrance. The last 1.7 m of the leader have almost no foliage.
    spine = [
        (-.15,0,0,.28), (.07,0,0,.239), (.49,.015,0,.19), (1.75,.04,-.06,.165),
        (2.92,.018,-.09,.146), (4.14,.085,-.07,.127), (5.39,.12,-.03,.103),
        (6.15,.153,-.01,.087), (7.11,.201,.03,.071), (7.77,.22,.06,.056),
        (8.44,.31,.04,.044), (8.82,.43,.09,.035), (9.1,.66,.1,.026),
        (9.48,.78,.09,.021), (9.78,.93,.12,.017), (10.23,1.04,.21,.011),
        (10.56,1.21,.23,.007), (10.84,1.25,.21,.003),
    ]
    # Anchor height, view azimuth, horizontal reach, drop, bow and spray density.
    # Separate lower tiers replace the old overlapping conifers. The two long
    # nearly level arms at 4.3 and 5.5 m and the gap above them are distinctive.
    boughs = (
        [(2.14,178,3.78,.36,.24,16),(2.36,91,2.86,.42,.16,15),
         (2.51,12,3.21,.51,.28,14),(2.66,245,3.56,.56,.18,14),
         (2.73,141,4.04,.54,.25,20),(2.98,332,3.56,.48,.32,18),
         (3.12,52,3.11,.45,.25,14),(3.21,198,3.89,.37,.16,19),
         (3.44,287,2.82,.62,.23,13),(3.58,159,3.54,.41,.21,16)],
        [(3.73,22,3.22,.46,.26,17),(3.98,108,2.83,.56,.19,13),
         (4.12,232,3.47,.63,.23,18),(4.23,175,4.42,.08,.09,16),
         (4.34,316,2.95,.79,.19,15),(4.55,67,2.73,.59,.21,14),
         (4.77,148,2.96,.65,.17,16),(4.94,273,2.54,.51,.21,11),
         (5.18,191,2.48,.61,.23,14),(5.27,37,2.79,.49,.22,15),
         (5.49,355,3.82,.13,.14,17),(5.58,103,2.45,.55,.11,12)],
        [(5.83,209,2.02,.67,.11,9),(6.03,306,1.36,.49,.16,6),
         (6.28,141,1.58,.55,.12,8),(6.61,73,1.02,.33,.09,5),
         (6.83,264,1.42,.39,.13,6),(7.03,9,2.28,.32,.16,10),
         (7.15,175,2.31,-.09,.053,7),(7.24,324,1.87,.49,.16,9),
         (7.48,220,1.24,.48,.13,7),(7.68,39,1.72,.42,.19,10),
         (7.84,263,1.17,.32,.17,6),(7.98,128,1.29,.36,.08,7),
         (8.09,346,1.37,.49,.17,7),(8.24,191,1.09,.37,.13,8),
         (8.35,81,.94,.39,.18,6),(8.48,295,.96,.28,.12,7),
         (8.57,161,1.18,.29,.14,7),(8.66,12,.87,.39,.15,6),
         (8.77,212,.82,.23,.12,5),(8.89,62,.71,.28,.12,4)],
    )

    def __init__(self):
        super().__init__((22,'C',10.84,4.6,4.2,2.14,1.25,0,0))
        self.right = Vector((.885,-.466,0)).normalized()
        self.depth = self.up.cross(self.right)
        self.points = [self.right*x + self.depth*y + self.up*z for z,x,y,_ in self.spine]

    @staticmethod
    def along(path, t):
        k = min(len(path)-2,int(t))
        return path[k].lerp(path[k+1],t-k)

    def anchor(self, height):
        j = next(k for k,p in enumerate(self.points) if p.z >= height)
        a,b = self.points[j-1:j+1]
        return a.lerp(b,(height-a.z)/(b.z-a.z))

    def spray(self, start, ray, side, length, sparse=False):
        # Follow the actual midrib in the scanned fir alpha. The terminal
        # fan hangs below the shoot, with a narrow bright edge when backlit.
        rnd = self.rng.uniform
        x = ray.normalized()*length
        y = (side-ray.normalized().dot(side)*ray.normalized()).normalized()
        y *= length*rnd(.32,.455)
        mid = start + x*.5 + self.up*(.084*length)
        end = start + x - self.up*(.092*length)
        k = len(self.xyz)
        self.xyz.extend(map(tuple,(start-y,start+y,mid+y,mid-y,end+y*.86,end-y*.86)))
        self.faces.extend(((k,k+1,k+2,k+3),(k+3,k+2,k+4,k+5)))
        self.ids.extend([self.rng.choice((1,1,2))]*2)
        u,v,U,V = (.471,.603,.609,.752) if sparse else (.309,.226,.637,.586)
        m = (v+V)*.5
        self.uv.extend(((u,v),(U,v),(U,m),(u,m),(u,m),(U,m),(U,V),(u,V)))

    def leader(self):
        self.tube(self.points,[p[3] for p in self.spine],16)
        rnd = self.rng.uniform
        for j in range(8):
            d = self.axis(j*2.4)
            self.tube([self.up*.43,d*.29+self.up*.08,d*.64-self.up*.13],
                      [.109,.083,.025],7)
        # In both the doorway panorama and the reverse view in DJI_0111
        # the leader is almost bare, but carries fine forked, arching ribs.
        for j in range(45):
            h = 8.94+j*.0418+rnd(-.014,.014)
            start = self.anchor(h)
            f = (10.84-h)/1.9
            angle = j*2.4+rnd(-.26,.26)
            d = self.right*cos(angle)+self.depth*sin(angle)
            side = d.cross(self.up)
            length = (.13+.77*f**.65)*rnd(.71,1.1)
            if j in (31,34):
                length *= 1.43
            fall = length*rnd(.04,.33)
            arc = [start]
            for t in (.26,.56,.8,1.):
                rise = length*(.14*sin(pi*t)+.07*t)-fall*t*t
                arc.append(start+d*length*t+side*rnd(-.024,.024)+self.up*rise)
            r = .006+.008*f
            self.tube(arc,[r,r*.84,r*.62,r*.39,.002],5)
            for b in range(8):
                p = self.along(arc,.54+.465*b)
                x = (d*.51+side*(-1)**b+self.up*rnd(-.82,.57)).normalized()
                reach = (.036+length*rnd(.12,.28))*(1-.039*b)
                v = x*reach
                self.tube((p,p+v*.58+self.up*.017,p+v),(.0045,.003,.0013),4)
                for k in (0,1):
                    a = p+v*(.39+.38*k)
                    bud = (x*.72+d*(-1)**k+self.up*rnd(-.45,.52)).normalized()
                    self.tube((a,a+bud*reach*.41),(.0028,.0011),4)
                if self.rng.random() < .34*f+.39:
                    self.spray(p,x,side+self.up,.046+reach*.78,True)

    def branch(self, h, azimuth, reach, drop, arch, count):
        rnd = self.rng.uniform
        d = self.right*cos(radians(azimuth))+self.depth*sin(radians(azimuth))
        side = self.up.cross(d)
        start = self.anchor(h)
        path = [start]
        bend = rnd(-.125,.125)*reach
        radius = .012+.013*reach
        for k in range(1,9):
            t = k/8
            offset = side*(bend*sin(t*pi)+rnd(-.038,.038))
            rise = arch*sin(t*pi)-drop*t**1.58+rnd(-.031,.031)
            path.append(start+d*reach*t+offset+self.up*rise)
        self.tube(path,[radius*(1-.94*j/8)**1.1 for j in range(9)],8)
        for j in range(count):
            t = .11+.88*(j+rnd(.1,.88))/count
            p = self.along(path,t*8)
            wing = side*(-1)**j
            l = (.21+.28*reach)*rnd(.56,1.24)*(1-.57*t**3)
            axis = (d*rnd(.23,.89)+wing+self.up*rnd(-.23,.12)).normalized()
            mid = p+axis*l*.55+self.up*rnd(-.02,.095)
            tip = p+axis*l-self.up*l*rnd(.18,.49)
            self.tube((p,mid,tip),(.012+.009*l,.011,.003),5)
            across = axis.cross(self.up).normalized()
            for q in range(6):
                a = self.along((p,mid,tip),.16+q*.35)
                ray = axis*rnd(.22,.78)+across*(-1)**q*rnd(.47,.96)
                ray += self.up*rnd(-.62,.15)
                v = ray.normalized()*(.12+l*rnd(.16,.39))
                self.tube((a,a+v*.54+self.up*.04,a+v),(.006,.004,.0018),4)
                for b in range(3 if reach<1.75 else 4):
                    pos = a+v*(.15+.26*b)
                    turn = axis*rnd(-.64,.84)
                    heading = ray+turn+self.up*rnd(-.54,.2)
                    width = heading.cross(self.up)+self.up*rnd(-1.1,1.1)
                    self.spray(pos,heading,width,rnd(.21,.47)*(.55+.53*l))
            self.spray(tip,axis-self.up*.66,across,.18+.19*l)

    def build(self, objects, world, evidence):
        base, low, middle = objects
        for tier, (ob,label) in enumerate(((low,"低垂枝"),(middle,"横展枝"),(base,"主干与偏梢"))):
            self.xyz,self.faces,self.ids,self.uv = [],[],[],[]
            if ob == base:
                self.leader()
            for row in self.boughs[tier]:
                self.branch(*row)
            offset = world.inverted().to_3x3() @ (base.location-ob.location)
            self.section(ob,world,offset,label,evidence)


def wx_rebuild_trees(world):
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    roots = {int(o.name.split()[1]):o for o in scene.objects if o.name.startswith("树冠 ")}
    assert set(roots) == {r[0] for rows in WX_GROUPS.values() for r in rows} - WX_OTHER_ROOTS.keys()
    paired = {}
    for ob in scene.objects:
        if not ob.name.startswith("复冠 ·") or ob.name in WX_OTHER_ROOTS.values():
            continue
        matches = [i for i,root in roots.items()
                   if (ob.matrix_world.translation-root.matrix_world.translation).length < .4]
        number, = matches
        assert number not in paired
        paired[number] = ob
    assert len(paired)==52
    roots.update({i:scene.objects[n] for i,n in WX_OTHER_ROOTS.items()})
    pine = [scene.objects[n] for n in ("为学楼环岛 · 塔状常绿树",
                                       "环岛常绿树 · 下层平展枝","环岛常绿树 · 下层平展枝.001")]
    WXIsland().build(pine,world,"正门全景 70 / 2022-11-18、DJI_0111、2023-06-06 地面照")
    names = [o.name for o in pine]
    for group,rows in WX_GROUPS.items():
        for row in rows:
            number = row[0]
            parts = [roots[number]]
            if number in paired:
                parts.append(paired[number])
            WXTree(row).build(parts,world,group)
            names.extend(o.name for o in parts)
        print("WEIXUE TREES", group, len(rows), flush=True)
    assert len(names)==len(set(names))==206
    bpy.context.view_layer.update()
    return names


def wx_limewash(world):
    # Paint was made from the former stock trunks and bundled with the bench
    # and kerbs. Replace just those four shells, keeping each paint line.
    objects = bpy.context.scene.objects
    trunks = {o["为学树号"]:o for o in objects if o.get("为学树号") in (144,146,160,161)}
    batches = {
        "求是路 · 人文河海树干刷白及路边长椅": ((144,1.17),(160,1.17)),
        "若水广场 · 南北沿街树池与步道接头": ((146,1.29+.061*sin(4.62)),(161,1.29+.061*sin(2.31))),
    }
    for name, targets in batches.items():
        ob = objects[name]
        xf = world.inverted() @ ob.matrix_world
        local = xf.inverted()
        slot = ob.data.materials.find("水池边 · 树干刷白")
        assert slot >= 0 and ob.data.users == 1
        bm = bmesh.new()
        bm.from_mesh(ob.data)
        for i, top in targets:
            tree = trunks[i]
            mat = world.inverted() @ tree.matrix_world
            origin = mat.translation
            old = [f for f in bm.faces if f.material_index == slot
                   and ((xf @ f.calc_center_median())-origin).xy.length < 1.4]
            assert old, (name,i)
            bmesh.ops.delete(bm, geom=old, context='FACES')
            # Use the new bark normals, including the root flare. Create one
            # contiguous skin so bevels cannot outline individual bark faces.
            normals = mat.to_3x3().inverted().transposed()
            points = {}
            mesh = tree.data
            for face in mesh.polygons:
                if face.material_index:
                    continue
                src = [mesh.vertices[k] for k in face.vertices]
                if all((mat @ v.co).z > top for v in src):
                    continue
                ring = [mat @ v.co + (normals @ v.normal).normalized()*.004 for v in src]
                clipped = []
                for a,b in zip(ring,ring[1:]+ring[:1]):
                    if a.z < top:
                        clipped.append(a)
                    if (a.z < top) != (b.z < top):
                        clipped.append(a.lerp(b,(top-a.z)/(b.z-a.z)))
                verts = []
                for p in clipped:
                    key = tuple(round(x,4) for x in p)
                    if key not in points:
                        points[key] = bm.verts.new(local @ p)
                    if points[key] not in verts:
                        verts.append(points[key])
                if len(verts) >= 3:
                    skin = bm.faces.new(verts)
                    skin.material_index = slot
                    skin.smooth = True
        bm.to_mesh(ob.data)
        bm.free()
        ob.data.update()
    return list(batches)


wx_tree_edits = wx_rebuild_trees(W) + wx_limewash(W)
