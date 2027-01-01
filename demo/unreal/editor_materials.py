"""Build a small number of shaders, reuse them across named material instances."""
import unreal as u
from editor_assets import BASE, TOOLS, LIB, DATA, save
import blossom_lod
import surface_filter

ME=u.MaterialEditingLibrary
MP=u.MaterialProperty
TARGET=BASE+('/Campus/Materials' if DATA.get('campus') else '/Materials')
EXPOSED={'若水旱喷 · 浅灰火烧麻石','若水旱喷 · 暗褐石嵌带','馆外 | 方砖步道','馆 | 广场拼方','馆 | 灰色踏面','路面 | 沥青',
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
    if kind in ('flagCloth','spray'):
        # Offset in campus centimetres. FBX is the neutral basis, not the
        # evaluated first frame. The red field and print use one set of UVs.
        clock=node('Time',-1770,960)
        if kind=='flagCloth':
            coord=node('TextureCoordinate',-1770,790)
            source='''
float u = saturate(Coord.x), v = saturate(Coord.y);
float4 phase=float4(7.1*u-1.27*v+.54*sin(4*v),13.6*u+2.65*v,
                    22.1*u-4.1*v,2.2*u+.36*v)-Seconds*float4(4.2,6.7,10.4,1.58);
float q=dot(sin(phase),float4(.19,.057,.022,.165)*pow(max(.000001,u),float4(.78,1.32,2.,1.35)));
float r=dot(cos(phase),float4(.043,.022,.009,.034))*u*u;
float z=dot(sin(phase+1.18),float4(.064,.026,.018,.074))*pow(u,1.4);
return 100*float3(.5*r-.8660254*q,-.5*q-.8660254*r,z);
'''
        else:
            coord=node('WorldPosition',-1770,790)
            source='''
// Same 42 s edit as areas/ruoshui/photo/jet_cycle.py. All detached
// droplets use their parent nozzle, rather than the nearest world point.
float id = round(Nozzle.x);
bool side = id >= 5;
float lane = side ? fmod(id-5,65)-32 : id-2;
float groupId = side ? floor(abs(lane)/9) : abs(lane);
float offset = side ? (id < 70 ? -2.85 : 2.85) : 0;
float3 pivot = float3(120.14-offset, -63-lane*(side ? .245 : 2.04), .047);
float t = fmod(Seconds+33,42);
if (id >= 135) return float3(0,0,0);
float delay = .23*groupId;
float fan = smoothstep(13.4,15.5,t)-smoothstep(18.1,20.8,t);
float haze = smoothstep(18.2,20.4,t)-smoothstep(23.4,25.3,t);
float height, reach;
if (side) {
    float crest = smoothstep(28+delay,31+delay,t)-smoothstep(36-delay,40,t);
    height = .034+.39*fan+.165*haze+.96*crest;
    reach = .055+.56*fan+.87*haze+.94*crest;
} else {
    float pulse = smoothstep(0,2+delay,t)-smoothstep(3.2,6.5,t)
                + smoothstep(6.6,8.7+delay,t)-smoothstep(10,13.4,t);
    float rise = smoothstep(24+delay,27+delay,t)-smoothstep(35-delay,39.8,t);
    height = .122+(.78-.058*groupId)*pulse+.115*fan-.067*haze
             +(.825-.052*groupId+.046*cos(3*t+groupId))*rise;
    reach = .42+.5*pulse+.56*rise+1.12*fan+.83*haze;
}
float h = Coord.z*.01;
float phase = (id-5)*2.39996;
float spread = side ? saturate((.56*fan+.87*haze)*1.66)*saturate((h-.064)/2.46) : 0;
float3 plume = spread*float3(34*cos(phase),-54*sin(phase),26.5*sin(3*phase));
float3 rest = Coord.xyz-100*pivot;
float3 moving = rest*float3(reach,reach,height)+plume;
float v = abs(Nozzle.y-.5);
if (v>1.5) {
    float flight = frac(v-2+Seconds*(side ? 30.0 : 21.0)/42);
    return moving*float3(flight,flight,4*flight*(1-flight))-rest;
}
float a = phase + v*(14+2*sin(phase))-Seconds*5.684786706;
float r = sin(3.14159265*v);
return moving-rest + r*r*(side ? .5 : 1.2)*float3(cos(a),sin(a),.39*sin(a+.76));
'''
        pins=[]
        for key in (('Coord','Seconds','Nozzle') if kind=='spray' else ('Coord','Seconds')):
            pin=u.CustomInput()
            pin.set_editor_property('input_name',key)
            pins.append(pin)
        wave=node('Custom',-1290,850,inputs=pins,code=source,description='Ruoshui displacement',
                  output_type=u.CustomMaterialOutputType.CMOT_FLOAT3)
        link(coord,wave,'Coord')
        link(clock,wave,'Seconds')
        if kind=='spray':
            nozzle=node('TextureCoordinate',-1770,1150,coordinate_index=1)
            link(nozzle,wave,'Nozzle')
        output(wave,'WORLD_POSITION_OFFSET')
        if kind=='flagCloth':
            # WPO changes the silhouette but leaves the rest-frame normals
            # in place. Differentiate the lateral travel in cloth UVs to let
            # the light follow the folds, including the smaller fly ripples.
            slopes='''
float u=clamp(Coord.x,.006,1.), v=saturate(Coord.y);
float4 freq=float4(7.1,13.6,22.1,2.2);
float4 vertical=float4(-1.27,2.65,-4.1,.36);
float4 ph=freq*u+vertical*v-Seconds*float4(4.2,6.7,10.4,1.58);
ph.x+=.54*sin(4*v);
vertical.x+=2.16*cos(4*v);
float4 power=float4(.78,1.32,2.,1.35);
float4 amp=float4(.19,.057,.022,.165)*pow(u,power);
float du=dot(amp,cos(ph)*freq+sin(ph)*power/u);
float dv=dot(amp,cos(ph)*vertical);
return normalize(float3(du/(1.925-.035*v),dv/1.41,1.));
'''
            normal=node('Custom',-1250,1200,inputs=pins,code=slopes,description='Ruoshui moving folds',
                        output_type=u.CustomMaterialOutputType.CMOT_FLOAT3)
            link(coord,normal,'Coord')
            link(clock,normal,'Seconds')
            output(normal,'NORMAL')
            output(value('FabricSpecular',.18,-330,460),'SPECULAR')
        if kind=='spray':
            m.set_editor_properties(dict(blend_mode=u.BlendMode.BLEND_TRANSLUCENT,two_sided=True,
                translucency_lighting_mode=u.TranslucencyLightingMode.TLM_SURFACE_PER_PIXEL_LIGHTING))
            # Integrate mist in world space through a single, transparent box.
            # No camera-facing cards, per-frame random values or solid particles.
            mist_code='''
float t = fmod(Seconds+33,42);
if (Id.x < 134.5) {
    // The core atomises around the crest. Let highlights travel downstream
    // and let the mist carry the light when pressure falls to the floor.
    float fogMix = smoothstep(18.1,20.5,t)-smoothstep(23.4,25.5,t);
    float v = abs(Id.y-.5);
    if (v>1.5) return Density*(1-.32*fogMix);
    float phase = 6.2831853*(v*3.2-Seconds*38/42)+Id.x*2.39996;
    float ragged = .66+.20*sin(phase)+.14*sin(phase*2+v*6.2);
    float tip = smoothstep(.28,.95,v);
    float decay = lerp(1,ragged,tip);
    if (Id.x>4.5) {
        float fanMix = smoothstep(13.4,15.5,t)-smoothstep(18.1,20.8,t);
        decay *= (.87-.22*tip)*(1-.87*fogMix-.35*fanMix);
    } else decay *= 1-.58*fogMix;
    return Density*decay;
}
if (Facing < 0) return 0;
float pressure = .48*(smoothstep(13.4,16,t)-smoothstep(18.5,21,t))
               + .93*(smoothstep(18.5,21,t)-smoothstep(23.3,25.6,t))
               + .18*(smoothstep(28,31,t)-smoothstep(36,40,t));
if (pressure < .001) return 0;
float3 p = Pos.xyz*.01-float3(120.14,-63,.052);
float3 ray = -normalize(ToEye.xyz);
float3 safeRay = sign(ray)*max(abs(ray),.0001)+.000001;
float3 edge = float3(3.85,8.82,.852);
float3 farHit = (sign(safeRay)*edge-(p-float3(0,0,.852)))/safeRay;
float span = clamp(min(farHit.x,min(farHit.y,farHit.z)),0,16);
float optical = 0;
float w = 6.2831853*t/42;
[unroll] for (int i=0;i<14;i++) {
    float3 q=p+ray*(span*(i+.5)/14);
    float2 fade=1-smoothstep(float2(1.84,5.17),float2(3.81,8.77),abs(q.xy));
    float n=.48+.105*sin(2.3*q.y+sin(q.x+2*w)+1.9*sin(2*w))
            +.068*cos(4.3*q.x-1.4*q.y+q.z+2.1*cos(3*w))
            +.041*sin(7.7*q.y+3.1*q.z+1.6*q.x-5*w);
    float f=max(0,n-.76*q.z/(1.704*pressure));
    optical+=fade.x*fade.y*f*f;
}
return 1-exp(-.71*optical*span/14);
'''
            mist_inputs={'Id':nozzle,'Pos':coord,'ToEye':node('CameraVectorWS',-1610,1580),
                         'Facing':node('TwoSidedSign',-1610,1670),'Seconds':clock,
                         'Density':value('Density',.27,-1610,1780)}
            args=[]
            for label in mist_inputs:
                pin=u.CustomInput()
                pin.set_editor_property('input_name',label)
                args.append(pin)
            opacity=node('Custom',-1120,1530,inputs=args,code=mist_code,description='Ruoshui optical depth',
                         output_type=u.CustomMaterialOutputType.CMOT_FLOAT1)
            for label,wire in mist_inputs.items():
                link(wire,opacity,label)
            output(opacity,'OPACITY')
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
    def field_node(source,pins,label,size,x,y):
        inputs=[]
        for key in pins:
            pin=u.CustomInput()
            pin.set_editor_property('input_name',key)
            inputs.append(pin)
        q=node('Custom',x,y,description=label,code=source,inputs=inputs,
               output_type=getattr(u.CustomMaterialOutputType,'CMOT_FLOAT'+str(size)))
        for key,p in pins.items():
            link(p,q,key)
        return q
    def components(src,keys,x,y):
        q=node('ComponentMask',x,y,**{k:k in keys for k in 'rgba'})
        link(src,q,'')
        return q
    samples={}
    outside=kind in ('asphalt','basketWeave','pavingStone','sprayDeck','facadeTile','facadePaint','weixueWall')
    wall=kind in ('facadeTile','facadePaint','weixueWall')
    if outside:
        site=node('WorldPosition',-3110,-1450)
        flags={'SitePos':site,'IsWall':node('Constant',-3100,-1200,r=float(wall))}
        use=field_node(surface_filter.EXTERIOR_FIELD,flags,'Site wear',3,-2800,-1340)
        fraction=components(use,'r',-2430,-1330)
        pigment=components(use,'g',-2420,-1160)
        polish=components(use,'b',-2420,-1010)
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
        alternate=None
        if kind=='asphalt':
            coords=field_node(surface_filter.ASPHALT_COORDS,{'SitePos':site,'InvSize':mask},'Road projections',4,-2370,-480)
            repeat=components(coords,'rg',-1960,-470)
            alternate=components(coords,'ba',-1960,-650)
            intact=node('SmoothStep',-1950,-940,const_min=.04,const_max=.66)
            link(fraction,intact,'Value')
            fraction=node('LinearInterpolate',-1710,-950,const_a=.23,const_b=1.)
            link(intact,fraction,'Alpha')
        elif kind in ('basketWeave','facadeTile','weixueWall','pavingStone','sprayDeck') and 'D' in channels:
            delta=components(rgb('BondShift',-1840,-910,(0,0,0)),'rg',-1490,-910)
            alternate=node('Add',-1140,-820)
            link(repeat,alternate,'A')
            link(delta,alternate,'B')
        for idx,ch in enumerate(channels):
            sampler={'N':'NORMAL','R':'MASKS','A':'MASKS','D':'COLOR','W':'MASKS','G':'MASKS'}[ch]
            tex=node('TextureSampleParameter2D',-805,-780+idx*320,parameter_name='Map_'+ch,
                     texture=textures[spec['textures'][ch]],
                     sampler_type=getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+sampler))
            if ch=='G':
                # Site-wide grass pigment at 1:1 UVs, independent of the
                # small repeating blade tile. Keep the original FBX V flip.
                link(uv,tex,'UVs')
            elif ch=='W':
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
            if alternate is not None and ch in 'DNR':
                second=node('TextureSampleParameter2D',-1140,680+idx*300,parameter_name='Map_'+ch,
                            texture=textures[spec['textures'][ch]],
                            sampler_type=getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+sampler))
                link(alternate,second,'UVs')
                mix=node('LinearInterpolate',-530,700+idx*300)
                link(tex,mix,'A')
                link(second,mix,'B')
                link(fraction,mix,'Alpha')
                tex=mix
                if ch=='N':
                    tex=node('Normalize',-310,730+idx*300)
                    link(mix,tex,'')
            samples[ch]=tex
    color=rgb('Tint',-770,-1050,(1,1,1))
    if 'D' in samples:
        color=mul(color,samples['D'],-400,-690)
    if kind=='summerTurf':
        color=mul(color,samples['G'],-220,-810)
        output(value('GrassSpecular',.19,-370,1030),'SPECULAR')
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
    if outside:
        color=mul(color,pigment,740,-1000)
        if not weather:
            output(value('MineralSpecular',.25,-170,420),'SPECULAR')
    if kind=='sprayDeck':
        wet=field_node(surface_filter.SPRAY_FOOTPRINT,{'SitePos':site,'Mottle':fraction},'Splash zone',1,-1130,2450)
        dye=node('LinearInterpolate',-450,2420,const_a=1.)
        link(rgb('WetStone',-880,2450,(.34,.36,.4)),dye,'B')
        link(wet,dye,'Alpha')
        color=mul(color,dye,915,-810)
        smooth=node('LinearInterpolate',-250,2620)
        link(samples['N'],smooth,'A')
        link(rgb('SmoothNormal',-785,2660,(0,0,1)),smooth,'B')
        link(wet,smooth,'Alpha')
        samples['N']=node('Normalize',-70,2620)
        link(smooth,samples['N'],'')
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
    if 'R' in samples:
        rough_map=components(samples['R'],'r',-430,345)
        if outside:
            rough_map=mul(rough_map,polish,-250,345)
    if 'R' in samples and kind in ('street','asphalt','pavingStone','sprayDeck'):
        finish=node('LinearInterpolate',-225,58,const_b=.18)
        link(rough_map,finish,'A')
        link(value('Film',0,-530,152),finish,'Alpha')
        if kind=='sprayDeck':
            splash=node('LinearInterpolate',160,220,const_b=.094)
            link(finish,splash,'A')
            link(wet,splash,'Alpha')
            finish=splash
        output(finish,'ROUGHNESS')
    elif weather:
        variation=node('LinearInterpolate',-440,1750)
        link(value('RoughLow',.53,-830,1730),variation,'A')
        link(value('RoughHigh',.74,-830,1920),variation,'B')
        link(aggregate,variation,'Alpha')
        if 'R' in samples:
            combined=node('LinearInterpolate',-150,1710,const_alpha=.46)
            link(rough_map,combined,'A')
            link(variation,combined,'B')
            variation=combined
        if outside and 'R' not in samples:
            variation=mul(variation,polish,140,1710)
        output(variation,'ROUGHNESS')
    elif 'R' in samples:
        output(rough_map,'ROUGHNESS')
    else:
        output(value('Roughness',.56,-340,100),'ROUGHNESS')
    output(value('Metallic',0,-340,-35),'METALLIC')
    emission=rgb('Glow',-340,255,(0,0,0))
    if kind=='spray':
        # The recessed fittings light the foot of each stream most strongly.
        height=node('ComponentMask',-1110,2030,r=False,g=False,b=True,a=False)
        link(coord,height,'')
        falloff=node('SmoothStep',-860,2030,const_min=10.,const_max=530.)
        link(height,falloff,'Value')
        light=node('LinearInterpolate',-615,2010,const_a=1.5,const_b=.74)
        link(falloff,light,'Alpha')
        emission=mul(emission,light,-160,540)
    output(emission,'EMISSIVE_COLOR')
    # NullRHI assembles the graph. The DX12 client compiles for its actual
    # shader model when the level is opened.
    m.set_editor_property('two_sided',kind in ('glass','foliage','print','flagCloth','spray'))
    if kind not in ('glass','flagCloth','spray'):
        m.set_editor_property('used_with_nanite',True)
    m.set_editor_property('used_with_instanced_static_meshes',True)
    m.modify()
    save(m)
    return m


