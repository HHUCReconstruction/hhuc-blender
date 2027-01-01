"""Create independent, freely navigable day, dusk and night levels in Unreal."""
from math import sqrt,ceil,dist
import unreal as u
import editor_assets as src
import daylight

ACTORS=u.get_editor_subsystem(u.EditorActorSubsystem)
UTIL=u.EditorLoadingAndSavingUtils
V=u.Vector
ZERO=V(0,0,0)


def direction(v):
    return V(v[0],-v[1],v[2])


def point(v):
    return V(100*v[0],-100*v[1],100*v[2])


def transform(rows):
    sx=src.LOCAL_SIGN
    i,j,k=[[rows[r][c] for r in range(3)] for c in range(3)]
    scale=V(*(sqrt(sum(t*t for t in col)) for col in (i,j,k)))
    # World Y is reflected, as is the FBX's own local handedness.
    forward=direction([sx*x for x in i])
    right=direction([-sx*x for x in j])
    return point([r[3] for r in rows[:3]]),u.MathLibrary.make_rot_from_xy(forward,right),scale


def spawn(cls,label,folder,here=ZERO,rot=None):
    a=ACTORS.spawn_actor_from_class(cls,here,rot or u.Rotator())
    if not a:
        raise RuntimeError("Could not spawn "+label)
    a.set_actor_label(label)
    a.set_folder_path("HHUC/"+folder)
    a.set_editor_property('tags',[u.Name("HHUC_Generated")])
    return a


def override(volume,values):
    settings=volume.get_editor_property('settings')
    for name,val in values.items():
        settings.set_editor_property('override_'+name,True)
        settings.set_editor_property(name,val)
    volume.set_editor_property('settings',settings)


def day_environment(volume,mist,sky):
    sky.set_light_color(u.LinearColor(*daylight.SKY_TINT,1))
    mist.set_editor_property('fog_density',daylight.FOG_DENSITY)
    mist.set_editor_property('start_distance',daylight.FOG_START_CM)
    override(volume,daylight.OUTDOOR)
    for i,(name,box,blend,minimum,angle) in enumerate(daylight.rooms(src.CAMPUS)):
        axes=list(zip(box[::2],box[1::2]))
        center=point([(a+b)/2 for a,b in axes])
        zone=spawn(u.PostProcessVolume,'室内测光 · '+name,'环境/室内测光',center)
        zone.set_editor_properties(dict(unbound=False,priority=10.+i,blend_radius=100*blend,
                                        tags=['HHUC_Generated','HHUC_InteriorExposure']))
        # Use the actual default brush dimensions, in centimetres.
        _,half=zone.get_actor_bounds(False)
        zone.set_actor_scale3d(V(*(50*(b-a)/d for (a,b),d in zip(axes,(half.x,half.y,half.z)))))
        zone.set_actor_rotation(u.Rotator(yaw=-angle),False)
        override(zone,daylight.interior(minimum,name))


def refresh_daylight():
    """Refresh just the generated metering volumes, fog and skylight on disk."""
    name='Campus' if src.CAMPUS else 'Library'
    package=src.BASE+'/Maps/'+name
    world=UTIL.load_map(package)
    if not world:
        raise RuntimeError('Missing '+package)
    generated=[a for a in ACTORS.get_all_level_actors() if a.actor_has_tag('HHUC_Generated')]
    old=[a for a in generated if a.actor_has_tag('HHUC_InteriorExposure')]
    volume,=[a for a in generated if isinstance(a,u.PostProcessVolume) and a.get_editor_property('unbound')]
    fog,=[a for a in generated if isinstance(a,u.ExponentialHeightFog)]
    sky,=[a for a in generated if isinstance(a,u.SkyLight)]
    if old:
        ACTORS.destroy_actors(old)
    day_environment(volume,fog.get_component_by_class(u.ExponentialHeightFogComponent),
                    sky.get_component_by_class(u.SkyLightComponent))
    ACTORS.set_selected_level_actors([])
    if not UTIL.save_map(world,package):
        raise RuntimeError('Map save failed: '+package)
    u.log('HHUC daylight updated '+package)


