"""North entrance (pano 96 and p716), west return (97) and DJI_0374."""
def zy_facade_glass():
    # This building has a cooler, more reflective outer sheet. Keep all the
    # geometry and the angle-dependent reflection of the ordinary clear pane.
    name="卓越外墙 · 蓝灰镀膜玻璃"
    pane=M["外窗3"].copy()
    pane.name=name
    M[name]=pane
    tint=(.316,.524,.772)
    pane["HHUC_tint"]=list(tint)
    pane["HHUC_opacity"]=.326
    pane["HHUC_roughness"]=.061
    pane.diffuse_color=(*tint,.326)
    for n in pane.node_tree.nodes:
        if n.type=="BSDF_TRANSPARENT":
            n.inputs[0].default_value=(*tint,1)
        elif n.type in ("BSDF_GLOSSY","BSDF_ANISOTROPIC"):
            n.inputs["Color"].default_value=(.59,.789,1.,1)
            n.inputs["Roughness"].default_value=.061
        elif n.type=="MATH" and n.operation=="MULTIPLY_ADD":
            n.inputs[1].default_value=.809
            n.inputs[2].default_value=.191
    return name


def zy_finish_facade():
    tile="卓越外墙 · 珍珠灰小面砖"
    spandrel="卓越外墙 · 中灰窗间板"
    white="卓越外墙 · 白色竖框"
    west="卓越外墙 · 西山墙浅银灰"
    jamb="卓越外墙 · 窗洞内衬"
    # Calibrated against the contrast with the white pilasters. North-facing
    # glass takes its reflections from the sky and the rooms remain visible.
    zy_finish(tile,"ceramic",(202,200,197),.62,0,1.56,122)
    zy_finish(white,"pilaster",(235,239,243),.51,.045,2.45,123)
    zy_finish(spandrel,"panels",(116,120,128),.52,.112,2.88,124)
    zy_finish(west,"west",(198,206,216),.60,.026,2.16,125)
    mat(jamb,"777f8b",.79)
    windows=zy_facade_glass()
    trim="卓越外墙 · 两翼竖向深灰压边"
    mat(trim,"535c67",.54,.13)
    for ob in (zy_shell,zy_base,zy_closure):
        for slot in ob.material_slots:
            key=slot.name
            if key.startswith("外窗") or key=="东区 · 蓝绿幕墙":
                slot.material=M[windows]
            elif key==zy_sand:
                slot.material=M[tile]
            elif key==cloud:
                slot.material=M[white]
            elif key=="卓越 · 咖灰铝板":
                slot.material=M[spandrel]
            elif key in ("窗内 · 纱帘","窗内 · 米色布帘","窗内 · 浅灰帘","窗内 · 灰白粉刷"):
                # North-facing, unlit reveals behind coated glass.
                slot.material=M[jamb]
    # The west wall has much larger, silvery fields than the areas under the
    # middle windows. The dark outer trim sits just inside the white strips.
    me=zy_shell.data
    xf=ZY.inverted()@zy_shell.matrix_world
    tile_idx=me.materials.find(tile)
    idx=len(me.materials)
    me.materials.append(M[west])
    for face in me.polygons:
        if face.material_index!=tile_idx:continue
        p=xf@face.center
        if p.x>28.04 and 0< p.y <22.56:
            face.material_index=idx
    me.update()
    for sign in (-1,1):
        box(sign*27.345,-.466,.145,1.206,.063,42.147,trim)
        box(sign*19.024,-.463,.145,.374,.061,42.147,trim)
    zy_batch("两翼外缘 · 深色竖向收边",.003,"按北侧全景及西北角照片推定")


zy_finish_facade()