# Linear gains for the campus panorama pass, before the night wetness layer.
# Keep neutral paved paths distinct from the turf even in strong sunlight.
SURVEY_TONES = {
    '若水广场 · 夏草': (.71,.68,.75),
    '醉花樱 · 草地微地形': (.67,.78,.71),
    '草地 | 冷季草': (.60,.69,.57),
    '西园 · 草皮与树荫': (.75,.77,.74),
    '人行道 | 灰色联锁砖': (.69,.72,.74),
    '路面 | 沥青': (.82,.83,.83),
    '现场 · 文体馆 路面 | 沥青': (.74,.76,.78),
    '现场 · 文体馆 东区 · 小砖': (.74,.76,.79),
    '铺地 | 刷面': (.63,.68,.76),
    '现场 · 为学 为学 | 天然石地坪': (.76,.79,.84),
    '为学 | 天然石地坪': (.81,.84,.89),
    '馆内 | 书架实木封板': (.84,.86,.91),
    '英才内装 · 门厅灰麻水磨石': (.87,.88,.90),
    '为学中庭 · 嵌卵石': (.76,.8,.85),
}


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
    if spec['kind']=='spray':
        scalar('Density',spec['opacity'])
        tint=(.53,.64,.68) if time=='day' else (.13,.17,.19)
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
    if spec['kind']=='foliage' and 'D' in maps and not spec.get('garden'):
        tint=(.53,.71,.46) if '深绿' in spec['name'] else (.75,.87,.63)
        if spec.get('leaf') and 'A' in maps:
            # Scanned cards already contain the sunlit leaf colour. Keep the
            # canopy mid-tones below the limestone walls in the air view.
            tint=tuple(channel*gain for channel,gain in zip(tint,(.68,.72,.59)))
        if spec['name']=='色叶 | 枫叶' and 'A' in maps:
            # Blender mixes 61% russet over the tree_small_02 leaf scan.
            # Match that mix at its alpha-weighted mean in linear light,
            # retaining the scan's veins and a neutral canopy exposure.
            mean=(.1424,.1920,.0410)
            pigment=surface_filter.linear('98412a')
            tint=tuple(.56*(.39+.61*c/a) for c,a in zip(pigment,mean))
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
        if spec['kind']=='glass' and not spec.get('pane') and not spec.get('shade') and not spec['name'].startswith(('馆内','馆外')):
            tint=[.09*v for v in spec['base']]
        if spec.get('garden')=='pad':
            tint=(.52,.58,.52)
        if spec['name'].startswith('池岸 · 风掠暗水'):
            tint=tuple(c*.54 for c in spec['base'])
        if spec['name'].startswith('池鹤 · '):
            tint=(.83,.83,.83)
        if spec['name']=='泳池 · 低风速绿水':
            tint=(.019,.064,.062)
        if spec['name']=='师生 · 老白石与原照凿痕':
            tint=(.74,.72,.66)
        if spec['name']=='若水路 · 风化混凝土':
            tint=(.63,.61,.59)
        if spec['name'] in SURVEY_TONES and 'D' in maps:
            tint=SURVEY_TONES[spec['name']]
        if spec['kind']=='foliage':
            leaf=spec.get('leaf')
            strength=.27 if not leaf else min(.84,.22+1.46*leaf['weight'])
            scalar('Transmission',{'leaf':.38,'petal':.46,'pad':.16,'canvas':.326}.get(spec.get('garden'),strength))
            if leaf and leaf['back']:
                vector('LeafBack',leaf['back'])
                scalar('LeafBackWeight',.47)
        exterior=surface_filter.exterior_kind(spec)
        if spec.get('tile') or exterior in ('basketWeave','pavingStone','sprayDeck'):
            vector('BondShift',surface_filter.bond_shift(spec))
        if 'W' in maps:
            profile=spec.get('finish',{})
            rough=max(.60 if spec.get('leaf') else .42,spec['roughness'])
            if 'runoff' in spec:
                scalar('FacadeAge',spec['runoff'])
                rough=min(.93,rough+.125*spec['runoff'])
            delta=profile.get('scatter',.085)
            facade=exterior in ('facadeTile','facadePaint') or 'runoff' in spec
            if facade:
                rough=max(.65,rough)
            scalar('RoughLow',max(.56 if facade else .23,rough-delta))
            scalar('RoughHigh',min(.98,rough+delta))
            scalar('Reflectance',min(.24 if facade else 1.,profile.get('specular',.19)))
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
        if spec['name']=='卓越外墙 · 蓝灰镀膜玻璃':
            wash=.148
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
            specular=.32 if 'frost_cone' in spec else .72 if spec['pane']=='bronze' else .53
            scalar('GlassSpecular',.78 if spec['name']=='卓越外墙 · 蓝灰镀膜玻璃' else specular)
        elif spec.get('shade')=='roller':
            scalar('GlassSpecular',.14)
        elif DATA.get('campus') and not spec['name'].startswith(('馆内','馆外')):
            if spec['name'] not in ('花廊 · 雾面玻璃','西园小屋 · 窗玻璃'):
                opacity=min(opacity,.18 if '蓝绿' in spec['name'] else .105)
        scalar('BodyOpacity',opacity)
    glow=spec.get('emission')
    if glow:
        gain=26 if '夜间发光边缘' in spec['name'] else 16
        if spec['kind']=='spray':
            # Thin, moving translucent ribbons only cover a fraction of a
            # pixel in a wide shot. Calibrate against the lit dusk reference.
            gain={'水帘':112,'水雾':295}.get(spec['name'].split(' · ')[-1],181)
        if time=='day' and spec['name']=='馆内 | 阅览灯管':
            gain=144
        if spec['name']=='馆外 | 檐口蓝白灯带':
            gain=19
        if spec['name']=='为学正门 · 楼名字面受光':
            gain=35
        if spec['name']=='为学正门 · 蓝白线灯':
            gain=20
        if spec['name'].startswith('为学物联 · '):
            gain={'湖蓝灯面':25.,'红心灯面':28.,'透白灯面':21.,'校徽蓝':34.}[spec['name'].split(' · ')[1]]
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
            kind=surface_filter.exterior_kind(spec) or kind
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
