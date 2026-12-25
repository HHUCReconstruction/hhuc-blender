"""Build a small number of shaders, reuse them across named material instances."""
import unreal as u
from editor_assets import BASE, TOOLS, LIB, DATA, save
import blossom_lod
import surface_filter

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
    if kind in ('glass','frosted'):
        m.set_editor_properties(dict(blend_mode=u.BlendMode.BLEND_TRANSLUCENT,two_sided=True,
            translucency_lighting_mode=u.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING))
        fresnel=node('Fresnel',-610,590)
        density=value('BodyOpacity',.09,-600,470)
        output(value('GlassSpecular',.5,-310,824),'SPECULAR')
    if kind=='frosted':
        # Replace the view through the pane with blurred scene radiance. A
        # normal alpha blend would superimpose an in-focus copy of the room.
        pins={'CenterRGB':node('SceneColor',-820,-1160),
              'FilmUV':node('TextureCoordinate',-820,-1350),
              'BehindDepth':node('SceneDepth',-820,-970),
              'PaneDepth':node('PixelDepth',-820,-800),
              'Cone':value('FrostCone',.105,-820,-660),
              'Transmission':rgb('TransmissionTint',-820,-500,(1,1,1)),
              'FilmDensity':density,'Edge':fresnel}
        inputs=[]
        for label in pins:
            pin=u.CustomInput()
            pin.set_editor_property('input_name',label)
            inputs.append(pin)
        transmitted=node('Custom',-360,-970,inputs=inputs,code=surface_filter.FROSTED_TRANSMISSION,
                         output_type=u.CustomMaterialOutputType.CMOT_FLOAT3,description='Etched transmission')
        for label,source in pins.items():
            link(source,transmitted,label)
        output(transmitted,'EMISSIVE_COLOR')
        output(node('Constant',-280,480,r=.998),'OPACITY')
        output(rgb('Tint',-350,-240,(.04,.05,.055)),'BASE_COLOR')
        output(value('Roughness',.085,-340,100),'ROUGHNESS')
        m.modify()
        save(m)
        return m
    if kind=='glass':
        op=node('LinearInterpolate',-275,630,const_b=.84)
        link(density,op,'A')
        link(fresnel,op,'Alpha')
        output(op,'OPACITY')
    if kind=='foliage':
        m.set_editor_property('two_sided',True)
        m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE)
        if 'A' in channels:
            m.set_editor_properties(dict(blend_mode=u.BlendMode.BLEND_MASKED,opacity_mask_clip_value=.255))
    if kind=='wallTransfer':
        # The RGBA print uses the wall lighting. Keep the lettering crisp
        # without treating it as glazing or a two-sided foliage card.
        m.set_editor_properties(dict(blend_mode=u.BlendMode.BLEND_MASKED,opacity_mask_clip_value=.34))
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
            sampler={'N':'NORMAL','R':'MASKS','A':'MASKS','D':'COLOR','W':'MASKS'}[ch]
            tex=node('TextureSampleParameter2D',-805,-780+idx*320,parameter_name='Map_'+ch,
                     texture=textures[spec['textures'][ch]],
                     sampler_type=getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+sampler))
            if ch=='W':
                # A long, skewed projection avoids a visible reset every 1.75 m
                # and projects onto roofs and both campus facade directions.
                wp=node('WorldPosition',-2470,-1900)
                coords=node('AppendVector',-1460,-1990)
                for i,vec in enumerate(((.000797,.000463,0),(-.00031,.000719,.000788))):
                    axis=node('Constant3Vector',-2420,-1660+165*i,constant=u.LinearColor(*vec,1))
                    dot=node('DotProduct',-1900,-1850+165*i)
                    link(wp,dot,'A')
                    link(axis,dot,'B')
                    link(dot,coords,'AB'[i])
                link(coords,tex,'UVs')
            else:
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
    if kind in ('sprig','towerGrain') or kind in surface_filter.PAIRS:
        # Pixel footprint in cm, including changes in FOV and resolution.
        fov=node('ViewProperty',-1850,-635,
                 property=u.MaterialExposedViewProperty.MEVP_TAN_HALF_FIELD_OF_VIEW)
        ratio=node('Divide',-1570,-560)
        link(fov,ratio,'A')
        link(node('ViewSize',-1850,-425),ratio,'B')
        x=node('ComponentMask',-1330,-565,r=True,g=False,b=False,a=False)
        link(ratio,x,'')
        half_pixel=mul(x,node('PixelDepth',-1320,-360),-1090,-560)
        pixel=node('Multiply',-840,-540,const_b=2.)
        link(half_pixel,pixel,'A')
    if kind=='sprig':
        # Nanite preserves area, but the remaining triangles mostly carry
        # calyx and twig IDs. Zooming in restores the original material.
        # Smoothly replace unresolved detail over 2 to 7 cm per pixel.
        fade=node('SmoothStep',-575,-510,const_min=2.,const_max=7.)
        link(pixel,fade,'Value')
        mix=node('LinearInterpolate',-355,-650)
        link(color,mix,'A')
        link(rgb('PetalTint',-775,-800,(1,1,1)),mix,'B')
        link(fade,mix,'Alpha')
        color=mix
    if kind in surface_filter.PAIRS:
        pins={'Original':color,'Ground':rgb('GroundTint',-765,-1330,(0,0,0)),
              'Stripe':rgb('StripeTint',-765,-1600,(0,0,0)),
              'P':node('WorldPosition',-780,-1820),
              'Ray':node('CameraVectorWS',-780,-800),'Pixel':pixel}
        inputs=[]
        for label in pins:
            item=u.CustomInput()
            item.set_editor_property('input_name',label)
            inputs.append(item)
        color=node('Custom',-310,-980,inputs=inputs,code=surface_filter.CODE[kind],
                   output_type=u.CustomMaterialOutputType.CMOT_FLOAT3,description=kind)
        for label,source in pins.items():
            link(source,color,label)
    if kind=='towerGrain':
        # Reconstruct the metre-space cement ramp and its fine aggregate.
        # Bound the noise octaves by the pixel footprint to avoid sparkling.
        pos=node('WorldPosition',-1840,-1430)
        def grain(scale,y,levels):
            field=node('Noise',-850,y,levels=levels,scale=1.,turbulence=False,
                       output_min=0.,output_max=1.)
            link(mul(pos,scale,-1120,y),field,'')
            link(mul(pixel,scale,-1120,y+145),field,'FilterWidth')
            return field
        mottling=grain(value('CyclesPerCm',.0158,-1530,-1160),-1440,4)
        fine=grain(value('AggregatePerCm',1.2,-1530,-1940),-2020,2)
        # UE's gradient noise has a wider distribution than Blender Noise.
        # Restrain broad patches while keeping fine aggregate near the camera.
        ramp=node('SmoothStep',-595,-1260,const_min=.22,const_max=.8)
        link(mottling,ramp,'Value')
        contrast=node('LinearInterpolate',-385,-1380,const_a=.415,const_b=.605)
        link(ramp,contrast,'Alpha')
        base=node('LinearInterpolate',-350,-1180)
        link(color,base,'A')
        link(rgb('LightTint',-635,-1570,(1,1,1)),base,'B')
        link(contrast,base,'Alpha')
        speckle=node('LinearInterpolate',-565,-1910,const_a=.915,const_b=1.)
        link(fine,speckle,'Alpha')
        color=mul(base,speckle,-165,-860)
    weather=samples.get('W')
    if weather:
        # Let hardware mip filtering remove fine grain on distant surfaces.
        field=node('LinearInterpolate',-470,-1720,const_alpha=.29)
        link(weather,field,'A','R')
        link(weather,field,'B','G')
        aggregate=node('LinearInterpolate',-190,-1710,const_alpha=.23)
        link(field,aggregate,'A')
        link(weather,aggregate,'B','B')
        stain=node('LinearInterpolate',30,-1740,const_b=1.025)
        link(value('MinTint',.88,-420,-1500),stain,'A')
        link(aggregate,stain,'Alpha')
        color=mul(color,stain,230,-890)
        output(value('Reflectance',.32,-80,422),'SPECULAR')
    if kind=='weixueWall':
        # Secondary U is the interpolated distance below a sill or coping in
        # metres. Use the existing mip-filtered RGB mask for all three scales.
        pins={'Pigment':color, 'FieldRGB':weather,
              'DripUV':node('TextureCoordinate',-1150,-2420,coordinate_index=1),
              'SitePos':node('WorldPosition',-1150,-2580),
              'WearAmount':value('FacadeAge',1,-1150,-2740)}
        inputs=[]
        for label in pins:
            pin=u.CustomInput()
            pin.set_editor_property('input_name',label)
            inputs.append(pin)
        color=node('Custom',470,-1190,inputs=inputs,code=surface_filter.WEIXUE_WALL,
                   output_type=u.CustomMaterialOutputType.CMOT_FLOAT3,description='Weixue runoff')
        for label,source in pins.items():
            link(source,color,label)
    output(color,'BASE_COLOR')
    if kind=='foliage':
        back=node('LinearInterpolate',-404,1240)
        link(color,back,'A')
        link(rgb('LeafBack',-850,1360,(.18,.245,.064)),back,'B')
        link(value('LeafBackWeight',0.,-770,1540),back,'Alpha')
        output(mul(back,value('Transmission',.43,-610,1120),-110,1110),'SUBSURFACE_COLOR')
    if 'N' in samples:
        output(samples['N'],'NORMAL')
    if kind=='wallTransfer':
        output(samples['D'],'OPACITY_MASK','A')
    elif 'A' in samples:
        output(samples['A'],'OPACITY_MASK','R')
    if 'R' in samples and kind=='street':
        finish=node('LinearInterpolate',-225,58,const_b=.18)
        link(samples['R'],finish,'A','R')
        link(value('Film',0,-530,152),finish,'Alpha')
        output(finish,'ROUGHNESS')
    elif weather:
        variation=node('LinearInterpolate',-440,1750)
        link(value('RoughLow',.53,-830,1730),variation,'A')
        link(value('RoughHigh',.74,-830,1920),variation,'B')
        link(aggregate,variation,'Alpha')
        if 'R' in samples:
            combined=node('LinearInterpolate',-150,1710,const_alpha=.46)
            link(samples['R'],combined,'A','R')
            link(variation,combined,'B')
            variation=combined
        output(variation,'ROUGHNESS')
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


