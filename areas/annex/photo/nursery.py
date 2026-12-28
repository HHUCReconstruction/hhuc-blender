"""Inner yard seen from the east, looking west into the grey tile gateway."""
from pathlib import Path
component("survey_detail")
component("garden_shrubs")


def nursery():
    global T,collection
    ref = "花圃院门补照。右手白尖桩、叠盆、龙纹大缸与盆栽红花树；树种、数量、尺度和被挡的龙纹推定。"
    collection = s.objects["南沿矮房 · 西小院转角"].users_collection[0]
    T = W
    chalk,ash,clay,ochre,soil = ("花圃 · "+n for n in ("旧白漆","灰陶口","紫砂釉","模印赭金","盆土"))
    for key,lo,hi,rough in [(chalk,"abaea4","e1e2d7",.53),(ash,"24201c","534538",.78),
            (clay,"402821","794730",.46),(ochre,"925925","c6984b",.56),(soil,"231c11","564531",.91)]:
        p = grain(key,lo,hi,rough,15,.00047)
        M[key]["中间色"] = [(a+b)*.5 for a,b in zip(rgb(lo)[:3],rgb(hi)[:3])]
        M[key]["园林表面"] = "brick" if key!=chalk else "wood"
    # The iron overhead trellis is outside. The lower fence inside the gate
    # uses painted square staves; leave the west and east runs unchanged.
    survey_remove("南花廊 · 开口铁格与外挑藤架",W,
                  lambda m,x,y,z,w,d,h: -109.04<x<-99 and z<2.01)
    for j in (5,6):
        ob = s.objects[f"南花廊 · 粉白蔷薇 {j:02}"]
        xf = inv @ ob.matrix_world
        local = xf.inverted()
        pts = np.empty((len(ob.data.vertices),3),'f')
        ob.data.vertices.foreach_get("co",pts.ravel())
        coords = pts@np.asarray(xf.to_3x3()).T+np.asarray(xf.translation)
        # Retain a high run of foliage on the street side, with worn-through
        # gaps revealing the white pickets on the inner side of the lane.
        x = coords[:,0]
        coords[:,1] = -51.327+.46*(coords[:,1]+51.86)
        coords[:,2] *= .48+.103*np.cos(1.47*x)+.093*np.sin(2.13*x)
        ob.data.vertices.foreach_set("co",np.ascontiguousarray(coords@np.asarray(local.to_3x3()).T+np.asarray(local.translation),'f').ravel())
        ob.data.update()
    for z in (.304,1.01):
        box(-104.056,-51.905,z,9.97,.042,.063,chalk)
    for i in range(56):
        x = -109.026+i*.181
        y = -51.856
        box(x,y,.051,.064,.061,1.169,chalk)
        build([(x+a,y+b,1.22) for a,b in ((-.034,-.034),(.034,-.034),(.034,.034),(-.034,.034))]+
              [(x,y,1.292)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],chalk)
        for z in (.334,1.044):rod((x,-51.925,z),(x,-51.932,z),.0053,ash,8)
    # Cut the opening out of the original wall return and build the pierced breeze blocks.
    survey_remove("南沿矮房 · 西小院转角",W,
                  lambda m,x,y,z,w,d,h: abs(x+109.23)<.01 and -52.55<y<-51.69 and h>2.39)
    white = "园林 · 花廊 · 旧白灰"
    slab = "园林 · 花廊 · 院内方板"
    for z,h in ((-.021,1.481),(1.904,.557)):
        box(-109.23,-52.1155,z,.26,.851,h,white)
    for y in (-52.503,-51.718):
        box(-109.23,y,1.46,.26,.064,.444,white)
    for i in range(3):
        y = -52.351+.239*i
        for z in (1.469,1.663,1.862):box(-109.209,y,z,.202,.239,.038,white)
        for z in (1.5,1.695):
            for k in (-1,1):box(-109.21,y+.103*k,z,.195,.033,.176,white)
            box(-109.219,y,z+.059,.18,.117,.046,white)
    for y in (-52.415,-51.856):box(-108.845,y,.079,.33,.079,.32,slab)
    box(-108.845,-52.131,.391,.383,.875,.074,slab)
    # Bell garden light next to the tiled eaves.
    cyl(-108.36,-51.68,.053,.034,1.936,chalk)
    rod((-108.36,-51.68,1.989),(-108.36,-51.68,2.235),.065,"灯阵 · 奶黄玻璃",24,.164)
    rod((-108.36,-51.68,2.235),(-108.36,-51.68,2.302),.186,ash,24,.037)
    for j in range(4):
        a = j*pi/2
        rod((-108.36+.067*cos(a),-51.68+.067*sin(a),1.989),
            (-108.36+.164*cos(a),-51.68+.164*sin(a),2.241),.006,ash,6)
    survey_batch("南花廊 · 白尖桩与院门花窗",ref,.0017)

    def vessel(radius,h,paint):
        profile = ((.004,.012),(.71,.012),(.72,.066),(.7,.089),(.865,.372),
                   (.95,.853),(1,.883),(1.015,.963),(.98,1),(.914,1),(.893,.93),
                   (.83,.54),(.65,.144),(.004,.144))
        n = 144 if paint==clay else 48
        points = [(radius*w*cos(j*tau/n),radius*w*sin(j*tau/n),h*z) for w,z in profile for j in range(n)]
        build(points,[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j)
                      for k in range(len(profile)-1) for j in range(n)],paint)
    for col in range(3):
        for row in range(4-col):
            for j in range(3):
                T = W @ pose(-108.04+.267*row+.131*col+.019*j,-52.138-.071*j,.218+.228*col,-1.308)
                T = T @ Matrix.Rotation(pi/2,4,"Y")
                vessel(.132,.181,ash)
    px,py = -106.141,-52.274
    T = W @ pose(px,py,.069,.33)
    vessel(.405,.392,clay)
    cyl(0,0,.314,.353,.037,soil,64)
    rng = Random(9747)
    for i in range(115):
        a = rng.uniform(0,tau)
        start = Vector((cos(a),sin(a),0))*rng.uniform(.125,.333)+Vector((0,0,.35))
        rod(start,start+Vector((rng.uniform(-.027,.028),rng.uniform(-.022,.027),
                               rng.uniform(.031,.119))),.0019,"蔷薇 · 老枝",4,.00053)
    # Sample the generated relief over the same two tapered courses as
    # the vessel. The outer border sinks into the clay, with no flat card.
    with np.load(Path(__file__).parent/"long.npz",allow_pickle=False) as data:
        signal = data["rise"].astype(float)/255
    rows,cols = signal.shape
    z = np.linspace(.084,.32,rows)[:,None]
    theta = np.linspace(-.985,.985,cols)[None,:]
    skin = np.interp(z/.392,[.089,.372,.853],[.70,.865,.95])*.405
    relief = skin-.00059 + .0086*signal**.82
    points = np.stack([relief*np.sin(theta),-relief*np.cos(theta),np.broadcast_to(z,signal.shape)],axis=-1)
    peak = np.maximum(signal[1:],signal[:-1])
    rr,cc = np.nonzero(np.maximum(peak[:,:-1],peak[:,1:])>.061)
    ix = (rr*cols+cc)[:,None]+np.array([0,1,cols+1,cols])
    used,faceset = np.unique(ix.flatten(),return_inverse=True)
    for j in range(3):
        T = W @ pose(px,py,.069,1.137+j*tau/3)
        build(points.reshape(-1,3)[used],faceset.reshape(-1,4).tolist(),ochre)
    ob = survey_batch("南花廊 · 叠放陶盆与盘龙花缸",ref)
    for f in ob.data.polygons:f.use_smooth = len(f.vertices)==4
    ob["龙纹浮雕面数"] = len(ix)*3
    T = W
    # Narrow weedy strip between the three-row flags and the white fence.
    rng = Random(31054)
    for i in range(672):
        x,y = rng.uniform(-108.7,-100.12),rng.uniform(-52.512,-51.944)
        if (x-px)**2+(y-py)**2<.096 or x<-106.57 and y> -52.37:continue
        at = Vector((x,y,.066))
        for _ in range(rng.randint(5,13)):
            a = rng.uniform(0,tau)
            length = rng.uniform(.038,.17)
            u = Vector((cos(a),sin(a),rng.uniform(.18,1.15)))*length
            garden_leaf(at,u,rng.uniform(.003,.017),rng.choice(("蔷薇 · 中叶","蔷薇 · 阴叶","蔷薇 · 向阳叶")),rng.uniform(.13,.39))
    spring_plant((px,py,.407),1.82,1.105,824,True)
    garden_batch("南花廊 · 缸栽红花山茶",ref)
    T = W


nursery()
