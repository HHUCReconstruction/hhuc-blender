"""Run on the saved campus. Check through-clearances and a complete water cycle."""
from math import atan2, pi
from pathlib import Path
import bpy
import numpy as np
from mathutils import Matrix, Vector


def verify_gardens():
    scene = bpy.context.scene
    obs = scene.objects

    def place(x, y, a):
        return Matrix.Translation((x,y,0)) @ Matrix.Rotation(a,4,"Z")

    plaza = place(0,13.78,-.123).inverted() @ place(89.5,-71.3,atan2(.844,.536))
    world = plaza @ place(-63,159,-pi/2)
    bridge = world @ place(-124.3222,9.8336,-.004)
    ob = obs["西园 · 池腰石桥与两端踏步"]
    assert 2.3 < ob["净跨 m"] < 2.6

    def hit(ob, xf, xyz, direction, length):
        mat = ob.matrix_world.inverted() @ xf
        return ob.ray_cast(mat@Vector(xyz), mat.to_3x3()@Vector(direction), distance=length)[0]

    for z in (.21,.61,1.11):
        assert not hit(ob,bridge,(-1.5,0,z),(1,0,0),3)
    assert hit(ob,bridge,(-1.5,0,1.35),(1,0,0),3)
    assert hit(ob,bridge,(-1.5,1.56,.34),(1,0,0),3)
    for name in ("南沿矮房 · 西小院转角","南沿矮房 · 三进小院、沿墙雨棚和铁皮披檐",
                 "南花廊 · 开口铁格与外挑藤架","南沿矮房 · 西端灰屋面"):
        for y in (-53.57,-53.22,-52.86):
            for z in (.26,1.1,1.99):
                assert not hit(obs[name],world,(-106,y,z),(-1,0,0),16), (name,y,z)
    for tree in obs:
        if tree.name.startswith("为学 · jacaranda"):
            p = world.inverted()@tree.matrix_world.translation
            assert not (-141<p.x<-98 and -50.76<p.y<-47.85),tree.name
    for label,minimum in (("西园 · 双湾岛状睡莲",1200),("乐水园 · 柳岸睡莲",240)):
        pads=obs[label]
        assert pads["浮叶"]>minimum and pads["睡莲花"]>0
        assert sum(m.get("薄片")=="pad" for m in pads.data.materials)>=4
        assert pads.data.uv_layers.active
    for label in ("为学楼西 · 镜水双湾","乐水园 · 东西相连的池塘"):
        water=obs[label].data.materials[0]
        p=next(n for n in water.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
        assert abs(p.inputs["IOR"].default_value-1.333)<.001
        assert p.inputs["Metallic"].default_value==0 and p.inputs["Normal"].is_linked
    for name,word in (("乐水园 · 校友题名石","乐水园"),("海苑 · 岸芷汀兰","岸芷汀兰"),
                      ("厚德楼 · 草坪题名石与原照金字","海纳百川")):
        ob = obs[name]
        assert ob["题字"] == word and 5<=ob["刻深 mm"]<=11 and ob["题面采样"]>1450
        me = ob.data
        assert len(me.vertices)>120000 and len(me.materials)==1
        images = {n.label:n.image for n in me.materials[0].node_tree.nodes if n.type=="TEX_IMAGE"}
        assert set(images)=={"HHUC_D","HHUC_N","HHUC_R"}
        assert all(i.packed_file and tuple(i.size)==(2048,2048) for i in images.values())
        uv = np.empty((len(me.loops),2),'f')
        me.uv_layers["Carved elevation"].data.foreach_get("uv",uv.ravel())
        assert np.isfinite(uv).all() and uv.min()>=0 and uv.max()<=1
        assert (uv[:,1]>.5).any() and (uv[:,1]<.5).any()
    assert obs["海苑 · 狭长河塘"].data.materials[0] == obs["乐水园 · 东西相连的池塘"].data.materials[0]
    # Looking into the garden from Ruoshui Road, the tree is on the left
    # of the stone, which faces the road. Keep the entire path mouth open.
    tablet = obs["乐水园 · 校友题名石"]
    frame = world.inverted() @ tablet.matrix_world
    tree = world.inverted() @ obs["乐水园 · 题石左前的小树"].matrix_world.translation
    x,y,z = frame.translation
    kerb = 69.527-(x-159)*.0165
    assert tree.x<x and kerb<tree.y<y and kerb+1<y<kerb+2.5
    assert abs(z-.175)<.01 and (frame.to_3x3() @ Vector((0,-1,0))).y<-.8
    corners = [frame @ Vector(p) for p in tablet.bound_box]
    assert 297<x<298.4 and max(p.x for p in corners)<300.3 and min(p.y for p in corners)>kerb
    assert min(p.z for p in corners)<.175<max(p.z for p in corners)
    for y in (67.42,67.93,68.52,69.56,70.1):
        for dx in (-.51,0,.51):
            origin = (287.02-.133*(y-67.4)+dx,y,1.)
            for block in ("两侧路缘 · 入口处留空","校道 · 路灯曲臂、双灯头和竖幅",
                          "若水路 · 林带边缘.071","若水路 · 林带边缘.072"):
                assert not hit(obs[block],world,origin,(0,0,-1),1.),(block,origin)
            assert hit(obs["乐水园 · 树荫红砖路及圆心拼花节点"],world,origin,(0,0,-1),1.),origin
    print("INSCRIPTIONS VERIFIED",flush=True)
    legacy=obs["水岸 · 缺刻和叶脉睡莲"].data
    assert len(legacy.vertices)>0 and all(v.co.x>=287 for v in legacy.vertices)
    panel=obs["西园 · 步雲橋阴刻题名栏板"]
    assert panel["题字"]=="步雲橋" and panel["刻深 mm"]==10
    assert hit(panel,bridge,(1.3,0,1.93),(-1,0,0),.51)
    assert not hit(panel,bridge,(0,0,1.6),(0,0,1),1.5)
    cranes=obs["西园 · 展翼和俯首双鹤"]
    assert cranes["刻羽"]==18 and len(cranes.data.vertices)>12000
    assert obs["西园 · 竹后与桥堍杜鹃"]["株数"]==5
    assert all(obs[k]["卷叶"]>15 for k in ("西园 · 双湾岛状睡莲","乐水园 · 柳岸睡莲"))
    assert all(obs[k] for k in ("南花廊 · 白尖桩与院门花窗","南花廊 · 缸栽红花山茶","南花廊 · 叠放陶盆与盘龙花缸"))
    assert obs["南花廊 · 叠放陶盆与盘龙花缸"]["龙纹浮雕面数"]>20000
    assert obs["为学正门 · 物联之心与悬挂校徽"]["图案"].endswith("Internet of Things")
    exhibit = [o for o in obs if o.type=="LIGHT" and o.name.startswith("为学物联 · ")]
    assert len(exhibit)==5
    for o in exhibit:
        direction = o.matrix_world.to_3x3() @ Vector((0,0,-1))
        if "背光" in o.name:
            assert abs(direction.z)<.001
        else:
            assert -.53 < direction.z < -.41
        assert o.data.animation_data.drivers[0].driver.expression.startswith("0+")
    tiles=[m for m in bpy.data.materials if "材质工艺" in m]
    assert len(tiles)>=20
    for m in tiles:
        assert {n.label for n in m.node_tree.nodes if n.type=="TEX_IMAGE" and n.image.packed_file}=={"HHUC_D","HHUC_N","HHUC_R"}
    glyphs=obs["师泽亭 · 師澤亭原笔描摹"]
    assert glyphs["题字"]=="師澤亭" and glyphs.data.materials[0].get("园林表面")=="gilt"
    frame=(world@place(-126.2,37.05,1.065)).inverted()
    def bounds(o):
        return np.array([frame@o.matrix_world@v.co for v in o.data.vertices])
    plaque=bounds(obs["师泽亭 · 横匾木胎"])
    ink=bounds(glyphs)
    # Plane of the bare timber is 84 mm forward of its rear surface.
    surface=plaque[:,1].max()-.084
    assert ink[:,1].max()>=surface-.0002 and .004<surface-ink[:,1].min()<.007
    assert np.ptp(ink[:,0])<1.1 and np.ptp(ink[:,2])<.4
    print("PONDS AND PLAQUE VERIFIED",len(legacy.vertices),round((surface-ink[:,1].min())*1000,2),flush=True)
    pair = obs["西园 · 搀扶的师生与臂弯外套"]
    reader = obs["西园 · 捧书坐像"]
    assert "西园 · 林间坐像轮廓推定" not in obs
    assert pair["全景对照"]=="scRight" and reader["全景对照"]=="scLeft"
    carving = pair.data.materials[0]
    assert carving.get("HHUC_carved") and reader.data.materials[0]==carving
    book = obs["西园 · 坐像手中摊开的书页"]
    assert book.data.materials[0]==carving
    bird = obs["师生 · 展翅长羽与扇尾"]
    wire = obs["师生 · 镜框、镜腿与手杖"]
    base = obs["师生 · 凿毛整石座"]
    standing = world @ place(-83.45,27.54,1.51)
    seated = world @ Matrix.Translation((-85.1,41.73,.464)) @ Matrix.Rotation(1.89,4,"Z")
    for obj,frame in ((pair,standing),(wire,standing),(bird,standing),(base,standing),
                      (reader,seated),(book,seated)):
        assert max(abs(v) for row in (obj.matrix_world-frame) for v in row)<.0002,obj.name
        assert obj["实体分件"]>=1
    assert pair["实体分件"]>=60 and reader["实体分件"]>=33 and bird["实体分件"]>=35
    assert book["实体分件"]==17 and wire["实体分件"]==7
    # Probe a front and a back face at each landmark, verifying an actual
    # enclosed volume and outward normals after saving and re-opening.
    def check_solid(obj, x, t, lower, upper):
        seated_part = obj in (book,reader)
        scale,mid,floor = (.00155,561,1174) if seated_part else (.00197,512,1507)
        depth = []
        for sign in (-1,1):
            origin = Vector(((x-mid)*scale,sign*1.4,(floor-t)*scale))
            direction = Vector((0,-sign,0))
            ok,where,normal,_ = obj.ray_cast(origin,direction,distance=2.8)
            assert ok and normal.dot(direction)<0,(obj.name,x,t,sign,where,normal)
            depth.append(where.y)
        assert lower < depth[1]-depth[0] < upper,(obj.name,x,t,depth)
    for args in [(pair,421,211,.22,.49),(pair,648,251,.22,.49),
                 (pair,186,208,.08,.25),(pair,275,1150,.16,.39),
                 (wire,455,1150,.017,.056),(bird,314,991,.08,.23),
                 (base,520,1430,.68,1.11),(reader,562,195,.14,.45),
                 (reader,531,899,.11,1.05),(reader,304,1053,.29,.92)]:
        check_solid(*args)
    for side in (-1,1):
        check_solid(book,545+side*57,443,.015,.115)
        # Top and underside of each half must also survive back-face culling.
        for sign in (-1,1):
            origin = Vector(((-16+side*60)*.00155,-.308,1.13+.19*sign))
            direction = Vector((0,0,-sign))
            ok,where,normal,_ = book.ray_cast(origin,direction,distance=.4)
            assert ok and normal.dot(direction)<-.15,("leaf",side,sign,normal)
    layers = {n.label:n.image for n in carving.node_tree.nodes if n.type=="TEX_IMAGE"}
    assert set(layers)=={"Carving_D","Carving_N","Carving_R"}
    assert all(im.packed_file and tuple(im.size)==(2048,2048) for im in layers.values())
    assert all(im.colorspace_settings.name==("sRGB" if key.endswith("_D") else "Non-Color")
               for key,im in layers.items())
    for o in (pair,reader,bird,wire,base,book):
        assert o.data.materials[0]==carving
        uv = np.empty((len(o.data.loops),2),"f")
        o.data.uv_layers["Carving"].data.foreach_get("uv",uv.ravel())
        assert np.isfinite(uv).all() and uv.min()>=0 and uv.max()<=1,o.name
        front = uv[uv[:,1]>.25]
        if o in (reader,pair,bird):
            assert len(front)>len(uv)*.08,o.name
            assert (front[:,0].min()>.5 if o==reader else front[:,0].max()<.5),o.name
        assert (uv[:,1]<.25).any(),o.name
    print("CARVINGS VERIFIED",len(pair.data.vertices),len(reader.data.vertices),flush=True)
    for prefix,count in (("南花廊 · 粉白蔷薇",7),("乐水园 · 梁顶白蔷薇",5)):
        assert sum(o.name.startswith(prefix) for o in obs)==count
    water = [obs["若水水花 · "+name] for name in ("五束高喷与散沫","两侧内拱水帘","贴地低雾")]
    assert all(o["周期（秒）"]==42 and o.data.uv_layers.get("Nozzle") for o in water)
    assert not bpy.data.actions
    frame = scene.frame_current
    fps = scene.render.fps/scene.render.fps_base
    def sample(t):
        scene.frame_set(1+round(t*fps))
        deps = bpy.context.evaluated_depsgraph_get()
        values=[]
        for o in water:
            mesh = o.evaluated_get(deps).data
            points = np.empty((len(mesh.vertices),3),'f')
            mesh.vertices.foreach_get("co",points.ravel())
            values.append(points+np.array(o.location))
        return values

    try:
        normal = sample(0)
        low = sample(9)
        peak = sample(12)
        again = sample(18.5)
        fans = sample(25)
        fog = sample(31)
        final = sample(42)
        for a,b in zip(normal,final):
            assert np.max(abs(a-b))<.0001
        # On a pressure plateau, only the small travelling ripple can move
        # the core. Droplets must nevertheless keep travelling independently.
        following = sample(12+1/fps)
        for i,(sides,steps,beads) in enumerate(((5,33,80),(6,29,24))):
            n = sides*steps
            delta = (following[i]-peak[i]).reshape(130,n+6*beads,3)
            core = np.linalg.norm(delta[:,:n],axis=2)
            travel = np.linalg.norm(delta[:,n:].reshape(130,beads,6,3).mean(2),axis=2)
            print("FLOW STEP (mm)",water[i].name, "outlet",round(1000*core[:,:sides].max(),3),
                  "core",round(1000*core.max(),3),"drops median",round(1000*np.median(travel),2))
            assert core[:,:sides].max()<.0001 and core.max()<.004
            assert np.median(travel)>.002
        volume = water[-1].data.materials[0].node_tree
        output = next(n for n in volume.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output)
        assert output.inputs["Volume"].is_linked and not output.inputs["Surface"].is_linked
        heights = np.round([[a[:,2].max() for a in row] for row in (normal,low,peak,again,fans,fog)],2)
        print("WATER HEIGHTS",heights.tolist(),flush=True)
        assert heights[0,1]>2 and heights[1,1]<.22
        assert heights[1,0]<1 and min(heights[2:4,0])>4
        assert heights[4,1]>.9 and heights[5,0]<.55 and heights[5,2]>1
        for i,(n,stride) in enumerate(((5,16770),(130,318))):
            for row in (normal,low,peak,again,fans,fog):
                rings = row[i].reshape(n,stride,3)[:,:6 if i else 5,:]
                assert np.max(abs(rings[:,:,2]-.047))<.006
                origins = normal[i].reshape(n,stride,3)[:,:6 if i else 5,:].mean(1)
                assert np.linalg.norm(rings.mean(1)-origins,axis=1).max()<.006
    finally:
        scene.frame_set(frame)
    print("GARDENS VERIFIED",len(obs),"objects, arch and gate open, 135 nozzles, 42 s",flush=True)


verify_gardens()
