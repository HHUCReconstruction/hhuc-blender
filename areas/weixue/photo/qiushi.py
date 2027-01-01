"""Qiushi Road in the surveyed W frame. Heights and forks are fitted, not measured.
P25/26 here are filenames (25-全景 and 26-全景), not the panorama list offsets.
"""
import bpy
import bmesh
from mathutils import Vector
from random import Random
from math import cos, sin

# From the library southwards: two wells north of the Renwen entrance, then
# six from sign 10 to the turning. The white trunks coincide in the opposing
# view 英才楼-为学楼路口. Two roots had been fitted to the hedge behind them.
QS_NORTH = "25、26 全景 / 为学楼前门1外、英才楼-为学楼路口 / 2022-11-18 正门"
QS_SOUTH = "31 全景 / 英才楼入口1、英才楼-为学楼路口"
QS_EXISTING = {
    144: ("Q01","Q","求是路牌与投光灯之间"),
    160: ("Q02","Q","长椅前，秋照留有少量黄色"),
    146: ("Q05","Q","开口南侧，后方常绿树冠分离"),
    161: ("Q06","Q","转角灯杆旁"),
    145: ("林01","Q","位于人行道后，非前排树池"),
    147: ("西01","Q","转角西侧白干"),
    148: ("西02","Q","楼角北侧"),
    149: ("西03","Q","路口看西侧，局部遮挡"),
    151: ("西04","Q","窗墙北端，位置沿用"),
    152: ("西05","Q","窗下麦冬丛"),
    153: ("西06","Q","窗墙前，冬季疏枝"),
    154: ("西07","Y","停车线旁黄绿混冠"),
    155: ("西08","Q","南向逆光，局部遮挡"),
    131: ("西09","Q","南端林缘，树位沿用，物候推定"),
}
# Name, secondary bough if present, field ID, habit, height, two radii,
# first fork, eccentricity and azimuth. Paired crowns share one trunk.
QS_NEW = (
    ("花砖路 · 行道树",None,"北01","Q",10.26,3.51,3.78,3.13,.26,-.19,25),
    ("tree_small_02.181",None,"Q03","Q",9.88,3.46,3.19,3.26,.19,.18,305),
    ("tree_small_02.180",None,"Q04","Q",9.27,3.19,3.67,2.86,-.14,-.25,115),
    ("英才楼 · 深绿树冠.004","英才楼 · 复冠.001","东01","Q",9.35,3.15,3.75,2.68,.32,.28,316),
    ("英才楼 · 深绿树冠.011","英才楼 · 复冠.008","东02","Y",9.58,3.6,3.39,2.99,-.36,.13,27),
    ("英才楼 · tree_small树冠.007","英才楼 · 复冠.009","东03","Y",9.39,3.26,3.18,2.61,.32,-.12,166),
    ("英才楼 · 深绿树冠.012",None,"东04","Q",8.51,2.86,3.27,3.04,.08,.32,228),
    ("英才西门 · 行道树 1",None,"东05","Q",8.97,2.71,3.48,3.33,-.31,.25,21),
    ("英才西门 · 行道树 2",None,"东06","Y",8.42,3.27,3.09,2.59,.29,-.39,264),
    ("英才西门 · 行道树 3",None,"东07","Y",8.73,3.51,2.98,2.78,.11,.19,92),
    ("英才楼 · 深绿树冠.013",None,"东08","Y",9.08,3.47,3.29,2.6,-.27,.26,136),
    ("英才楼 · 深绿树冠.014","英才楼 · 复冠.010","东09","Y",9.85,3.96,3.91,2.86,.28,.37,335),
)
QS_WELLS = {"Q03":(67.96,47.57), "Q04":(67.84,42.01)}


class QiushiTree(WXTree):
    def section(self, ob, world, offset, label, evidence):
        self.xyz = np.asarray(self.xyz)+np.array(offset)
        self.install(ob,world,"求是独株 · "+self.tag+" "+label)
        ob["求是树位"],ob["冠形"],ob["树群依据"] = self.tag,self.kind,evidence
        ob["求是部位"] = label


