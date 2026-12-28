"""Spring planting. Leaf rosettes and corollas are attached to individual twigs."""
component("garden_flora")


def spring_plant(origin, height, spread, seed, camellia=False):
    rng = Random(seed)
    r = rng.uniform
    root = Vector(origin)
    up = Vector((0,0,1))
    bark = "蔷薇 · 老枝"
    tones = ("春植 · 叶背","春植 · 老叶","春植 · 新叶")
    pink = ("春植 · 深玫红","春植 · 洋红","春植 · 绯红")
    for i,(key,lo,hi) in enumerate(zip(tones+pink,("24321d","172719","4e6628","791236","a01752","8b1020"),
                                       ("586d32","394e28","91aa50","dd3279","f571ab","eb304b"))):
        if key in M:continue
        p = grain(key,lo,hi,.354 if i<3 else .59,42,.000075)
        p.inputs["Coat Weight"].default_value = .154 if i<3 else .022
        M[key]["薄片"] = "leaf" if i<3 else "petal"
        t = node("TexCoord",-1250,-670)
        uv = node("SeparateXYZ",-976,-539)
        link(t.outputs["UV"],uv.inputs[0])
        v = ramp(uv.outputs[1],"8b7646" if i<3 else "760b2e","ffffff",-670,-434,.09,.78)
        tint = mult(p.inputs[0].links[0].from_socket,v,.59)
        link(tint,p.inputs[0])
        back = node("BsdfTranslucent",88,-430)
        link(tint,back.inputs[0])
        mix = node("MixShader",423,89)
        mix.inputs[0].default_value = .16 if i<3 else .24
        link(p.outputs[0],mix.inputs[1])
        link(back.outputs[0],mix.inputs[2])
        link(mix.outputs[0],next(o for o in N if o.type=="OUTPUT_MATERIAL").inputs[0])

    def flower(c,n):
        n = n.normalized()
        if camellia:
            garden_blossom(c,n,r(.042,.068),rng.choice((pink[0],pink[2],pink[2])),rng,rng.random()<.17)
            return
        u = n.orthogonal().normalized()
        v = n.cross(u)
        angle = r(0,tau)
        R = r(.023,.038)
        tone = rng.choice((pink[0],pink[1],pink[0]))
        for j in range(5):
            a = angle+j*tau/5
            axis = u*cos(a)+v*sin(a)
            side = n.cross(axis)
            pts,uv,quads = [],[],[]
            for h,w,lift in ((.055,.045,.0),(.195,.161,.57),(.564,.42,.944),(.857,.487,1.008),(1,.105,.96)):
                for k in (-1,0,1):
                    pts.append(c+R*(axis*h+side*(k*w)+n*(lift+k*k*.088+.05*sin(a*4))))
                    uv.append((k*.5+.5,h))
                    i = len(pts)-1
                    if i>=4 and k!=-1:quads.append((i-4,i-1,i,i-3))
            garden_patch(pts,quads,uv,tone)
        for i in range(6):
            a = 2.4*i
            tip = c+R*(n*r(1.17,1.43)+(u*cos(a)+v*sin(a))*.316)
            rod(c,tip,.00053,"蔷薇 · 初粉",4,.00044)
            rod(tip,tip+n*.002,.00081,"蔷薇 · 花药",5)
    fork = root+up*height*(.32 if camellia else .125)
    if camellia:
        # A tapered, slightly leaning leader carries the main limbs at
        # different heights. Side shoots share the older wood below them.
        knots = [root,root+Vector((-.028,.006,.183)),root+Vector((.018,.009,.374)),
                 fork+Vector((.023,.041,-.058)),fork+Vector((-.054,.032,.173)),
                 fork+Vector((-.095,.048,.45)),fork+Vector((-.156,.034,.834))]
        for i,(a,b) in enumerate(zip(knots,knots[1:])):
            rod(a,b,.048-.0063*i,bark,11,.042-.0063*i)
        forks = []
        for j in range(7):
            angle = j*2.3999
            axis = Vector((cos(angle),sin(angle),0))
            start = knots[2+j%4]
            elbow = start+axis*r(.12,.29)+up*r(.14,.31)
            end = elbow+axis*r(.165,.277)+up*r(.105,.24)+Vector((r(-.1,.1),r(-.08,.08),0))
            rod(start,elbow,.024,bark,9,.017)
            rod(elbow,end,.017,bark,8,.011)
            forks.append((elbow,end,angle))
        fork = knots[4]
    else:
        rod(root,fork,.038*height,bark,11,.022*height)
    for j in range(32 if camellia else 15):
        a = j*2.3999+r(-.24,.24)
        h = r(.49,1.01)
        radius = spread*sqrt(max(.08,1-((h-.59)/.49)**2))*r(.61,1.08)
        if camellia:
            elbow,end,angle = forks[j%len(forks)]
            a = angle+r(-.694,.694)
            fork = elbow.lerp(end,r(.22,1.))
            h = max(h,(fork.z-root.z)/height+.061)
            radius = max(radius,.52)
        tip = root+up*h*height+Vector((cos(a),sin(a),0))*radius
        mid = fork.lerp(tip,.45)+Vector((r(-.075,.075),r(-.075,.075),r(.025,.146))) if camellia else fork.lerp(tip,.54)
        girth = .009 if camellia else .013*height
        rod(fork,mid,girth,bark,7,girth*.61)
        rod(mid,tip,girth*.61,bark,7,girth*.253)
        for k in range(18 if camellia else 12):
            b = a+r(-1.94,1.94)
            extent = spread*r(.115,.39)
            start = mid.lerp(tip,r(.25,1))
            axis = Vector((cos(b),sin(b),r(-.45,1.1))).normalized()
            end = start+axis*extent
            rod(start,end,.0028,bark,5,.0013)
            for i in range(10 if camellia else 8):
                theta = i*2.4+b
                vec = Vector((cos(theta),sin(theta),r(-.85,.92)))+axis*.59
                garden_leaf(start.lerp(end,.13+i*.087),vec.normalized()*r(.065,.122)*(1 if camellia else .77),
                           r(.019,.034) if camellia else r(.012,.022),rng.choices(tones,(3,6,1))[0],r(.032,.165))
            if rng.random() < (.345 if camellia else .42):
                for l in range(1 if camellia else rng.randint(2,4)):
                    n = (axis+Vector((r(-1,1),r(-1,1),r(.05,1.15)))).normalized()
                    base = end+n*.022
                    rod(end,base,.0015,"蔷薇 · 新梢",4)
                    flower(base,n)
