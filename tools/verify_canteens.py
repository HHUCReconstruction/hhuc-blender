"""Blender background check of the five dining sets, doors and all six storey transitions."""
from math import atan2, pi
import bpy
import bmesh
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree


def pose(x=0, y=0, angle=0):
    return Matrix.Translation((x,y,0)) @ Matrix.Rotation(angle,4,'Z')


def verify_canteens():
    campus=pose(0,13.78,-.123).inverted()@pose(89.5,-71.3,atan2(.844,.536))@pose(-63,159,-pi/2)
    river,sea=campus@pose(54.63,183.17),campus@pose(341.4,206.9)
    scene=bpy.context.scene
    groups={c.name[:2]:c for c in bpy.data.collections if c.name[:3] in ('91 ','92 ','93 ')}
    tables={}
    bvhs=[]
    for group in groups.values():
        for ob in group.objects:
            if ob.type!='MESH' or ob.hide_render:continue
            if ob.get('餐桌式样'):
                style=ob['餐桌式样']
                assert style not in tables and ob['每桌座位']==4
                assert abs(ob.location.z-(.674 if style=='yellow' else 5.129 if style=='bench' else
                           .596+4.381*('mint','round','wood').index(style)))<.004,ob.name
                tables[style]=ob['餐桌组数']
            bvhs.append((ob.name,ob.matrix_world.inverted(),BVHTree.FromObject(ob,bpy.context.evaluated_depsgraph_get(),deform=True,cage=False)))
    assert set(tables)=={'yellow','bench','mint','round','wood'}
    assert min(tables.values())>10
    lamps=[o for o in scene.objects if o.name.startswith('食堂室内 · ')]
    assert len(lamps)==70 and all(o.data.animation_data.drivers for o in lamps)
    for m in ('灰底细粒水磨石','象牙米抛光砖','奶油色耐火板'):
        mat=bpy.data.materials['食堂实材 · '+m]
        assert {node.label for node in mat.node_tree.nodes if node.type=='TEX_IMAGE' and node.image.packed_file}=={'HHUC_D','HHUC_N','HHUC_R'}
    for key in ("heyuan","haiyuan","feature","murals","identity","minzu","fascias","lightboxes","upper","riverline"):
        assert bpy.data.images["dn_"+key+".png"].packed_file
    # The sloping flags are viewed from the reverse. Count the triangles on the
    # dining side of the cloth and verify their winding, not just the presence of yellow.
    for story,count in (("一楼",10),("二楼",12)):
        ob=scene.objects["河苑 · "+story+"档口、柱网与方格吊顶"]
        local=river.inverted()@ob.matrix_world
        mesh=ob.data
        visible=[p for p in mesh.polygons if mesh.materials[p.material_index].name=="河苑 · 轮架黄漆"
                 and len(p.vertices)==3 and abs((local@p.center).y-11.5348)<.00025]
        assert len(visible)==50*count and all((local.to_3x3()@p.normal).y<-.99 for p in visible),(
            story,len(visible))
    # Count physical service-window badges, not just the number in the scene metadata.
    for level in range(3):
        ob=scene.objects[f"海苑 · {level+1}楼抛光砖、嵌机和柱缝"]
        assert ob["售餐窗组数"]==(1 if level==2 else 6)
        local=sea.inverted()@ob.matrix_world
        mesh=ob.data
        printed=[]
        badges=[]
        upper=[]
        plinths=[]
        for poly in mesh.polygons:
            material=mesh.materials[poly.material_index].name
            pt=local@poly.center
            if material=="餐厅印刷 · 食堂彩色门楣":
                printed.append((pt.x,mesh.uv_layers.active.data[poly.loop_start].uv.y))
            if level==1 and material=="餐厅印刷 · 二楼饮品和橙色门楣":
                upper.append((pt.x,mesh.uv_layers.active.data[poly.loop_start].uv.y))
            if level==1 and abs(pt.z-5.128)<.0003 and .35<poly.area<.36 and poly.normal.z>.99:
                plinths.append((round(pt.x,2),round(pt.y,2)))
            if material=="食堂 · 排队贴" and abs(pt.z-(2.61+level*4.381))<.002:
                if abs(pt.y-(3.407 if level else 3.406))<.0002:
                    badges.append(pt.x)
        assert len(printed)==(1,3,0)[level],printed
        if level==1:
            assert [int((1-v-.01)*6) for x,v in sorted(printed)]==[0,0,1]
            assert [int((1-v-.01)*4) for x,v in sorted(upper)]==[0,1,2],upper
            assert -10.4<upper[0][0]<-10.19 and len(plinths)==15,(upper,plinths)
            assert sorted(plinths)==sorted((round(i*4.976,2),y)
                for y,n in ((-.61,3),(-6.56,2),(-10.72,1)) for i in range(-n,n+1)),plinths
        if level<2:
            expected=[(j-2.5)*4.976+k*1.472+.133 for j in range(6) for k in (-1,0,1)]
            assert len(badges)==len(expected) and all(abs(a-b)<.001 for a,b in zip(sorted(badges),expected)),badges
    # Sample each tread and the return landing in both towers, including the first
    # and last riser. An unobstructed centreline by itself cannot detect missing steps.
    for side,base in (("西",sea@pose(-28.08,-9.82)),("东",sea@pose(24.65,4.87,pi))):
        ob=scene.objects["海苑 · "+side+"梯一至三楼"]
        local=ob.matrix_world.inverted()@base
        for lo in (.596,4.977):
            for i in range(29):
                if i==28:
                    x,y,z=0,.87,lo+4.381/2
                else:
                    x=-.9 if i<14 else .9
                    y=1.89+.3*(13-i if i<14 else i-14)
                    z=lo+(i+1)*4.381/28
                start=local@Vector((x,y,z+.07))
                hit,pt,_,_=ob.ray_cast(start,Vector((0,0,-1)),distance=.14)
                assert hit and abs((local.inverted()@pt).z-z)<.002,(side,i,z)
    print("DINING VERIFIED 36 numbered windows, 112 treads, 4 landings",flush=True)
    # Check the actual cross sections at the lip and near the wall, plus the
    # shared valley and winding. A front-only ribbon must not pass this check.
    for suffix,base in (("南面双拱雨篷",river@pose(-35.2,0)),
                        ("东面双拱与侧窗",river@pose(0,35.672,pi/2))):
        ob=scene.objects["河苑 · "+suffix]
        mesh=ob.data
        xf=base.inverted()@ob.matrix_world
        coords=[xf@v.co for v in mesh.vertices]
        for name,sign in (("长廊 · 黛瓦",1),("门厅 · 天花",-1)):
            panels=[p for p in mesh.polygons if mesh.materials[p.material_index].name==name]
            assert len(panels)>=80 and all(p.normal.z*sign>.02 for p in panels),(suffix,name,len(panels))
        # The door lintel overlaps this bounding box. Follow only the connected
        # vault from the valley and check both halves of that same mesh island.
        bm=bmesh.new()
        bm.from_mesh(mesh)
        try:
            start,=[v for v in bm.verts if abs(coords[v.index].x)<.0003
                    and abs(coords[v.index].y+1.693)<.0003 and 3.48<coords[v.index].z<3.51]
            pending=[start]
            vault=[]
            while pending:
                v=pending.pop()
                if v.tag:continue
                v.tag=True
                vault.append(coords[v.index])
                for edge in v.link_edges:
                    assert edge.is_manifold and edge.is_contiguous,(suffix,v.index)
                    pending.append(edge.other_vert(v))
        finally:
            bm.free()
        for depth in (-1.693,-1.604,.008):
            for x in (-1.156,1.156):
                crown=sorted(v.z for v in vault if abs(v.x-x)<.0003 and abs(v.y-depth)<.0003)
                assert len(crown)==2 and abs(crown[1]-4.334)<.0003,(suffix,x,depth,crown)
                assert abs(crown[1]-crown[0]-.190)<.0003,(suffix,x,depth,crown)
            valley=[v for v in vault if abs(v.x)<.0003 and abs(v.y-depth)<.0003 and 3.48<v.z<3.51]
            assert len(valley)==1,(suffix,depth,valley)
    print("RIVER ARCHES 4 crowns, 190 mm deep, closed fascia and soffits",flush=True)
    # Measure the built meshes in building coordinates after loading the file.
    for ch in "河苑餐厅":
        ob=scene.objects["河苑餐厅 · 立体字 "+ch]
        xf=river.inverted()@ob.matrix_world
        xs=[(xf@v.co).x for v in ob.data.vertices]
        assert abs(min(xs)+.002)<.0002 and abs(max(xs)-.036)<.0002,(ch,min(xs),max(xs))
    ob=scene.objects["河苑 · 真窗墙裙与双梯洞口"]
    mesh=ob.data
    xf=river.inverted()@ob.matrix_world
    uv=mesh.uv_layers.active.data
    floors=0
    for face in mesh.polygons:
        m=mesh.materials[face.material_index].name
        if m!="食堂实材 · 灰底细粒水磨石" or face.normal.z<.99:continue
        pts=[xf@mesh.vertices[i].co for i in face.vertices]
        z=pts[0].z
        assert min(abs(z-.674),abs(z-5.129))<.00005
        assert max(abs(q.z-z) for q in pts)<.00001
        for j,q in zip(face.loop_indices,pts):
            assert (uv[j].uv-q.xy).length<.0002,(face.index,uv[j].uv,q)
        floors+=1
    assert floors>4
    for face in mesh.polygons:
        if face.normal.z<.99:continue
        pts=[xf@mesh.vertices[i].co for i in face.vertices]
        # Horizontal slabs and ceiling panels must terminate inside the wall skin.
        if min(abs(pts[0].z-z) for z in (4.324,5.129,8.791))<.0001 and face.area>3:
            assert min(v.x for v in pts)>-45.99 and max(v.x for v in pts)<-.01,face.index
            assert min(v.y for v in pts)>.01 and max(v.y for v in pts)<39.59,face.index
    feet=0
    for label,z in (("一楼黄色弯板连桌",.674),("二楼蓝色连体长凳桌",5.129),
                    ("民族餐厅白桌与蓝色连凳",.674)):
        ob=scene.objects["河苑 · "+label]
        xf=river.inverted()@ob.matrix_world
        count=sum(1 for v in ob.data.vertices if abs((xf@v.co).z-z)<.00001)
        assert count==16*ob["餐桌组数"],(label,count)
        feet+=count//4
    print("RIVER FLOORS",floors,"FEET",feet,"LETTER BACK -2 mm FACE +36 mm",flush=True)
    checks=[]
    def test(label,xf,a,b):
        checks.append((label,xf@Vector(a),xf@Vector(b)))
    for xf,start,end,name,z in (
        (river@pose(-4.5,4.5,pi/4),(0,-3),(0,6.3),'河苑正门',.674),
        (river,(-35.76,-1.5),(-35.76,3.4),'河苑南门',.674),
        (river,(3.11,34.528),(-7.29,34.528),'河苑民族餐厅东门',.674),
        (sea,(0,-17),(0,2.71),'海苑正门',.596),
        (sea,(-24.88,-12.6),(-24.88,-2.37),'海苑西门',.596),
        (sea,(19.7,-2.07),(24.31,-2.07),'海苑东门',.596),
        (sea,(19.57,-1.306),(16.47,-1.306),'海苑东侧餐厅门',.596)):
        for h in (.25,.89,1.56,1.95):
            test(name,xf,(*start,z+h),(*end,z+h))
    for base,levels,rev,name in [
        (river@pose(-11.6,.32),(.674,5.129),1,'河苑南梯'),
        (river@pose(-.32,11.6,pi/2),(.674,5.129),-1,'河苑东梯'),
        (sea@pose(-28.08,-9.82),(.596,4.977,9.358),1,'海苑西梯'),
        (sea@pose(24.65,4.87,pi),(.596,4.977,9.358),1,'海苑东梯')]:
        for lo,hi in zip(levels,levels[1:]):
            mid=(lo+hi)/2
            for dx in (-.32,0,.32):
                left,right=-rev*.9+dx,rev*.9+dx
                for h in (.5,.92,1.78):
                    path=[(left,6.52,lo+h),(left,5.94,lo+h),(left,1.74,mid+h),
                          (left,.87,mid+h),(right,.87,mid+h),(right,1.74,mid+h),
                          (right,5.94,hi+h),(right,6.52,hi+h)]
                    for a,b in zip(path,path[1:]):test(name,base,a,b)
    for z in (4.977,9.358):
        for h in (.37,1.31,1.86):
            for a,b in ((-27.8,-15.85),(15.8,24.18)):
                if z==4.977 and a<0:
                    # The sliding door has fixed sidelights. Step off the landing towards its clear half.
                    for dx in (-.32,0,.32):
                        path=[(a,-1.725+dx),(-20.33+dx,-1.725+dx),(-20.33+dx,dx),(b,dx)]
                        for p,q in zip(path,path[1:]):test("海苑二楼西梯玻璃门",sea,(*p,z+h),(*q,z+h))
                else:
                    test('海苑楼上连廊',sea,(a,-1.725,z+h),(b,-1.725,z+h))
    for h in (.37,1.19,1.82):
        path=[(-3.514,15.78),(-3.514,22.19),(-1.15,22.19),(-1.15,23.232),
              (-3.16,23.232),(-3.16,24.303)]
        for a,b in zip(path,path[1:]):
            test('河苑彩绘墙东侧过道',river,(*a,5.129+h),(*b,5.129+h))
        test('河苑超市入口',river,(-7.37,14.229,.674+h),(-2.58,14.229,.674+h))
        # The central column occupies x=0. Check both entrances and both aisles
        # seen from the queue, at the edges as well as the centre of each path.
        for offset in (-.278,0,.278):
            y=.669+offset
            for x in (-15.85,15.8):
                test("海苑二楼梯厅转角",sea,(x+offset,offset if x<0 else -1.725,4.977+h),(x+offset,y,4.977+h))
            test("海苑二楼排队区",sea,(-15.85,y,4.977+h),(15.8,y,4.977+h))
            for x,end in ((-6.86,-10.39),(-.736,-11.25)):
                test("海苑二楼弧窗与饮品柜通道",sea,(x+offset,y,4.977+h),(x+offset,end,4.977+h))
            # The tea counter is on the window side of the second row.
            test("海苑二楼饮品柜转角",sea,(-6.86,-7.15+offset,4.977+h),(-9.25,-7.15+offset,4.977+h))
            test("海苑二楼饮品柜",sea,(-9.25+offset,-7.15,4.977+h),(-9.25+offset,-8.418,4.977+h))
    for y in (33.995,35.065):
        for h in (.96,1.82):
            test("民族餐厅双扇门净宽",river,(2.5,y,.674+h),(-6.8,y,.674+h))
    for y in (34.528,36.87):
        test("东面双拱净空",river,(3.1,y,2.47),(1.77,y,3.37))
    assert "河苑 · 西侧双拱入口" not in scene.objects
    assert "河苑 · 民族餐厅西拱门与内隔墙" not in scene.objects
    # The old opening by the pool must have real masonry below the sill.
    for y in (8.58,9.779,10.923):
        name,inv,acc=next(row for row in bvhs if row[0]=="河苑 · 真窗墙裙与双梯洞口")
        a,b=[inv@river@Vector((x,y,1.12)) for x in (-46.3,-45.6)]
        assert acc.ray_cast(a,(b-a).normalized(),(b-a).length)[0] is not None
    tables_ne=scene.objects["河苑 · 民族餐厅白桌与蓝色连凳"]
    to_local=river.inverted()@tables_ne.matrix_world
    assert tables_ne["餐桌组数"]==12
    assert all(-7.65<p.x<-.24 and 28.24<p.y<37.8 for p in
               (to_local@v.co for v in tables_ne.data.vertices))
    blocked=[]
    for name,a,b in checks:
        for ob,inv,acc in bvhs:
            p,q=inv@a,inv@b
            hit=acc.ray_cast(p,(q-p).normalized(),(q-p).length)
            if hit[0] is not None:
                blocked.append((name,ob,round(a.z,2),tuple(round(v,3) for v in (sea.inverted()@inv.inverted()@hit[0]))))
    print('DINING TABLES',tables,'RAYS',len(checks),'BLOCKED',sorted(set(blocked)),flush=True)
    assert not blocked,blocked[:10]


if __name__=='__main__':
    verify_canteens()
