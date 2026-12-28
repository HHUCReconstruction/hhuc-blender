"""为学楼南小路。按航拍的屋面范围、沿街花廊和灰瓦院门重排西段。"""
component("survey_detail")
from random import Random


def rose_yard():
    global T, collection
    src = "柏的航拍 DJI_0068、0075、0076 · 校区花廊、4 月 27 日记录。门宽、温室内侧及棚下布置推定"
    tag = "南沿矮房 · 西端灰屋面"
    collection = s.objects[tag].users_collection[0]
    T = W
    rng = Random(427)
    plaster, base, tile, rust, zinc, alum, glass, slab, dirt = [
        "花廊 · "+n for n in ("旧白灰", "湿墙脚", "小青瓦", "锈铁", "波纹棚", "铝型材", "雾面玻璃", "院内方板", "草缝")]
    for name, lo, hi, r, f, depth in [
        (plaster,"979384","d7d4c4",.86,1.24,.0012), (base,"55554d","908e7b",.87,2.7,.002),
        (tile,"353432","66645b",.72,5.3,.0018), (rust,"472c22","875742",.61,4.4,.001),
        (zinc,"77766d","aeaca0",.58,7,.0006), (slab,"8b8878","bcb7a5",.8,7,.0014),
        (dirt,"37432b","6c6c46",.94,5,.005)]:
        grain(name, lo, hi, r, f, depth)
    mat(alum, "b0b4b0", .39, .68)
    p = grain(glass, "77867a", "bdc6b5", .33, 1.9, .00013)
    p.inputs["Transmission Weight"].default_value = .52
    p.inputs["IOR"].default_value = 1.49
    # The greenhouse has an open steel skeleton, a low opaque kick and three bands of panes.
    x0, x1, cy = -129.932, -110.031, -57.883
    L = x1-x0
    mid = (x0+x1)/2
    box(mid,cy,-.11,L,5.942,.209,dirt)
    for side in (-1, 1):
        y = cy+side*2.971
        box(mid,y,.07,L,.16,.411,base)
        for j in range(21):
            x = x0+j*L/20
            box(x,y,.47,.056,.083,2.545,alum)
            if j % 4 == 0:
                box(x,y-side*.087,.085,.099,.108,2.93,alum)
                rod((x,y,3.02),(x,cy,3.52),.048,alum,8)
                rod((x,y,2.68),(x,cy,3.52),.023,alum,6)
        for z in (.48,1.392,2.304,2.992):
            box(mid,y,z,L+.08,.086,.045,alum)
        for j in range(20):
            x = x0+(j+.5)*L/20
            for z,h in [(.513,.888),(1.431,.886),(2.344,.664)]:
                box(x,y,z,L/20-.052,.009,h,glass)
        T = W @ pose(mid,cy+side*1.522,3.254) @ Matrix.Rotation(-side*atan(.17),4,'X')
        for j in range(20):
            x = (j-9.5)*L/20
            box(x,0,0,L/20-.013,3.102,.022,glass)
            box(x-L/40,0,.014,.032,3.108,.026,alum)
        for y in (-1.54,0,1.54):
            box(0,y,.023,L+.11,.048,.024,alum)
        T = W
        x = x0 if side<0 else x1
        for j in range(7):
            a = cy+(j-3)*.99
            box(x,a,.088,.061,.059,2.93+.166*(2.97-abs(a-cy)),alum)
        for z in (.48,1.392,2.304,2.992):
            box(x,cy,z,.075,5.94,.045,alum)
        for j in range(6):
            a = cy+(j-2.5)*.99
            box(x,a,.1,.014,.936,2.91,glass)
        build([(x,cy-2.97,3),(x,cy,3.51),(x,cy+2.97,3)],[(0,1,2)],glass)
    box(mid,cy,3.5,L+.1,.115,.068,alum)
    survey_batch(tag,src,.0016,True)
    survey_remove("南沿矮房 · 三进小院、沿墙雨棚和铁皮披檐", W,
                  lambda m,x,y,z,w,d,h: -111<x<-95 and -65<y<-52)
    box(-103.35,-59.35,-.12,13.01,10.29,.184,dirt)
    for x,y,w,h in [(-103.1,-64.41,13.86,.22),(-96.32,-59.59,.22,9.72),(-109.23,-59.56,.21,9.86)]:
        box(x,y,.012,w,h,2.501,plaster)
        box(x,y,2.507,w+.081,h+.081,.104,tile)
    # Wall normal to the lane, with a real, unobstructed opening.
    for a,b in [(-54.85,-53.901),(-52.541,-51.69)]:
        box(-109.23,(a+b)/2,-.021,.26,b-a,2.482,plaster)
        box(-109.23,(a+b)/2,0,.277,b-a,.434,base)
    box(-109.23,-53.222,2.237,.261,1.365,.223,plaster)
    box(-109.23,-53.24,2.442,.55,3.36,.087,tile)
    for side in (-1,1):
        for i in range(39):
            y = -54.87+i*.086
            rod((-109.23,y,2.689),(-109.23+side*.375,y,2.493),.055,tile,9)
    rod((-109.23,-54.99,2.69),(-109.23,-51.52,2.69),.078,tile,12)
    for z in (.189,1.08,2.119):
        box(-109.91,-53.84,z,1.3,.036,.052,rust)
    for j in range(13):
        box(-109.29-j*.103,-53.84,.17,.022,.035,1.99,rust)
    # Lean-to shed, folding ridges, stacked half-round tiles and open hoop frames.
    box(-106.62,-59.077,.034,4.41,6.877,2.21,base)
    T = W @ pose(-106.94,-58.94,2.34) @ Matrix.Rotation(-.084,4,'Y')
    box(0,0,0,5.24,7.18,.042,zinc)
    for j in range(73):
        rod((-2.62,-3.55+j*.099,.04),(2.62,-3.55+j*.099,.04),.029,zinc,7)
    T = W
    for i in range(7):
        for j in range(9-i):
            x = -108.37+.15*j+.071*i
            rod((x,-55.56,.151+i*.116),(x,-54.82,.151+i*.116),.075,tile,10)
    for j in range(7):
        x = -104.25+j*1.171
        for i in range(14):
            def hoop(k):
                a = pi*k/14
                return (x,-59.27+3.82*cos(a),.09+2.15*sin(a))
            rod(hoop(i),hoop(i+1),.019,zinc,6)
    survey_batch("南沿矮房 · 西小院转角",src,.002,True)
    box(-116.8,-53.21,-.019,44.9,1.89,.101,dirt)
    grass = Random(3184)
    for t,c in enumerate(("3a5028","637739","69753c")):
        mat("花廊 · 石缝草 "+str(t),c,.68)
    for j in range(93):
        x = -139+j*.481
        for k in (-1,0,1):
            box(x,-53.223+k*.481,.066,.463,.465,rng.uniform(.036,.043),slab)
            for side in range(2):
                if grass.random()>.64:continue
                for _ in range(grass.randint(4,11)):
                    pos = grass.uniform(-.23,.23)
                    b = Vector((x+(.24 if side else pos),-53.223+k*.481+(pos if side else .24),.081))
                    for _ in range(grass.randint(3,6)):
                        a = grass.uniform(0,tau)
                        h = grass.uniform(.039,.113)
                        vec = Vector((cos(a),sin(a),0))*h
                        cross = Vector((-sin(a),cos(a),0))*.0031
                        mid = b+vec*.27+Vector((0,0,h*.68))
                        tip = b+vec*.77+Vector((0,0,h*.87))
                        build([b-cross,b+cross,mid+cross,mid-cross,tip],[(0,1,2,3),(3,2,4)],
                              "花廊 · 石缝草 "+str(grass.randrange(3)))
            if rng.random()<.43:
                for i in range(6):
                    b = Vector((x+.24,-53.22+k*.481+rng.uniform(-.2,.2),.083))
                    build([b-Vector((.007,0,0)),b+Vector((.007,0,0)),b+Vector((rng.uniform(-.061,.061),.02,rng.uniform(.037,.117)))],[(0,1,2)],dirt)
    for x in (-108.47,-107.61):
        box(x,-54.41,.074,.132,.341,.353,base)
    box(-108.04,-54.41,.408,1.34,.425,.101,slab)
    for x in (-137.9,-126.1,-113.63,-100.14):
        cyl(x,-51.612,.042,.045,2.496,alum,14)
        cyl(x,-51.612,2.51,.145,.135,"灯阵 · 奶黄玻璃",18)
        rod((x,-51.612,2.644),(x,-51.612,2.71),.19,base,18,.058)
    for x in (-117.13,-132.14):
        cyl(x,-49.56,.098,.293,.005,tile,44)
        cyl(x,-49.56,.103,.26,.004,base,44)
        for i in range(-4,5):
            box(x,-49.56+i*.044,.107,2*sqrt(.225**2-(i*.044)**2),.011,.002,tile)
    for i in range(12):
        box(-140.86,-50.51+i*.216,.098,.276,.212,.037,"灯阵 · 奶黄玻璃" if i%2 else tile)
    for x in (-123.8,-116.56):
        for k in (-1,1):
            box(x+k*.34,-46.56,.031,.084,.741,.369,rust)
            for z in (.106,.265):
                box(x,-46.56+.35*k,z,.807,.065,.137,rust)
        box(x,-46.56,.089,.646,.652,.211,dirt)
    survey_batch("南花廊 · 草缝方板、石凳和巷口",src,.002,floor_space=W)
    T = W


rose_yard()