def qs_foot(ob, world, paint, well):
    """Cut the paint line into the new bark. Never leave a second, straight trunk."""
    xf = world.inverted() @ ob.matrix_world
    back = xf.inverted()
    x,y,z = xf.translation
    mesh = ob.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.transform(xf)
    low = [f for f in bm.faces if f.material_index==0 and min(v.co.z for v in f.verts)<1.55]
    geom = low+list({e for f in low for e in f.edges})+list({v for f in low for v in f.verts})
    height = 1.18+.068*sin(y)
    bmesh.ops.bisect_plane(bm,geom=geom,dist=.00001,plane_co=(0,0,height),plane_no=(0,0,1))
    slot = len(mesh.materials)
    mesh.materials.append(bpy.data.materials[paint])
    for f in bm.faces:
        if f.material_index==0 and f.calc_center_median().z<height:
            f.material_index=slot
    if well:
        # Cover the masonry subbase and bury the root flare in the topsoil.
        for mat in ("校道 · 林下腐殖土","英才 · 旧花岗岩边石","校道 · 麦冬 0","校道 · 麦冬 1","校道 · 麦冬 2"):
            mesh.materials.append(bpy.data.materials[mat])
        def block(a,b,w,d,h,k):
            verts = bmesh.ops.create_cube(bm,size=1)['verts']
            for v in verts:
                u,r,s = v.co
                v.co = (x+a+w*u,y+b+d*r,.100+h*(s+.5))
            for v in verts:
                for face in v.link_faces:
                    face.material_index = slot+k
        block(0,0,1.27,1.27,.088,1)
        for sign in (-1,1):
            for j in range(-1,2):
                block(sign*.666,j*.469,.073,.466,.118,2)
                block(j*.421,sign*.666,.417,.073,.118,2)
        rand = Random(round(391*y))
        for i in range(175):
            a = i*2.4
            r = rand.uniform(.21,.555)
            p = Vector((x+r*cos(a),y+r*sin(a),.185))
            for j in range(8):
                a = rand.uniform(0,6.28)
                u,v = Vector((cos(a),sin(a),0)),Vector((-sin(a),cos(a),0))*.009
                h = rand.uniform(.135,.264)
                reach = rand.uniform(.06,.154)
                before = None
                for t in (0,.45,.81,1.):
                    center = p+u*(t*t*reach)+Vector((0,0,h*t*(1.8-t)))
                    pair = [bm.verts.new(center+v*c*(1.01-t*t)) for c in (-1,1)]
                    if before:
                        f = bm.faces.new(before+pair[::-1])
                        f.material_index = slot+3+(i+j)%3
                    before = pair
    bm.transform(back)
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()


def qs_apply(world):
    objects = bpy.context.scene.objects
    edits = []
    for ob in objects:
        number = ob.get("为学树号")
        if number not in QS_EXISTING:
            continue
        tag,kind,anchor = QS_EXISTING[number]
        assert ob.data.users==1 and len(ob.data.materials)==3
        for i in range(2):
            ob.data.materials[i+1]=rs_material(kind,i)
        ob["冠形"],ob["求是树位"] = kind,tag
        ob["树群依据"] = (QS_SOUTH if tag.startswith("西") else QS_NORTH)+" / "+anchor
        edits.append(ob.name)
    for i,(name,second,tag,*profile) in enumerate(QS_NEW):
        ob = objects[name]
        if tag in QS_WELLS:
            ob.location = world @ Vector((*QS_WELLS[tag],.138))
            bpy.context.view_layer.update()
        group = [ob,objects[second]] if second else [ob]
        tree = QiushiTree((2050+i,*profile))
        tree.tag = tag
        tree.build(group,world,QS_SOUTH if tag.startswith("东") else QS_NORTH)
        qs_foot(ob,world,"英才 · 树干石灰水" if tag.startswith("东") else "水池边 · 树干刷白",tag in QS_WELLS)
        edits.extend(q.name for q in group)
    # North light: preserve its hand-fitted low branch skeleton and UVs.
    ob=objects["投光灯旁 · 行道树"]
    ob.data=ob.data.copy()
    ob.data.name="求是独株 · 北02"
    ob["求是树位"],ob["冠形"],ob["树群依据"]="北02","Q",QS_NORTH
    for i,m in enumerate(ob.material_slots):
        ob.data.materials[i]=m.material
        m.link='DATA'
    ob.data.materials[1]=rs_material("Q",1)
    edits.append(ob.name)
    return edits


