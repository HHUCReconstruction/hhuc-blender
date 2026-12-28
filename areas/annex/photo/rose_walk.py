"""Separate the narrow flagstone walk from the concrete service lane."""
component("survey_detail")
component("garden_flora")


def rose_walk():
    global collection, T
    collection = s.objects["南沿矮房 · 西端灰屋面"].users_collection[0]
    src = "4 月 27 日记录、蔷薇花墙和柏的低空跟拍 · 藤架疏密随镜头分段，株数推定"
    T = W
    # A former broad-canopy proxy was rooted in the middle of the service lane.
    for tree in s.objects:
        if tree.name.startswith("为学 · jacaranda"):
            pt = inv @ tree.matrix_world.translation
            if -106.1 < pt.x < -105.3 and -50.5 < pt.y < -48:
                tree.location += W.to_3x3() @ Vector((1.67, 6.7, 0))
    rng = Random(42721)
    r = rng.uniform
    iron = "花廊 · 青黑铁格"
    mat(iron, "3c4742", .54, .44)
    pink = ("蔷薇 · 乳白", "蔷薇 · 初粉", "蔷薇 · 初粉", "蔷薇 · 复粉")
    for a, b in [(-139.22,-130.22),(-129.31,-109.44),(-108.99,-99.11),(-97.49,-94.59)]:
        n = round((b-a)/1.51)
        for j in range(n+1):
            x = a+(b-a)*j/n
            cyl(x,-51.862,.051,.023,2.084,iron,8)
            rod((x,-51.862,2.107),(x,-52.592,2.359),.018,iron,7)
            rod((x,-51.862,1.65),(x,-52.343,2.278),.012,iron,6)
        for z in (.243,.92,1.82,2.113):
            rod((a,-51.862,z),(b,-51.862,z),.012,iron,6)
        for j in range(4):
            rod((a,-51.87-j*.235,2.112+j*.082),(b,-51.87-j*.235,2.112+j*.082),.006,iron,5)
        for x in np.arange(a,b,.132):
            rod((x,-51.862,.12),(x,-51.862,1.84),.008,iron,5)
    survey_batch("南花廊 · 开口铁格与外挑藤架",src)
    for idx, (a,b) in enumerate([(-139.21,-130.27),(-129.27,-122.71),(-122.71,-116.2),
                                 (-116.2,-109.46),(-108.99,-104.12),(-104.12,-99.06),(-97.48,-94.6)]):
        for j in range(round((b-a)*3.6)):
            x = a+(j+.5)/round((b-a)*3.6)*(b-a)
            h = 1.95+.19*cos(x*1.32)+r(-.24,.41)
            start = Vector((x,-51.97,.035))
            for k in range(9):
                p = (k+1)/9
                end = Vector((x+.19*sin(5*p+x),-51.94+.092*cos(8*p-x),.055+p*h))
                rod(start,end,.022-.014*p,"蔷薇 · 老枝",6,.02-.014*p)
                for side in (-1,1):
                    # The open trellis can be seen through gaps low on the wall.
                    if p<.34 and rng.random()<.45:continue
                    spread = Vector((r(-.65,.65),side*r(.56,1),r(-.58,.46)))
                    length = r(.176,.44)*(.65+.46*p)
                    point = end+spread*length
                    rod(end,point,.006,"蔷薇 · 老枝",5,.003)
                    for i in range(3 if k>3 else 2):
                        garden_spray(point,spread+Vector((r(-1,1),r(-.45,.45),r(-.66,.55))),
                                     r(.116,.28),rng,pink,rng.random()<(.14+.39*p+.18*cos(1.6*x)))
                start = end
            for i in range(6):
                garden_spray(start, (r(-1,1),r(-1,1),r(-.24,.63)),r(.19,.44),rng,pink,rng.random()<.65)
            if j%2==0:
                trail_a = start
                for k in range(rng.randint(4,9)):
                    trail_b = trail_a+Vector((r(-.12,.12),-.134 if k<4 else -.035,.069 if k<3 else -.127))
                    rod(trail_a,trail_b,.006-.0004*k,"蔷薇 · 老枝",6)
                    garden_spray(trail_b,(r(-.64,.64),-.41,-.66),.18,rng,pink,k>1)
                    trail_a = trail_b
        garden_batch(f"南花廊 · 粉白蔷薇 {idx+1:02}",src)
    # Low conifers in the two slatted training boxes across the lane.
    for x in (-123.8,-116.56):
        root = Vector((x,-46.56,.254))
        crown = root+Vector((.12,.041,.71))
        rod(root,crown,.056,"蔷薇 · 老枝",9,.022)
        for j in range(14):
            a = 2.41*j
            base = root.lerp(crown,.35+.046*j)
            end = base+Vector((cos(a),sin(a),.49))*(.47-.023*j)
            rod(base,end,.022,"蔷薇 · 老枝",7,.007)
            for _ in range(24):
                b = r(0,tau)
                tip = end+Vector((.143*cos(b),.143*sin(b),r(.01,.117)))
                garden_leaf(end,tip-end,.028,rng.choice(("蔷薇 · 阴叶","蔷薇 · 中叶")))
    garden_batch("南花廊 · 草地木箱盆景",src)
    T = W


rose_walk()
