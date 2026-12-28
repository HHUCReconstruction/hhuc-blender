"""全景 43–45。青砖路沿两侧卵石带错半砖，不改变原有坡度和路口。"""
component("survey_detail")
from random import Random


def west_walk(name, ref):
    global T, collection
    ob = s.objects[name]
    collection = ob.users_collection[0]
    T = Matrix.Identity(4)
    mesh = ob.data
    lanes = {}
    row = 0
    for face in mesh.polygons:
        m = mesh.materials[face.material_index].name
        pts = [ob.matrix_world @ mesh.vertices[i].co for i in face.vertices]
        if "青灰地砖" not in m:
            build(pts,[tuple(range(len(pts)))],m)
            if m=="水园 · 风化石缝":row=0
            continue
        row += 1
        if row%2:
            build(pts,[(0,1,2,3)],m)
            continue
        a,b,c,d0 = pts
        mid = (a.lerp(b,.493),d0.lerp(c,.493))
        if row in lanes and (lanes[row][2]-a).length<.035:
            start,end,_,prev = lanes[row]
            build([start,*mid,end],[(0,1,2,3)],prev)
        else:
            if row in lanes:
                start,end,q,prev = lanes[row]
                build([start,q,q+end-start,end],[(0,1,2,3)],prev)
            build([a,*mid,d0],[(0,1,2,3)],m)
        lanes[row]=(a.lerp(b,.507),d0.lerp(c,.507),b,m)
    for start,end,q,m in lanes.values():
        build([start,q,q+end-start,end],[(0,1,2,3)],m)
    survey_batch(name,ref,replace=True)
    T = W


def west_carving(mesh,part):
    # Smooth only the cut marks. The four limbs, dovetail collar and bridged
    # fingers are already fused, so an isotropic remesh would lose the gaps.
    edges = np.empty((len(mesh.edges),2),'i')
    mesh.edges.foreach_get("vertices",edges.ravel())
    a,b = np.hstack((edges,edges[:,::-1])).reshape(-1,2).T
    pts = np.empty((len(mesh.vertices),3),'f')
    mesh.vertices.foreach_get("co",pts.ravel())
    count = np.maximum(1,np.bincount(a,minlength=len(pts)))
    base = "石座" in part
    bird = "长羽" in part
    for _ in range(13 if base else 3 if bird else 5):
        for j in range(3):
            avg = np.bincount(a,weights=pts[b,j],minlength=len(pts))/count
            pts[:,j] += .43*(avg-pts[:,j])
    if not base and not bird:
        # Portrait measurements in the same rectified elevation as P15.
        x,y,z = pts.T
        for cx,cz,cy,angle,older in [(201,105,-6,-.234,False),(291,124,-7,-.532,True)]:
            dx,dy = x/.0051+247-cx,y/.0051-cy
            dz = 584-(z-.119)/.0051-cz
            side = dx*cos(angle)+dy*sin(angle)
            dep = dy*cos(angle)-dx*sin(angle)
            region = (abs(side)<26)&(abs(dz)<32)&(dep<-8)
            u = side[region]
            t = dz[region]
            q = np.abs(u)
            def g(x,z,w,h):
                return np.exp(-.5*((x/w)**2+(z/h)**2))
            # Shallow upper lids, arched brows, cheek pads and a small mouth crease.
            # Re-establish the plane of the cheek before cutting the lids.
            # A projection through the entire head would affect the back of the hair.
            dome = 24.1-.021*q*q-.008*(t-2)**2
            lid = .049*(q-9)**2
            eyes = (1.24*g(q-9,t+3.4,5.86,2.36)-1.35*g(q-9,t-.13,5.56,2.32)
                    +1.36*g(q-9,t-.39,3.86,1.51)+.42*g(q-9,t+.51-lid,4.46,.78)
                    -.63*g(q-9,t+.99-lid,4.7,.56)-.54*g(q-9,t-.39-lid*.18,4.31,.47))
            nose = (3.71*g(u,t-3.03,2.63,6.7)+4.23*g(u,t-8.36,2.5,2.43)
                    +1.87*g(q-3.23,t-9.05,1.59,1.43)-.89*g(q-2.72,t-10.26,1.06,.74))
            lip = t+.019*u*u
            lower = (2.54*g(u,lip-15.64,7.61,3.34)+.93*g(u,lip-17.6,5.7,1.09)
                     -1.14*g(u,lip-16.24,6.67,.65)-.64*g(u,t-19.66,6.5,1.36)
                     +3.76*g(u,t-23,7.4,3.83)+1.44*g(q-11,t-7,5.8,4.21))
            if older:
                lower -= 1.06*g(q-5.7-.52*(t-10),t-14,1.34,4.44)
                eyes -= .5*g(q-9,t-3.7,4.87,.98)
            feather = np.clip((19.95-q)/5,0,1)*np.clip((t+13)/5,0,1)*np.clip((29-t)/5,0,1)
            d = (dome+eyes+nose+lower+dep[region])*feather*np.clip((-dep[region]-8)/6,0,1)
            x[region] += .0051*sin(angle)*d
            y[region] -= .0051*cos(angle)*d
        # Soften the comb-like channels on the crown and the raised shirt collar.
        smooth = np.zeros(len(pts),'f')
        for cx,cz in [(201,105),(291,124)]:
            u = (x/.0051+247-cx)/27
            v = (584-(z-.119)/.0051-cz)
            smooth = np.maximum(smooth,np.clip((-v-8)*.13,0,1)*np.clip(3.5-2.5*u*u,0,1))
        for _ in range(16):
            for j in range(3):
                avg = np.bincount(a,weights=pts[b,j],minlength=len(pts))/count
                pts[:,j] += .48*smooth*(avg-pts[:,j])
        # Low ridges at the elbow, waistband and knees, tapered out towards the seams.
        px = x/.0051+247
        py = 584-(z-.119)/.0051
        for cx,cy,w,m,amp in [(169,193,16,.47,.004),(178,248,24,.26,.006),(201,262,19,-.23,.004),
                               (287,231,25,-.19,.004),(296,255,28,-.13,.005),(337,226,17,.35,.005),
                               (306,386,19,-.29,.004),(161,402,18,.22,.004),(193,484,12,-.34,.004)]:
            t = py-cy-m*(px-cx)
            y -= .42*amp*np.exp(-((px-cx)/w)**2)*np.clip(-y/.055,0,1)*(
                np.exp(-(t/3.3)**2)-.77*np.exp(-((t-5)/3.1)**2))
    mesh.vertices.foreach_set("co",pts.ravel())
    mesh.update()