def environment(night,deep=False):
    atm=spawn(u.SkyAtmosphere,"大气散射","环境").get_component_by_class(u.SkyAtmosphereComponent)
    sky_color=(.066,.236,.27) if night else (1.57,1.61,1.66)
    if deep:
        sky_color=(.013,.041,.054)
    if src.CAMPUS and night and not deep:
        sky_color=(.135,.292,.315)
    atm.set_editor_property('sky_luminance_factor',u.LinearColor(*sky_color,1))
    atm.set_editor_property('mie_scattering_scale',.0033 if night else .0058)
    if not night:
        spawn(u.VolumetricCloud,"高层云","环境")
    # Below the horizon after sunset. Let the atmosphere attenuate the sun
    # once, keeping the facade out of the direct solar beam.
    light=spawn(u.DirectionalLight,"薄暮余晖" if night else "上午日光","环境",
                V(0,0,8200),u.Rotator(pitch=(2.7 if src.CAMPUS and not deep else 4.4) if night else -64.73,yaw=8 if night else -167.42,roll=0))
    sun=light.get_component_by_class(u.DirectionalLightComponent)
    sun.set_mobility(u.ComponentMobility.MOVABLE)
    sun.set_editor_property('atmosphere_sun_light',True)
    sun.set_editor_property('light_source_angle',.75 if night else .925)
    if not night:
        from editor_materials import skylight_transmission
        sun.set_light_function_material(skylight_transmission(light.get_actor_forward_vector()))
    sun.set_light_color(u.LinearColor(1,1,1,1) if night else u.LinearColor(1.,.976,.937,1))
    sun.set_intensity(36000 if night else 72800)
    sky=spawn(u.SkyLight,"天空漫射","环境",V(0,0,6600)).get_component_by_class(u.SkyLightComponent)
    sky.set_mobility(u.ComponentMobility.MOVABLE)
    sky.set_real_time_capture(True)
    # Preserve the cool ambient fill when fading the visible sky to night.
    sky.set_intensity(8.7 if deep else (2.1 if src.CAMPUS else 1.28) if night else 1.045)
    if deep:
        sky.set_light_color(u.LinearColor(.75,1,1,1))
    fog=spawn(u.ExponentialHeightFog,"远景空气透视","环境",V(0,0,-60))
    mist=fog.get_component_by_class(u.ExponentialHeightFogComponent)
    volume=spawn(u.PostProcessVolume,"室内外曝光过渡","环境")
    volume.set_editor_property('unbound',True)
    override(volume,dict(vignette_intensity=.16,lumen_scene_lighting_quality=1.5,
                         lumen_final_gather_quality=1.5,lumen_reflection_quality=1.5))
    if not night:
        day_environment(volume,mist,sky)
        return
    mist.set_editor_property('fog_density',.006)
    mist.set_editor_property('start_distance',3400)
    override(volume,dict(auto_exposure_min_brightness=3.8,auto_exposure_max_brightness=10.,
                         auto_exposure_bias=-.38,auto_exposure_speed_up=4.,auto_exposure_speed_down=2.3,
                         bloom_intensity=.195 if deep else .105,local_exposure_highlight_contrast_scale=.84,
                         local_exposure_shadow_contrast_scale=.91))


def workstation_lamp(label, width, height, time):
    """Reach the outer worktops from the shared bank of ceiling fittings."""
    if not label.startswith(('英才室内 · 科协工作室','英才室内 · 大创基地')):
        return None
    # The centres are up to 5.36 m apart, 2.5 m above desk height.
    # Allow for the soft cutoff beyond the outermost workstation.
    reach=sqrt((.5*width+.80)**2 + (.8*height)**2 + 2.5**2)
    return 140*reach, 68 if time=='day' else 53


