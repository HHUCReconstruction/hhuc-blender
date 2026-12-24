"""Planting in the B–C courtyard. The image of the tower establishes east."""
from math import acos
from mathutils import Vector
component("plant_mesh")
T=W
collection=wx_bed.users_collection[0]
court_rng=Random(65194)


def garden_group(name, stock, points):
    graph=s.objects[stock].modifiers[-1].node_group
    return scatter("为学中庭 · "+name,pointset("中庭点位 · "+name,points),graph,W)


def alter_tree(name, x, y, height, spread):
    ob=s.objects[name]
    old_height=ob.dimensions.z
    ob.scale.x*=height/old_height*spread
    ob.scale.y*=height/old_height*spread
    ob.scale.z*=height/old_height
    ob.location=W@Vector((x,y,.024))
    if "树干坐标 m" in ob:
        ob["树干坐标 m"]=[x,y]


def align_bed():
    # The dense end is seen looking west. Keep the bed itself fixed. The
    # west end faces Yingcai and has grass, two low stones and sparse sprigs.
    for ob in s.objects:
        if ob.name.startswith(("中庭 · 紫叶球","中庭花池 · 月季花枝")):
            ob.matrix_world=W@Matrix.Rotation(pi,4,'Z')@inv@ob.matrix_world
            if ob.name.startswith("中庭花池 · 月季花枝"):
                xf=inv@ob.matrix_world
                back=xf.inverted()
                for vertex in ob.data.vertices:
                    p=xf@vertex.co
                    if p.x<-.65 and p.z>.94:
                        p.z=.94+(p.z-.94)*.56
                    vertex.co=back@p
                ob.data.update()
        if ob.name.startswith("为学 · 麦冬"):
            x,y,z=inv@ob.location
            if abs(x)<4.5 and abs(y)<2.3 and z>.31:
                ob.location=W@Vector((1.21+.77*x,y,.371))
                ob.scale.z*=.78
    # Clear two misplaced saplings from the stones. Use them along the
    # opposite walk, not in the sightline from the path to the white tiles.
    for entry in [
        ("为学 · 枫叶.001",-8.62,5.99,3.17,.72),
        ("为学 · tree_small.016",9.02,7.33,3.19,.78),
        ("为学 · 乌桕",-18.94,-2.11,3.04,.87),
        ("为学 · 乌桕.001",-17.12,4.24,3.85,.72),
        ("为学 · tree_small.008",-18.46,-9.26,3.51,.96),
        ("树冠 089 · 中庭树群",-12.22,-13.88,4.65,.64),
        ("树冠 090 · 中庭树群",-17.97,-13.46,4.33,.88),
        ("树冠 095 · 中庭树群",-18.95,-5.34,4.04,.81),
        ("树冠 088 · 中庭树群",-5.90,-8.27,5.46,.91),
        ("树冠 087 · 中庭树群",.91,-7.72,5.26,.92),
        ("为学 · 绿篱 ·.033",-5.86,-7.96,1.68,1.12),
        ("为学 · 绿篱 ·.034",-3.03,-7.45,1.44,1.27),
        ("为学 · 绿篱 ·.031",2.56,7.37,1.16,1.04),
        ("为学 · 绿篱 ·.032",5.47,7.89,1.25,1.16),
    ]:
        alter_tree(*entry)
    bpy.context.view_layer.update()


