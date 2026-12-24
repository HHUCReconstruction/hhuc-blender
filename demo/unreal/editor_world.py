"""Create independent, freely navigable day, dusk and night levels in Unreal."""
from math import sqrt,ceil,dist
import unreal as u
import editor_assets as src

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


def environment(night,deep=False):
    atm=spawn(u.SkyAtmosphere,"大气散射","环境").get_component_by_class(u.SkyAtmosphereComponent)
    sky_color=(.066,.236,.27) if night else (1.86,1.86,1.86)
    if deep:
        sky_color=(.013,.041,.054)
    atm.set_editor_property('sky_luminance_factor',u.LinearColor(*sky_color,1))
    atm.set_editor_property('mie_scattering_scale',.0033 if night else .0075)
    if not night:
        spawn(u.VolumetricCloud,"高层云","环境")
    # Below the horizon after sunset. Let the atmosphere attenuate the sun
    # once, keeping the facade out of the direct solar beam.
    light=spawn(u.DirectionalLight,"薄暮余晖" if night else "上午日光","环境",
                V(0,0,8200),u.Rotator(pitch=4.4 if night else -64.73,yaw=8 if night else -167.42,roll=0))
    sun=light.get_component_by_class(u.DirectionalLightComponent)
    sun.set_mobility(u.ComponentMobility.MOVABLE)
    sun.set_editor_property('atmosphere_sun_light',True)
    sun.set_editor_property('light_source_angle',.75 if night else 1.82)
    if not night:
        from editor_materials import skylight_transmission
        sun.set_light_function_material(skylight_transmission(light.get_actor_forward_vector()))
    sun.set_light_color(u.LinearColor(1,1,1,1) if night else u.LinearColor(.93,.966,1,1))
    sun.set_intensity(36000 if night else 76000)
    sky=spawn(u.SkyLight,"天空漫射","环境",V(0,0,6600)).get_component_by_class(u.SkyLightComponent)
    sky.set_mobility(u.ComponentMobility.MOVABLE)
    sky.set_real_time_capture(True)
    # Preserve the cool ambient fill when fading the visible sky to night.
    sky.set_intensity(8.7 if deep else 1.28 if night else 1.18)
    if deep:
        sky.set_light_color(u.LinearColor(.75,1,1,1))
    fog=spawn(u.ExponentialHeightFog,"远景空气透视","环境",V(0,0,-60))
    mist=fog.get_component_by_class(u.ExponentialHeightFogComponent)
    mist.set_editor_property('fog_density',.006 if night else .009)
    mist.set_editor_property('start_distance',3400)
    volume=spawn(u.PostProcessVolume,"室内外曝光过渡","环境")
    volume.set_editor_property('unbound',True)
    settings=volume.get_editor_property('settings')
    for name,val in dict(auto_exposure_min_brightness=3.8 if night else 4.2,
                         auto_exposure_max_brightness=10.0 if night else 16.4,
                         auto_exposure_bias=-.38 if night else .03,
                         auto_exposure_speed_up=4.0,auto_exposure_speed_down=2.3,
                         bloom_intensity=.195 if deep else .105 if night else .16,vignette_intensity=.16,
                         local_exposure_highlight_contrast_scale=.84,
                         local_exposure_shadow_contrast_scale=.91 if night else .77,
                         lumen_scene_lighting_quality=1.5,lumen_final_gather_quality=1.5,
                         lumen_reflection_quality=1.5).items():
        settings.set_editor_property('override_'+name,True)
        settings.set_editor_property(name,val)
    volume.set_editor_property('settings',settings)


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


def level(name,time,mesh_bank,palette):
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
    environment(time=='night',deep=name=='Night')
    lamps(time)
    if time=='night':
        wall_wash()
        entrance_bounce()
    else:
        west_window_light()
    position,target=src.DATA['viewpoints']['Dusk' if time=='night' else 'Entrance']
    rot=u.MathLibrary.find_look_at_rotation(point(position),point(target))
    spawn(u.PlayerStart,'图书馆正门 · 自由飞行','出发点',point(position),rot)
    count=0
    for key,(mesh,slots) in mesh_bank.items():
        items=src.DATA['meshes'][key]['instances']
        overrides=[palette[n] for n in slots]
        for item in items:
            pos,rot,scale=transform(item['matrix'])
            actor=spawn(u.StaticMeshActor,item['name'],'建筑与场地/'+item['group'],pos,rot)
            c=actor.static_mesh_component
            c.set_editor_property('static_mesh',mesh)
            c.set_editor_property('override_materials',overrides)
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
    ACTORS.set_selected_level_actors([])
    if not UTIL.save_map(world,package):
        raise RuntimeError("Map save failed: "+package)
    actors=ACTORS.get_all_level_actors()
    assert sum(isinstance(a,u.RectLight) for a in actors)>=len(src.DATA['lights'])
    assert sum(isinstance(a,u.StaticMeshActor) for a in actors)>=count
    u.log(f'HHUC saved {name} with {count} meshes plus {sum(isinstance(a,u.RectLight) for a in actors)} rect lights')


def build_maps(mesh_bank,variants):
    src.LIB.make_directory(src.BASE+'/Maps')
    for name,time in [('Library','day'),('Evening','night'),('Night','night')]:
        level(name,time,mesh_bank,variants[time])
