"""若水晚霞视频按镜头重排的 42 秒水型。原片有跳切，非控制柜时码。"""
component("survey")


def rs_pressure_curve(key, fps):
    # A driver response curve is intrinsic to the object, like the existing
    # cloth drivers. No scene actions, camera tracks or timeline markers.
    curve = key.driver_add("value")
    curve.driver.expression = f"1+(frame-1)%{42*fps:.8f}"
    for modifier in list(curve.modifiers):
        curve.modifiers.remove(modifier)
    curve.keyframe_points.clear()
    return curve


def rs_score(t, section, curtain):
    t = (t + 33) % 42

    def ramp(a, b):
        v = min(1., max(0., (t-a)/(b-a)))
        return v*v*(3-2*v)

    def peak(a, b, c, d):
        return ramp(a, b)-ramp(c, d)

    delay = .23*section
    fan = peak(13.4, 15.5, 18.1, 20.8)
    haze = peak(18.2, 20.4, 23.4, 25.3)
    if curtain:
        crest = peak(28+delay, 31+delay, 36-delay, 40)
        height = .034 + .39*fan + .165*haze + .96*crest
        return height, .055 + .56*fan + .87*haze + .94*crest
    pulse = peak(0, 2+delay, 3.2, 6.5) + peak(6.6, 8.7+delay, 10, 13.4)
    rise = peak(24+delay, 27+delay, 35-delay, 39.8)
    height = .122 + (.78-.058*section)*pulse + .115*fan - .067*haze
    height += (.825-.052*section+.046*cos(3*t+section))*rise
    return height, .42 + .5*pulse + .56*rise + 1.12*fan + .83*haze


def rs_animate(ob, curtain):
    mesh = ob.data
    n = len(mesh.vertices)
    each = 6*29+24*6 if curtain else 26*(5*33+80*6)
    assert n == each*(130 if curtain else 5), "更新出水几何后须同步喷头索引"
    head = np.arange(n)//each
    lane = head % 65 - 32 if curtain else head - 2
    section = abs(lane)//9 if curtain else abs(lane)
    # UV1.U is an integer source ID, including detached beads. UV0 remains
    # the original tangent frame. No guessing a source from a moving droplet.
    indices = np.empty(len(mesh.loops), 'i')
    mesh.loops.foreach_get("vertex_index", indices)
    uv = np.zeros((len(indices), 2), 'f')
    uv[:, 0] = head[indices] + (5 if curtain else 0)
    mesh.uv_layers.new(name="Nozzle", do_init=False).data.foreach_set("uv", uv.ravel())
    mesh.uv_layers.active_index = 0
    mesh.uv_layers[0].active_render = True
    basis = np.empty((n, 3), 'f')
    mesh.vertices.foreach_get("co", basis.ravel())
    pitch = .245 if curtain else 2.04
    offset = np.where(head < 65, -2.85, 2.85) if curtain else np.zeros(n)
    tips = np.column_stack((lane*pitch, 38.86+offset, np.full(n, .047)))
    xf = np.array(P)
    # New meshes may not have an evaluated matrix_world until view-layer update.
    local_tips = tips @ xf[:3, :3].T + xf[:3, 3] - np.array(ob.location)
    rs_prepare_flow(ob, curtain, basis, local_tips, indices, uv)
    delta = local_tips - basis
    fps = s.render.fps/s.render.fps_base
    keys = mesh.shape_keys
    # Close the faster ripple on the same frame as the pressure programme.
    for fc in keys.animation_data.drivers:
        if '水纹' in fc.data_path:
            fc.driver.expression = fc.driver.expression.replace('.39*frame', f'{tau*38/(42*fps):.10f}*(frame-1)')
    for group_id in range(int(max(section))+1):
        mask = section == group_id
        for axis, label in enumerate(("扬程", "射程")):
            k = ob.shape_key_add(name=f"{label} {group_id+1}", from_mix=False)
            k.slider_min = -1.
            target = basis.copy()
            dims = slice(0, 2) if axis else slice(2, 3)
            target[mask, dims] += delta[mask, dims]
            k.data.foreach_set("co", target.ravel())
            fc = rs_pressure_curve(k, fps)
            pts = [(1+i*fps/10, 1-rs_score(i*.1, group_id, curtain)[axis]) for i in range(421)]
            fc.keyframe_points.add(len(pts))
            fc.keyframe_points.foreach_set('co', np.array(pts, 'f').ravel())
            for point in fc.keyframe_points:
                point.interpolation = 'LINEAR'
            fc.update()
    ob["周期（秒）"] = 42
    ob["水型依据"] = "若水晚霞录像 · 两轮升降、扇喷、低雾与内拱水帘，剪辑间隔为推定"
    if curtain:
        # During the low jet sequence alternate tips fan to either side.
        # Keep the departure ring fixed and break up the perfectly parallel arches.
        k = ob.shape_key_add(name="扇形散水", from_mix=False)
        amt = np.clip((basis[:,2]-.017)/2.46,0,1)
        phase = head*2.39996
        disp = np.column_stack((.34*np.cos(phase), .54*np.sin(phase), .265*np.sin(phase*3)))
        target = basis+amt[:,None]*(disp @ np.array(W)[:3,:3].T)
        k.data.foreach_set("co", target.astype('f').ravel())
        fc = rs_pressure_curve(k, fps)
        pts = [(1+i*fps/10, min(1,(rs_score(i*.1,0,True)[1]-.055)*1.66)
                if 13 < (33+i*.1)%42 < 26 else 0) for i in range(421)]
        fc.keyframe_points.add(len(pts))
        fc.keyframe_points.foreach_set('co',np.array(pts,'f').ravel())
        fc.update()
    return fps


for rs_side, rs_name in enumerate(("五束高喷与散沫", "两侧内拱水帘")):
    rs_fps = rs_animate(s.objects["若水水花 · "+rs_name], bool(rs_side))
s.frame_end = max(s.frame_end, round(42*rs_fps))
s.frame_set(s.frame_current)
