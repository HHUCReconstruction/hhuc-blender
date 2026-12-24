"""Lighting for the teaching block. Reference IMG_20230824_205330, 20:53.

Letter trays exist in the surveyed entry. Keep the painted returns and iron dark.
The shrouded lamps, their wash and narrow roof profiles have separate surfaces.
"""
def wx_evening():
    global T,collection
    saved_t,saved_c=T,collection
    ctl=s.objects['HHUC · 环境控制']
    # The facade follows the same solar altitude convention as the campus sky.
    decl='(.4091*sin(1.570796*s))'
    altitude=f'(.5272*sin({decl})+.8497*cos({decl})*cos((h-12)*.261799))'
    twilight=f'min(1,max(0,(.075-{altitude})*12.5))'
    def bind_light(owner,path,expr,seasonal=True):
        dr=owner.driver_add(path).driver
        for var in list(dr.variables):dr.variables.remove(var)
        for name,key in [('h','当地时间'),('s','季节')][:2 if seasonal else 1]:
            var=dr.variables.new()
            var.name=name
            var.type='SINGLE_PROP'
            var.targets[0].id=ctl
            var.targets[0].data_path='["'+key+'"]'
        dr.expression=expr
        assert len(expr)<250
    def lit_surface(name,base,tint,strength):
        m=M[base].copy()
        m.name=name
        M[name]=m
        p=m.node_tree.nodes.get('Principled BSDF')
        p.inputs['Emission Color'].default_value=(*tint,1)
        bind_light(p.inputs['Emission Strength'],'default_value',f'{strength}*{twilight}')
        return m
    # The fixture and the visible tubes have to agree on the occupancy state.
    # Use four shared schedules instead of copying a material per room.
    saved_hour=ctl['当地时间']
    lamps=[o for o in s.objects if o.type=='LIGHT' and o.name.startswith('为学室内 · 格栅灯')]
    rooms=[o for o in s.objects if '门外点' in o and o.name.startswith('为学室内 · ')]
    assert len(rooms)==len(lamps)
    states={}
    for h in (13.,21.):
        ctl['当地时间']=h
        ctl.update_tag()
        bpy.context.view_layer.update()
        states[h]={l.name:int(l.data.energy>.01) for l in lamps}
    ctl['当地时间']=saved_hour
    ctl.update_tag()
    bpy.context.view_layer.update()
    tube='为学 · 乳白荧光灯管'
    variants={(1,1):M[tube]}
    for day,night,suffix in [(1,0,'日用'),(0,1,'夜用'),(0,0,'熄灯')]:
        m=M[tube].copy()
        m.name=tube+' · '+suffix
        M[m.name]=m
        power=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
        bind_light(power,'default_value',f'2.35*({day}+({night-day})*min(1,max(0,abs(h-12)-5)))',False)
        variants[day,night]=m
    used=set()
    for room in rooms:
        # Resolve the source by its position over the actual room. Order in
        # the scene and suffixes of copied lights are not stable on rebuild.
        corners=[room.matrix_world@Vector(c) for c in room.bound_box]
        centre=sum(corners,Vector())/8
        centre.z=max(c.z for c in corners)-.136
        lamp=min(lamps,key=lambda l:(l.matrix_world.translation-centre).length)
        assert (lamp.matrix_world.translation-centre).length<.48 and lamp.name not in used,room.name
        used.add(lamp.name)
        fixture=s.objects['为学样间 · 吊顶灯排、窗帘盒和后墙设备'] if room.name.startswith('为学室内 · 西南阶梯 1F-01 ') else room
        slot,=[i for i,m in enumerate(fixture.data.materials) if m.name==tube]
        fixture.data.materials[slot]=variants[states[13.][lamp.name],states[21.][lamp.name]]
        fixture['格栅光源']=lamp.name
    assert len(used)==len(lamps)
    collection=s.objects['三组角钢 · 后斜撑与投光灯'].users_collection[0]
    F0=W@pose(42.75,35.7,0,pi-atan2(98,167))
    def lamp(name,base,loc,target,size,watts,tint):
        data=bpy.data.lights.new(name,'AREA')
        data.shape='RECTANGLE'
        data.size,data.size_y=size
        data.color=tint
        if '反射' in name:
            data.specular_factor=0.
            data.use_shadow=True
        bind_light(data,'energy',f'{watts}*{twilight}')
        light=bpy.data.objects.new(name,data)
        collection.objects.link(light)
        normal=(Vector(target)-Vector(loc)).normalized()
        right=Vector((1,0,0)) if abs(normal.x)<.98 else Vector((0,1,0))
        right=(right-normal*normal.dot(right)).normalized()
        up=(-normal).cross(right)
        basis=Matrix((right,up,-normal)).transposed().to_4x4()
        light.matrix_world=base@Matrix.Translation(loc)@basis
        if '反射' in name:
            light.visible_glossy=False
        light['灯组']='为学楼 · 正门夜景'
        return light
    # Only the front enamel needs a diffuse return for the unresolved LED
    # sources. Sidewalls, bevels, rear and iron brackets retain the day paint.
    face=lit_surface('为学正门 · 楼名字面受光','蓝色烤漆楼名',(.195,.71,.69),.071)
    lens=lit_surface('为学正门 · 投光灯透镜','灯罩',(.95,1.,.62),22.)
    down=lit_surface('为学正门 · 檐底筒灯','灯罩',(1.,.88,.63),6.)
    line=lit_surface('为学正门 · 蓝白线灯','灯罩',(.225,.178,1.),5.35)
    warm=lit_surface('为学正门 · 西侧暖光槽','灯罩',(1.,.20,.013),3.6)
    for name,m in [('三组角钢 · 后斜撑与投光灯',lens),('为学正门 · 面砖女儿墙与外挑雨篷',down)]:
        me=s.objects[name].data
        idx=me.materials.find('灯罩')
        assert idx>=0
        me.materials[idx]=m
    # The original thick double-sided entry material transmitted only
    # about one fifth of the foyer light. The photo shows the rear mural.
    pane=M['窗玻璃 | 3'].copy()
    pane.name='为学正门 · 无框白玻'
    M[pane.name]=pane
    # The entrance has two modelled air/glass boundaries on each door.
    # Use 4% reflection per boundary, rather than 8% per assembled sheet.
    pane['HHUC_opacity']=.052
    pane['HHUC_tint']=[.985,.993,.986]
    for n in pane.node_tree.nodes:
        if n.type=='BSDF_TRANSPARENT':
            n.inputs[0].default_value=(*pane['HHUC_tint'],1)
        if n.type=='MATH' and n.operation=='MULTIPLY_ADD':
            n.inputs[1].default_value=.96
            n.inputs[2].default_value=.04
    ceiling=s.objects['大厅 · 弧形吊顶、放射灯槽与筒灯'].data
    fixture=lit_surface('为学正门 · 门厅暖白灯盘','灯罩',(1.,.75,.39),3.7)
    for slot in ('顶灯','灯罩'):
        idx=ceiling.materials.find(slot)
        assert idx>=0
        ceiling.materials[idx]=fixture
    for name in ('正厅 · 落地玻璃与不锈钢拉手','为学衔接 · 正厅两侧柱廊与门扇'):
        me=s.objects[name].data
        idx=me.materials.find('大厅玻璃')
        assert idx>=0
        # The weathering pass installs an object override on the fixed doors.
        # Change the effective slot as well as the backing mesh assignment.
        me.materials[idx]=pane
        slot=s.objects[name].material_slots[idx]
        slot.material=pane
        assert slot.material==pane
    # Preserve daytime power. Warm the three existing ceiling banks and
    # raise their output at night independently of the original mural wash.
    for obj in s.objects:
        if obj.type=='LIGHT' and obj.name.startswith('门厅 · 柔光'):
            var=obj.data.animation_data.drivers.find('energy').driver
            obj.data.color=(1.,.685,.343)
            var.expression='max(254*min(1,max(0,abs(h-12)-5)),'+var.expression+')'
            assert len(var.expression)<250
    dg=bpy.context.evaluated_depsgraph_get()
    for x,han in zip((-3.84,0.,3.84),'为学楼'):
        key='为学楼原字 · '+han
        src=s.objects[key]
        assert src.type=='CURVE' and src.data.materials[0].name=='蓝色烤漆楼名'
        mesh=bpy.data.meshes.new_from_object(src.evaluated_get(dg),depsgraph=dg,preserve_all_data_layers=True)
        mesh.name='为学正门 · 原字轮廓 '+han
        mesh.materials.append(face)
        mesh.update()
        for f in mesh.polygons:
            if f.normal.z>.999 and f.center.z>.05:f.material_index=1
        area=sum(f.area for f in mesh.polygons if f.material_index==1)
        assert .16<area<3.2,(key,area)
        obj=bpy.data.objects.new(key+'临时',mesh)
        collection.objects.link(obj)
        obj.matrix_world=src.matrix_world.copy()
        curve=src.data
        bpy.data.objects.remove(src,do_unlink=True)
        if not curve.users:bpy.data.curves.remove(curve)
        obj.name=key
        obj['参考']='IMG_20230824_205330，烤漆正面投光，字侧与支架无自发光'
        lamp('为学正门 · 楼名投光 '+han,F0,(x,-2.052,6.222),(x,-1.731,7.765),
             (.29,.123),194.,(1.,1.,.426))
    # Keep the three observed profiles local to this entrance. The two taller
    # wings use the actual orthogonal parapets, not the diagonal lobby axes.
    T=F0
    box(0,-1.969,4.412,21.737,.022,.024,line.name)
    # A small lip on the projector lens is visible below the roof line.
    for x in (-3.84,0.,3.84):
        box(x,-2.115,6.149,.283,.012,.052,lens.name)
    T=W
    # Night photo plus the daytime panorama: the warm reveal is continuous
    # across the end bay. Match the visible edge, leaving both surveyed
    # structural roof decks, the teaching rooms and the entrance frame in place.
    # The height of the tiled screen and its side returns is a photographic fit.
    collection=s.objects['为学正门 · 面砖女儿墙与外挑雨篷'].users_collection[0]
    tile='为学 | 白釉条砖'
    trim='为学 | 灰白石材'
    grey='为学 · 灰铝通风百叶'
    x0,x1=34.02,53.93
    crest=10.68
    length=x1-x0
    mid=(x1+x0)/2
    # A raised edge can follow the lower roof without raising the whole wing.
    box(mid,26.158,7.255,length,.072,crest-7.255,tile)
    box(mid,26.259,crest-.69,length+.04,.185,.69,tile)
    box(mid,26.27,crest,length+.114,.261,.058,trim)
    box(mid,26.411,crest+.009,length+.104,.024,.031,line.name)
    box(mid,26.316,crest-.716,length-.103,.066,.028,warm.name)
    for x,z in ((x0+.087,9.205),(x1-.087,8.245)):
        box(x,25.94,z,.174,.375,crest-z,tile)
        box(x,25.94,crest,.224,.401,.049,trim)
    # Recessed barred high lights and the piers visible under the left eave.
    for j in range(6):
        x=x1-.111-j*3.507
        box(x,26.25,7.29,.191,.14,2.685,tile)
        if j<3:
            cx=x-1.686
            box(cx,26.208,7.38,2.17,.018,.767,grey)
            for n in range(16):
                box(cx-1.041+.1388*n,26.238,7.368,.026,.049,.794,trim)
            for z in (7.361,8.144):
                box(cx,26.246,z,2.192,.062,.038,trim)
    # Short return on the right carries the cool line, with no amber lamp.
    box(33.845,37.278,9.23,.179,10.944,1.31,tile)
    box(33.846,37.278,10.54,.261,11.028,.062,trim)
    box(33.989,37.278,10.551,.026,11.02,.032,line.name)
    for y in (31.91,42.654):
        box(33.47,y,9.243,.574,.182,1.297,tile)
        box(33.47,y,10.54,.58,.223,.055,trim)
    ob=flush('为学正门 · 雨篷及两翼灯线')
    ob['参考']='2023-08-24 20:53 与正门日景。三条蓝白灯线及左上暖色洗墙。檐口标高、侧向收边和照度按照片估计，保留原始屋面标高。'
    bpy.context.view_layer.update()
    weixue_wear(s,[ob])
    for j in range(5):
        x=x1-1.84-j*3.507
        lamp('为学正门 · 高窗暖光',W,(x,26.481,crest-.755),(x,26.195,8.82),
             (3.37,.063),18.,(1.,.188,.003))
    for j,x in enumerate((-9.3,-7.5,-5.5,-3.38,-.86,1.35,3.59,5.82,8.25,9.66)):
        lamp('为学正门 · 下照 '+str(j+1),F0,(x,-1.101,4.361),(x,-1.59,1.),(.174,.174),18.,(1.,.984,.773))
    # Light the existing furnished bay, on the room side of the curtain.
    lamp('为学正门 · 转角窗内',W,(54.72,30.58,3.19),(54.72,30.23,1.9),(2.8,.41),72.,(1.,.95,.624))
    # Diffuse return from the garden and courtyard lighting. These broad
    # sources stand in for off-frame light, not additional street furniture.
    lamp('为学正门 · 前场反射',F0,(-8.1,-12.6,6.15),(-5.,-10.2,.02),(5.35,2.2),107.,(1.,.916,.798))
    lamp('为学正门 · 立面反射',F0,(-5.8,-10.,5.9),(-1.,-1.2,5.),(9.,4.3),11.,(.61,.734,1.))
    lamp('为学正门 · 东侧反射',W,(40.,43.6,9.),(33.88,38.5,7.3),(5.9,4.1),16.,(1.,.809,.695))
    lamp('为学正门 · 陶板画暖光',F0,(0.,4.81,3.89),(0.,6.84,2.17),(6.8,.39),84.,(1.,.592,.247))
    lamp('为学正门 · 树下反射',F0,(9.,-6.4,4.25),(13.8,-2.3,2.3),(3.4,2.15),35.,(.856,.92,1.))
    lamp('为学正门 · 花池反射',F0,(-10.4,-6.7,3.16),(-13.9,-3.8,1.53),(2.7,1.98),15.,(1.,.961,.738))
    T,collection=saved_t,saved_c
    bpy.context.view_layer.update()
wx_evening()
