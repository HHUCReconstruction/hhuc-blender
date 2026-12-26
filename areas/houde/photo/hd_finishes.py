"""Houde-only, metre-scale colour, tangent normal and roughness textures.
These pack into the blend and travel together through the UE texture exporter.
"""
component("metric_image")


def hd_headrest_print(colour):
    """Fill the campus vector paths on the fabric tile, including the counters."""
    n=len(colour)
    for name,cx,cy,w,h in (('crest',.5,.551,.183,.183),('paths',.5,.393,.398,.099)):
        paths=json.loads((official_dir/(name+'.json')).read_text('utf8'))
        points=np.array([p for shape in paths for path in shape for p in path])
        low=points.min(0)
        span=np.ptp(points,axis=0)
        for shape in paths:
            rows={}
            for path in shape:
                pts=(((np.array(path)-low)/span-.5)*[w,-h]+[cx,cy])*n
                for (x,y),(u,v) in zip(pts,np.roll(pts,1,axis=0)):
                    for j in range(ceil(min(y,v)-.5),ceil(max(y,v)-.5)):
                        rows.setdefault(j,[]).append(x+(u-x)*(j+.5-y)/(v-y))
            for j,edges in rows.items():
                edges.sort()
                for a,b in zip(edges[::2],edges[1::2]):
                    patch=colour[j,ceil(a-.5):ceil(b-.5)]
                    patch[:]=.18*patch+.82*np.array([63,77,115])


