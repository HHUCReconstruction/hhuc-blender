"""P1045891, P1046975, DJI_0356–0358. Surveyed roof access and cable routes."""
def yingcai_roof():
    global T, collection
    saved = T, collection
    base = W @ pose(89.559,-4.053,0,-pi/2)
    T = base
    collection = s.objects['塔楼 · 方形主楼、山墙、退台窗组与侧面检修梯'].users_collection[0]
    iron, dull, cable = '英才 · 氧化钢件', '英才 · 热镀锌件', '英才 · 馈管护套'
    hatch, concrete, white = '英才 · 检修铁门', '英才 · 雨篷混凝土', '陶瓷天线罩'
    for key,dark0,light,m in ((iron,'53463b','876b52',.57),(dull,'737576','aba89e',.65),
                              (hatch,'313536','505552',.42),(concrete,'8f8a7e','cac2b4',0)):
        grain(key,dark0,light,.57,10,.00065).inputs['Metallic'].default_value = m
    mat(cable,'222321',.58,.04)

    def path(pts,r,m,n=7):
        for a,b in zip(pts,pts[1:]):
            rod(a,b,r,m,n)

    # Rear door and a projecting concrete hood with a folded drip edge.
    box(.03,10.105,25.58,1.047,.072,2.256,hatch)
    frame(.03,10.153,25.594,1.087,2.275,.063,.154,iron)
    box(.03,10.842,27.889,1.991,1.135,.136,concrete)
    box(.03,11.397,27.855,2.036,.062,.176,dull)
    for z in (25.853,27.531):
        box(.462,10.164,z,.051,.058,.134,dull)
    rod((-.361,10.14,26.61),(-.361,10.262,26.61),.024,dull)
    rod((-.361,10.262,26.61),(-.198,10.262,26.61),.017,dull)
    for x in (-2.075,-1.519):
        cyl(x,10.722,25.58,.026,5.423,iron,10)
        for k in range(5):
            z = 25.89+k*1.033
            box(x,10.455,z-.092,.096,.055,.169,iron)
            rod((x,10.428,z),(x,10.73,z),.024,iron,8)
    for j in range(17):
        z = 25.789+j*.302
        rod((-2.107,10.722,z),(-1.487,10.722,z),.016,dull,8)
    # Ladder-style perimeter cable tray and its risers.
    for r in (9.88,10.21):
        box(0,r,30.596,10.30,.032,.076,dull)
    for x in np.arange(-5.09,5.11,.267):
        box(x,10.045,30.594,.028,.359,.03,dull)
    for x in (-4.96,-2.4,.0,2.4,4.96):
        box(x,10.033,30.287,.056,.061,.316,iron)
    for sign in (-1,1):
        x = sign*5.092
        # Independent rods and vertically offset panel antenna on each corner.
        cyl(x,10.342,30.287,.045,2.141,dull)
        cyl(x,10.342,32.428,.013,.432,steel)
        box(x+sign*.293,10.367,30.832,.163,.274,1.36,white)
        box(x-sign*.216,10.434,30.896,.285,.198,.384,hatch)
        for z in (30.938,31.254,31.965):
            rod((x-.292*sign,10.334,z),(x+.293*sign,10.334,z),.023,dull)
            cyl(x,10.342,z-.038,.068,.076,iron,10)
        path([(x-sign*.527,10.11,30.625),(x,10.342,31.011),(x,10.342,31.96)],.016,cable)
        for k in (0,1):
            p = [(x+sign*(.077+(.168+k*.033)*cos(t)),10.48+k*.042,
                  30.72+(.187+k*.024)*sin(t)) for t in np.linspace(0,tau,25)]
            path(p,.012,cable)
        # Cap runs the full length of the open diagonal return, not across the gap.
        path([(sign*5.057,10.395,30.484),(sign*5.057,19.74,23.747)],.035,dull)
    # Loops run over the southern parapet, not down the glass face.
    for j in range(5):
        y = 4.118+.089*j
        path([(4.025,y,30.324),(4.953,y,30.65),(5.309,y,30.625),
              (5.422,y,30.31),(5.436,y+.16,28.987),(5.407,y+.626,28.436),
              (5.42,y+1.44,28.11),(5.405,y+1.813,28.171)],.027,cable)
    for y in (6.751,):
        cyl(5.385,y,22.69,.064,7.38,dull,12)
        for z in np.arange(23.08,30.,1.11):
            box(5.321,y,z,.22,.193,.035,iron)
    roof = flush('英才塔楼 · 后门、爬梯、双角天线和馈线架')
    roof['依据'] = 'P1045891、P1046975、DJI_0356–0358。爬梯在后墙，南侧为落管和电缆。'

    collection = s.objects['塔楼屋面 · 四座锚墩、两道检修平台及独立避雷针'].users_collection[0]
    T = base @ pose(1.898,4.372,30.287) @ Matrix.Diagonal((1,1,1.126,1))
    for i in (-1,1):
        for j in (-1,1):
            for u in (-.17,.17):
                for v in (-.17,.17):
                    x,y = 2.156*i+u,2.156*j+v
                    cyl(x,y,.26,.039,.03,iron,6)
                    cyl(x,y,.29,.018,.042,dull,8)
    for z,r in ((6.34,1.696),(11.83,.928)):
        for i in (-1,1):
            for j in (-1,1):
                a = (i*(r-.103),j*(r-.105),z-.065)
                rod(a,(i*r*.78,j*r*.78,z-1.106),.031,iron,8)
                box(i*(r-.038),j*(r-.042),z-.11,.132,.131,.172,dull)
        # Keep panel brackets and service loops attached to the two platforms.
        for a in ([0,2,3] if z<8 else [2]):
            old = T
            T = old @ pose(a=a*pi/2)
            for x in ([-.823,.624] if z<8 else [.267]):
                cyl(x,-r-.524,z-.162,.026,1.948,dull,8)
                for h in (.47,1.493):
                    box(x,-r-.539,z+h,.119,.159,.057,iron)
                path([(x,-r-.619,z+.32),(x,-r-.657,z+.064),(x,-r-.534,z-.16),
                      (x,-r-.321,z-.204),(x,-r,z-.081)],.014,cable)
            T = old
    flush('英才天线塔 · 底脚螺栓、托臂与垂线')
    T,collection = saved


yingcai_roof()
