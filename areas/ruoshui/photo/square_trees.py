"""Unique, rooted crowns for the flag lawn, fountain and the western grove."""
import bpy
import numpy as np
from mathutils import Vector, Matrix
from math import pi, cos, sin, radians, tau
from random import Random

# Two sets of terminal sprays per crown. The shaded interior sheds first.
# The two phenological phases on K/L are separate from leaf senescence.
# Q is the sparse grey-green row opposite Weixue. Y is the more yellow
# foliage on the Yingcai side. Both describe observed colour, not taxa.
RS_AUTUMN = dict(J=(2.48,.92,.47), B=(1.78,.93,.52),
                 Q=(1.26,.87,.63), Y=(2.24,1.13,.36),
                 P=(3.2, .97, .29), D=(2.92, .79, .29), M=(3.6, .59, .25),
                 E=(.73, .91, .72), C=(.71, .87, .79), K=(3.08, .92, .19), L=(3.08, .92, .19))
RS_SUMMER = dict(J=(.81,.99,.71), B=(.79,.91,.65),
                 Q=(.77,.91,.74), Y=(.85,.97,.73),
                 P=(.84, .99, .82), D=(.92, .97, .74), M=(.88, 1.07, .65),
                 E=(.57, .78, .63), C=(.60, .78, .79), K=(.75, .96, .67), L=(.75, .96, .67))

# Positions before clearing the red brick paths. Never move a different tree
# to compensate for a changed asset order on a later rebuild.
RS_PATH_ROOTS = {79:(39.60,25.), 81:(40.92,39.), 82:(39.19,46.),
                 103:(43.36,19.97), 124:(41.06,21.5), 128:(40.59,49.5), 129:(37.93,56.5)}
RS_PATH_TREES = set(RS_PATH_ROOTS) | {1,7,23,38,47,52,58,78,98,99,119,121,122}


def rs_material(habit, phase):
    label = "若水树物候 · " + habit + str(phase)
    if label in bpy.data.materials:
        return bpy.data.materials[label]
    source = ("fir_tree_01_twig" if habit in "CM" else
              "jacaranda_tree_leaves" if habit in "KL" and phase < 2 else "tree_small_02_leaves")
    m = bpy.data.materials[source].copy()
    m.name = label
    nt = m.node_tree
    nt.animation_data_clear()
    # Keep the original scan, normal map and alpha. Do not edit the campus-wide materials.
    def drive(socket, expression):
        d = socket.driver_add("default_value").driver
        d.type = "SCRIPTED"
        v = d.variables.new()
        v.name = "s"
        v.type = "SINGLE_PROP"
        v.targets[0].id = bpy.data.objects["HHUC · 环境控制"]
        v.targets[0].data_path = '["季节"]'
        d.expression = expression

    def image(tag):
        return next(n for n in nt.nodes if n.type == "TEX_IMAGE" and n.image and
                    ("_" + tag + "_") in n.image.filepath.lower())
    diffuse = image("diff")
    alpha = image("alpha")
    for n in list(nt.nodes):
        if n.type != 'TEX_IMAGE':
            nt.nodes.remove(n)
    def node(kind, x, y):
        n = nt.nodes.new("ShaderNode" + kind)
        n.location = (x,y)
        return n
    link = nt.links.new
    for j, n in enumerate([n for n in nt.nodes if n.type == 'TEX_IMAGE']):
        n.location = (-1100, 320-290*j)
    surface = node("BsdfPrincipled", 100, 240)
    surface.inputs["Roughness"].default_value = .73
    surface.inputs["Specular IOR Level"].default_value = .24
    link(surface.outputs[0], node("OutputMaterial",470,240).inputs[0])
    normal = node("NormalMap", -285, -440)
    normal.inputs["Strength"].default_value = .48
    link(image("nor_gl").outputs[0], normal.inputs["Color"])
    link(normal.outputs[0], surface.inputs["Normal"])
    link(image("rough").outputs[0], surface.inputs["Roughness"])
    coverage = node("Math",-260,-170)
    coverage.operation = 'MULTIPLY'
    link(alpha.outputs[0], coverage.inputs[0])
    link(coverage.outputs[0], surface.inputs["Alpha"])
    gain = 1.04 if phase else .76
    if phase < 2:
        change = node("MixRGB",-720,340)
        change.inputs[1].default_value = (*[c*gain for c in RS_SUMMER[habit]],1)
        change.inputs[2].default_value = (*[c*gain for c in RS_AUTUMN[habit]],1)
        onset = (2.15 if habit in 'KL' else 1.97 if habit == "M" else 1.86) + phase*.13
        drive(change.inputs[0], f"max(0,min(1,(s-{onset:.2f})*2.65,(3.45-s)*3))")
        mix = node("MixRGB",-320,340)
        mix.blend_type = 'MULTIPLY'
        mix.inputs[0].default_value = 1
        link(diffuse.outputs[0],mix.inputs[1])
        link(change.outputs[0],mix.inputs[2])
        link(mix.outputs[0],surface.inputs[0])
        if habit in "CE":
            coverage.inputs[1].default_value = 1
        else:
            fall = {"M":2.68, "Q":2.36, "Y":2.46}.get(habit,2.52)+phase*.19
            # White flowers precede leaves. V53 29 s shows small leaves on pink sprigs before the full canopy.
            bud = {"J":-.48, "B":-.37}.get(habit,.20) + phase*(.22 if habit in "JB" else .42)
            drive(coverage.inputs[1], f"max(0,min(1,({fall:.2f}-s)*4 if s<3 else 1,(s if s<3 else s-4)*3+({bud:.2f})))")
    else:
        # A loose panicle of yellow flowers is succeeded by three-valved papery fruit.
        tint = (.96,.62,.032) if phase==2 else ((.76,.053,.072) if habit=='K' else (.89,.375,.201))
        surface.inputs[0].default_value = (*tint,1)
        gate = "max(0,min(1,(s-1.33)*4,(2.02-s)*5))" if phase==2 else "max(0,min(1,(s-1.73)*5,(2.6-s)*4))"
        drive(coverage.inputs[1],gate)
    m["rs_phenology"] = habit+str(phase)
    return m