def west_lawn():
    global T, collection
    ref = "全景 43、44、45、柏的航拍 DJI_0156 · 蓝顶双通风帽、邻屋瓦顶。树下遮挡的门窗与尺寸推定"
    for n in ("西园 · 随坡青砖路 05","西园 · 南坡岔路与草坪弯道"):
        west_walk(n, ref)
    cream, plinth = "师生 · 米白细粒石","师生 · 凿毛灰麻"
    grain(cream,"b1afa4","e5e0cf",.75,10,.00044)
    grain(plinth,"706f68","a49e90",.8,15,.0016)
    for n in ("西园 · 搀扶的师生与臂弯外套","师生 · 展翅长羽与扇尾","师生 · 镜框、镜腿与手杖","师生 · 凿毛整石座"):
        s.objects[n].data.materials[0] = M[plinth if "石座" in n else cream]
        if "镜框" not in n:
            west_carving(s.objects[n].data,n)
    tag = "师泽亭 · 两段台阶、六根朱柱和四围石凳"
    T = W @ pose(-126.2,37.05,.247,1.065)
    collection = s.objects[tag].users_collection[0]
    survey_remove(tag,T,lambda m,x,y,z,w,d,h: y< -3.844 and z<.74)
    rng = Random(445)
    for j in range(3):
        w = 2.55-.188*j
        def edge(t,k):
            return (t*(w-.189*k),-5.231+.461*(j+k)+.346*t*t*(1-(j+k)/3))
        for i in range(18):
            a,b = -1+(i+.005)/9,-1+(i+.995)/9
            pts = [edge(a,0),edge(b,0),edge(b,1),edge(a,1)]
            z = .301+j*.153
            poly(pts,.058,z-.098,"水园 · 风化石缝")
            poly(pts,z-.04,.04,"林间 · 青灰地砖 "+str(rng.randrange(5)))
            poly([edge(a,0),edge(b,0),edge(b,.045),edge(a,.045)],z-.146,.121,plinth)
    survey_batch("师泽亭 · 三层放射青砖弧阶",ref,.002,floor_space=T)
    collection = s.objects["西园 · 水边靠背石凳与庭院灯"].users_collection[0]
    wall, trim, sky, red, glass = ["西园小屋 · "+n for n in ("灰白墙","压型折边","蓝色彩钢","褐红瓦","窗玻璃")]
    grain(wall,"a7a698","d5d3c9",.83,3.4,.001)
    mat(trim,"959a98",.43,.57)
    mat(sky,"5498bf",.49,.31)
    grain(red,"663c36","995f4f",.72,8,.001)
    p = mat(glass,"536662",.22,.14)
    p.inputs["Coat Weight"].default_value=.43
    for j,(x,y,width,depth,base) in enumerate([(-98.39,3.24,5.93,4.18,.325),(-104.07,4.15,5.04,4.46,.391)]):
        T = W @ pose(x,y,base,-.036)
        box(0,0,-.43,width+.123,depth+.117,.478,plinth)
        box(0,0,.048,width,depth-.26,2.746,wall)
        for side in (-1,1):
            box(0,side*(depth/2-.092),.037,width,.163,.49,plinth)
            box(0,side*(depth/2-.092),2.248,width,.163,.534,wall)
            for k in range(3):
                box((k-1)*width*.427,side*(depth/2-.092),.503,width*(.146 if k!=1 else .202),.163,1.749,wall)
            for k in (-1,1):
                a = k*width*.228
                w = width*.254
                b = side*(depth/2-.12)
                box(a,b,.526,w,.014,1.72,glass)
                for off in (-.5,0,.5):box(a+off*w,b,.514,.045,.058,1.746,trim)
                for z in (.52,1.808,2.217):box(a,b,z,w,.059,.043,trim)
                box(a,b,.5,w+.145,.368,.066,plinth)
        box(-width/2-.021,0,.049,.042,1.088,2.173,trim)
        box(-width/2-.053,0,.069,.023,.996,2.087,red if j else sky)
        box(0,0,2.784,width+.438,depth+.432,.112,trim)
        a,b = width/2+.21,depth/2+.21
        m = red if j else sky
        for side in (-1,1):
            q = a if j else a-b*.75
            def roof_point(xx,v):
                return (xx,side*b*(1-v),2.896+v*.682)
            build([roof_point(-a,0),roof_point(a,0),roof_point(q,1),roof_point(-q,1)],[(0,1,2,3) if side<0 else (3,2,1,0)],m)
            if not j:
                build([(side*a,-b,2.896),(side*a,b,2.896),(side*q,0,3.578)],[(0,1,2) if side>0 else (2,1,0)],sky)
            for xx in np.arange(-a+.03,a,.155 if j else .203):
                rod(roof_point(xx,0),roof_point(xx,1 if j else min(1,(a-abs(xx))/(a-q))),.023 if j else .016,m,7)
            if not j:
                xx = side*.795
                box(xx,0,3.404,.479,.483,.481,trim)
                for k in range(5):box(xx,0,3.58+k*.065,.552,.552,.032,sky)
            else:
                build([(side*a,-b,2.896),(side*a,b,2.896),(side*a,0,3.578)],[(0,1,2)],wall)
        rod((-q,0,3.578),(q,0,3.578),.064,m,10)
    survey_batch("西园 · 草坪南侧蓝顶小屋与邻屋",ref,.002)
    T = W
    for x,y in [(-110.46,5.77),(-100.79,24.78)]:
        cyl(x,y,.031,.062,3.82,"白漆",14)
        rod((x,y,3.839),(x+.467,y,4.18),.041,"白漆",12)
        box(x+.642,y,4.119,.451,.219,.072,"白漆")
        box(x+.642,y,4.088,.398,.18,.036,"灯阵 · 奶黄玻璃")
    survey_batch("西园 · 岔路口白色折臂灯",ref,.004)


west_lawn()