def instance(name,master,spec,textures,time,petal_tint=None):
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
        if spec.get('leaf') and 'A' in maps:
            # Scanned cards already contain the sunlit leaf colour. Keep the
            # canopy mid-tones below the limestone walls in the air view.
            tint=tuple(channel*gain for channel,gain in zip(tint,(.68,.72,.59)))
    if '冷季草' in spec['name']:
        tint=(.72,.84,.56)
    if spec['kind']=='bark':
        scalar('LimeHeight',122 if '纵裂' in spec['name'] else 128)
    if DATA.get('campus') and spec['name'] in surface_filter.FAMILIES:
        family=surface_filter.FAMILIES[spec['name']]
        for label,source in zip(('GroundTint','StripeTint'),surface_filter.PAIRS[family]):
            vector(label,next(s['base'] for s in DATA['materials'].values() if s['name']==source))
    if DATA.get('campus') and spec['name'] in surface_filter.TOWER:
        low,high,rate=surface_filter.TOWER[spec['name']]
        tint=surface_filter.linear(low)
        vector('LightTint',surface_filter.linear(high))
        scalar('CyclesPerCm',rate*.01)
    if DATA.get('campus'):
        if spec['kind']=='glass' and not spec.get('pane') and not spec['name'].startswith(('馆内','馆外')):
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
            leaf=spec.get('leaf')
            scalar('Transmission',.27 if not leaf else min(.84,.22+1.46*leaf['weight']))
            if leaf and leaf['back']:
                vector('LeafBack',leaf['back'])
                scalar('LeafBackWeight',.47)
        if 'W' in maps:
            profile=spec.get('finish',{})
            rough=max(.60 if spec.get('leaf') else .42,spec['roughness'])
            if 'runoff' in spec:
                scalar('FacadeAge',spec['runoff'])
                rough=min(.93,rough+.125*spec['runoff'])
            delta=profile.get('scatter',.085)
            scalar('RoughLow',max(.23,rough-delta))
            scalar('RoughHigh',min(.98,rough+delta))
            scalar('Reflectance',profile.get('specular',.19))
            scalar('MinTint',1-profile.get('variation',.17))
        if spec['name'].startswith(('水园 · 斧凿','西园 · 踏步','西园 · 花岗岩')):
            tint=(.64,.62,.59)
    if spec['name'] in EXPOSED:
        # The Blender night view has wetness 0.47 on exposed pavement.
        wet=.47 if time=='night' else 0.
        tint=[c*(1-wet+wet*f) for c,f in zip(tint,(.44,.48,.51))]
        scalar('Film',wet*1.78)
    if spec.get('pane'):
        wash={'etched':.35,'bronze':.039,'green':.094,'clear':.036}[spec['pane']]
        if 'frost_cone' in spec:
            wash=.11
            scalar('FrostCone',spec['frost_cone'])
            vector('TransmissionTint',spec['base'])
        tint=[v*wash for v in spec['base']]
    vector('Tint',tint)
    if petal_tint is not None:
        vector('PetalTint',petal_tint)
    if maps:
        vector('UVScale',(*spec['repeat'],1))
    scalar('Metallic',spec['metal'])
    if 'R' not in maps:
        rough=spec['roughness']
        scalar('Roughness',max(.045,rough))
    if spec['kind']=='glass':
        opacity=.104 if spec['name']=='馆内 | 烟灰窗玻璃' else spec['opacity']
        if spec.get('pane'):
            scalar('GlassSpecular',.32 if 'frost_cone' in spec else .72 if spec['pane']=='bronze' else .53)
        elif DATA.get('campus') and not spec['name'].startswith(('馆内','馆外')):
            opacity=min(opacity,.18 if '蓝绿' in spec['name'] else .105)
        scalar('BodyOpacity',opacity)
    glow=spec.get('emission')
    if glow:
        gain=26 if '夜间发光边缘' in spec['name'] else 16
        if time=='day' and spec['name']=='馆内 | 阅览灯管':
            gain=144
        if spec['name']=='馆外 | 檐口蓝白灯带':
            gain=19
        if spec['name']=='为学正门 · 楼名字面受光':
            gain=35
        if spec['name']=='为学正门 · 蓝白线灯':
            gain=20
        vector('Glow',[min(600,v*glow[time]*gain) for v in glow['rgb']])
    ME.update_material_instance(mi)
    LIB.set_metadata_tag(mi,'HHUC_Source',spec['name'])
    save(mi)
    return mi


