"""西园双湾，石岸留出开水面，鹤的姿态来自横移航拍。"""
component("survey_detail")
component("garden_flora")
component("garden_pond")


def west_pool():
    global collection, T
    pond = s.objects["为学楼西 · 镜水双湾"]
    collection = pond.users_collection[0]
    ref = "柏的航拍 DJI_0154、0159、0166 · 鹤的高度、莲群边界和竹丛密度按水岸参照推定"
    T = W
    rng = Random(6159)
    r = rng.uniform
    white,shade,ink,gold,blue = ["西园 · "+v for v in ("鹤羽","覆羽","鹤足","喙尖","池边蓝牌")]
    for n,c in [(white,"e9e9da"),(shade,"ccd0c6"),(ink,"353730"),(gold,"a08148"),(blue,"146994")]:
        mat(n,c,.52)
    garden_water(pond,"西园 · 林荫镜水")
    field = s.objects["水岸 · 缺刻和叶脉睡莲"]
    candidates = [(v.co.x,v.co.y) for v in field.data.vertices if v.co.x<0]
    bm = bmesh.new()
    bm.from_mesh(field.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x<0],context="VERTS")
    bm.to_mesh(field.data)
    bm.free()
    field.data.update()
    field["实例数"] = len(field.data.vertices)
    for x,y,rx,ry in [(-130.22,6.23,1.88,1.55),(-132.23,12.3,2.36,1.63),(-126.71,9.64,1.27,.86),
                       (-122.03,9.84,1.12,.77),(-118.43,14.7,1.61,1.84),(-118.47,19.5,2.09,2.84),
                       (-112.6,14.88,2.21,1.83),(-111.05,20.96,2.43,2.36),(-115.12,24.56,2.11,1.76),
                       (-107.7,18.67,1.32,1.66)]:
        for i in range(int(rx*ry*115)):
            a = r(0,tau)
            f = sqrt(r(0,1))*(1+.1*cos(3*a+y)+.094*sin(6*a+x))
            xx,yy = x+rx*cos(a)*f,y+ry*sin(a)*f
            candidates.append((xx,yy))
    rng.shuffle(candidates)
    wet = garden_islands(pond,.146,rng,candidates,ref,"西园 · 双湾岛状睡莲")
    for x,y in [(-122.62,13.79),(-121.89,14.52),(-125.66,6.61)]:
        for i in range(25):
            root = Vector((x+r(-.43,.43),y+r(-.43,.43),.075))
            if wet(root.x,root.y) or abs(root.x+124.32)<1.06:continue
            height = r(2.65,5.32)
            lean = Vector((r(-.91,.91),r(-.82,.82),0))
            start = root
            for k in range(1,14):
                t = k/13
                tip = root+Vector((0,0,t*height))+lean*t*t
                rod(start,tip,.018*(1-.64*t),"蔷薇 · 中叶",6)
                rod(tip,tip+Vector((0,0,.018)),.021*(1-.64*t),"蔷薇 · 向阳叶",6)
                if k>4:
                    a = r(0,tau)
                    branch = Vector((cos(a)*.554,sin(a)*.554,r(.11,.34)))
                    rod(tip,tip+branch,.006,"蔷薇 · 中叶",5,.002)
                    for l in range(11):
                        b = a+r(-1.42,1.42)
                        garden_leaf(tip+branch*(.22+.078*l),(.229*cos(b),.229*sin(b),r(-.193,.057)),.021,
                                    rng.choice(("蔷薇 · 中叶","蔷薇 · 向阳叶")),.17)
                start = tip
    garden_batch("西园 · 拱桥两岸竹丛",ref)
    T = W @ pose(-122.87,15.54,.305,1.92)
    for x in (-.251,.251):cyl(x,0,-.087,.012,.394,ink,9)
    box(0,0,.148,.658,.023,.267,blue)
    survey_caption("水深危险",T @ pose(0,-.012,.305),.548,.114,white,.002)
    survey_batch("西园 · 池边水深提示牌",ref)
    T = W


west_pool()
