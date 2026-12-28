"""校正乐水园圆形铺砌和小桥，不将推定的卵石拼花当作原图案。"""
component("survey_detail")
component("garden_flora")
component("garden_pond")
from random import Random


def ls_shore():
    global collection,T
    ref = "乐水园地面实拍、全景 49、51 和航拍 · 河卵石拼花纹样、桥边草丛位置推定"
    collection = s.objects["乐水园 · 树荫红砖路及圆心拼花节点"].users_collection[0]
    T = W
    rng = Random(5149)
    r = rng.uniform
    pebble = ["乐水园 · 河卵石 "+str(i) for i in range(4)]
    for m,c in zip(pebble,("45413a","69706c","aea894","d6cdba")):
        mat(m,c,.68)
    for x,y in [(212.82,99.6),(238.34,115.06),(218.48,96.85),(284.7,101.1),(269.17,98.35)]:
        cyl(x,y,.178,.951,.016,"水园 · 风化石缝",64)
        for row in range(15):
            rad = .032+.061*row
            count = max(4,round(rad*tau/.086))
            for i in range(count):
                a = tau*(i+.48*(row%2)+r(-.052,.052))/count
                c = Vector((x+cos(a)*rad,y+sin(a)*rad,.193))
                u = Vector((cos(a),sin(a),0))
                v = Vector((-sin(a),cos(a),0))
                dark = row in (0,3,13) or abs(rad-.48-.215*cos(a*5))<.044
                ring = [c+u*cos(k*tau/7)*r(.024,.032)+v*sin(k*tau/7)*r(.036,.045) for k in range(7)]
                height = Vector((0,0,r(.009,.017)))
                dome = ring+[c+(p-c)*.78+height*.74 for p in ring]+[c+(p-c)*.39+height for p in ring]
                faces = [(k+q,(k+1)%7+q,(k+1)%7+q+7,k+q+7) for q in (0,7) for k in range(7)]
                build(dome,faces+[tuple(range(14,21))],rng.choice(pebble[:2] if dark else pebble[2:]))
        for j in range(2):
            inner = .963+j*.218
            for i in range(58):
                a = tau*(i+.5*(j%2))/58
                b = a+tau*.966/58
                poly([(x+d*cos(t),y+d*sin(t)) for d,t in ((inner,a),(inner+.212,a),(inner+.212,b),(inner,b))],
                     .166,.021,"醉花樱 · 红砖 "+f"{rng.randrange(7):02}")
    mosaic = survey_batch("乐水园 · 五处红砖滚边与河卵石拼心",ref)
    for face in mosaic.data.polygons:
        face.use_smooth = mosaic.data.materials[face.material_index].name in pebble
    collection = s.objects["乐水园 · 池腰砖面小桥"].users_collection[0]
    T = W @ pose(263.54,87.69)
    for j in range(27):
        y = -4.42+j*.34
        z = .179+.262*sin(pi*j/26)
        box(0,y,z-.144,1.529,.339,.145,"水园 · 风化石缝")
        for k in range(8 if j%2 else 7):
            left = max(-.749,-.749+(k-.5*(j%2))*.214)
            right = min(.749,-.749+(k+1-.5*(j%2))*.214)
            box((left+right)/2,y,z,(right-left)-.005,.336,.048,"醉花樱 · 红砖 "+f"{rng.randrange(7):02}")
        for side in (-1,1):
            box(.783*side,y,z-.066,.088,.336,.141,"水园 · 斧凿灰麻")
    for y in (-2.41,.7,2.71):
        for side in (-1,1):
            cyl(side*.592,y,.047,.132,.048+.256*sin(pi*(y+4.42)/8.83),"水园 · 风化石缝",14)
    survey_batch("乐水园 · 池腰砖面小桥",ref,.002,True,floor_space=T)
    T = W
    for y in (83.69,91.54):
        for side in (-1,1):
            for i in range(36):
                base = Vector((263.54+side*r(.998,1.73),y+r(-.57,.57),.115))
                for k in range(11):
                    a = k*2.39996
                    w = r(.081,.278)
                    h = r(.126,.446)
                    edge = Vector((-.013*sin(a),.013*cos(a),0))
                    mid = base+Vector((.38*w*cos(a),.38*w*sin(a),.72*h))
                    top = base+Vector((w*cos(a),w*sin(a),h))
                    build([base-edge,base+edge,mid+edge,mid-edge,top],[(0,1,2,3),(3,2,4)],
                          rng.choice(("蔷薇 · 向阳叶","蔷薇 · 中叶","蔷薇 · 阴叶")))
    garden_batch("乐水园 · 桥头垂叶水草",ref)
    pond = s.objects["乐水园 · 东西相连的池塘"]
    garden_water(pond,"乐水园 · 柳岸镜水")
    field = s.objects["水岸 · 缺刻和叶脉睡莲"]
    candidates = [(v.co.x,v.co.y) for v in field.data.vertices if 210<v.co.x<287]
    bm = bmesh.new()
    bm.from_mesh(field.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if 210<v.co.x<287],context="VERTS")
    bm.to_mesh(field.data)
    bm.free()
    field.data.update()
    field["实例数"] = len(field.data.vertices)
    garden_islands(pond,.139,rng,candidates,ref,"乐水园 · 柳岸睡莲")
    T = W


ls_shore()

component("garden_surfaces")