def edge_plants():
    r=court_rng.uniform
    shrubs=[]
    canopy=[]
    def set_plant(x,y,z,w,d,h,variant):
        shrubs.append(((x,y,z),(0,0,r(-.31,.31)),(w,d,h),variant))
    # Closely clipped, connected evergreen silhouettes south of the flower bed.
    for x,y,h,w in [(-6.3,-8.06,4.66,2.13),(-3.76,-7.86,5.16,2.39),
                    (-1.0,-7.67,4.96,2.37),(1.56,-7.7,4.74,2.09),
                    (4.5,-7.78,4.43,2.12),(6.76,-8.32,3.88,1.91)]:
        for j in range(112):
            # Use real twig fans at leaf scale. Their base points up the
            # local Z axis. Splay the outer fans from the tree centre.
            a=j*2.399
            t=r(.12,.92) if j%4==0 else r(.83,1.0)
            z=r(-.92,.97)
            ring=sqrt(1-z*z)*t
            x1,y1=x+w*cos(a)*ring,y+1.62*sin(a)*ring
            z0=.56*h+.34*z*h
            scale=r(.39,.71)
            canopy.append(((x1,y1,z0),(0,acos(z),a),(scale,scale,.81*scale),j%8))
        for j in range(12):
            set_plant(x+r(-1.21,1.19),y+1.83+r(-.24,.23),.015,
                      r(.43,.91),r(.57,1.05),r(.41,1.15),j%5)
    # Flank the rocks with low sprays, leaving their principal faces exposed.
    for x,y,z,h in [(-9.04,-5.39,.025,1.59),(-9.46,-5.31,.024,.99),
                    (-10.01,-6.18,.025,.91),(1.48,-1.21,.369,1.22),
                    (.21,-.93,.369,.92),(2.36,.69,.369,.74),(-.29,.91,.369,1.08)]:
        for j in range(5):
            set_plant(x+r(-.24,.24),y+r(-.23,.23),z,r(.33,.77),r(.38,.64),h*r(.61,1.04),8+j%4)
    garden_group("常绿树下缘与石隙植丛","西园 · 林下阔叶灌丛",shrubs)
    garden_group("常绿树冠外层细枝","西门阔叶 · 北排 089 · 叶冠",canopy)
    low=[]
    for j in range(230):
        x,y=r(-.95,3.71),r(-1.9,1.94)
        if ((x-1.31)/2.53)**2+(y/2.01)**2<1:
            k=r(.45,1.01)
            low.append(((x,y,.366),(0,0,r(0,tau)),(k,k,r(.48,1.07)),j%5))
    for j in range(150):
        x,y=r(-10.98,-8.13),r(-6.65,-4.85)
        if ((x+9.56)/1.56)**2+((y+5.79)/.97)**2<1:
            k=r(.26,.67)
            low.append(((x,y,.022),(0,0,r(0,tau)),(k,k,r(.33,.76)),j%5))
    garden_group("花池地被与峰脚小叶","西园 · 台地到水岸的常绿地被",low)


