"""Small, printable meshes for the two spring rose walks, in local metres."""
from random import Random


def garden_finishes():
    for name, low, high in [
        ("蔷薇 · 老枝", "392c20", "716047"), ("蔷薇 · 新梢", "556127", "8a9642"),
        ("蔷薇 · 阴叶", "19301b", "486038"), ("蔷薇 · 中叶", "2e491f", "648441"),
        ("蔷薇 · 向阳叶", "547032", "9eb752"), ("蔷薇 · 乳白", "e3ddc3", "fffcf4"),
        ("蔷薇 · 初粉", "eaa3b9", "fff4f3"), ("蔷薇 · 复粉", "d47b92", "ffccd9"),
        ("蔷薇 · 胭脂", "8b2744", "e85e78"), ("蔷薇 · 花药", "b67620", "ffd267"),
    ]:
        if name not in M:
            leaf = "叶" in name
            p = grain(name,low,high,.45 if leaf else .66,28,.000063)
            p.inputs["Specular IOR Level"].default_value = .32 if leaf else .21
            if name.endswith(("枝","梢","花药")):
                continue
            # The transverse coordinate follows each petal, independent of world orientation.
            tc = node("TexCoord",-1400,-450)
            uv = node("SeparateXYZ",-1130,-490)
            link(tc.outputs["UV"],uv.inputs[0])
            if leaf:
                vein = node("Math",-870,-580)
                vein.operation = "PINGPONG"
                vein.inputs[1].default_value = .5
                link(uv.outputs[0],vein.inputs[0])
                grad = ramp(vein.outputs[0],"d1d9b9","fff6cb",-540,-550,.479,.498)
                bump(p,vein.outputs[0],.00078,.26,p.inputs["Normal"].links[0].from_socket)
            else:
                grad = ramp(uv.outputs[1],"d37f86" if "乳白" not in name else "e6bf87",
                            "ffffff",-540,-530,.02,.87)
            col = mult(p.inputs[0].links[0].from_socket,grad,.84,-260,120)
            link(col,p.inputs[0])
            back = node("BsdfTranslucent",40,-390)
            link(col,back.inputs[0])
            blend = node("MixShader",385,155)
            blend.inputs[0].default_value = .28 if leaf else .31
            link(p.outputs[0],blend.inputs[1])
            link(back.outputs[0],blend.inputs[2])
            link(blend.outputs[0],next(o for o in N if o.type=="OUTPUT_MATERIAL").inputs[0])
            M[name]["薄片"] = "leaf" if leaf else "petal"


def garden_patch(pts,polys,coords,material):
    base = len(verts)
    verts.extend(tuple(T @ p) for p in pts)
    for f in polys:
        faces.append(tuple(base+i for i in f))
        uvs.extend(coords[i] for i in f)
    ids.extend([material]*len(polys))


def garden_batch(name,ref):
    ob = survey_batch(name,ref)
    fs = ob.data.polygons
    fs.foreach_set("use_smooth",np.ones(len(fs),dtype=bool))
    ob.data.update()
    return ob


def garden_leaf(at,axis,width,material,bend=.21):
    u = Vector(axis)
    side = Vector((-u.y,u.x,0)).normalized()*width
    ridge = Vector((0,0,u.length*bend))
    c = Vector(at)
    pts = [c]
    for k,w,lift in ((.27,.78,.72),(.57,1.,1.),(.814,.57,.65)):
        mid = c+u*k+ridge*lift
        pts.extend((mid-side*w-ridge*.225,mid,mid+side*w-ridge*.39))
    pts.append(c+u)
    garden_patch(pts,((0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),(4,7,8,5),(5,8,9,6),(7,10,8),(8,10,9)),
                 ((.5,0),(0,.27),(.5,.27),(1,.27),(0,.57),(.5,.57),(1,.57),(0,.81),(.5,.81),(1,.81),(.5,1)),material)


