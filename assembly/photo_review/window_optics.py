"""Thin sheets, in world metres. Leave the modelled reading rooms and entry doors alone."""
import re

# The numeric suffix used to choose an opaque swatch. It now only changes
# the tint/roughness of a pane by a small amount. No camera-facing cards.
WINDOW_NAME = re.compile(r"(窗玻璃 \| \d+|外窗\d+|公寓窗影\d+|英才 \| 玻璃\d+(?: · V6)?|^玻璃\d+)$")
FROST = "为学 · 窗下磨砂玻璃"


def etched_transmission(m, geo, through, tint, width):
    """Blur what lies behind a thin film without bending the central ray."""
    m['HHUC_frost_cone'] = width
    # A single physical interface would shift the image at oblique angles.
    # Centre the microfacet lobe on the straight ray through a parallel sheet.
    # For Beckmann near normal incidence, slope ~ roughness² * (1 - 1 / IOR).
    ior = 1.48
    blur = node('BsdfRefraction', -580, -340)
    blur.label = '磨砂背面 · 透射扩散'
    blur.distribution = 'BECKMANN'
    blur.inputs['IOR'].default_value = ior
    blur.inputs['Color'].default_value = (*tint, 1)
    link(geo.outputs['Incoming'], blur.inputs['Normal'])
    grain = noise(geo.outputs['Position'], 380., -1210, -480, 2)
    slope = node('Math', -905, -530)
    slope.operation = 'MULTIPLY_ADD'
    roughness = (width / (1 - 1 / ior)) ** .5
    slope.inputs[1].default_value = .22 * roughness
    slope.inputs[2].default_value = .89 * roughness
    link(grain, slope.inputs[0])
    link(slope.outputs[0], blur.inputs['Roughness'])
    # Broad scattering fills dark regions. The original sharp ray is used
    # only for shadow visibility, never to draw a second, focused background.
    haze = node('BsdfTranslucent', -580, -630)
    haze.inputs['Color'].default_value = (*tint, 1)
    spread = node('MixShader', -290, -360)
    spread.inputs[0].default_value = .16
    link(blur.outputs[0], spread.inputs[1])
    link(haze.outputs[0], spread.inputs[2])
    ray = node('LightPath', -320, -825)
    shadow = node('MixShader', 0, -165)
    link(ray.outputs['Is Shadow Ray'], shadow.inputs[0])
    link(spread.outputs[0], shadow.inputs[1])
    link(through, shadow.inputs[2])
    return shadow.outputs[0]


def window_optics(m, *, film=None):
    tower = bool(re.search(r"英才 \| 玻璃[789] · V6$",m.name))
    dorm = "公寓窗影" in m.name
    green = bool(re.search(r"英才 \| 玻璃1[0-3]|翠色反射玻璃|北排楼 · 绿玻璃",m.name))
    frost = m.name == FROST
    number = re.search(r'\d+',m.name)
    variant = int(number[0]) % 5 if number else 0
    rough = .235 if frost else (.043 if tower else .073 if dorm else .058) + .006*variant
    tint = ((.76,.67,.56) if tower else (.32,.69,.60) if green else
            (.47,.626,.584) if frost else (.84,.90,.91) if dorm else (.875,.925,.925))
    opacity = .395 if frost else .29 if green else .21 if tower else .106 if dorm else .089
    cone = 0.
    if film is not None:
        tint, rough, opacity, cone = film
        frost = cone > 0
    m['HHUC_window'] = 'etched' if frost else 'bronze' if tower else 'green' if green else 'clear'
    m['HHUC_opacity'] = opacity
    m['HHUC_roughness'] = rough
    m['HHUC_tint'] = list(tint)
    m.diffuse_color = (*tint,opacity)
    nodes(m)
    N.clear()
    out=node("OutputMaterial",660,145)
    # A parallel sheet has no net deflection. Use one interface with a
    # straight-through transmitted ray, including Cycles shadow rays.
    through=node("BsdfTransparent",-285,105)
    through.inputs[0].default_value=(*tint,1)
    # Schlick on both sides of a sheet. A face viewed from inside still
    # has air on the camera side and must not act like a glass/air exit.
    geo=node("NewGeometry",-1700,490)
    cosine=node("VectorMath",-1460,455)
    cosine.operation="DOT_PRODUCT"
    link(geo.outputs["Normal"],cosine.inputs[0])
    link(geo.outputs["Incoming"],cosine.inputs[1])
    angle=node("Math",-1230,475)
    angle.operation="ABSOLUTE"
    link(cosine.outputs['Value'],angle.inputs[0])
    edge=node("Math",-1010,475)
    edge.operation="SUBTRACT"
    edge.inputs[0].default_value=1.
    link(angle.outputs[0],edge.inputs[1])
    fresnel=node("Math",-785,475)
    fresnel.operation="POWER"
    link(edge.outputs[0],fresnel.inputs[0])
    fresnel.inputs[1].default_value=5.
    incidence=node("Math",-467,475)
    incidence.operation="MULTIPLY_ADD"
    incidence.inputs[1].default_value=.84 if tower else .92
    incidence.inputs[2].default_value=.16 if tower else .08
    link(fresnel.outputs[0],incidence.inputs[0])
    reflection=node("BsdfGlossy",-185,341)
    reflection.inputs['Roughness'].default_value=rough
    reflection.inputs['Color'].default_value=(1,.93,.835,1) if tower else (.956,.98,1,1)
    transmitted=through.outputs[0]
    if cone:
        transmitted = etched_transmission(m,geo,transmitted,tint,cone)
    elif frost:
        haze=node('BsdfTranslucent',-262,-280)
        haze.inputs['Color'].default_value=(*tint,1)
        milk=node('MixShader',10,-205)
        milk.inputs[0].default_value=.615
        link(through.outputs[0],milk.inputs[1])
        link(haze.outputs[0],milk.inputs[2])
        transmitted=milk.outputs[0]
    mix=node('MixShader',280,188)
    link(incidence.outputs[0],mix.inputs[0])
    link(transmitted,mix.inputs[1])
    link(reflection.outputs[0],mix.inputs[2])
    link(mix.outputs[0],out.inputs[0])


def reveal_palette():
    # Interior paint is more muted than exterior cladding. Group the shades
    # by room, never by individual light of a multi-pane sash.
    for suffix,col,r in [
        ("灰白粉刷","bdbbb1",.84),("暖灰墙裙","858781",.76),
        ("旧水磨石","656865",.66),("顶棚","d5d4cb",.9),
        ("压条","363839",.54),("边封","252826",.68),("木饰面","886853",.6),
        ("隐框","636763",.4),("纱帘","e2ddc7",.82),("青灰布帘","93a5ac",.81),
        ("米色布帘","c6b298",.85),("浅灰帘","c8c9c2",.82),("墨绿板","354844",.78),
        ("磨砂隔断","98b1b2",.42),("窗间背板","403d38",.72)]:
        mat("窗内 · "+suffix,col,r)


def make_windows():
    targets=[m for m in bpy.data.materials if m.users and (WINDOW_NAME.search(m.name) or m.name==FROST)]
    assert targets and not any(m.get('HHUC_window') for m in targets)
    for material in targets:
        window_optics(material)
    reveal_palette()
    print('HHUC WINDOW OPTICS',len(targets),flush=True)