def maple_and_lawn():
    r=court_rng.uniform
    up=Vector((0,0,1))
    wood=Mesh13()
    leaves=[]
    def polar(a,d,z):
        return Vector((d*cos(a),d*sin(a),z))
    # Fan leaves under the dark hedge in 65 L and the opposite walk.
    for x,y in [(-7.42,-6.62),(-5.16,-5.84),(-4.18,-5.87),(-2.09,-5.77),
                (-.47,-5.97),(1.3,-5.93),(3.19,-5.67),(5.01,-5.72),(7.16,-6.25)]:
        root=Vector((x,y,.017))
        for i in range(14):
            a=i*2.399
            at=root+polar(a,r(.22,.46),r(.31,.92))
            wood.tube([root,at],[.014,.007],"棕榈叶5",5)
            rise=r(.1,.48)
            size=r(.29,.58)
            for j in range(19):
                b=a+(j-9)*.126
                side=polar(b+pi/2,.019,0)
                mid=at+polar(b,size*.54,rise*.56)
                tip=at+polar(b,size*r(.89,1.1),rise-r(.08,.32))
                wood.fill([at,mid-side,mid+up*.011,mid+side,tip],
                          [(0,1,2),(0,2,3),(1,4,2),(2,4,3)],"棕榈叶"+str(j%3 if i%3 else 5))
    # A low woody spray breaks the joint between the front slabs in both photographs.
    for j in range(12):
        foot=Vector((-9.25,-5.28,.018))
        tip=foot+polar(j*2.4,r(.24,.63),r(.81,1.49))
        wood.tube([foot,foot.lerp(tip,.56)+up*.19,tip],[.015,.008,.002],"滨水 · 纵裂老树皮",6)
        for b in range(8):
            start=foot.lerp(tip,r(.55,.98))
            end=start+polar(r(0,tau),r(.17,.48),r(.06,.31))
            wood.tube([start,end],[.004,.001],"滨水 · 纵裂老树皮",4)
            for i in range(10):
                v=start.lerp(end,(i+.3)/10)
                a=i*2.399+j
                u=polar(a,r(.053,.13),r(-.03,.07))
                w=polar(a+pi/2,r(.013,.033),0)
                wood.fill([v,v+u*.44-w,v+u*.56+up*.01,v+u*.51+w,v+u],
                          [(0,1,2),(0,2,3),(1,4,2),(2,4,3)],"黄杨 · 日照嫩叶 · %02d"%(1+i))
    # Visible multi-stem trees beyond the lawn in 65 F. No new stems on
    # the pebble walk or on the tile surround. Keep a gap to the end wall.
    for x,y,h,w in [(-12.48,-11.32,4.99,2.13),(-14.96,-12.82,4.62,2.07),
                    (-17.74,-10.58,4.33,1.91)]:
        p=Vector((x,y,-.039))
        assert not path_at(x,y,.23),("Maple foot on path",x,y)
        trunk=[p,p+Vector((.03,-.04,.41)),p+Vector((-.11,.04,1.02)),p+Vector((.06,.09,1.43))]
        wood.tube(trunk,[.132,.093,.077,.057],"滨水 · 纵裂老树皮",12)
        for i in range(12):
            a=2.399*i+r(-.21,.21)
            o=trunk[1+i%3]
            length=w*(1-.039*i)*r(.83,1.06)
            tip=p+polar(a,length,h*(.49+i*.036))
            mid=o.lerp(tip,.49)+polar(a+.9,.19,.23)
            branch=[o,mid,mid.lerp(tip,.58)+polar(a-.95,.15,.09),tip]
            wood.tube(branch,[.053,.033,.017,.005],"滨水 · 纵裂老树皮",8)
            for j in range(9):
                root=branch[1].lerp(tip,r(.1,1))
                end=root+polar(a+r(-1.74,1.74),r(.33,.78),r(.02,.55))
                wood.tube([root,root.lerp(end,.53)+up*.115,end],[.014,.007,.003],"滨水 · 纵裂老树皮",5)
                for k in range(7):
                    start=root.lerp(end,r(.26,1.04))
                    end2=start+polar(r(0,tau),r(.13,.44),r(-.18,.25))
                    if end2.x>-11.19 and end2.y<-11.71: continue
                    wood.tube([start,end2],[.0038,.001],"滨水 · 纵裂老树皮",4)
                    f=r(.66,1.19)
                    leaves.append((end2,(r(-.37,.29),r(-.41,.35),r(0,tau)),(f,f,f),k))
    grass=[]
    for j in range(2850):
        x,y=r(-17.38,-7.48),r(-12.26,-.96)
        if x>-11.09 and y<-11.76: continue
        if path_at(x,y,.18): continue
        f=r(.38,1.19)
        grass.append(((x,y,.026),(0,0,r(0,tau)),(f,f,r(.36,.86)),j%6))
        if y<-7 or j%4==0:
            a=r(0,tau)
            ll=polar(a,r(.038,.107),.003)
            ww=polar(a+pi/2,r(.01,.036),0)
            p=Vector((x,y,r(.031,.041)))
            wood.fill([p,p+ll*.4+ww,p+ll*.51+up*.007,p+ll*.53-ww,p+ll],
                      [(0,2,1),(0,3,2),(1,2,4),(2,3,4)],"西园 · 枯叶 %d"%(j%5))
    tag="为学中庭 · 红枫分枝与草上落叶"
    assign13(tag,wood.mesh(tag),W)
    garden_group("林缘红枫掌状叶","西园 · 亭前红枫与掌状叶",leaves)
    garden_group("卵石路两侧草丛","西园 · 草坪剪草与路边草层",grass)


def path_at(x,y,margin):
    # Test against the actual corrected path, including the fork.
    for a,b in ((0,0),(margin,0),(-margin,0),(0,margin),(0,-margin)):
        if court_walk.ray_cast(Vector((x+a,y+b,1)),Vector((0,0,-1)),1.1)[0] is not None:
            return True
    return False


from mathutils.bvhtree import BVHTree
walk=s.objects["路网 · 中西天井卵石路"]
walk_xf=inv@walk.matrix_world
court_walk=BVHTree.FromPolygons([walk_xf@v.co for v in walk.data.vertices],
                               [tuple(f.vertices) for f in walk.data.polygons])
align_bed()
edge_plants()
maple_and_lawn()
bpy.context.view_layer.update()