def garden_blossom(c,normal,radius,colour,rng,bud=False):
    n = normal.normalized()
    u = n.orthogonal().normalized()
    v = n.cross(u)
    twist = rng.uniform(0,tau)
    tone = {"蔷薇 · 初粉":"蔷薇 · 复粉","蔷薇 · 复粉":"蔷薇 · 胭脂"}.get(colour,colour)
    opening = rng.uniform(.739,1.09)
    for layer,count in enumerate((5,) if bud else (6,5,4)):
        for j in range(count):
            a = twist+layer*1.38+j*tau/count+rng.uniform(-.14,.14)
            reach = radius*(.48 if bud else (1,.72,.412)[layer])*opening*rng.uniform(.93,1.1)
            axis = (u*cos(a)+v*sin(a))*reach
            side = (v*cos(a)-u*sin(a))*reach*(.73 if layer<2 else .92)
            lift = n*radius*(1.37 if bud else (.263+.166*layer+1-opening+rng.uniform(-.08,.08)))
            crown = c+axis+lift
            mid = c+axis*.63+lift*.42
            curl = n*radius*rng.uniform(.065,.158)
            # Curved base, shallow central notch and asymmetric turned-back shoulders.
            garden_patch([c,mid-side*.84+curl,mid,mid+side*.9+curl,crown-axis*.21-side*.84+curl,
                          crown-axis*.02-side*.39,crown-axis*.078+curl*.19,crown+side*.41+curl*.36,
                          crown-axis*.26+side*.83+curl*1.2],
                         ((0,1,2),(0,2,3),(1,4,5,2),(2,5,6),(2,6,7),(2,7,8,3)),
                         ((.5,0),(0,.56),(.5,.5),(1,.56),(0,.86),(.29,1),(.5,.95),(.72,1),(1,.87)),
                         tone if bud or layer==2 else colour)
    if not bud:
        for j in range(6):
            a = j*2.4
            tip = c+radius*(n*rng.uniform(.32,.465)+(u*cos(a)+v*sin(a))*(.05+.019*j))
            garden_patch([c,tip-u*radius*.035,tip+n*radius*.062,tip+v*radius*.047],
                         ((0,1,2),(0,2,3),(1,3,2)),((0,0),(0,1),(.5,.96),(1,.87)),"蔷薇 · 花药")



def garden_spray(point, normal, size, rng, palette, bloom=True):
    """A branching spray with alternate compound leaves and a terminal corymb."""
    rand = rng.uniform
    origin = Vector(point)
    axis = Vector(normal).normalized()
    side = Vector((-axis.y, axis.x, .025)).normalized()
    tip = origin + axis*size
    rod(origin, tip, .005, "蔷薇 · 新梢", 5, .002)
    for i in range(5):
        base = origin.lerp(tip, .14+i*.162)
        a = side*((-1)**i*rand(.08, .15)) + Vector((0, 0, rand(-.052, .085))) + axis*.045
        for k in (-1, 1, 0):
            offset = a*(.38 if k else .76)
            direction = a*.59 + axis*(.046*k) + Vector((0, 0, rand(-.054, .03)))
            garden_leaf(base+offset, direction, rand(.021, .032),
                        rng.choice(("蔷薇 · 阴叶", "蔷薇 · 中叶", "蔷薇 · 中叶", "蔷薇 · 向阳叶")))
        rod(base, base+a*.83, .0019, "蔷薇 · 新梢", 4, .001)
    if bloom:
        colour = rng.choice(palette)
        for i in range(rng.randint(3, 5)):
            n = (axis+Vector((rand(-.75, .75), rand(-.53, .53), rand(-.4, .66)))).normalized()
            b = tip+n*rand(.038, .098)-Vector((0,0,.013*i))
            rod(tip, b, .0018, "蔷薇 · 新梢", 4, .0014)
            bud = rng.random() < .13
            garden_blossom(b, n, .013 if bud else rand(.024, .039), colour, rng, bud)


garden_finishes()
