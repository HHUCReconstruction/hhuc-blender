"""The two surveyed ponds use the same floating habit, with independent water levels."""


def garden_water(pond, label):
    p = mat(label,"18251c",.059)
    p.inputs["IOR"].default_value = 1.333
    tc = node("TexCoord",-1520,30).outputs["Object"]
    vec = node("VectorMath",-1260,-56)
    vec.operation = "MULTIPLY"
    vec.inputs[1].default_value = (1.16,3.36,1)
    link(tc,vec.inputs[0])
    wind = noise(vec.outputs[0],1.96,-990,-155,2)
    calm = noise(tc,.32,-1040,190,3)
    link(ramp(calm,"0e1814","283026",-610,271,.23,.82),p.inputs[0])
    # The diffuse lobe represents submerged silt. All reflections are from the scene.
    crests = bump(p,wind,.0058,.44)
    bump(p,noise(tc,21,-900,-425,2),.00071,.25,crests)
    pond.data.materials[0] = M[label]
    pond["水面折射率"] = 1.333


def garden_aquatics():
    colors = []
    for i,(a,b) in enumerate([("254530","6c8948"),("344e28","8b9b50"),("536534","aeb961"),
                              ("394a31","7d9360"),("624834","967845")]):
        name = f"西园 · 浮叶 {i+1}"
        colors.append(name)
        if name in M:
            continue
        p = grain(name,a,b,.416,13,.000127)
        p.inputs["Coat Weight"].default_value = .094
        p.inputs["Coat Roughness"].default_value = .31
        M[name]["薄片"] = "pad"
        tc = node("TexCoord",-1440,-310).outputs["UV"]
        sep = node("SeparateXYZ",-1170,-530)
        link(tc,sep.inputs[0])
        # U spans 16 radial veins. V measures the distance from the petiole.
        rib = node("Math",-843,-606)
        rib.operation = "PINGPONG"
        rib.inputs[1].default_value = .03125
        link(sep.outputs[0],rib.inputs[0])
        vein = ramp(rib.outputs[0],"fffed7","bcc9a5",-620,-501,0,.0027)
        col = mult(p.inputs[0].links[0].from_socket,vein,.69)
        link(col,p.inputs[0])
        bump(p,rib.outputs[0],.00078,.13,p.inputs["Normal"].links[0].from_socket)
    return colors


def garden_lily(x,y,z,size,rng):
    """Three whorls of lanceolate tepals and an upright ring of stamens."""
    r = rng.uniform
    n = Vector((r(-.16,.16),r(-.16,.16),1)).normalized()
    c = Vector((x,y,z))+n*r(.031,.066)
    rod((x,y,z-.02),c,.004,"西园 · 浮叶 1",6)
    for layer,count in enumerate((10,9,7)):
        for j in range(count):
            a = tau*j/count+layer*.91+r(-.07,.07)
            side = n.cross(Vector((cos(a),sin(a),0))).normalized()
            axis = side.cross(n)
            length = size*r(.93,1.12)
            pts,uv = [],[]
            for t,w in ((0,.045),(.29,.183),(.59,.192),(.83,.098),(1,.005)):
                mid = c+length*(axis*(1-.245*layer)*t+n*(.37+.25*layer)*t**1.38)
                for sign in (-1,0,1):
                    pts.append(mid+length*w*(side*sign+n*abs(sign)*.26))
                    uv.append((sign*.5+.5,t))
            garden_patch(pts,[(k,k+3,k+4,k+1) for k in range(12) if k%3<2],uv,"蔷薇 · 乳白")
    for j in range(24):
        a = j*2.39996
        tip = c+size*(n*r(.27,.47)+Vector((cos(a),sin(a),0))*(.035+.15*sqrt(j/24)))
        rod(c,tip,.00123,"蔷薇 · 花药",5,.00183)


def garden_islands(pond,level,rng,candidates,ref,label):
    xf = inv @ pond.matrix_world
    mesh = pond.data
    rim = max(mesh.polygons,key=lambda f: f.normal.z*len(f.vertices))
    shore = np.array([xf@mesh.vertices[i].co for i in rim.vertices])[:,:2]
    ax,ay = shore.T
    bx,by = np.roll(shore,1,axis=0).T
    def wet(x,y):
        return np.count_nonzero(((ay>y)!=(by>y)) & (x<ax+(y-ay)*(bx-ax)/(by-ay+1e-12)))%2
    r = rng.uniform
    leaves = garden_aquatics()
    grid = {}
    count = flowers = 0
    for x,y in candidates:
        radius = r(.079,.153)
        if not wet(x,y) or ((ax-x)**2+(ay-y)**2).min()<.069:
            continue
        if abs(x+124.322)<1 and abs(y-9.83)<3.45 or abs(x-263.54)<.98 and abs(y-87.69)<4.62:
            continue
        gx,gy = int(x//.32),int(y//.32)
        if any((x-a)**2+(y-b)**2<(.881*(radius+rad))**2 for i in range(gx-1,gx+2)
               for j in range(gy-1,gy+2) for a,b,rad in grid.get((i,j),())):
            continue
        grid.setdefault((gx,gy),[]).append((x,y,radius))
        yaw = r(0,tau)
        slit = r(.044,.191)
        curl = r(.001,.0067)
        z = level+r(.0002,.0013)
        pts,uv,polys = [],[],[]
        for k in range(65):
            u = k/64
            a = yaw+slit+u*(tau-2*slit)
            w = radius*(1-.081*cos(a-yaw)+.012*sin(14*a+y)+.027*sin(5*a+y)+.023*sin(9*a+x))
            for j,t in enumerate((.002,.35,.794,1.)):
                h = .00105*t+curl*t**5*(.54+.6*sin(3*a+x)+.52*cos(5*a-y)+.27*sin(9*a+x))
                h += .00066*t*(k%4==0)+.0035*abs(2*u-1)**14*t
                pts.append(Vector((x+w*t*cos(a),y+w*t*.942*sin(a),max(level+.00014,z+h))))
                uv.append((u,t))
                if k and j:
                    q = 4*k+j
                    polys.append((q-5,q-4,q,q-1))
        tone = rng.choices(leaves,(34,32,11,21,2))[0]
        garden_patch(pts,polys,uv,tone)
        if rng.random()<.023:
            garden_lily(x+radius*.59*cos(yaw),y+radius*.59*sin(yaw),level,r(.052,.08),rng)
            flowers+=1
        count+=1
    ob = garden_batch(label,ref)
    ob["浮叶"],ob["睡莲花"] = count,flowers
    print("ISLANDS",label,count,flowers,flush=True)
    return wet
