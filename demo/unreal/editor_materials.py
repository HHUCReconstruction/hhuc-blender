"""Build a small number of shaders, reuse them across named material instances."""
import unreal as u
from editor_assets import BASE, TOOLS, LIB, DATA, save

ME=u.MaterialEditingLibrary
MP=u.MaterialProperty
TARGET=BASE+('/Campus/Materials' if DATA.get('campus') else '/Materials')
EXPOSED={'馆外 | 方砖步道','馆 | 广场拼方','馆 | 灰色踏面','路面 | 沥青',
         '广场西路 · 补面沥青','西门 · 旧沥青'}


def asset(name,cls,factory):
    path=TARGET+'/'+name
    result=LIB.load_asset(path) if LIB.does_asset_exist(path) else TOOLS.create_asset(name,TARGET,cls,factory())
    if result is None:
        raise ValueError('Cannot create '+path)
    return result


def shader(kind,channels,textures,spec):
    name='M_Library_'+kind+'_'+(channels or 'Plain')
    m=asset(name,u.Material,u.MaterialFactoryNew)
    ME.delete_all_material_expressions(m)
    def node(what,x,y,**kw):
        n=ME.create_material_expression(m,getattr(u,'MaterialExpression'+what),x,y)
        if kw:
            n.set_editor_properties(kw)
        return n
    def link(a,b,pin,out=''):
        if not ME.connect_material_expressions(a,out,b,pin):
            raise ValueError(f"Failed {name}: {out} -> {pin}")
    def output(n,prop,out=''):
        if not ME.connect_material_property(n,out,getattr(MP,'MP_'+prop)):
            raise ValueError(f"Failed output {name}: {prop}")
    def value(label,num,x,y):
        return node('ScalarParameter',x,y,parameter_name=label,default_value=float(num))
    def rgb(label,x,y,v):
        return node('VectorParameter',x,y,parameter_name=label,default_value=u.LinearColor(*v,1))
    def mul(a,b,x,y):
        f=node('Multiply',x,y)
        link(a,f,'A')
        link(b,f,'B')
        return f
    if kind=='led':
        # Lumen skips these tiny camera-visible emitters. Lighting of the
        # adjacent wall is supplied separately from the source centrelines.
        m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_UNLIT)
        output(rgb('Glow',-340,255,(0,0,0)),'EMISSIVE_COLOR')
        m.set_editor_property('two_sided',True)
        m.modify()
        save(m)
        return m
    if kind=='glass':
        m.set_editor_properties(dict(blend_mode=u.BlendMode.BLEND_TRANSLUCENT,two_sided=True,
            translucency_lighting_mode=u.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING))
        fresnel=node('Fresnel',-610,590)
        op=node('LinearInterpolate',-275,630,const_b=.84)
        link(value('BodyOpacity',.09,-600,470),op,'A')
        link(fresnel,op,'Alpha')
        output(op,'OPACITY')
    if kind=='foliage':
        m.set_editor_property('two_sided',True)
        m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE)
        if 'A' in channels:
            m.set_editor_properties(dict(blend_mode=u.BlendMode.BLEND_MASKED,opacity_mask_clip_value=.255))
    if kind=='print':
        m.set_editor_property('two_sided',True)
    samples={}
    if channels:
        if kind=='bark':
            # The linked plane trees have no UV seam. Project the mottled
            # bark in metres, then restore the whitewash up to the trunk line.
            pos=node('WorldPosition',-2600,-480)
            dots=[]
            for i,axis in enumerate(((.0082,.0057,.0005),(-.0013,.0003,.01),(0,0,1))):
                v=node('Constant3Vector',-2530,-180+i*190,constant=u.LinearColor(*axis,1))
                dot=node('DotProduct',-2190,-270+i*190)
                link(pos,dot,'A')
                link(v,dot,'B')
                dots.append(dot)
            uv=node('AppendVector',-1790,-410)
            link(dots[0],uv,'A')
            link(dots[1],uv,'B')
        elif kind=='water':
            pos=node('WorldPosition',-2060,-480)
            xy=node('ComponentMask',-1840,-480,r=True,g=True,b=False,a=False)
            link(pos,xy,'')
            uv=node('Multiply',-1580,-480,const_b=.01)
            link(xy,uv,'A')
        else:
            uv=node('TextureCoordinate',-1580,-480)
        multiplier=rgb('UVScale',-1580,-310,(1,1,1))
        mask=node('ComponentMask',-1300,-310,r=True,g=True,b=False,a=False)
        link(multiplier,mask,'')
        repeat=mul(uv,mask,-1090,-490)
        for idx,ch in enumerate(channels):
            sampler={'N':'NORMAL','R':'MASKS','A':'MASKS','D':'COLOR'}[ch]
            tex=node('TextureSampleParameter2D',-805,-780+idx*320,parameter_name='Map_'+ch,
                     texture=textures[spec['textures'][ch]],
                     sampler_type=getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+sampler))
            link(repeat,tex,'UVs')
            samples[ch]=tex
    color=rgb('Tint',-770,-1050,(1,1,1))
    if 'D' in samples:
        color=mul(color,samples['D'],-400,-690)
    if kind=='bark':
        h=node('Subtract',-910,1210)
        link(value('LimeHeight',130,-1140,1250),h,'A')
        link(dots[2],h,'B')
        bias=node('Add',-660,1230)
        link(h,bias,'A')
        link(mul(value('Flakes',19,-850,1420),color,-570,1480),bias,'B')
        band=node('Saturate',-420,1230)
        link(bias,band,'')
        wash=node('LinearInterpolate',-125,1090)
        link(color,wash,'A')
        grey=node('Add',-335,1570,const_b=.27)
        link(mul(color,value('Grain',1.16,-730,1610),-475,1610),grey,'A')
        link(grey,wash,'B')
        link(band,wash,'Alpha')
        color=wash
    output(color,'BASE_COLOR')
    if kind=='foliage':
        output(mul(color,value('Transmission',.43,-610,1120),-300,1110),'SUBSURFACE_COLOR')
    if 'N' in samples:
        output(samples['N'],'NORMAL')
    if 'A' in samples:
        output(samples['A'],'OPACITY_MASK','R')
    if 'R' in samples and kind=='street':
        finish=node('LinearInterpolate',-225,58,const_b=.18)
        link(samples['R'],finish,'A','R')
        link(value('Film',0,-530,152),finish,'Alpha')
        output(finish,'ROUGHNESS')
    elif 'R' in samples:
        output(samples['R'],'ROUGHNESS','R')
    else:
        output(value('Roughness',.56,-340,100),'ROUGHNESS')
    output(value('Metallic',0,-340,-35),'METALLIC')
    output(rgb('Glow',-340,255,(0,0,0)),'EMISSIVE_COLOR')
    # NullRHI assembles the graph. The DX12 client compiles for its actual
    # shader model when the level is opened.
    m.set_editor_property('two_sided',kind in ('glass','foliage','print'))
    if kind!='glass':
        m.set_editor_property('used_with_nanite',True)
    m.set_editor_property('used_with_instanced_static_meshes',True)
    m.modify()
    save(m)
    return m