def sprig_materials():
    result={}
    master=None
    for key,spec in DATA['materials'].items():
        if spec['name'] not in blossom_lod.SUPPORTS:
            continue
        if master is None:
            master=shader('sprig','',{},spec)
        for species,tint in blossom_lod.PETALS.items():
            slot=blossom_lod.slot_key(species,key,spec)
            result[slot]=instance('MI_'+slot[2:],master,spec,{},'day',petal_tint=tint)
    return result


def build_materials(textures):
    masters={}
    variants={'day':{},'night':{}}
    for i,(key,spec) in enumerate(DATA['materials'].items(),1):
        street=spec['name'] in EXPOSED
        kind='street' if street else spec['kind']
        if spec.get('frost_cone'):
            kind='frosted'
        if DATA.get('campus') and spec['name'] in ('旗帜','星'):
            kind='print'  # Single sheet with two visible sides.
        if DATA.get('campus'):
            kind=surface_filter.FAMILIES.get(spec['name'],kind)
            if spec['name'] in surface_filter.TOWER:
                kind='towerGrain'
            if 'runoff' in spec:
                kind='weixueWall'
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
    sprigs=sprig_materials() if DATA.get('campus') else {}
    for palette in variants.values():
        palette.update(sprigs)
    u.log(f"HHUC {len(masters)+int(bool(sprigs))} shader families")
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