def qs_walk(world):
    # P26 and the April 27 ground clips show one run of pale tiled pavement
    # behind the six wells. Finish at the actual end of the Renwen tiles.
    objects=bpy.context.scene.objects
    north=objects["临街 · 米白小方砖、红花格、路沿及雨水口"]
    xf=world.inverted() @ north.matrix_world
    edges=[xf @ v.co for v in north.data.vertices]
    join=min(v.y for v in edges if v.x>67.3 and .15<v.z<.16)
    assert 50.78<join<51.,join
    obj=objects["若水广场 · 南北沿街树池与步道接头"]
    mesh=obj.data
    assert mesh.users==1
    bm=bmesh.new()
    bm.from_mesh(mesh)
    xf=world.inverted() @ obj.matrix_world
    bm.transform(xf)
    # Retain the crossfall to the earlier corner. Remove the redundant
    # downhill return into the strip which used to be filled with grass.
    for v in bm.verts:
        x,y,z=v.co
        if 66.56<x<71.05 and 37.98<y<41.301 and z>.001:
            v.co.z+=.133*(y-37.98)/(41.3-37.98)
    def slab(points,material):
        face=bm.faces.new([bm.verts.new(p) for p in points])
        slot=mesh.materials.find(material)
        if slot<0:
            slot=len(mesh.materials)
            mesh.materials.append(bpy.data.materials[material])
        face.material_index=slot
    stone="校道 · 路缘石"
    rng=Random(1959)
    def rect(a,b,y,v,z,mat):
        slab([(a,y,z),(b,y,z),(b,v,z),(a,v,z)],mat)
    start=41.3
    # Taper only the landward side to meet the older, narrower paving.
    for a,b,w,t in ((start,48.,71.04,71.04),(48.,join,71.04,69.67)):
        slab([(66.692,a,.149),(w,a,.149),(t,b,.149),(66.692,b,.149)],"英才 · 砖缝")
        slab([(w,a,.005),(t,b,.005),(t,b,.149),(w,a,.149)],stone)
        rows=round((b-a)/.15)
        for j in range(rows):
            y=a+(b-a)*j/rows+.003
            v=a+(b-a)*(j+1)/rows-.003
            width=w+(t-w)*j/rows
            for k in range(29):
                x=66.695+k*.15
                m="英才 · 赭红十字砖" if abs((j+4)%12-6)+abs(k-9)==1 else "英才 · 广场方砖"+str(rng.randrange(4))
                points=[(x,y,.154),(x+.144,y,.154),(x+.144,v,.154),(x,v,.154)]
                if x+.144>width-.003:
                    if x>=width-.003:
                        break
                if t<w:
                    # Clip the edge crossing each grout line independently.
                    side=lambda p:w+(t-w)*(p[1]-a)/(b-a)-p[0]-.002
                    clipped=[]
                    for p,q in zip(points,points[1:]+points[:1]):
                        u1,u2=side(p),side(q)
                        if u1>=0:
                            clipped.append(p)
                        if (u1<0)!=(u2<0):
                            clipped.append(Vector(p).lerp(Vector(q),u1/(u1-u2)))
                    points=clipped
                if len(points)>2:
                    slab(points,m)
    for j in range(13):
        a=start+(join-start)*j/13
        b=start+(join-start)*(j+1)/13
        rect(66.57,66.692,a,b,.157,stone)
        slab([(66.57,a,-.01),(66.57,a,.157),(66.57,b,.157),(66.57,b,-.01)],stone)
    bm.transform(xf.inverted())
    bm.to_mesh(mesh)
    bm.free()
    mesh.update()
    obj["求是路铺地北端"]=join
    edits=[obj.name]
    # Trim the oversized instanced hedge back to the landward edge. Keep
    # the other occurrences of those shared meshes untouched.
    for i,n in enumerate((321,305,335,353,311,333,323)):
        ob=objects["绿篱 · 修剪灌木.%03d"%n]
        tr=world.inverted() @ ob.matrix_world
        x,y,z=tr.translation
        assert 69<x<72.1 and 43<y<48
        scale=(.31,.33,.35,.3,.39,.38,.34)[i]
        me=ob.data.copy()
        me.name="求是路 · 绿篱退界 %02d"%i
        mat=Matrix.Translation((72.19+.1*sin(i),42.16+i*.99,-.018))
        mat=mat @ Matrix.Scale(scale,4) @ tr.to_3x3().to_4x4()
        # Keep a continuous 1.55 m clear strip even at the two largest bushes.
        mn=min((mat @ Vector(p)).x for p in ob.bound_box)
        mat.translation.x+=max(0.,70.98-mn)
        me.transform(tr.inverted() @ mat)
        ob.data=me
        edits.append(ob.name)
    return edits


qs_edits = qs_apply(W) + qs_walk(W)