def hd_finish(tag, label, tint, span, roughness, seed, metallic=0., n=1024):
    rng=np.random.default_rng(90137+seed)
    t=np.arange(n,dtype="f")/n
    def field(nx,ny=None):
        ny=ny or nx
        def interp(a,k):
            p=t*k
            i=p.astype('i')
            w=p-i
            w=(w*w*(3-2*w)).astype('f')
            return a[:,i]*(1-w)+a[:,(i+1)%k]*w
        return interp(interp(rng.random((ny,nx),dtype='f')-.5,nx).T,ny).T
    def groove(freq,axis=0,width=.004):
        q=np.abs((t*freq+.5)%1-.5)*span/freq
        line=np.clip(.5+(width-q)*n/span,0,1)
        return line[:,None] if axis else line[None,:]
    broad=field(4)*.74+field(12)*.48+field(31)*.25
    grain=rng.standard_normal((n,n),dtype='f')
    stone=field(n//4)*.63+field(n//9)*.59+grain*.109
    fine=field(79)*.66+field(166)*.48
    tone=7*broad+4*fine+grain*1.43
    height=.00047*broad+.00024*fine+.000039*grain
    rough=roughness+.068*fine+.041*broad+.024*grain
    if tag in ('panel','spandrel','render','plaster'):
        # Powdery paint, narrow runoff starting below joints, satin cladding.
        rain=field(115,6)*.51+field(279,12)*.42+field(42,3)*.55
        runoff=np.maximum(-rain-.075,0)*(.5+np.clip(field(12,5)+.36,0,1))
        tone+=6*broad+7*stone-32*runoff
        rough+=.092*runoff
        if tag in ('panel','spandrel'):
            joint=np.maximum(groove(4,width=.0027),groove(4,1,.0027)) if tag=='panel' else groove(6,width=.0023)
            tone-=joint*33
            rough+=joint*.14
            height=.00028*broad+.00012*fine+.000014*grain-.0018*joint
        elif tag=='plaster':
            tone=6*broad+4*stone+grain*1.13
            height=.00023*stone+.000084*fine
        else:
            height+=.00029*stone
    elif tag=='roof':
        # Long felt courses parallel to the parapets. Stagger the short
        # transverse laps instead of drawing a floor-tile grid on the roof.
        strip=(t*7).astype(int)
        ends=rng.uniform(.05,.95,7).astype('f')[strip]
        q=abs((t[:,None]-ends[None,:]+.5)%1-.5)*span
        seam9=np.maximum(groove(7,width=.019),np.clip((.018-q)*n/span,0,1))
        aggregate=field(192,43)*.6+stone*.56
        tone=13*broad+21*aggregate+4*grain-17*seam9+rng.uniform(-6,6,7)[strip]
        height=.00062*aggregate+.0028*seam9
        rough+=.043*aggregate+.045*seam9
    elif tag in ('granite','rose','limestone','apron','porcelain','border','terrazzo'):
        chip=np.clip((stone-.185)*11,0,1)
        pit=np.clip((-stone-.178)*11,0,1)
        if tag in ('granite','rose','apron'):
            tone+=broad*20+stone*17+chip*8-pit*14+grain
            height+=.00054*stone-.00024*pit
            rough+=.064*pit-.075*chip
            if tag=='apron':
                # A tile of this map covers the entire width of the plaza.
                # Follow the actual joints on the landing, with no second grid.
                panel=rng.normal(0,3.1,(12,10)).astype('f')
                tints=panel[(t*12).astype(int)[:,None],(t*10).astype(int)[None,:]]
                wear=field(11,5)*.63+field(41,22)*.42+field(105)*.32
                tone+=tints+20*wear-14*np.clip(-.42-1.6*wear,0,1)
                rough+=.075*wear
        elif tag=='limestone':
            tone+=field(24,81)*5.6+stone*7-pit*8
            height=.00011*stone+.00012*broad-.00012*pit
        elif tag=='terrazzo':
            tone+=stone*18+chip*18-pit*22
            height=.00016*stone+.00002*grain
            rough+=.048*pit-.027*chip
        else:
            # Pairs of 80 cm tiles with fine, flush joints. Keep the
            # original light strips at the entrance slightly smoother.
            joint=np.maximum(groove(4,width=.0016),groove(4,1,.0016))
            pieces=rng.uniform(-3.,3.,(4,4)).astype('f')
            ix=(t*4).astype(int)
            tone=6*broad+stone*6+grain*.97+pieces[ix[:,None],ix[None,:]]-joint*30
            rough+=.09*joint+field(23)*.063
            height=.00012*broad+.000028*stone-.00083*joint
    elif tag=='perforated':
        # Perforations on a 38 mm pitch. The recesses and the black baffles
        # stay separate so the checkerboard does not read as painted squares.
        u=((t*12+.5)%1-.5)**2
        radius=np.sqrt(u[:,None]+u[None,:])
        holes=np.clip((.224-radius)*62,0,1)
        tone=5*broad+grain*1.7-94*holes
        rough+=.1*holes
        height-=.0029*holes
    elif tag in ('velour','wool','slipcover','curtain','chaircloth'):
        nap=field(178,490)*.59+grain*.17
        tone=9*broad+19*nap+2.1*grain
        height=.00028*nap+.000071*grain
        rough+=nap*.12
        if tag=='curtain':
            tone+=7*np.cos(t[None,:]*tau*27)+12*field(54,8)
    elif tag=='beech':
        fibre=field(7,267)*.64+field(11,92)*.57+field(4,43)*.41
        tone=9*broad+20*fibre+grain*1.64
        height=.000061*fibre+.000011*grain
        rough+=.04*fibre
    def slope(axis):
        return (np.roll(height,1,axis)-np.roll(height,-1,axis))*(.5*n/span)
    normal=np.stack((slope(1),slope(0),np.ones_like(height)),axis=-1)
    normal=.5+.5*normal/np.linalg.norm(normal,axis=-1,keepdims=True)
    colour=np.array(tint,'f')+tone[:,:,None]+broad[:,:,None]*np.array([4.,1.,-3.],'f')
    if tag=='slipcover':
        hd_headrest_print(colour)
    name='厚德实材 · '+label
    p=mat(name,bytes(tint).hex(),roughness,metallic)
    p.inputs['Specular IOR Level'].default_value=.32 if tag!='porcelain' else .45
    if tag in ('velour','wool','slipcover','curtain','chaircloth'):
        p.inputs['Sheen Weight'].default_value=.09
    m=M[name]
    m['HHUC_metric_span']=span
    scale=node("VectorMath",-951,246)
    scale.operation='SCALE'
    scale.inputs['Scale'].default_value=1/span
    link(node('TexCoord',-1160,243).outputs['UV'],scale.inputs[0])
    for ch,buf,y in [('D',colour/255,491),('N',normal,-72),('R',rough,214)]:
        q=node('TexImage',-697,y)
        q.label='HHUC_'+ch
        q.image=metric_image('HD',tag,ch,buf)
        link(scale.outputs[0],q.inputs[0])
        if ch=='N':
            nm=node('NormalMap',-320,-90)
            link(q.outputs[0],nm.inputs['Color'])
            link(nm.outputs[0],p.inputs['Normal'])
        else:
            link(q.outputs[0],p.inputs['Base Color' if ch=='D' else 'Roughness'])
    return m


def hd_roof_courses(ob, tag):
    # Survey UV starts in world coordinates. The main building and the
    # rotated oval have different axes. Use one origin per roof, across slabs.
    mesh=ob.data
    slot=mesh.materials.find('厚德实材 · '+('炭褐卷材屋面' if tag=='roof' else '北侧旧石坪'))
    assert slot>=0
    origin=HD_OVAL if ob.name.startswith('西侧附楼 · 椭圆玻璃幕墙') else HD
    frame=origin.inverted() @ ob.matrix_world
    layer=mesh.uv_layers.active.data
    for face in mesh.polygons:
        if face.material_index!=slot or face.normal.z<.999:
            continue
        for li,vi in zip(face.loop_indices,face.vertices):
            p=frame @ mesh.vertices[vi].co
            layer[li].uv=(p.y,-p.x) if tag=='roof' else (p.x+29.135,(p.y+6.771)*12.41/(12*1.019))
    mesh.update()


def hd_apply_finishes():
    # Restrict reassignments to this building. In particular, the auditorium
    # fabrics, gallery stone and timber were originally shared across campus.
    roster=[
        (hd_ice,'panel','浅蓝缎面氟碳板',(182,194,202),4.08,.47,.17),
        (mid,'spandrel','淡青灰窗下板',(163,177,184),5.82,.57,.09),
        (hd_wash,'render','乳白细砂外墙',(203,208,207),5.62,.79,0),
        (hd_tilewall,'limestone','暖白细孔石灰岩',(206,199,185),2.91,.43,0),
        (hd_paint,'plaster','室内米白细涂料',(213,211,204),3.33,.805,0),
        (hd_tile,'porcelain','浅米抛光地砖',(186,173,154),3.20,.158,0),
        ('门厅 · 浅带','border','象牙白嵌带',(213,208,194),3.20,.152,0),
        (hd_floor,'terrazzo','银灰水磨石',(157,160,157),1.63,.358,0),
        (stone,'granite','细凿灰麻石',(154,148,141),1.72,.67,0),
        (pink,'rose','粉灰花岗岩',(163,148,139),2.97,.678,0),
        (pave,'apron','北侧旧石坪',(119,113,107),12.41,.721,0),
        (roof,'roof','炭褐卷材屋面',(68,66,66),6.916,.82,0),
        (hd_fabric,'velour','报告厅靛蓝绒布',(29,51,97),.58,.846,0),
        ('礼堂 · 暖灰地毯','wool','报告厅暖灰地毯',(134,125,116),1.12,.883,0),
        (hd_ceiling,'perforated','报告厅穿孔吸声板',(153,151,144),.456,.761,0),
        (hd_birch,'beech','浅榉木清漆',(190,171,136),1.922,.431,0),
        (hd_cover,'slipcover','校名棉布椅套',(235,231,228),1.,.851,0),
        (hd_drape,'curtain','报告厅棕色褶帘',(129,85,50),.80,.82,0),
        (hd_chair,'chaircloth','报告厅灰褐座面',(120,103,99),.54,.817,0)]
    local={'80','81','82','239','240','241','242','243','244','245'}
    relevant=[ob for c in bpy.data.collections if c.name.split()[0] in local
              for ob in c.objects if ob.type=='MESH']
    relevant.extend([s.objects[name] for name in ('厚德 · 北翼梯前石坪与三道斜园路','厚德楼 · 四层球灯花架')])
    for index,(old,tag,title,rgb9,span,r,m) in enumerate(roster):
        entries=[(ob,slot) for ob in relevant for slot in ob.material_slots if slot.name==old]
        if tag=='perforated':
            entries=[(ob,slot) for ob,slot in entries if '木饰面、窗帘、舞台与条形吊顶' in ob.name]
        if not entries:continue
        size=2048 if tag=='apron' else 768 if tag in ('border','plaster','velour') else 1024
        finish=hd_finish(tag,title,rgb9,span,r,index,m,size)
        for ob,slot in entries:
            assert ob.data.users==1,ob.name
            slot.material=finish
            if tag in ('roof','apron'):
                hd_roof_courses(ob,tag)
            if ob.name not in hd_changed:hd_changed.append(ob.name)
    for ob in relevant:
        if ob.name.startswith(('北翼 · 首层','门厅 · 点式')):
            for slot in ob.material_slots:
                if slot.name in ('东区 · 芝麻灰踏步','现场 · 厚德 东区 · 芝麻灰踏步'):
                    slot.material=M['厚德实材 · 细凿灰麻石']
    print('Houde material batches:',len(hd_changed),flush=True)


hd_apply_finishes()
