"""Historic signs, as physical lettering. All coordinates are in metres.
Stair location by recollection. The course of the wall follows the model flight.
"""
from pathlib import Path
import json


def wx_signs():
    global T,collection
    collection=wx_core_collection
    blue='为学导视 · 院名深蓝'
    royal='为学导视 · 校徽蓝'
    red='为学导视 · 团委红'
    paper='为学导视 · 亚克力白'
    sky='为学导视 · 展板浅蓝'
    for name,c,r,m in [(blue,'163976',.38,.16),(royal,'17518b',.37,.10),
                       (red,'9c1931',.48,.032),(paper,'f2f3f1',.4,.07),(sky,'b9d6ed',.43,.11)]:
        mat(name,c,r,m)

    # Evaluate type in an empty graph rather than rebuilding the campus
    # dependency graph for every small Chinese character.
    typesetter=bpy.data.scenes.new('为学临时排版')
    def cast(title,x,z,w,h,colour,front=.0,thickness=.009,spacing=1.,outline=None,bold=0.):
        # Convert the existing packed fonts to closed relief meshes once.
        cu=bpy.data.curves.new('为学导视排版','CURVE' if outline else 'FONT')
        cu.dimensions='2D'
        cu.fill_mode='BOTH'
        cu.resolution_u=4
        if outline:
            for q in outline:
                loop=[]
                for a,b in q:
                    if not loop or loop[-1]!=(a,b):loop.append((a,b))
                if loop[0]==loop[-1]:loop.pop()
                if len(loop)<3:continue
                spline=cu.splines.new('POLY')
                spline.points.add(len(loop)-1)
                for v,(a,b) in zip(spline.points,loop):v.co=(a,-b,0,1)
                spline.use_cyclic_u=True
        else:
            if not title.isascii():
                cu.font=next(f for f in bpy.data.fonts if f.name.startswith('SimHei'))
            cu.body=title
            cu.space_character=spacing
            cu.offset=bold
        cu.extrude=.03 if not outline else .42
        temp=bpy.data.objects.new('为学导视排版',cu)
        typesetter.collection.objects.link(temp)
        with bpy.context.temp_override(scene=typesetter,view_layer=typesetter.view_layers[0]):
            dg=bpy.context.evaluated_depsgraph_get()
            me=bpy.data.meshes.new_from_object(temp.evaluated_get(dg),depsgraph=dg)
        bpy.data.objects.remove(temp,do_unlink=True)
        bpy.data.curves.remove(cu)
        co=np.empty((len(me.vertices),3),np.float32)
        me.vertices.foreach_get('co',co.ravel())
        assert np.ptp(co,axis=0).min()>.000001,title
        co=(co-co.min(0))/np.ptp(co,axis=0)-.5
        build([(x+u*w,-front-(d+.5)*thickness,z+v*h) for u,v,d in co],
              [tuple(p.vertices) for p in me.polygons],colour)
        bpy.data.meshes.remove(me)

    def panel(points,material,back,depth):
        from mathutils.geometry import tessellate_polygon
        p=[Vector((x,z,0)) for x,z in points]
        if sum(a.x*b.y-b.x*a.y for a,b in zip(p,p[1:]+p[:1]))<0:p.reverse()
        n=len(p)
        tris=tessellate_polygon([p])
        fs=[tuple(q) for q in tris]+[tuple(i+n for i in reversed(q)) for q in tris]
        fs.extend((i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n))
        build([(a.x,-d,a.y) for d in (back+depth,back) for a in p],fs,material)

    # IMG_20211014_073009. On the left as one climbs, with the rail on the right.
    stair=s.objects['为学楼梯 · 北楼西梯 1']
    coords=stair['梯间坐标']
    flight=W@Matrix([coords[i:i+4] for i in range(0,16,4)])
    wall=flight@pose(.055,0,0,pi/2)
    T=wall
    rise=stair['下层高差']/2
    pitch=atan2(rise,2.86)
    bottom=.904
    top=bottom+rise
    panel([(.012,.021),(3.08,.021),(3.08,top),(.21,bottom),(.012,bottom)],wx_skirt,0.,.019)
    # The blue cap rises with the nosings and returns horizontally on the landing.
    panel([(.01,bottom-.028),(.21,bottom-.028),(3.073,top-.028),(4.455,top-.028),
           (4.455,top+.053),(3.07,top+.053),(.21,bottom+.053),(.01,bottom+.053)],royal,.014,.016)
    T=wall@pose(.21,0,bottom)@Matrix.Rotation(-pitch,4,'Y')
    # The source photograph shows three coiled lobes and two thin tails.
    # The generated ink silhouette was rectified along the sloping tile cap.
    cloud=json.loads((Path(__file__).parent/'cloud.json').read_text('utf8'))
    for j in range(5):
        u=.164+j*.657
        cast('',u,.01,.093,.046,paper,.0299,.0017,outline=cloud)
        cast('物联网工程学院',u+.297,.010,.365,.025,paper,.0299,.0017,1.6)
    T=wall
    for u in (3.27,3.952):
        cast('',u,top+.012,.093,.046,paper,.0299,.0017,outline=cloud)
        cast('物联网工程学院',u+.299,top+.012,.364,.025,paper,.0299,.0017,1.6)
    T=wall
    crest=json.loads((official_dir/'crest.json').read_text('utf8'))
    outline=[q for paths in crest for q in paths]
    rim=max(outline,key=lambda loop:max(x for x,y in loop)-min(x for x,y in loop))
    cast('',.923,2.637,.553,.553,royal,0,.018,outline=[rim])
    cast('',.923,2.637,.555,.555,paper,.0175,.0045,outline=outline)
    cn='河海大学物联网工程学院'
    en='COLLEGE OF INTERNET OF THINGS ENGINEERING'
    cast(cn,.923,2.213,1.361,.133,blue,0,.016,1.09,bold=.0095)
    cast(en,.923,2.077,1.734,.061,blue,0,.008,1.05)
    ob=flush('为学导视 · 物联网工程学院双语院名、校徽与楼梯饰带')
    ob['字样']=cn+' / '+en
    ob['依据']='IMG_20211014_073009。B 区附近楼梯据回忆定位，梯号与尺度推定。'
    ob['梯间']=stair.name
    ob['饰带']='2021年原照局部引导生成祥云轮廓，斜段5枚，平台2枚。'
    # Portrait display boards and the anti-slip nosing. No names or faces.
    for j,x in enumerate((2.145,2.929,3.719)):
        z=2.465+j*.348
        box(x,-.009,z,.498,.017,.734,sky)
        box(x,-.019,z+.692,.49,.005,.035,royal)
        for k in range(3):
            u=x-.158+k*.158
            for row in range(2):
                v=z+.136+row*.133
                build([(u-.072,-.021,v),(u+.072,-.021,v),(u+.072,-.021,v+.111),(u-.072,-.021,v+.111)],
                      [(0,1,2,3)],'校园影像 · %02d'%(2+j*6+k+row*3),[(0,0),(1,0),(1,1),(0,1)])
        cast('物联网工程学院',x,z+.606,.297,.04,blue,.0175,.0017)
        for k in range(6):
            box(x,-.0189,z+.559-k*.027,.407-(k%3)*.026,.002,.004,blue)
    T=flight
    for j in range(10):
        y=.21+j*.286
        z=(j+1)*rise/10
        box(.865,y-.001,z-.032,1.57,.01,.031,royal)
        box(.865,y+.024,z-.001,1.568,.051,.005,blue)
        cyl(1.591,y+.136,z-.009,.016,.939,wx_steel,12)
        for s0 in (.05,.108,.163,.729,.802):
            cyl(1.591,y+.136,z+s0,.020,.022,wx_steel,12)
    flush('为学导视 · B区梯段展板、防滑条与不锈钢内扶手')

    # Panorama 66 looks from the covered gallery at the offset opening to
    # the south passage. The red chevron is part of the old wall mark.
    T=W@pose(22.338,-20.489,.392,pi)
    box(0,.016,.002,1.875,.038,2.909,wx_coat)
    box(0,-.015,.006,1.875,.031,1.05,wx_skirt)
    for x in (-.389,-.011):box(x,-.008,1.797,.036,.014,.622,red)
    for z in (1.797,2.384):box(-.2,-.008,z,.391,.014,.035,red)
    # Trace the long hooked stroke and the rising curve inside the
    # rectangular frame. The sign has a much taller shape than printed 团.
    box(-.189,-.01,2.184,.258,.014,.043,red)
    panel([(-.164,2.31),(-.121,2.31),(-.121,1.917),(-.127,1.882),
           (-.146,1.865),(-.223,1.862),(-.236,1.906),(-.172,1.906),(-.164,1.915)],red,.003,.014)
    panel([(-.164,2.203),(-.127,2.195),(-.158,2.131),(-.199,2.073),
           (-.252,2.015),(-.313,1.967),(-.346,2.004),(-.286,2.047),
           (-.232,2.101),(-.191,2.155)],red,.003,.011)
    cast('委',.155,2.255,.252,.278,red,.002,.014,bold=.012)
    for d in (.273,.328):
        panel([(d,2.394),(d+.052,2.394),(d+.166,2.254),(d+.052,2.111),
               (d,2.111),(d+.112,2.254)],red,.002,.014)
    for t,z,w in [('Youth League',2.029,.426),('Committee',1.934,.374),('of HHU',1.842,.239)]:
        cast(t,.036+w/2,z,w,.066,red,.003,.007)
    ob=flush('为学导视 · BC交叉口团委右转标识')
    ob['依据']='全景66正面，红色团字方框、委字与右转箭头。具体墙面尺寸推定。'
    ob['字样']='团委 / Youth League Committee of HHU'
    # The poster strip faces the incoming pedestrian on the right.
    T=W@pose(20.666,-16.22,.392,pi/2)
    box(0,-.012,1.39,3.88,.032,.054,red)
    for j,title in enumerate(('热爱伟大祖国','团员权利','勇于砥砺奋斗','团员义务','练就过硬本领')):
        x=-.62+j*.535
        bg,fg=(red,paper) if j%2 else (paper,red)
        z=1.432 if j%2 else 1.192
        box(x,-.038,z,.434,.023,1.132,bg)
        if j%2:
            cast(title,x,z+.985,.327,.067,fg,.05,.003)
            for k in range(18):
                box(x,-.051,z+.887-.043*k,.349-.036*(k%3),.004,.008,fg)
        else:
            for u in (-.201,.201):box(x+u,-.051,z+.015,.006,.004,1.102,fg)
            for v in (.015,1.115):box(x,-.051,z+v,.409,.004,.006,fg)
            for col,line in enumerate((title,('树立远大理想','担当时代责任','锤炼品德修为')[j//2])):
                for k,ch in enumerate(line):cast(ch,x+.052-col*.104,z+.831-.108*k,.081,.087,fg,.05,.003)
            panel([(x+(.08 if n%2==0 else .037)*sin(n*pi/5),z+.993+(.08 if n%2==0 else .037)*cos(n*pi/5)) for n in range(10)],fg,.05,.005)
    for x,txt in ((-1.95,'不忘初心'),(1.99,'牢记使命')):
        for j,ch in enumerate(txt):cast(ch,x,2.413-.19*j,.144,.149,'老铜',0,.014)
    panel([(-1.79,1.583),(-1.82,2.331),(-1.56,2.394),(-1.198,2.554),(-.947,2.503),(-.937,1.721),(-1.375,1.707)],red,0,.038)
    cast('入团誓词',-1.365,2.242,.48,.085,paper,.038,.004)
    for j in range(6):box(-1.372,-.04,2.101-.052*j,.689-.035*(j%3),.004,.009,paper)
    flush('为学导视 · 团委文化墙与入团誓词展板')
    # Only the wall carries a blue relief. The glass mark is unetched.
    T=W@pose(17.7405,-39.65,0,pi/2)
    cast('',-2.31,3.023,.249,.249,royal,-.0003,.0038,outline=outline)
    school=json.loads((official_dir/'paths.json').read_text('utf8'))
    wx_rear_glass(typesetter,crest,school)
    T=W@pose(20.039,-37.0175,0)
    cast('禁止吸烟',.024,2.012,.187,.044,paper,0,.0016,1.1)
    # Narrow adjacent wall between the sill and side window.
    T=W@pose(22.670,-37.367,0,-pi/2)
    box(0,-.009,1.283,.626,.021,1.326,paper)
    for k,(floor,cn,english) in enumerate([('1F','团委',('Youth League','Committee of','HHU')),('2F','学生工作办公室',('Student','Affairs Office','of HHU'))]):
        z=1.797+k*.435
        cast(floor,-.193,z,.104,.082,red,.0195,.003)
        cast(cn,-.108+.017*len(cn),z+.005,.034*len(cn),.031,wx_trim,.0195,.003)
        for j,line in enumerate(english):
            width=len(line)*.018
            cast(line,-.108+width/2,z-.045-.048*j,width,.032,wx_trim,.0195,.003)
        if k:panel([(-.122,z+.08),(-.102,z+.08),(-.102,z+.122),(-.083,z+.122),(-.112,z+.16),(-.141,z+.122),(-.122,z+.122)],red,.0195,.003)
        else:panel([(-.134,z+.097),(-.092,z+.069),(-.092,z+.085),(-.054,z+.085),(-.054,z+.109),(-.092,z+.109),(-.092,z+.125)],red,.0195,.003)
    for j in range(23):box(-.283+j*.0257,-.021,1.296,.024,.003,.035+.015*(j*7%4),sky)
    mark=flush('为学后厅 · 墙面校徽和楼层牌')
    mark['依据']='全景74左侧的墙面蓝色校徽，右侧楼层牌，1F团委、2F学生工作办公室。'
    # Panorama 62, between the two blue self-study doors. No cabinet
    # repeats at arbitrary intervals. The small top diagram is schematic.
    for j,(x,y,a) in enumerate([(-32.267,11.558,0),(-11.78,-34.832,0)]):
        T=W@pose(x,y,.401,a)
        enamel='为学 · 消防箱漆面'
        for dx in (-.165,.165):
            for dy in (-.196,-.035):box(dx,dy,0,.032,.036,.041,wx_frame_dark)
        box(0,-.118,.031,.403,.227,.553,enamel)
        box(0,-.119,.584,.426,.249,.032,enamel)
        box(0,-.233,.065,.382,.008,.399,wx_frame_dark)
        box(0,-.239,.07,.376,.01,.388,enamel)
        box(0,-.248,.359,.304,.006,.081,paper)
        cast('灭火器箱',0,.398,.268,.057,wx_frame_dark,.251,.0019,1.12,bold=.004)
        for d in (-.194,.194):
            box(d,-.112,.471,.023,.094,.033,wx_trim)
            box(d,-.112,.474,.026,.079,.018,wx_steel)
        for u in (-.132,.132):cyl(u,-.246,.112,.009,.057,wx_steel,10)
        box(0,-.25,.193,.198,.006,.067,paper)
        cast('灭火器',0,.227,.158,.036,red,.253,.0017)
        box(0,-.118,.616,.351,.193,.0017,paper)
        for n in range(4):
            box((n-1.5)*.08,-.121,.618,.06,.092,.001,red)
            for z in range(3):box((n-1.5)*.08,-.104-.014*z,.619,.043-.006*z,.005,.001,paper)
        # Short diagonal stripes clipped to the four sides of a taped box.
        for xx,yy,L,angle in [(0,-.376,.613,0),(-.282,-.195,.327,pi/2),(.282,-.195,.327,pi/2)]:
            T=W@pose(x,y,.401,a)@pose(xx,yy,0,angle)
            box(0,0,-.004,L,.054,.0049,'校道 · 旧黄漆')
            for n in range(int(L/.099)):
                q=-L/2+.013+n*.099
                build([(q,-.027,.0016),(q+.045,-.027,.0016),(q+.083,.027,.0016),(q+.038,.027,.0016)],[(0,1,2,3)],wx_frame_dark)
        flush('为学消防 · '+('北楼自习室门间' if not j else '南院窗间')+'灭火器箱')
    bpy.data.scenes.remove(typesetter)
    T=W
wx_signs()
