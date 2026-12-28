"""花架顶三段密花、白花垂枝和南侧红花丛。保留原十一跨转折和两个出入口。"""
component("survey_detail")
component("garden_flora")


def ls_arbour():
    global T, collection
    ref = "柏的航拍 DJI_0057、0104、0105 与全景 49、51 · 花期、枝量及枝架绑扎位置推定"
    collection = s.objects["乐水园 · 十一跨折梁花架、壁灯和通长坐凳"].users_collection[0]
    rng = Random(10549)
    r = rng.uniform
    white = ("蔷薇 · 乳白",)*8+("蔷薇 · 初粉",)
    rust = "乐水园 · 灯架紫铜"
    mat(rust,"563e37",.44,.57)
    stone = "乐水园 · 断面浅灰条石"
    grain(stone,"87857f","c2bdb0",.81,8,.0026)
    def start(j):
        return Vector((222.43+j*3.136,100.38+2.517*sin(j*.247),0))
    def frame(j):
        a = start(j)
        v = start(j+1)-a
        return W @ pose(a.x,a.y,0,atan2(v.y,v.x)),v.length
    for j in range(11):
        T,length = frame(j)
        for k in range(7):
            for i in range(6):
                box((i+.5)*length/6,(k-3)*.403,.21,length/6-.005,.398,.013,
                    "林间 · 青灰地砖 "+str(rng.randrange(5)))
        for side in (-1,1):
            y = side*1.236
            box(0,y,.196,.299,.299,2.575,stone)
            if j%2==0:
                for z in (1.789,1.977,2.155):
                    box(0,side*.933,z,.167,.013,.018,rust)
                for x in (-.074,.074):
                    box(x,side*.931,1.725,.014,.014,.53,rust)
            if j not in (4,9):
                for k in (1,2,3):
                    box(length*k/4,side*1.191,.65,.006,.383,.0016,"水园 · 风化石缝")
    T = W @ pose(222.06,75.32,0,.084)
    for j in range(11):
        for i in range(11):
            box((i-5)*.345,(j-5)*.345,.248,.34,.34,.013,"林间 · 青灰地砖 "+str(rng.randrange(5)))
    for i in range(4):
        T = W @ pose(222.06,75.32,0,.084+i*pi/2)
        for j in range(13):
            t = j/13
            box(0,-1.638+t*1.671,3.261+.927*t,3.346*(1-t),.133,.061,"师泽亭 · 紫褐木构")
    survey_batch("乐水园 · 花架凿面条石、灯框和方亭木底",ref,.0014)
    for idx,(lo,hi) in enumerate([(-.06,1.63),(2.51,3.64),(5.64,6.23),(8.08,8.79),(9.47,11.05)]):
        for j in range(round((hi-lo)*22)):
            t = r(lo,hi)
            span = max(0,min(10,int(t)))
            T,length = frame(span)
            x = length*(t-span)
            side = rng.choice((-1,1))
            y = side*r(.13,1.427)
            h = 3.427-.34*min(1,max(0,(abs(y)-.66)/.32))
            core = Vector((x,y,h+r(-.016,.165)))
            rod((x,side*1.23,3.071),core,.016,"蔷薇 · 老枝",6,.009)
            for k in range(11):
                a = k*tau/11
                shoot = Vector((.49*cos(a),.475*sin(a),r(-.15,.27)))
                tip = core+shoot
                rod(core,tip,.007,"蔷薇 · 老枝",5,.003)
                for u in range(2):
                    garden_spray(tip,shoot+Vector((r(-.35,.35),r(-.28,.28),r(-.42,.38))),r(.121,.254),
                                 rng,white,rng.random()<.51)
            if abs(y)>.97:
                v = core
                for q in range(rng.randint(4,9)):
                    b = v+Vector((r(-.11,.11),side*.064,-.121))
                    rod(v,b,.004,"蔷薇 · 老枝",5)
                    garden_spray(b,(r(-.41,.41),side*.6,-.37),.149,rng,white,q<2)
                    v = b
        garden_batch(f"乐水园 · 梁顶白蔷薇 {idx+1:02}",ref)
    for j in (1,3,6,8):
        T,length = frame(j)
        for k in range(10):
            x = r(.25,length-.32)
            p = Vector((x,-r(2.11,2.78),.047))
            q = p+Vector((r(-.21,.23),r(-.25,.25),r(.473,.698)))
            rod(p,q,.012,"蔷薇 · 老枝",6,.005)
            for l in range(9):
                a = l*tau/9
                garden_spray(q,(cos(a),sin(a),r(-.44,.86)),r(.18,.374),rng,
                             ("蔷薇 · 胭脂","蔷薇 · 复粉"),rng.random()<.34)
    garden_batch("乐水园 · 花架南侧红花灌丛",ref)
    T = W


ls_arbour()
