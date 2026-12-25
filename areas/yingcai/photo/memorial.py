"""Northwest dedication stone and east court cutter inscription."""


def settle_yingcai_pebbles():
    '''Keep the surveyed bed and kerbs while breaking up rows of identical domes.'''
    import numpy as np
    rng=np.random.default_rng(20061126)
    def groups(label,per_stone):
        ob=s.objects[label]
        verts=ob.data.vertices
        co=np.empty(3*len(verts),dtype=np.float32)
        verts.foreach_get('co',co)
        return ob.data,co.reshape(-1,per_stone,3)
    bed,gravel=groups('浅色卵石 · 校道至碑前',18)
    centres=gravel.mean(axis=1,keepdims=True)
    x,y=centres[:,:,0],centres[:,:,1]
    count=len(gravel)
    offset=gravel-centres
    # The long axes follow small, irregular sweeps. Local displacement falls
    # away at the kerb. Keep the river stones embedded in the mortar bed.
    az=rng.uniform(-.88,.88,(count,1))+.43*np.sin(4*x+6*y)
    c,t=np.cos(az),np.sin(az)
    vx,vy=offset[:,:,0].copy(),offset[:,:,1].copy()
    offset[:,:,0]=vx*c-vy*t
    offset[:,:,1]=vx*t+vy*c
    offset*=rng.uniform(.74,1.10,(count,1,3))
    edge=np.clip((1.02+.349*np.maximum(0,-y-.468)-abs(x))/.18,0,1)
    centres[:,:,0]+=edge*(.011*np.sin(16*y+2*x)+rng.uniform(-.006,.006,(count,1)))
    centres[:,:,1]+=edge*(.009*np.cos(13*x-3*y)+rng.uniform(-.006,.006,(count,1)))
    centres[:,:,2]+=rng.uniform(-.004,.005,(count,1))
    offset[:,:,2]+=rng.uniform(-.27,.27,(count,1))*offset[:,:,0]
    bed.vertices.foreach_set('co',(centres+offset).ravel())
    bed.update()
    # Broad buff stones in the photograph are low ledges with broken edges.
    feet,chunks=groups('碑脚 · 两块黄石与散置山石',144)
    for piece in chunks[:2]:
        centre=piece.mean(axis=0)
        delta=piece-centre
        delta[:,:2]*=1+.077*np.sin(20*delta[:,0:1]+16*delta[:,1:2])
        delta[:,2]=.066*np.tanh(14*delta[:,2])+.052*delta[:,0]-.08*delta[:,1]
        piece[:]=centre+delta
    feet.vertices.foreach_set('co',chunks.ravel())
    feet.update()