class SquareTree:
    def __init__(self,row):
        i,name,north,west,self.kind,self.h,self.r,self.fork,u,v,a,refs = row
        self.rng = Random(42731+i*7109)
        self.lean = Vector((-v,u,0))
        self.angle = radians(a+90)
        self.profile = self.rng.uniform(.77,1.12)
        self.i = i
        self.xyz, self.faces, self.ids, self.uv = [],[],[],[]
        self.tip, self.fruit = [],[]
        self.up = Vector((0,0,1))

    def tube(self,path,radii,sides):
        # Parallel-transport the ring; a fresh basis on every segment twists the bark.
        d = (path[1]-path[0]).normalized()
        u = d.orthogonal().normalized()
        dist = 0.
        for j,p in enumerate(path):
            direction = (path[min(j+1,len(path)-1)]-path[max(0,j-1)]).normalized()
            u = (u-direction.dot(u)*direction).normalized()
            v = direction.cross(u)
            start = len(self.xyz)
            for k in range(sides):
                a = tau*k/sides
                r = radii[j]*(1+.064*sin(3*a+self.i)+.042*cos(5*a-j*.26))
                self.xyz.append(tuple(p + r*(cos(a)*u+sin(a)*v)))
            if j:
                z = dist+(p-path[j-1]).length*.52
                for k in range(sides):
                    a,b=start+k,start+(k+1)%sides
                    self.faces.append((a-sides,b-sides,b,a))
                    self.ids.append(0)
                    self.uv.extend([(k/sides,dist),((k+1)/sides,dist),((k+1)/sides,z),(k/sides,z)])
                dist = z

    def axis(self,a):
        return Vector((cos(a),sin(a),0))

    def twig(self,start,delta,width,layers):
        rnd = self.rng.uniform
        length = delta.length
        bend = delta.orthogonal().normalized()*length*rnd(-.17,.17)
        mid = start+delta*.47+bend
        tip = start+delta
        self.tube([start,mid,tip],[width,width*.71,width*.29],6 if layers==2 else 4)
        if layers:
            axis = delta.normalized()
            x = axis.orthogonal().normalized()
            y = axis.cross(x)
            phase = rnd(0,tau)
            for j in range(3):
                a = phase+j*2.4
                branch = cos(a)*x+sin(a)*y
                reach = axis*rnd(.23,.6)+branch*rnd(.31,.56)
                if self.kind!="C":
                    reach.z += .18
                self.twig(mid.lerp(tip,(.02,.55,.99)[j]),reach*length,width*rnd(.40,.61),layers-1)
        else:
            for j in range(3):
                self.tip.append((*mid.lerp(tip,j*.5),*delta.normalized()))
            if self.kind in "KL" and tip.z>self.h*.54 and self.rng.random()<.74:
                self.fruit.append(tuple(tip))

    def crown(self):
        rnd = self.rng.uniform
        h,r,t,a = self.h,self.r,self.fork,self.angle
        cone = self.kind in "CM"
        pop = self.kind=="P"
        radius = min(.37,.047+.0109*h+.009*r)*rnd(.90,1.14)
        if self.i in (7,119):
            # A close pair at the training centre with a shared root flare.
            radius *= .64
        foot = Vector((0,0,-.165))
        stem = self.lean*.26+self.up*t
        for j in range(6):
            direction = self.axis(a+j*1.047+rnd(-.28,.28))
            self.tube([self.up*radius*1.82,direction*radius*1.26+self.up*.06,
                       direction*radius*rnd(2.3,3.6)-self.up*.13],[radius*.47,radius*.38,.03],6)
        joint = stem*.59+self.axis(a)*(.048 if self.i in (7,119) else .094)
        self.tube([foot,self.up*.16,self.up*.45,joint,stem],
                  [radius*1.72,radius*1.31,radius*1.06,radius*.97,radius*.90],14)
        if cone:
            self.tube([stem,stem.lerp(self.lean+self.up*h,.49)+self.axis(a)*.16,self.lean+self.up*h],
                      [radius*.91,radius*.48,.018],10)
            cedar = self.kind=="C"
            count = 54 if cedar else 67
            for k in range(count):
                f = (k+.3)/count
                ang = a+2.39996*k+rnd(-.24,.24)
                axis = self.axis(ang)
                base = stem.lerp(self.lean+self.up*h,f)+self.axis(a)*(.151*(1-abs(f*2-1)))
                span = r*(1-f)**(.66 if cedar else .79)*rnd(.65,1.07)
                end = axis*span+self.up*((-.06 if cedar else .21)*span+.13)
                mid = base+end*.55-self.up*span*(.145 if cedar else .033)
                self.tube([base,mid,base+end],[.079*(1-f)+.023,.042,.009],6)
                for b in range(5):
                    v = (b+1)/5
                    start = base.lerp(mid,2*v) if v<.5 else mid.lerp(base+end,2*v-1)
                    dv = self.axis(ang+(-1)**b*rnd(.34,1.18))*(.26+.24*span)
                    dv.z = (.09 if cedar else .26)+rnd(-.12,.19)
                    self.twig(start,dv,.026 if cedar else .02,0)
            return
        # Independently bent scaffolds carry two orders of bifurcation.
        count = self.rng.randrange(5,8)
        # Primary limbs depart at irregular heights along the bent leader.
        shape = Random(8039*self.i)
        extent = (h-t)*shape.uniform(*((.55,.79) if pop else (.22,.50)))
        leader = self.lean + self.axis(a+shape.uniform(1.8,4.6))*r*shape.uniform(.053,.19)
        base = [stem]
        widths = [radius*.90]
        for k in range(1,count):
            f = (k+shape.uniform(-.34,.34))/(count-1) if k<count-1 else 1.
            base.append(stem.lerp(leader+self.up*(t+extent),f)+self.axis(a+2.31*k)*r*shape.uniform(.012,.05))
            widths.append(radius*(.86-.62*f))
        self.tube(base,widths,12)
        for j in range(count):
            start = base[j]
            f = j/(count-1)
            ang = a+2.4*j+rnd(-.37,.37)
            radial = self.axis(ang)
            lateral = self.axis(ang+pi/2)
            ht = t+(h-t)*(.39+.52*f if pop else .31+.58*f)+shape.uniform(-.38,.36)
            ht = max(start.z+.37,ht)
            spread = r*(1.0-.69*f**3)*rnd(.57,.83)*shape.uniform(.81,1.17)
            rise = self.up*(ht-start.z)
            endpoint = self.lean+radial*spread+self.up*ht
            path = [start]
            for q in (.2,.41,.63,.84,1.):
                point = start.lerp(endpoint,q)+lateral*(r*rnd(-.086,.086))
                point += radial*(sin(pi*q)*spread*(-.14 if pop else .27))
                point += self.up*(rise.z*rnd(-.028,.028))
                path.append(point)
            self.tube(path,[radius*q*(1-.45*f) for q in (.56,.46,.36,.25,.16,.045)],9)
            for b in range(1,6):
                point = path[b]
                axis = self.axis(ang+(-1)**b*rnd(.24,1.61))
                tip = axis*r*rnd(.17,.39)
                tip.z = (h-point.z)*rnd(.13,.31) if pop else (h-point.z)*rnd(.07,.25)
                if b==5:tip.z=max(.39,(h-point.z)*.31)
                self.twig(point,tip,.034+radius*(6-b)*.048,2)

    def foliage(self):
        np_rng = np.random.default_rng(173*self.i+539)
        rand = np_rng.uniform
        cone = self.kind in "CM"
        compound = self.kind in "KL"
        def normalized(a):
            return a/np.maximum(.00001,np.linalg.norm(a,axis=1,keepdims=True))
        def sprays(anchor,axis,length,width,material,bounds,rotate=False):
            side = normalized(np.cross(axis,np_rng.normal(size=axis.shape)))
            twist = np.cross(axis,side)
            fold = twist*(width*.19)
            half = side*(width*.5)
            center = anchor+axis*length*.49+fold
            end = anchor+axis*length
            corners = np.stack([anchor-half,anchor+half,center+half,center-half,
                                end+half*.91,end-half*.91],axis=1)
            idx = np.arange(len(anchor))[:,None,None]*6+len(self.xyz)
            self.xyz.extend(corners.reshape(-1,3).tolist())
            self.faces.extend((idx+np.array(((0,1,2,3),(3,2,4,5)))).reshape(-1,4).tolist())
            self.ids.extend(np.repeat(material,2).tolist())
            x,y,X,Y=bounds
            uv = np.array(((0,0),(1,0),(1,.5),(0,.5),(0,.5),(1,.5),(1,1),(0,1)))
            uv = (uv[:,::-1] if rotate else uv)*(X-x,Y-y)+(x,y)
            self.uv.extend(np.tile(uv,(len(anchor),1)).tolist())
        ends = np.array(self.tip)
        # Each bent spray starts on a real twig, never on the surface of an ellipsoid.
        n = (12 if cone else 8) if not compound else 10
        points = np.repeat(ends,n,axis=0)
        count = len(points)
        direction = normalized(np_rng.normal(size=(count,3)) + points[:,3:]*.71)
        if cone:
            direction[:,2] *= .48
            direction[:,2] += -.085 if self.kind=="C" else .085
            direction = normalized(direction)
        span = max(.74,min(1.18,(self.h/13)**.34))
        length = rand(.29,.68,(count,1))*span
        if cone:length *= 1.26
        width = length*rand(.49,.73,(count,1))
        if cone:width *= 1.33
        slot = np.where(rand(0,1,count)<self.profile*.54,1,2)
        if cone:
            window = (.309,.226,.637,.586)
        elif compound:
            window = (.046,.50,.965,.995)
        else:
            window = (.54,.343,.848,.845)
        sprays(points[:,:3],direction,length,width,slot,window,compound)
        if not self.fruit:
            return
        # Small upright flower panicles and drooping rose/paper capsules.
        origins = np.array(self.fruit)
        # Keep flower and fruit clusters outside the last pair of compound leaves.
        rays = normalized(origins-np.array((0,0,self.h*.52)))
        rays[:,2] += .39
        tips = origins + normalized(rays)*rand(.37,.69,(len(origins),1))
        for x,y in zip(origins,tips):
            self.tube([Vector(x),Vector(y)],[.009,.004],4)
        for slot in (3,4):
            base = np.repeat(tips,25 if slot==3 else 20,axis=0)
            count = len(base)
            axis = np_rng.normal(size=base.shape)
            axis[:,2] += 1.23 if slot==3 else -.7
            axis = normalized(axis)
            base += axis*rand(.013,.225,(count,1))
            length = rand(.056,.121,(count,1)) if slot==3 else rand(.072,.159,(count,1))
            sprays(base,axis,length,length*.78,np.full(count,slot),(.57,.623,.663,.711))

    def make(self,ob,world):
        self.crown()
        self.foliage()
        label = "园路树形" if self.i in RS_PATH_TREES else "独立树冠"
        self.install(ob, world, "若水广场 · %s %03d"%(label,self.i))
        ob["若水树号"] = self.i
        ob["冠形"] = self.kind

    def install(self, ob, world, name):
        """Write a rooted tree or a branch section in the existing object's frame."""
        mesh = bpy.data.meshes.new(name)
        xyz = np.asarray(self.xyz,dtype=np.float32)
        # The old assets have arbitrary yaw, lean and nonuniform scale.
        # Solve back to object space; preserve the exact surveyed foot and actor transform.
        basis = np.array((world.inverted() @ ob.matrix_world).to_3x3().inverted())
        xyz = np.ascontiguousarray(xyz@basis.T,dtype='f')
        faces = np.asarray(self.faces,dtype='i')
        mesh.vertices.add(len(xyz))
        mesh.vertices.foreach_set('co',xyz.ravel())
        mesh.loops.add(faces.size)
        mesh.loops.foreach_set('vertex_index',faces.ravel())
        mesh.polygons.add(len(faces))
        mesh.polygons.foreach_set("loop_start",np.arange(0,faces.size,4,dtype='i'))
        mesh.update(calc_edges=True)
        mesh.uv_layers.new(name="Twig UV").data.foreach_set("uv",np.asarray(self.uv,'f').ravel())
        # The scanned small-tree atlas has stretched gutters outside its original UV islands.
        # These continuous trunk rings need a tileable bark, with different seams per tree.
        if self.kind in "PE":
            uv = np.asarray(self.uv,'f').reshape(-1,4,2)
            uv[np.asarray(self.ids)==0] += ((self.i*.618034)%1, (self.i*.41421)%1)
            mesh.uv_layers.active.data.foreach_set("uv",uv.ravel())
        bark = "fir_tree_01_bark" if self.kind in "CM" else "jacaranda_tree_trunk"
        mesh.materials.append(bpy.data.materials[bark])
        for slot in range(4 if self.kind in "KL" else 2):
            mesh.materials.append(rs_material(self.kind,slot))
        ids = np.asarray(self.ids,dtype='i')
        mesh.polygons.foreach_set("material_index",ids)
        mesh.polygons.foreach_set("use_smooth",ids==0)
        mesh.update()
        ob.data = mesh
        for slot in ob.material_slots:
            slot.link = 'DATA'