def instance(name,master,spec,textures,time):
    mi=asset(name,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew)
    ME.set_material_instance_parent(mi,master)
    def scalar(n,v):
        ME.set_material_instance_scalar_parameter_value(mi,n,float(v))
    def vector(n,v):
        ME.set_material_instance_vector_parameter_value(mi,n,u.LinearColor(*v,1))
    maps=spec['textures']
    for ch,path in maps.items():
        ME.set_material_instance_texture_parameter_value(mi,'Map_'+ch,textures[path])
    tint=spec['base'] if 'D' not in maps else (1,1,1)
    if spec['name'] in ('路面 | 沥青','广场西路 · 补面沥青'):
        tint=(.48,.53,.59)
    if spec['name']=='西门 · 旧沥青':
        tint=(.155,.196,.242)
    if spec['name']=='馆内 | 烟灰窗玻璃':
        # The viewport colour stored in Blender is for solid preview. Using it
        # as a lit diffuse surface on both interfaces turns sunlit panes white.
        tint=(.026,.037,.041)
    if spec['name']=='馆内 | 清玻':
        tint=(.048,.061,.069)
    if spec['name']=='馆内 | 蓝灰夹胶采光玻璃':
        tint=(.18,.255,.32)
    if spec['kind']=='foliage' and 'D' in maps:
        tint=(.53,.71,.46) if '深绿' in spec['name'] else (.75,.87,.63)
    if '冷季草' in spec['name']:
        tint=(.72,.84,.56)
    if spec['kind']=='bark':
        scalar('LimeHeight',122 if '纵裂' in spec['name'] else 128)
    if DATA.get('campus'):
        if spec['kind']=='glass' and not spec['name'].startswith(('馆内','馆外')):
            tint=[.09*v for v in spec['base']]
        if spec['name']=='若水广场 · 夏草':
            tint=(.32,.67,.29)
        if spec['name']=='泳池 · 低风速绿水':
            tint=(.019,.064,.062)
        if spec['name']=='师生 · 老白石与原照凿痕':
            tint=(.74,.72,.66)
        if spec['name']=='若水路 · 风化混凝土':
            tint=(.63,.61,.59)
        if spec['kind']=='foliage':
            scalar('Transmission',.27)
        if spec['name'].startswith(('水园 · 斧凿','西园 · 踏步','西园 · 花岗岩')):
            tint=(.64,.62,.59)
    if spec['name'] in EXPOSED:
        # The Blender night view has wetness 0.47 on exposed pavement.
        wet=.47 if time=='night' else 0.
        tint=[c*(1-wet+wet*f) for c,f in zip(tint,(.44,.48,.51))]
        scalar('Film',wet*1.78)
    vector('Tint',tint)
    if maps:
        vector('UVScale',(*spec['repeat'],1))
    scalar('Metallic',spec['metal'])
    if 'R' not in maps:
        rough=spec['roughness']
        if DATA.get('campus') and ('外窗' in spec['name'] or '窗玻璃 | ' in spec['name']):
            rough=max(.145,rough)
        scalar('Roughness',max(.045,rough))
    if spec['kind']=='glass':
        opacity=.104 if spec['name']=='馆内 | 烟灰窗玻璃' else spec['opacity']
        if DATA.get('campus') and not spec['name'].startswith(('馆内','馆外')):
            opacity=min(opacity,.18 if '蓝绿' in spec['name'] else .105)
        scalar('BodyOpacity',opacity)
    glow=spec.get('emission')
    if glow:
        gain=26 if '夜间发光边缘' in spec['name'] else 16
        if time=='day' and spec['name']=='馆内 | 阅览灯管':
            gain=144
        if spec['name']=='馆外 | 檐口蓝白灯带':
            gain=19
        vector('Glow',[min(600,v*glow[time]*gain) for v in glow['rgb']])
    ME.update_material_instance(mi)
    LIB.set_metadata_tag(mi,'HHUC_Source',spec['name'])
    save(mi)
    return mi


