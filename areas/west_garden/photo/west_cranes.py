"""DJI_0159 and 0164. The two ornaments share a water line, not a silhouette."""
component("survey_detail")


def west_cranes():
    global T, collection
    collection = s.objects["为学楼西 · 镜水双湾"].users_collection[0]
    ref = "DJI_0159 14.1、25.8 秒，0164 9.5 秒。依生图全身参考重建，背面、涂层和羽槽进深推定"
    ivory, belly, carbon, bill, pin, lid = ["池鹤 · "+v for v in
        ("象牙漆羽板","灰白旧漆","颈背墨漆","氧化铁喙","铁脚","嵌眼")]
    for key,low,high,roughness in [(ivory,"a89983","f5f1e6",.54),(belly,"8a8171","edeadd",.69),
            (carbon,"161719","4d4945",.54),(bill,"302d27","887863",.43),
            (pin,"1d1e20","60534a",.58),(lid,"100d09","29231c",.29)]:
        p = mat(key,high,roughness,.32 if key in (pin,bill) else .035)
        pos = node("NewGeometry",-1450,0).outputs["Position"]
        mass = noise(pos,8.8,-1180,0,5)
        chips = noise(pos,122,-1160,-280,3)
        patina = mult(mass,chips,.57,-876,91)
        color = ramp(patina,low,high,-640,210,.195 if key==ivory else .236,.337 if key==ivory else .391)
        link(color,p.inputs[0])
        bump(p,chips,.00068 if key==belly else .00025,.47)
        M[key]["园林表面"] = "enamel"
        M[key]["中间色"] = list(rgb(high)[:3])
        M[key]["底漆"] = list(rgb(low)[:3])

    def sweep(controls, material, rings=24, steps=6, flank=(0,1,0)):
        # Interpolate centre line AND section radii. Transport the section
        # through the bend so the neck has no separate cylinders or end caps.
        path = []
        for i in range(len(controls)-1):
            a,b,c,d = (np.array(controls[min(len(controls)-1,max(0,i+k))]) for k in (-1,0,1,2))
            for j in range(steps):
                t = j/steps
                path.append(b+.5*t*((c-a)+t*((2*a-5*b+4*c-d)+t*(-a+3*b-3*c+d))))
        path.append(controls[-1])
        points,polys = [],[]
        lateral = Vector(flank)
        for i,row in enumerate(path):
            axis = (Vector(path[min(i+1,len(path)-1)][:3])-Vector(path[max(0,i-1)][:3])).normalized()
            normal = axis.cross(lateral).normalized()
            lateral = normal.cross(axis).normalized()
            for j in range(rings):
                a = tau*j/rings
                points.append(Vector(row[:3])+lateral*(cos(a)*max(.0006,row[3]))+
                              normal*(sin(a)*max(.0005,row[4])))
                if i:
                    k = i*rings+j
                    l = i*rings+(j+1)%rings
                    polys.append((k-rings,l-rings,l,k))
        polys.extend([tuple(reversed(range(rings))),tuple(range(len(points)-rings,len(points)))])
        # Unroll the entire bent section into one strip. Projecting each
        # small quad onto a separate tangent made the paint look chequered.
        first = len(uvs)
        build(points,polys,material)
        path_xyz = np.asarray(path)[:,:3]
        distance = np.r_[0,np.cumsum(np.linalg.norm(np.diff(path_xyz,axis=0),axis=1))]
        width = tau*np.median(np.asarray(path)[:,3:5])
        strip = []
        for a,b in zip(distance,distance[1:]):
            for j in range(rings):
                left,right = width*j/rings,width*(j+1)/rings
                strip.extend(((left,a),(right,a),(right,b),(left,b)))
        uvs[first:first+len(strip)] = strip

    def feather(root,mid,end,width,depth,normal,paint=ivory):
        a,b,c = map(Vector,(root,mid,end))
        controls = [(*a,width*.48,depth*.57),(*a.lerp(b,.53),width*.89,depth),
                    (*b,width,depth),(*b.lerp(c,.68),width*.84,depth*.67),(*c,.0017,.0014)]
        sweep(controls,paint,12,4,normal)

    for feeding,(x,y,yaw) in enumerate(((-117.45,16.49,.24),(-118.47,18.94,-.29))):
        T = W @ pose(x,y,0,yaw)
        # Axes run tail to beak, dimensions in metres above the campus datum.
        if not feeding:
            sweep([(-.319,0,.883,.007,.008),(-.209,0,.904,.116,.093),(-.038,0,.923,.162,.158),
                   (.127,0,.953,.146,.143),(.252,0,.996,.091,.087),(.343,0,1.05,.036,.039)],belly,40)
            sweep([(.23,0,.994,.072,.064),(.316,0,1.066,.046,.041),(.367,0,1.184,.033,.034),
                   (.386,0,1.365,.028,.029),(.43,0,1.507,.026,.027),(.49,0,1.568,.038,.039),
                   (.54,0,1.576,.04,.036),(.568,0,1.57,.021,.025)],carbon,32,9)
            sweep([(.446,0,1.554,.015,.019),(.486,0,1.593,.039,.035),(.534,0,1.602,.043,.031),
                   (.564,0,1.584,.023,.025)],ivory)
            eye = (.522,.039,1.598)
            beak = [(.549,0,1.583,.025,.023),(.633,0,1.573,.016,.012),(.731,0,1.553,.001,.0015)]
        else:
            sweep([(-.32,0,1.098,.006,.006),(-.208,0,1.077,.092,.076),(-.08,0,1.014,.147,.14),
                   (.104,0,.944,.145,.133),(.225,0,.892,.097,.094),(.327,0,.84,.052,.047),
                   (.454,0,.763,.034,.034),(.559,0,.659,.028,.029),(.614,0,.547,.027,.029),
                   (.636,0,.458,.034,.038),(.641,0,.399,.032,.032)],belly,36,8)
            sweep([(.628,0,.491,.023,.022),(.643,0,.433,.037,.035),(.65,0,.387,.031,.031),
                   (.651,0,.362,.017,.019)],bill)
            eye = (.65,.035,.418)
            beak = [(.65,0,.381,.019,.018),(.654,0,.271,.013,.012),(.659,0,.169,.001,.001)]
        sweep(beak,bill,16)
        for sign in (-1,1):
            a,b,c = eye
            sweep([(a-.008,sign*b,c,.001,.001),(a,sign*b,c,.007,.007),
                   (a+.008,sign*b,c,.001,.001)],lid,14)
            u = sign
            # Diverging legs, cast upper shanks and small iron hocks.
            joint = -.134+.089*u
            foot = -.067+.211*u
            hip = -.049+.032*u
            sweep([(hip,.068*u,.94,.044,.062),(hip-.028,.073*u,.818,.056,.063),
                   (joint*.72,.083*u,.741,.019,.021)],belly,20)
            sweep([(joint*.72,u*.083,.771,.014,.014),(joint,.101*u,.605,.012,.012),
                   (joint,.102*u,.582,.018,.017),(joint+.004,.103*u,.562,.012,.011),
                   (foot,u*.134,.128,.009,.01),(foot,u*.134,.074,.012,.012)],pin,16,4)
            if not feeding:
                # A cambered, pressed sheet with fluted primaries and stepped tips.
                for i in range(9):
                    t = i/8
                    feather((.127-.344*t,.066*u,.987-.056*t),
                            (.179-.394*t,(.438-.159*t)*u,1.344-.239*t),
                            (.217-.472*t,(.846-.346*t**1.19)*u,1.626-.379*t**1.27+.037*sin(5*t)),
                            .067,.012,(1,0,0),ivory)
                sweep([(.107,.077*u,.996,.045,.034),(.146,.269*u,1.202,.035,.024),
                       (.202,.503*u,1.411,.022,.016),(.217,.841*u,1.622,.002,.002)],ivory,16,6,(1,0,0))
            else:
                for layer in range(3):
                    for i in range(8):
                        f = (i+.5)/8
                        offset = .058*layer
                        yy = u*(.019+.134*f)
                        feather((.207-offset,.65*yy,1.015-.06*f*f),
                                (.095-offset,yy,1.11-.087*f**2+.012*layer),
                                (-.103-offset-.099*(1-f),yy*.87,1.137-.059*f*f+.014*layer),
                                .034,.016,(0,1,0))
        for j in range(-3,4):
            z = 1.128 if feeding else .93
            feather((-.135,j*.029,z),(-.27,j*.031,z-.013),
                    (-.419+.013*abs(j),j*.026,z-.118+.007*j),.034,.014,(0,1,0))
    name = "西园 · 展翼和俯首双鹤"
    ob = survey_batch(name,ref,replace=name in s.objects)
    ob.data.polygons.foreach_set("use_smooth",np.ones(len(ob.data.polygons),dtype=bool))
    ob["刻羽"] = 18
    ob["喙尖离水 mm"] = 23
    T = W


west_cranes()