def rebuild_square(register,world):
    scene = bpy.context.scene
    bpy.context.view_layer.update()
    frame = world.inverted()
    result = []
    for row in register:
        i,name,n,w,*_ = row
        if i in (148,149) and name not in scene.objects:
            seed = scene.objects[register[0][1]]
            obj = bpy.data.objects.new(name,seed.data)
            seed.users_collection[0].objects.link(obj)
            obj.matrix_world = world @ Matrix.Translation((159-w,63+n,-.03))
        ob = scene.objects[name]
        x,y,z = (frame @ ob.matrix_world).translation
        if i in RS_PATH_ROOTS:
            old_n, old_w = RS_PATH_ROOTS[i]
            if abs(x-159+old_w)<.025 and abs(y-63-old_n)<.025:
                ob.matrix_world.translation = world @ Vector((159-w,63+n,z))
                x,y,z = (frame @ ob.matrix_world).translation
        assert abs(x-159+w)<.025 and abs(y-63-n)<.025, (name,x,y,n,w)
        SquareTree(row).make(ob,world)
        ob["影像索引"] = row[-1]
        result.append(name)
        if len(result)%20==0:
            print("SQUARE CANOPIES",len(result),flush=True)
    bpy.context.view_layer.update()
    return result


rs_updated_trees = rebuild_square(RS_REGISTER,W)