def build_materials(textures):
    masters={}
    variants={'day':{},'night':{}}
    for i,(key,spec) in enumerate(DATA['materials'].items(),1):
        street=spec['name'] in EXPOSED
        kind='street' if street else spec['kind']
        if DATA.get('campus') and spec['name'] in ('旗帜','星'):
            kind='print'  # Single sheet with two visible sides.
        group=(kind,''.join(sorted(spec['textures'])))
        if group not in masters:
            masters[group]=shader(*group,textures,spec)
        mat=instance('MI_'+key[2:],masters[group],spec,textures,'day')
        variants['day'][key]=mat
        e=spec.get('emission')
        if street or (e and abs(e['day']-e['night'])>.0001 and max(e['rgb'])>0):
            night_parent=masters[group]
            if spec['name']=='馆外 | 檐口蓝白灯带':
                night_parent=shader('led','',textures,spec)
            mat=instance('MI_'+key[2:]+'_Evening',night_parent,spec,textures,'night')
        variants['night'][key]=mat
        if i%100==0:
            u.log(f"HHUC material {i}")
    u.log(f"HHUC {len(masters)} shader families")
    return variants


def skylight_transmission(sun_ray):
    """Project the five skylight edges onto receiving geometry along the sun.

    Virtual shadow maps resolve the truss, but the translucent glass does not
    attenuate direct sun in the same way as the two Cycles interfaces. Use a
    world-space light function so the exterior and the stairwell stay separate.
    The profile is in library metres, as in rooms/atrium.py.
    """
    m=asset('M_AtriumTransmission',u.Material,u.MaterialFactoryNew)
    ME.delete_all_material_expressions(m)
    m.set_editor_property('material_domain',u.MaterialDomain.MD_LIGHT_FUNCTION)
    def node(cls,x,y,**kw):
        item=ME.create_material_expression(m,getattr(u,'MaterialExpression'+cls),x,y)
        if kw:
            item.set_editor_properties(kw)
        return item
    def link(source,dest,pin):
        if not ME.connect_material_expressions(source,'',dest,pin):
            raise ValueError('Unconnected skylight material input '+pin)
    pos=node('WorldPosition',-1720,0)
    # Local X, Y are in metres. UE Y is reversed. A positive distance for
    # every edge means the ray intersects the glazing before reaching the sky.
    dx=sun_ray.x/sun_ray.z
    dy=-sun_ray.y/sun_ray.z
    h=7.016
    slope=4.69/6.43
    planes=[(1,0,-26.49),(-1,0,41.28),(0,1,-94.15),
            (0,-1,103.86),(-slope,1,34.85*slope-94.15)]
    edges=[]
    for nx,ny,k in planes:
        z=-(nx*dx+ny*dy)
        edges.append((nx,-ny,z,k-z*h))
    edges.append((0,0,-1,h))
    bound=None
    for i,(a,b,c,d) in enumerate(edges):
        y=i*220-580
        axis=node('Constant3Vector',-1660,y+95,constant=u.LinearColor(a*.01,b*.01,c*.01,1))
        dot=node('DotProduct',-1400,y)
        link(pos,dot,'A')
        link(axis,dot,'B')
        distance=node('Add',-1220,y,const_b=d)
        link(dot,distance,'A')
        if bound is None:
            bound=distance
        else:
            pair=node('Min',-1140+i*112,y-85)
            link(bound,pair,'A')
            link(distance,pair,'B')
            bound=pair
    ramp=node('Multiply',-610,180,const_b=6.0)
    link(bound,ramp,'A')
    inner=node('Saturate',-445,180)
    link(ramp,inner,'')
    loss=node('Multiply',-287,180,const_b=.65)
    link(inner,loss,'A')
    trans=node('OneMinus',-145,180)
    link(loss,trans,'')
    assert ME.connect_material_property(trans,'',MP.MP_EMISSIVE_COLOR)
    m.modify()
    save(m)
    return m
