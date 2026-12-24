"""Old atrium, south return at the round stair. Photo predates the locker view.
The exhibition graphics are substitutes. Use the official HHU vector outlines.
"""
import json

def history_display():
    global T,collection
    collection=s.objects['门厅 · 落地展架及楼上摄影展墙'].users_collection[0]
    base=W@pose(27.566,93.904,.711,pi)
    T=base
    panel='校史馆 | 深蓝底漆'
    fin='校史馆 | 靛蓝波浪片'
    plinth='校史馆 | 蓝色落地台'
    face='校史馆 | 银白立体字'
    ivory='馆内 | 搪瓷白'
    steel='馆内 | 缎面不锈钢'
    warm='馆内 | 回廊筒灯'
    for name,col,r,m in [(panel,'102952',.54,.05),(fin,'24487e',.46,.17),
                         (plinth,'325999',.45,.12),(face,'f1f1ee',.32,.24)]:
        mat(name,col,r,m)
    # Stop at the existing post x=26.14. The opening to its west remains clear.
    box(0,.042,.021,2.342,.164,2.382,panel)
    box(0,-.049,.021,2.335,.036,2.369,panel)
    box(0,-.056,.027,2.422,.342,.312,plinth)
    box(0,-.048,0,2.38,.293,.027,steel)
    # Vertical strips undulate in the plane of the wall. The projecting ends
    # cast narrow shadows and connect the raised individual letters to the ribs.
    for j in range(24):
        pp=[]
        for k in range(73):
            z=.339+2.055*k/72
            x=(j-11.5)*.096+.023*sin((z-.31)*13.35+.15*j)
            pp.extend([(x+u,y,z) for u,y in ((-.009,-.064),(.009,-.064),(.009,-.145),(-.009,-.145))])
        fs=[(3,2,1,0),(288,289,290,291)]
        for k in range(72):
            for i in range(4):
                a,b=k*4+i,k*4+(i+1)%4
                fs.append((a,b,b+4,a+4))
        build(pp,[tuple(reversed(f)) for f in fs],fin)
    box(0,-.152,2.368,2.354,.312,.038,steel)
    for x in (-.76,0,.76):
        rod((x,-.285,2.36),(x,-.285,2.307),.016,steel)
        rod((x,-.30,2.323),(x,-.242,2.194),.042,ivory,16)
        rod((x,-.242,2.194),(x,-.239,2.188),.034,warm,16)
    flush('校史陈列馆 · 蓝色波纹墙和三盏射灯')
    # Flattened paths retain the voids and the spacing of the official logo.
    def relief(paths,text,x,front,z,w,h,t):
        cu=bpy.data.curves.new('校史馆排版','FONT' if text else 'CURVE')
        cu.dimensions='2D'
        cu.fill_mode='BOTH'
        cu.resolution_u=6
        if text:
            cu.font=next(f for f in bpy.data.fonts if f.name.startswith('SimHei'))
            cu.body=text
            cu.space_character=1.32 if len(text)==5 else 1.10
        else:
            for shape in paths:
                for q in shape:
                    loop=[]
                    for a,b in q:
                        if not loop or (a,b)!=loop[-1]:loop.append((a,b))
                    if len(loop)>1 and loop[-1]==loop[0]:loop.pop()
                    if len(loop)<3:continue
                    spline=cu.splines.new('POLY')
                    spline.points.add(len(loop)-1)
                    for v,(a,b) in zip(spline.points,loop):v.co=(a,-b,0,1)
                    spline.use_cyclic_u=True
        cu.extrude=.024 if text else .47
        temp=bpy.data.objects.new('排版',cu)
        collection.objects.link(temp)
        dg=bpy.context.evaluated_depsgraph_get()
        me=bpy.data.meshes.new_from_object(temp.evaluated_get(dg),depsgraph=dg)
        bpy.data.objects.remove(temp,do_unlink=True)
        bpy.data.curves.remove(cu)
        co=np.empty((len(me.vertices),3),np.float32)
        me.vertices.foreach_get('co',co.ravel())
        assert np.ptp(co,axis=0).min()>.00001
        co=(co-co.min(0))/np.ptp(co,axis=0)-.5
        build([(x+u*w,front-(d+.5)*t,z+v*h) for u,v,d in co],
              [tuple(p.vertices) for p in me.polygons],face)
        bpy.data.meshes.remove(me)
    crest=json.loads((official_dir/'crest.json').read_text('utf8'))
    school=json.loads((official_dir/'paths.json').read_text('utf8'))
    # Dark medallion backer and two narrow bars are concealed behind the text.
    rod((0,-.139,2.006),(0,-.154,2.006),.234,panel,72)
    relief(crest,None,0,-.154,2.006,.464,.464,.009)
    for x in (-.51,0,.51):
        box(x,-.107,1.198,.024,.084,.32,panel)
    box(0,-.146,1.405,1.338,.012,.017,panel)
    box(0,-.146,1.076,1.071,.012,.024,panel)
    relief(school,None,0,-.151,1.421,1.365,.338,.024)
    relief(None,'校史陈列馆',0,-.151,1.073,1.062,.122,.018)
    relief(None,'始建于1915',0,-.227,.204,.96,.102,.012)
    letters=flush('校史陈列馆 · 官方校徽、河海大学、馆名及始建于1915')
    letters['字样']='河海大学 / 校史陈列馆 / 始建于1915'
    letters['校标来源']='河海大学官网 logo.svg，与三座校门共用校名轮廓。'
    # Lightboxes, a continuous panoramic band and portable displays. All
    # subjects use the campus collection already present in the local model.
    def poster(x,y,z,w,h,number,v0=0.,v1=1.):
        build([(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],
              [(0,1,2,3)],'校园影像 · %02d'%number,[(0,v0),(1,v0),(1,v1),(0,v1)])
    T=W@pose(26.143,93.662,.711,pi/2)
    for j in range(3):
        x=.83+j*.79
        box(x,0,.388,.787,.098,1.627,panel)
        poster(x,-.055,.411,.784,1.573,1+j*4)
        box(x,0,.009,.057,.061,.392,steel)
        cyl(x,-.17,2.206,.044,.161,ivory,12)
        cyl(x,-.17,2.201,.036,.005,warm,12)
    T=W@pose(29.941,91.317,.711,pi)
    for j in range(4):
        x=(j-1.5)*1.16
        box(x,.007,.174,1.15,.101,1.988,ivory)
        poster(x,-.052,.254,1.062,1.761,j+3)
        box(x,-.197,2.19,1.16,.41,.04,ivory)
        box(x,-.28,2.172,1.04,.077,.021,warm)
        for xx in (x-.46,x+.46):
            box(xx,0,0,.045,.07,.19,steel)
    # Placed along the locker-side recess, beyond the right-hand stair pier.
    T=W@pose(26.397,100.32,.711,pi/2)
    for j in range(5):
        x=.328+j*.657
        frame(x,0,.055,.636,1.879,.022,.036,ivory)
        box(x,0,.083,.594,.015,1.811,ivory)
        poster(x,-.011,.205,.556,1.568,14+j)
        box(x,-.013,1.777,.566,.014,.093,panel)
        box(x,-.013,.101,.566,.014,.086,panel)
        for u in (-.264,.264):
            box(x+u,0,.017,.027,.037,.052,steel)
            box(x+u,0,0,.047,.41,.02,steel)
    flush('校史陈列馆 · 侧展带、四联灯箱和五块活动展架',.0014)
    T=W
    collection=s.objects['二楼 · 轨道射灯'].users_collection[0]
    # Tie the bank to the library exhibition circuit. The exhibit stays on
    # during daylight, including when the sunlight through the roof is weak.
    for j,(a,b,w,h,power,color) in enumerate([
        ((27.566,94.503,3.022),(27.566,94.041,2.052),1.78,.11,34,(1.,.929,.847)),
        ((26.71,94.98,2.98),(26.15,94.98,1.761),1.89,.14,34,(1.,.76,.49)),
        ((29.982,92.135,3.01),(29.982,91.33,1.96),4.13,.26,91,(1.,.688,.395)),
        ((29.69,92.83,3.029),(29.69,92.86,.747),3.98,1.36,58,(1.,.72,.454))]):
        lamp=bpy.data.lights.new('校史陈列馆 · 展墙洗光 %d'%(j+1),'AREA')
        lamp.shape='RECTANGLE'
        lamp.size=w
        lamp.size_y=h
        lamp.color=color
        ob=bpy.data.objects.new(lamp.name,lamp)
        collection.objects.link(ob)
        ob.location=W@Vector(a)
        ob.rotation_euler=(W.to_quaternion()@(Vector(b)-Vector(a)).to_track_quat('-Z','Y')).to_euler()
        ob['灯组']='图书馆 · 展墙'
        driver=lamp.driver_add('energy').driver
        for key,channel in [('g','图书馆 · 展墙'),('h','当地时间')]:
            v=driver.variables.new()
            v.name=key
            v.targets[0].id=s.objects['HHUC · 环境控制']
            v.targets[0].data_path='["'+channel+'"]'
        driver.expression=f"{power}*g*(.72+.28*min(1,max(0,abs(h-12)-5)))"
    bpy.context.view_layer.update()

history_display()