def yingcai_memorial(a):
    global T, collection
    import json
    from pathlib import Path
    saved=T,collection
    settle_yingcai_pebbles()
    stone=s.objects['心系河海 · 原石及阴刻金字']
    collection=stone.users_collection[0]
    T=stone.matrix_world.copy()
    me=stone.data
    rock='英才内装 · 题名石紫褐花岗岩'
    p=mat(rock,'71615c',.825)
    # Match the speckled, mica-rich surface at three physical scales. Keep
    # the light quartz and dark biotite discrete under the canopy.
    uv=node('TexCoord',-2130,20).outputs['Object']
    cloud=noise(uv,2.12,-1830,730,5)
    dust=noise(uv,24.7,-1790,380,4)
    facet=noise(uv,79,-1730,30,3)
    fines=noise(uv,424,-1750,-610,2)
    drift=node('VectorMath',-1720,920)
    drift.operation='MULTIPLY'
    drift.inputs[1].default_value=(7.1,3.7,1.0)
    link(uv,drift.inputs[0])
    wash=noise(drift.outputs[0],2.42,-1470,962,4)
    base=ramp(cloud,'392e32','9f897d',-1430,680,.30,.698)
    base=mult(base,ramp(wash,'5c4440','fffcf8',-1220,886,.36,.62),.62,-945,660)
    ground=node('SeparateXYZ',-1820,1140)
    link(uv,ground.inputs[0])
    base=mult(base,ramp(ground.outputs[2],'726551','ffffff',-1470,1180,.07,.49),.69,-711,641)
    base=mult(base,ramp(dust,'8d7f76','fff9ef',-1460,445,.32,.657),.52,-655,492)
    grain_map=node('TexVoronoi',-1450,-240)
    grain_map.voronoi_dimensions='3D'
    grain_map.inputs['Scale'].default_value=201
    link(uv,grain_map.inputs['Vector'])
    chips=node('RGBToBW',-1210,-225)
    link(grain_map.outputs['Color'],chips.inputs[0])
    minerals=chips.outputs[0]
    salt=ramp(minerals,'040304','ebe3d8',-965,-223,.656,.795)
    black=ramp(minerals,'34272b','ffffff',-983,38,.183,.371)
    granular=mult(base,black,.90,-404,367)
    granular=mult(granular,ramp(facet,'594940','ffffff',-1110,265,.308,.629),.69,-174,360)
    scatter=node('MixRGB',70,260)
    scatter.blend_type='ADD'
    scatter.inputs[0].default_value=.124
    link(granular,scatter.inputs[1])
    link(salt,scatter.inputs[2])
    grain_color=mult(scatter.outputs[0],ramp(fines,'574842','fff8ee',-924,-573,.32,.665),.65,298,267)
    quartz=node('MixRGB',541,250)
    quartz.blend_type='ADD'
    quartz.inputs[0].default_value=.131
    link(grain_color,quartz.inputs[1])
    link(ramp(fines,'000000','eddfcb',-611,-706,.574,.736),quartz.inputs[2])
    p.location=(842,188)
    # Pale feldspar-rich patch below the left side of the inscription.
    # Its weight tapers off towards the upper and right shoulders.
    stained=node('VectorMath',-1465,1460)
    stained.operation='DISTANCE'
    stained.inputs[1].default_value=(-.79,-.57,.61)
    link(uv,stained.inputs[0])
    bleached=node('MixRGB',515,665)
    bleached.blend_type='ADD'
    weight=ramp(stained.outputs['Value'],'e8e8e8','000000',-927,1325,.17,1.45)
    link(weight,bleached.inputs[0])
    link(quartz.outputs[0],bleached.inputs[1])
    link(ramp(wash,'130d0b','665246',-655,939,.29,.67),bleached.inputs[2])
    link(bleached.outputs[0],p.inputs['Base Color'])
    link(ramp(minerals,'f5f5f5','bdbdbd',-610,-98,.17,.81),p.inputs['Roughness'])
    # Differing rock hardness leaves shallow cavities between angular crystals.
    b0=bump(p,dust,.010,.51)
    b1=bump(p,facet,.0058,.55,b0)
    b2=bump(p,grain_map.outputs['Distance'],.00197,.54,b1)
    bump(p,fines,.00197,.64,b2)
    me.materials[me.materials.find('题名石 · 褐红色花岗岩')]=M[rock]
    # The original carved triangles remain distinct from the body. Introduce
    # worn areas in the gilding, leaving the incised shape fully legible.
    gild=me.materials[me.materials.find('题名石 · 刻槽贴金')]
    nodes(gild)
    gp=next(n for n in gild.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    tc=node('TexCoord',-1540,824).outputs['Object']
    wear=noise(tc,27.5,-1250,666,4)
    grit=noise(tc,185,-1250,341,3)
    ochre=ramp(wear,'98702f','ffdb79',-958,665,.277,.679)
    link(mult(ochre,ramp(grit,'64462c','fffdf1',-950,414,.27,.63),.54,-508,595),gp.inputs['Base Color'])
    gp.inputs['Base Color'].default_value=rgb('d7a44d')
    gp.inputs['Roughness'].default_value=.477
    gp.inputs['Metallic'].default_value=.58
    gp.inputs['Coat Weight'].default_value=.048
    bump(gp,grit,.00072,.37)
    # Fine blades at the foot and open yellow sprays to the right of the script.
    green='英才内装 · 石畔深绿叶'
    light='英才内装 · 石畔嫩叶'
    petal='英才内装 · 石畔黄花'
    for name,c,r in ((green,'365531',.59),(light,'718939',.56),(petal,'ffc629',.49)):
        mat(name,c,r)
    rng=np.random.default_rng(62139)
    R=rng.uniform
    # Pinkish grit and two ochre foot stones are retained from the original
    # bed. Leave small breaks for their upper faces and the inscription date.
    for x0,y0,count in ((-.99,-.58,128),(-.73,-.445,87),(-.465,-.638,109),
                        (-.263,-.545,83),(-.826,-.813,203),(-.203,-.885,123),(.345,-.615,148),(.641,-.541,136),(.797,-.828,145)):
        for j in range(count):
            az=R(0,tau)
            u=Vector((cos(az),sin(az),0))
            v=Vector((-u.y,u.x,0))
            base=Vector((x0+R(-.083,.083),y0+R(-.046,.046),.073))
            length=R(.082,.229)
            height=R(.046,.13)
            half=R(.0016,.0043)
            pts=[]
            for t in (0,.18,.38,.59,.8,1):
                c=base+u*length*t**1.49+Vector((0,0,height*sin(t*2.58)))
                pts.extend((c-v*half*(1-.96*t**3),c+v*half*(1-.96*t**3)))
            build(pts,[(i,i+1,i+3,i+2) for i in (0,2,4,6,8)],green if R(0,1)<.64 else light)
    # The right bank runs up the stone shoulder and falls toward the path.
    # Each shoot carries opposing folded, curved leaves and a flower or bud.
    for j in range(112):
        x=R(.978,1.65)
        y=R(-1.18,-.215)
        root=Vector((x,y,.084))
        high=.44+.52*max(0,1-((y+.36)/.94)**2)
        top=root+Vector((R(-.129,.158),R(-.17,.13),high*R(.68,1.081)))
        top.z=min(top.z,.753+max(0,top.x-1.13)*.81)
        rod(root,top,.0024,green,6,.001)
        az=R(0,tau)
        for i in range(10):
            az+=2.396
            u=Vector((cos(az),sin(az),R(.15,.62)))
            v=Vector((-u.y,u.x,0))
            c=root.lerp(top,.252+.08*i)
            length=R(.067,.14)*(1-.032*i)
            half=length*R(.203,.335)
            pts=[]
            for t in (0,.23,.48,.74,1):
                q=c+u*(length*t)+Vector((0,0,length*(.32*t-.48*t*t)))
                w=half*(.013+.987*sin(pi*t)**.82)
                pts.extend((q-v*w,q+Vector((0,0,w*.255)),q+v*w))
            build(pts,[(k,k+1,k+4,k+3) for k in range(12) if k%3!=2],green if R(0,1)<.69 else light)
        if j%5==0:
            rod(top,top+Vector((0,-.009,.018)),.0057,light,7,.003)
            continue
        if j%3==0:continue
        n=Vector((R(-.49,.54),R(-1,-.36),R(.32,1))).normalized()
        a1=n.cross(Vector((0,0,1))).normalized()
        a2=n.cross(a1)
        size=R(.016,.031)
        for k in range(5):
            angle=k*tau/5+az
            u=cos(angle)*a1+sin(angle)*a2
            v=n.cross(u)
            q=top+u*size*.68+n*size*.18
            build([top,q-v*size*.42,q+u*size*.26-v*size*.27,
                   q+u*size*.32+v*size*.21,q+v*size*.39,q-n*size*.12],
                  [(k,(k+1)%5,5) for k in range(5)],petal)
        for k in range(7):
            axis=a1*cos(k*2.4)+a2*sin(k*2.4)
            rod(top,top+n*size*R(.31,.55)+axis*size*R(.08,.38),.00064,petal,4,.00084)
    flush('心系河海 · 石根麦冬与右侧黄花')
    plaque=s.objects['绞刀座 · 侧面铜牌与四角固定件']
    collection=plaque.users_collection[0]
    T=a.origin@pose(62.453,-12.431,.054,pi-.025)@pose(a=-pi/2)
    purple='英才内装 · 绞刀紫红石'
    grain(purple,'431d27','854547',.31,46,.00024)
    M[purple].diffuse_color=rgb('663139')
    box(0,-1.862,.25,1.994,.003,.419,purple)
    paths=json.loads((Path(__file__).parent/'refs/yingcai-cutter.json').read_text('utf8'))
    gold='英才内装 · 绞刀题刻贴金'
    mat(gold,'f3c669',.383,.52)
    a.caption('',0,-1.864,.459,1.908,.16,gold,contours=paths,depth=.0045)
    ob=flush('绞刀座 · 研究中心原字金刻')
    ob['题字']='疏浚技术教育部工程研究中心'
    T,collection=saved


yingcai_memorial(yc_inside)