def lamps(time):
    for entry in src.DATA['lights']:
        label=entry['name']
        rot=u.MathLibrary.make_rot_from_xy(direction(entry['forward']),direction(entry['width_axis']))
        a=spawn(u.RectLight,label,"照明/"+entry['circuit'],point(entry['position']),rot)
        comp=a.get_component_by_class(u.RectLightComponent)
        comp.set_mobility(u.ComponentMobility.MOVABLE)
        comp.set_intensity_units(u.LightUnits.LUMENS)
        # Blender energy is a relative radiometric reference, not measured lux.
        # The fixture efficacy is a presentation parameter.
        watts=entry['watts'][time]
        # Short throws (especially the 29 cm gap behind the name) require
        # their own conversion to avoid a completely white sign and doorway.
        if not entry.get('library',True):
            # Other areas include both local ceiling fixtures and broad
            # diffuse skylight proxies. Keep the time-specific source levels.
            w,h=entry['size']
            proxy=any(t in label for t in ('漫射','反射','天光','补偿','散射','柔光板','补光'))
            comp.set_source_width(100*w)
            comp.set_source_height(100*h)
            comp.set_light_color(u.LinearColor(*entry['color'],1))
            efficacy=16 if proxy else 56
            radius=min(3400,max(460,100*max(w,h)+75*sqrt(watts)))
            if label.startswith('为学正门 · '):
                # Local throws only. The letter lights are 32 cm in front
                # of the paint. Keep their spill off adjacent roof faces.
                if '楼名投光' in label:
                    radius,efficacy=351,30
                elif '高窗暖光' in label:
                    radius,efficacy=306,31
                elif '转角窗内' in label:
                    radius,efficacy=321,41
                elif '前场反射' in label:
                    radius,efficacy=1620,32
                elif '立面反射' in label:
                    radius,efficacy=1810,36
                elif '东侧反射' in label:
                    radius,efficacy=1510,37
                elif '树下反射' in label or '花池反射' in label:
                    radius,efficacy=1170,36
                elif '陶板画暖光' in label:
                    radius,efficacy=510,19
                else:
                    radius,efficacy=699,46
                if '反射' in label:
                    comp.set_editor_property('specular_scale',0.)
            if label.startswith('为学后厅 · 格栅灯盘'):
                comp.set_editor_property('specular_scale',0.)
            if label.startswith('门厅 · 柔光') and time=='night':
                efficacy=23
            if label.startswith(('为学室内 · ','英才室内 · ')):
                # One area source approximates a bank of ceiling fixtures.
                # Its reach follows the floor footprint, not the combined
                # wattage. Otherwise it casts shadows across several wings.
                radius=min(radius, (min(870,465+48*max(w,h)) if '格栅灯' in label
                                    else 535 if '走廊灯' in label else 465))
            if label.startswith('英才室内 · 走廊灯'):
                # Each 8.1 m rectangle stands for a pair of fixtures. Their
                # centres are 14 m apart and 3.2 m above the floor.
                radius=978
                efficacy=49
            if label.startswith(('英才室内 · 西窗廊','英才室内 · 南楼内廊','英才室内 · 连桥顶灯')):
                # Each bank covers two to three fluorescent panels on the same run.
                radius=715
                efficacy=51 if time=='day' else 46
            if label.startswith(('厚德室内 · ','卓越室内 · ','食堂室内 · ')):
                # A bank spans several luminaires. Limit the highlight on
                # the lobby glass and keep spill inside the floor it serves.
                long_run=any(t in label for t in ('走廊灯','采光廊','教室','报告厅','椭圆厅'))
                radius=min(radius,810 if long_run else 615)
                efficacy=51 if time=='day' else 43
                comp.set_editor_property('specular_scale',.1)
            bank=workstation_lamp(label,w,h,time)
            if bank:
                radius,efficacy=bank
            if label.startswith(('礼堂 · 台口顶光','报告厅 · 暖光')):
                # The rear tier is 4 m above the floor and the proscenium
                # is 8-11 m from the stage bars. Avoid cutting the beam short.
                efficacy=86 if '台口' in label else 97
                radius=1560
            if label.startswith('为学物联 · '):
                # The panel is only a few centimetres from the plinth.
                # Confine the spill to the adjacent floor and rear return.
                rear='背光' in label
                radius,efficacy=(98,8.) if rear else (176,12.)
                comp.set_editor_property('specular_scale',.035)
            if label.startswith('若水旱喷 · '):
                radius,efficacy=405,39
            comp.set_intensity(watts*efficacy)
            comp.set_attenuation_radius(radius)
            # The 23 tiny uplights are flush with their housings. Avoid
            # allocating 23 overlapping virtual shadow maps on the same deck.
            comp.set_cast_shadows(watts>2 and not label.startswith('若水旱喷 · '))
            local=label.startswith(('为学室内 · ','英才室内 · ','厚德室内 · ','卓越室内 · ','食堂室内 · '))
            comp.set_max_draw_distance(6200 if local else 12000)
            comp.set_max_distance_fade_range(1350 if local else 2400)
            continue
        efficacy=next((k for token,k in [('字背',4.1),('门廊',22),('射灯',15),
                      ('橱窗',18),('檐下',22),('路灯',42)] if token in label),62)
        if time=='night':
            efficacy=next((k for token,k in [('字背',15),('门廊',36),('橱窗',23),
                          ('檐下',35),('路灯',50)] if token in label),efficacy)
            if '格栅灯组' in label:
                efficacy=49 if label.startswith('窗内') else 44
                comp.set_editor_property('indirect_lighting_intensity',1.36)
            if '门廊' in label or '檐下' in label:
                comp.set_editor_property('indirect_lighting_intensity',1.8)
        elif label.startswith('阅览 · 吸顶格栅灯组') and entry['position'][0]<22:
            comp.set_editor_property('indirect_lighting_intensity',2.2)
        comp.set_intensity(efficacy*watts)
        comp.set_light_color(u.LinearColor(*entry['color'],1))
        width,height=entry['size']
        comp.set_source_width(100*width)
        comp.set_source_height(100*height)
        limit=next((k for token,k in [('字背',94),('射灯',224),('门廊',340),
                    ('橱窗',161),('檐下',258),('筒灯',346),('路灯',1100)] if token in label),680)
        if time=='night' and '门廊' in label:
            limit=520
        comp.set_attenuation_radius(min(limit,150+60*sqrt(watts)+48*max(width,height)))
        comp.set_cast_shadows(watts>1.5 and not any(s in label for s in ('字背','橱窗','射灯')))
        comp.set_max_draw_distance(14000 if '路灯' in label else 6500)
        comp.set_max_distance_fade_range(1300)


