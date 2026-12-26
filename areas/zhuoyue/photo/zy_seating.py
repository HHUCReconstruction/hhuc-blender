"""Four individual upholstered letters facing the upper south rail."""
group("248 | 卓越楼 · 首层展览与字母坐凳")


def zy_outline(path):
    """Round sharp junctions before forming the successive upholstery sections."""
    result=[]
    for i,point in enumerate(path):
        p=Vector(point)
        a=(Vector(path[i-1])-p).normalized()
        b=(Vector(path[(i+1)%len(path)])-p).normalized()
        angle=a.angle(b)
        # Keep the continuous outside and inside curves of the U and C.
        if angle>radians(146):
            result.append(p)
            continue
        r=.112 if a.x*b.y-a.y*b.x<0 else .074
        centre=p+(a+b).normalized()*(r/sin(angle*.5))
        first=p+a*(r/tan(angle*.5))-centre
        last=p+b*(r/tan(angle*.5))-centre
        turn=atan2(first.x*last.y-first.y*last.x,first.dot(last))
        for j in range(11):
            t=turn*j/10
            result.append(centre+Vector((first.x*cos(t)-first.y*sin(t),
                                        first.y*cos(t)+first.x*sin(t))))
    ring=[]
    for p,q in zip(result,result[1:]+result[:1]):
        count=max(1,ceil((q-p).length/.051))
        ring.extend(p.lerp(q,j/count) for j in range(count))
    return ring


def zy_upholster(path,seed):
    # From the inset foot to the crown, in metres. The shallow trough and
    # narrow welt follow the entire edge, including the insides of the letters.
    section=[(.001,.058),(.014,.056),(.020,.045),(.024,.034),(.031,.022),
             (.044,.012),(.061,.005),(.084,.001),(.165,-.003),(.258,-.004),
             (.319,-.002),(.347,.001),(.357,.004),(.361,.007),(.363,.007),
             (.365,.003),(.368,.0015),(.371,.002),(.374,.004),(.376,.0065),
             (.381,.006),(.390,.009),(.401,.015),(.412,.025),(.420,.038),
             (.426,.054),(.430,.072),(.432,.084)]
    ring=zy_outline(path)
    normals=[]
    length=[0.]
    for j,p in enumerate(ring):
        u=(p-ring[j-1]).normalized()
        v=(ring[(j+1)%len(ring)]-p).normalized()
        normals.append(Vector((-u.y-v.y,u.x+v.x))/(1+u.dot(v)))
        length.append(length[-1]+(ring[(j+1)%len(ring)]-p).length)
    n=len(ring)
    start=len(verts)
    # A local UV island per panel keeps the grain upright on the skirt and
    # uninterrupted across the seat. The small ease at the seam varies by piece.
    for k,(z,offset) in enumerate(section):
        for j,(p,normal) in enumerate(zip(ring,normals)):
            t=tau*length[j]/length[-1]
            ease=.0013*sin(7*t+seed)+.00065*sin(21*t+seed*.76)
            xy=p+normal*(offset+ease*sin(z*pi/.432))
            height=z+ease*max(0.,1-abs(z-.367)/.065)
            verts.append(tuple(T@Vector((xy.x,xy.y,height))))
        if not k:
            continue
        a=start+(k-1)*n
        for j in range(n):
            l=(j+1)%n
            f=(a+j,a+l,a+n+l,a+n+j)
            faces.append(f)
            ids.append(zy_cobalt)
            if z>.376:
                for row,col in ((k-1,j),(k-1,l),(k,l),(k,j)):
                    pt=ring[col]+section[row][1]*normals[col]
                    uvs.append((pt.x+seed,pt.y))
            else:
                for row,col in ((k-1,j),(k-1,j+1),(k,j+1),(k,j)):
                    uvs.append((length[col],section[row][0]+seed))
    for k in (0,len(section)-1):
        indices=list(range(n))
        if not k:
            indices.reverse()
        faces.append(tuple(start+k*n+j for j in indices))
        ids.append(zy_cobalt)
        for j in indices:
            pt=ring[j]+section[k][1]*normals[j]
            uvs.append((pt.x+seed,pt.y))


def zy_seats():
    global T
    origin=ZY@pose(0,ZY0,ZY_FLOORS[0],pi)
    h=[(-.594,-.797),(-.206,-.797),(-.158,-.199),(.158,-.199),(.206,-.797),(.594,-.797),
       (.502,0),(.594,.797),(.206,.797),(.158,.199),(-.158,.199),(-.206,.797),(-.594,.797),(-.502,0)]
    u=[(-.674,.765),(-.674,-.135)]
    u+=[(.674*cos(t),-.135+.652*sin(t)) for t in np.linspace(pi,2*pi,53)[1:]]
    u+=[(.674,.765),(.269,.765),(.269,-.132)]
    u+=[(.269*cos(t),-.132+.267*sin(t)) for t in np.linspace(0,-pi,31)[1:]]
    u+=[(-.269,.765)]
    for dx,shape,angle in ((-2.577,h,0),(-.948,h,0),(.885,u,0),(2.64,u,-pi/2)):
        T=origin@pose(dx,0,0,angle)
        zy_upholster(shape,dx)
    T=ZY
    obj=zy_batch("HHUC · 蓝色软包字母座凳",0,"字形据毕业合照，坐高与软包收边推定。字间留空。")
    for f in obj.data.polygons:
        f.use_smooth=len(f.vertices)==4
    obj["座面高"]=.432
    obj["座凳数量"]=4


zy_seats()
