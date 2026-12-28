"""DJI_0154 的桥侧、全景 43 的桥面。横断面沿原有两条步道中心衔接。"""
component("survey_detail")
from random import Random


def west_arch():
    global collection, T
    name = "西园 · 池腰石桥与两端踏步"
    collection = s.objects[name].users_collection[0]
    ref = "柏的航拍 DJI_0154 19.7 秒、0159 14.1 秒和全景 43 · 拱净跨及踏步高推定"
    T = W @ pose(-124.3222,9.8336,0,-.004)
    stone = "西园 · 花岗岩桥柱"
    seam = "西园 · 润湿的桥侧石"
    rng = Random(154)
    ash = []
    for i,(lo,hi) in enumerate([("64635e","ada9a0"),("756f68","a29d96"),("767770","b4afaa"),("5e5d54","8b877d")]):
        k = f"西园 · 桥身条石 {i+1}"
        grain(k,lo,hi,.78,6.1,.0012)
        ash.append(k)
    # A closed masonry strip with a continuous soffit, extruded across the path.
    def block(x,w,yz,m):
        points = [(xx,y,z) for xx in (x-w/2,x+w/2) for y,z in yz]
        if sum(a*d-b*c for (a,b),(c,d) in zip(yz,yz[1:]+yz[:1]))<0:
            points = [(xx,y,z) for xx in (x-w/2,x+w/2) for y,z in reversed(yz)]
        build(points,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    def deck(y):
        return 1.553-.094*y*y if abs(y)<=1.6 else 1.312-.544*(abs(y)-1.6)
    def arch(a,out=0):
        return ((1.235+out)*cos(a),.134+(1.128+out)*sin(a))
    for j in range(31):
        a,b = pi*j/31,pi*(j+1)/31
        p,q = arch(a),arch(b)
        block(0,1.661,[p,q,(q[0],deck(q[0])-.091),(p[0],deck(p[0])-.091)],seam)
        for u in (-1,1):
            block(.833*u,.066,[arch(a+.002),arch(b-.002),arch(b-.002,.169),arch(a+.002,.169)],rng.choice(ash))
    for u in (-1,1):
        block(0,1.66,[(u*1.235,.033),(u*3.192,.033),(u*3.192,.336),(u*1.235,deck(1.235)-.092)],seam)
        for j in range(6):
            y = 3.037-j*.267
            z = .51+j*.159
            box(0,u*y,.173,1.65,.267,z-.247,seam)
            box(0,u*y,z-.077,1.684,.266,.077,rng.choice(ash[:3]))
            for l in range(3):
                box(0,u*(y+.101-l*.016),z,1.378,.005,.0016,seam)
        for side in (-1,1):
            for j in range(6):
                z = .094+j*.213
                # Shorten each course where it meets the arch and the abutment.
                def edge(h):
                    return 1.41*sqrt(max(0,1-(max(0,h-.13)/1.31)**2))
                right = min(3.18,1.6+(1.227-z-.206)/.544)
                left = edge(z)
                if right-left<.04:continue
                n = max(1,round((right-left)/.57))
                for i in range(n):
                    a,b = left+(right-left)*i/n+.003,left+(right-left)*(i+1)/n-.003
                    block(.838*side,.037,[(a*u,z),(b*u,z),(b*u,z+.203),
                          ((edge(z+.203)+.003 if i==0 else a)*u,z+.203)],rng.choice(ash if j>0 else ash[3:]))
    for j in range(10):
        y = -1.604+j*.3208
        q = y+.317
        block(0,1.711,[(y,deck(y)-.107),(q,deck(q)-.107),(q,deck(q)),(y,deck(y))],rng.choice(ash[:3]))
    bridge = survey_batch(name,ref,.0028,True)
    bridge["净跨 m"] = 2.47
    for side in (-1,1):
        x = .798*side
        for y in (-3.148,-1.844,-.712,.712,1.844,3.148):
            z = deck(y)
            box(x,y,z-.132,.202,.21,.798,stone)
            box(x,y,z-.078,.229,.233,.144,ash[1])
            box(x,y,z+.645,.222,.232,.054,stone)
            box(x,y,z+.698,.198,.206,.024,ash[2])
            for f in (-1,1):
                xx = x+.102*f
                for t in (-1,1):
                    box(xx,y+t*.061,z+.134,.011,.013,.438,ash[3])
                    box(xx,y,z+.342+t*.217,.011,.132,.013,ash[3])
        for a,b in [(-3.148,-1.844),(-1.844,-.712),(.712,1.844),(1.844,3.148)]:
            for j in range(5):
                p = a+.092+(b-a-.184)*j/5
                q = p+(b-a-.184)/5-.003
                for z,h,w,m in [(-.132,.171,.168,seam),(.036,.349,.124,ash[1]),(.38,.073,.168,stone)]:
                    block(x,w,[(p,deck(p)+z),(q,deck(q)+z),(q,deck(q)+z+h),(p,deck(p)+z+h)],m)
        if side < 0:
            box(x,0,1.455,.141,1.231,.653,ash[2])
    survey_batch("西园石桥 · 方望柱与压顶",ref,.003,True)
    T = W


west_arch()