def haiyuan_corridor_lights(time):
    """Match the recessed lenses in pn_haiyuan, 5 cm below the trim."""
    rot=u.MathLibrary.make_rot_from_xy(V(0,0,-1),V(1,0,0))
    for i in range(10):
        here=point((341.4-20.87+2.075*i,206.9+10.05,9.358+2.735))
        a=spawn(u.RectLight,f'海苑三楼 · 包厢走廊筒灯 {i+1:02d}','照明/海苑',here,rot)
        lamp=a.get_component_by_class(u.RectLightComponent)
        lamp.set_mobility(u.ComponentMobility.MOVABLE)
        lamp.set_intensity_units(u.LightUnits.LUMENS)
        lamp.set_source_width(15)
        lamp.set_source_height(15)
        lamp.set_light_color(u.LinearColor(.954,.978,1,1))
        lamp.set_intensity(6350 if time=='day' else 2550)
        lamp.set_attenuation_radius(438)
        lamp.set_cast_shadows(True)
        lamp.set_editor_property('specular_scale',.32)
    # The enclosed corridor receives no light through either exterior wall.
    # Approximate ceiling bounce separately from the direct downlights.
    up=u.MathLibrary.make_rot_from_xy(V(0,0,1),V(1,0,0))
    for i in range(5):
        here=point((321.5675+4.15*i,216.95,10.49))
        a=spawn(u.RectLight,f'海苑三楼 · 走廊天花反射 {i+1:02d}','照明/海苑',here,up)
        lamp=a.get_component_by_class(u.RectLightComponent)
        lamp.set_mobility(u.ComponentMobility.MOVABLE)
        lamp.set_intensity_units(u.LightUnits.LUMENS)
        lamp.set_source_width(380)
        lamp.set_source_height(114)
        lamp.set_light_color(u.LinearColor(.914,.96,1,1))
        lamp.set_intensity(910 if time=='day' else 390)
        lamp.set_attenuation_radius(322)
        lamp.set_cast_shadows(True)
        lamp.set_editor_property('specular_scale',0.)


def west_window_light():
    """Daytime sky transmitted through the recessed south windows only."""
    # Lumen misses most of the skylight incident through these small openings.
    # Keep sources just inside each pane, facing the stacks, never the street.
    for i in range(5):
        pitch=(22.618+20.486)/8
        for j in range(1,8):
            projection=(i+1)*.283+(.831 if j>=4+i else 0)
            y=88.413-(1.561 if i==4 else projection)
            x=-20.486+(j+.5)*pitch
            z=(i+.556)*17.916/5
            a=spawn(u.RectLight,f'窗内天光 · {i+1}F-{j+1}','照明/西翼窗洞',
                    point((x,y+.37,z)),u.Rotator(pitch=-7,yaw=-90,roll=0))
            lamp=a.get_component_by_class(u.RectLightComponent)
            lamp.set_mobility(u.ComponentMobility.MOVABLE)
            lamp.set_intensity_units(u.LightUnits.LUMENS)
            lamp.set_source_width(383)
            lamp.set_source_height(142)
            lamp.set_light_color(u.LinearColor(.81,.895,1,1))
            lamp.set_intensity((18500+1300*i)*(.76 if j==7 else 1.3 if j==1 else 1))
            lamp.set_attenuation_radius(1100)
            lamp.set_cast_shadows(True)
            lamp.set_editor_property('specular_scale',.24)
            lamp.set_max_draw_distance(6100)
            lamp.set_max_distance_fade_range(1550)


def wall_wash():
    """Line sources light the wall independently of pixel-sized emissive trim."""
    # Collapse the short chords on the two rounded corners into short sections.
    runs=[]
    for start,end,out in src.DATA['profiles']:
        if runs and dist(runs[-1][1],start)<.002 and dist(runs[-1][0],end)<.56:
            a,_,_=runs[-1]
            d=dist(a,end)
            runs[-1]=(a,end,[(end[1]-a[1])/d,(a[0]-end[0])/d,0])
        else:
            runs.append((start,end,out))
    idx=0
    for start,end,out in runs:
        # The west reading room return is behind its parapet in Cycles.
        # Leave the actual strip intact, but don't shine through that wall.
        if all(abs(p[0]-23.49)<.01 and abs(p[2]-18.2235)<.01 for p in (start,end)):
            continue
        length=dist(start,end)
        sections=ceil(length/2.35)
        axis=[(b-a)/length for a,b in zip(start,end)]
        rot=u.MathLibrary.make_rot_from_xy(direction([-x for x in out]),direction(axis))
        for j in range(sections):
            idx+=1
            center=[a+(b-a)*(j+.5)/sections+.154*n for a,b,n in zip(start,end,out)]
            a=spawn(u.RectLight,f'檐口反射 {idx:03d}','照明/图书馆 · 轮廓',point(center),rot)
            light=a.get_component_by_class(u.RectLightComponent)
            light.set_mobility(u.ComponentMobility.MOVABLE)
            light.set_intensity_units(u.LightUnits.LUMENS)
            light.set_light_color(u.LinearColor(.32,.58,1,1))
            light.set_source_width(100*length/sections)
            light.set_source_height(3.8)
            light.set_intensity((9 if center[2]<7 else 7)*length/sections)
            light.set_attenuation_radius(74+50*length/sections)
            light.set_cast_shadows(False)
            light.set_editor_property('indirect_lighting_intensity',0.)
            light.set_editor_property('specular_scale',.085)
            light.set_max_draw_distance(12500)
            light.set_max_distance_fade_range(2200)
    u.log(f'HHUC wall wash {idx} segments')


def entrance_bounce():
    """Replace the indirect light lost by excluding the LED from Lumen."""
    found=set()
    for start,end,out in src.DATA['profiles']:
        # The two long horizontal strips above the entrance. Only the upper
        # strip has a clear path to the asphalt across the landing.
        if not (max(start[2],end[2])<7 and dist(start,end)>10):
            continue
        upper=start[2]>5
        found.add(upper)
        axis=direction([b-a for a,b in zip(start,end)])
        center=[(a+b)*.5+.10*n for a,b,n in zip(start,end,out)]
        center[2]-=.05
        throw=1.9 if upper else .45
        rot=u.MathLibrary.make_rot_from_xy(V(out[0]*throw,-out[1]*throw,-1),axis)
        label='门楣线灯 · 路面反光' if upper else '门楣线灯 · 台阶反光'
        a=spawn(u.RectLight,label,'照明/图书馆 · 轮廓',point(center),rot)
        light=a.get_component_by_class(u.RectLightComponent)
        light.set_mobility(u.ComponentMobility.MOVABLE)
        light.set_intensity_units(u.LightUnits.LUMENS)
        light.set_source_width(dist(start,end)*100)
        light.set_source_height(12)
        light.set_light_color(u.LinearColor(.38,.63,1,1))
        light.set_intensity(2600 if upper else 1260)
        light.set_attenuation_radius(2650 if upper else 1230)
        light.set_cast_shadows(True)
        light.set_editor_property('indirect_lighting_intensity',0.)
    if len(found)!=2:
        raise RuntimeError('Entrance strip missing')


def level(name,time,mesh_bank,palette,dry):
    package=src.BASE+'/Maps/'+name
    if src.LIB.does_asset_exist(package):
        world=UTIL.load_map(package)
        generated=[a for a in ACTORS.get_all_level_actors() if a.actor_has_tag('HHUC_Generated')]
        if not generated:
            raise RuntimeError("Existing non-generated map: "+package)
        ACTORS.destroy_actors(generated)
    else:
        world=UTIL.new_blank_map(False)
    assert world
    environment(time=='night',deep=name.endswith('Night'))
    lamps(time)
    if src.CAMPUS:
        haiyuan_corridor_lights(time)
    if time=='night':
        wall_wash()
        entrance_bounce()
    else:
        west_window_light()
    position,target=src.DATA['viewpoints']['Dusk' if time=='night' else 'Entrance']
    if src.CAMPUS:
        position,target=(87,-246,480),(87,94,0)
    rot=u.MathLibrary.find_look_at_rotation(point(position),point(target))
    spawn(u.PlayerStart,'全校俯瞰 · 自由飞行' if src.CAMPUS else '图书馆正门 · 自由飞行','出发点',point(position),rot)
    count=shared=0
    for key,(mesh,slots) in mesh_bank.items():
        items=src.DATA['meshes'][key]['instances']
        if items[0]['group']=='prototype':
            continue
        # The photographed entrance forecourt was dry at 20:53. Keep the
        # campus wet preset available for the rest of the survey.
        forecourt=items[0]['name']=='为学正门 · 四级折角台阶'
        overrides=[dry[n] if forecourt and src.DATA['materials'][n]['name']=='广场西路 · 补面沥青'
                   else palette[n] for n in slots]
        if src.CAMPUS and len(items)>=4:
            from editor_instances import linked
            linked(key,items,mesh,overrides)
            shared+=len(items)
            continue
        for item in items:
            pos,rot,scale=transform(item['matrix'])
            actor=spawn(u.StaticMeshActor,item['name'],'建筑与场地/'+item['group'],pos,rot)
            if src.CAMPUS:
                from editor_instances import tag_plant
                tag_plant(actor,['HHUC_Generated','HHUC_Single',key],item)
            c=actor.static_mesh_component
            c.set_editor_property('static_mesh',mesh)
            c.set_editor_property('override_materials',overrides)
            if item['name'].startswith('若水水花 · '):
                # Spray in daylight, too. Only the recessed lights switch at dusk.
                actor.set_actor_hidden_in_game(False)
                c.set_visibility(True)
                c.set_cast_shadow(False)
                c.set_affect_distance_field_lighting(False)
                c.set_affect_dynamic_indirect_lighting(False)
            if item['name']=='若水旗台 · 五星红旗':
                c.set_editor_property('bounds_scale',1.55)
            if '连续线灯' in item['name']:
                c.set_editor_property('disallow_nanite',True)
                c.set_affect_dynamic_indirect_lighting(False)
                c.set_affect_distance_field_lighting(False)
                c.set_visible_in_ray_tracing(False)
                c.set_cast_shadow(False)
            actor.set_actor_scale3d(scale)
            actor.set_actor_enable_collision(False)
            count+=1
        if count%200==0:
            u.log(f'HHUC placed {count}')
    if src.CAMPUS:
        from editor_instances import plants
        plants(mesh_bank,palette)
        u.log(f'HHUC static placements {count} individual, {shared} linked')
    ACTORS.set_selected_level_actors([])
    if not UTIL.save_map(world,package):
        raise RuntimeError("Map save failed: "+package)
    actors=ACTORS.get_all_level_actors()
    assert sum(isinstance(a,u.RectLight) for a in actors)>=len(src.DATA['lights'])
    assert sum(isinstance(a,u.StaticMeshActor) for a in actors)>=count
    u.log(f'HHUC saved {name} with {count} meshes plus {sum(isinstance(a,u.RectLight) for a in actors)} rect lights')


def build_maps(mesh_bank,variants):
    src.LIB.make_directory(src.BASE+'/Maps')
    levels=([('Campus','day'),('CampusEvening','night'),('CampusNight','night')] if src.CAMPUS
            else [('Library','day'),('Evening','night'),('Night','night')])
    for name,time in levels:
        level(name,time,mesh_bank,variants[time],variants['day'])
