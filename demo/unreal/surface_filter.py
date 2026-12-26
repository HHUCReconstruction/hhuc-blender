"""Screen-space filtering of narrow, solid modelled markings.

The original line and its supporting surface use the same area integral when
the strip is smaller than a pixel. Geometry, close views and shadows stay intact.
All dimensions below are in campus centimetres, with Blender's north-positive Y.
"""

PAIRS = {
    'serviceRoof': ('南附楼 · 屋面方砖', '北区 · 炭灰压顶'),
    'trackLanes': ('操场 · 赭红胶粒', '球场 · 白色划线'),
}
FAMILIES = {name: kind for kind, names in PAIRS.items() for name in names}

# Integrate the opaque background in linear light. Rotate a spiral per grain
# of film to avoid repeating silhouettes. Keep the pattern fixed on the pane.
FROSTED_TRANSMISSION = """
#if PIXELSHADER && SHADING_PATH_DEFERRED
float2 uv = GetSceneTextureUV(Parameters);
float4 limits = View.BufferBilinearUVMinMax;
// The wall behind the panel is 1.5 m away. Limit the footprint at the
// opening so the transition there does not jump out to the sky's depth.
float dz = clamp(BehindDepth - PaneDepth, 0., 150.);
float gap = dz / max(PaneDepth + dz, 1.);
float2 focal = .5 * float2(ResolvedView.ViewToClip[0][0], ResolvedView.ViewToClip[1][1]);
float2 radius = min(.135, Cone * gap * focal) * View.ViewSizeAndInvSize.xy * View.BufferSizeAndInvSize.zw;
float3 sum = CenterRGB.rgb * .025;
float weight = .025;
float3 grain = frac(floor(FilmUV.xyx * 760.) * float3(.1031, .1030, .0973));
grain += dot(grain, grain.yzx + 33.33);
float2 phase = frac((grain.xx+grain.yz)*grain.zy);
float2 direction;
sincos(6.2831853 * phase.x, direction.y, direction.x);
[unroll] for (int i=0; i<64; ++i) {
    float r2 = (float(i)+phase.y) / 64.;
    float2 p = clamp(uv + direction * (sqrt(r2)*1.65) * radius, limits.xy, limits.zw);
    float front = smoothstep(-.5, 2., CalcSceneDepth(p) - PaneDepth);
    float w = exp2(-3.93 * r2) * front;
    float3 tap = DecodeSceneColorForMaterialNode(p);
    sum += w * tap;
    weight += w;
    direction = float2(-.73736888*direction.x - .67549029*direction.y,
                        .67549029*direction.x - .73736888*direction.y);
}
return (sum / weight) * Transmission.rgb * (1. - .34 * FilmDensity) * (1. - Edge);
#else
return CenterRGB.rgb * Transmission.rgb;
#endif
"""

# Same three regions as the Blender wall group. SitePos is in UE centimetres.
# UV0 remains available for the real tile sizes and their relief.
WEIXUE_WALL = """
float wide = smoothstep(.28,.79,FieldRGB.r);
float run = smoothstep(.52,.83,FieldRGB.g);
float thin = smoothstep(.37,.76,FieldRGB.b);
float reach = .16 + .61 * wide;
float edge = 1.0 - smoothstep(.025,reach,max(0.0,DripUV.x));
float base = 1.0 - smoothstep(7.,117.,SitePos.z);
float3 dust = float3(.035,.037,.040) * (.5 + wide) + .014 * thin;
float3 drip = float3(.365,.380,.395) * edge * (.14 + .73 * run + .29 * wide);
float3 splash = float3(.43,.425,.46) * base * (.24 + .76 * wide);
return Pigment * clamp(1.0 - WearAmount * (dust + drip + splash), .35, 1.0);
"""

# Blender grain() scales in cycles per metre. Retain the original two ramps
# and their different noise scales on the tower, including its darker ribs.
TOWER = {
    '水塔 · 风化细砂水泥': ('968570', 'bcad98', 1.58),
    '水塔 · 雨痕与分仓板缝': ('61594f', '988975', 4.43),
}


def linear(hex_rgb):
    return [((int(hex_rgb[i:i+2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)]


COMMON = """
float3 p = P * float3(1, -1, 1);
float2 slope = Ray.xy / max(abs(Ray.z), .04);
float2 footprint = max(Pixel * sqrt(1 + slope * slope), .01);
"""

# areas/annex/service.py north17(), shared/facilities/common17.py top17().
# Limit the filter to the two roof decks. Parapets and window trim also use
# the dark joint material, but their colours must be left alone.
ROOF = """
float2 origin = p.x < -8000 ? float2(-13361.4,23476) : float2(-4975.3,23988.6);
float2 size = p.x < -8000 ? float2(4463.7,1297.1) : float2(4099.2,1007.1);
float2 q = p.xy - origin;
if (abs(p.z - 1034.2) > 2.5 || any(q < 8) || any(q > size - 8)) return Original;
float2 stepXY = float2(310,311.1);
float2 width = float2(4,4.4);
float2 nearest = clamp(round(q/stepXY), 1, floor((size - 30)/stepXY)) * stepXY;
float2 d = abs(q - nearest);
float2 extent = min(footprint, stepXY);
float2 weight = saturate((min(d + .5*extent, .5*width)
                        - max(d - .5*extent, -.5*width)) / extent);
float blend = smoothstep(.72, 1.8, max(footprint.x/width.x, footprint.y/width.y));
float coverage = 1 - (1-weight.x)*(1-weight.y);
return lerp(Original, lerp(Ground, Stripe, coverage), blend);
"""

# areas/sports/track/field.py oval(), rad and lane. Straight extensions past
# the bends remain separately visible. Do not project onto the football pitch.
TRACK = """
float2 q = p.xy - float2(-18612,16572);
float2 radial = float2(q.x, max(abs(q.y)-4047,0));
float r = length(radial);
if (p.z < 7 || p.z > 14 || r < 3197 || r > 4230) return Original;
float d = r - 3223.4;
float lane = clamp(round(d/121.9),0,8);
float dist = abs(d - lane*121.9);
float width = clamp(length(footprint * radial / r), .1, 121.9);
float coverage = saturate((min(dist + .5*width, 3.45) - max(dist - .5*width, -3.45)) / width);
if (abs(q.y) > 4047 && q.y < 4602 && q.y > -4946) {
    float straight = abs(q.x)-3223.4;
    float dx = abs(straight - clamp(round(straight/121.9),0,8)*121.9);
    float fw = min(footprint.x,121.9);
    coverage = max(coverage, saturate((min(dx+.5*fw,3.4)-max(dx-.5*fw,-3.4))/fw));
}
return lerp(Original, lerp(Ground, Stripe, coverage), smoothstep(5,13,width));
"""
CODE = {'serviceRoof': COMMON + ROOF, 'trackLanes': COMMON + TRACK}


# Blend scans in site space. The three outputs are a whole-tile blend mask,
# an albedo multiplier and a roughness multiplier. None depends on the camera.
EXTERIOR_FIELD = """
struct HHUCField {
    float hash2(float2 c) {
        float3 h = frac(c.xyx * float3(.1031,.1030,.0973));
        h += dot(h,h.yzx + 33.33);
        return frac((h.x+h.y)*h.z);
    }
    float band(float2 x) {
        float2 i = floor(x), t = frac(x);
        t = t*t*(3.-2.*t);
        return lerp(lerp(hash2(i),hash2(i+float2(1,0)),t.x),
                    lerp(hash2(i+float2(0,1)),hash2(i+1.),t.x),t.y);
    }
};
HHUCField src;
float3 p = SitePos.xyz * .01;
float2 u = lerp(float2(.31*p.x-.15*p.y,.15*p.x+.31*p.y),
                float2(.72*p.x+.59*p.y,.21*p.z+.043*p.y),IsWall);
float2 v = float2(.83*u.x+.55*u.y,.83*u.y-.55*u.x);
float broad = .69*src.band(u)+.31*src.band(2.54*v+4.11);
float mid = src.band(v*5.41+23.7);
float blend = smoothstep(.23,.72,broad+.21*(mid-.5));
float tone = lerp(lerp(.831,1.105,blend),lerp(.947,1.043,blend),IsWall);
tone *= 1.-IsWall*.097*(1.-smoothstep(.045,.52,p.z));
float fine = src.band(11.81*u+3.63);
float rough = .91+.177*(.72*fine+.28*mid);
return float3(blend,tone,rough);
"""

# As in shared/core/asphalt.py, keep the second projection between the
# parallel cracks on the scan. UE uses centimetres and a flipped V.
ASPHALT_COORDS = """
float2 p = float2(SitePos.x,-SitePos.y)*.01;
float2 delta = .118*sin(p.yx*1.16+p.xy*.43)+.079*sin(p.xy*2.31-p.yx*.63);
p += delta;
float2 a = float2(.932327*p.x-.361615*p.y,.361615*p.x+.932327*p.y)*InvSize.x;
float2 b = float2(.573520*p.x+.819192*p.y,-.819192*p.x+.573520*p.y)*(InvSize.y*.821705)+float2(.34,.61);
b.x = .228+.399*(1.-abs(frac(b.x/.798)*2.-1.));
return float4(a.x,-a.y,b.x,-b.y);
"""


# Same physical footprint as rs_fountain. At the grate centre UE coordinates
# are (12014,-6300) cm. This mask also excludes the steps sharing this stone.
SPRAY_FOOTPRINT = """
float2 d = abs(SitePos.xy * .01 - float2(120.14,-63.0));
float2 w = 1.-smoothstep(float2(2.58,8.),float2(3.79,9.21),d+.39*(Mottle-.5));
return .92*w.x*w.y;
"""


def exterior_kind(spec):
    """Only matched exterior finishes receive a second projection."""
    name=spec['name']
    if name in ('路面 | 沥青','广场西路 · 补面沥青','西门 · 旧沥青','现场 · 文体馆 路面 | 沥青'):
        return 'asphalt'
    if name=='若水园路 · 红灰双砖编织':
        return 'basketWeave'
    if name in ('若水旱喷 · 浅灰火烧麻石','若水旱喷 · 暗褐石嵌带'):
        return 'sprayDeck'
    if name.startswith(('工训 · 旧场地','工训 · 旧混凝土','工训 · 坡道挡墙','工训 · 灰麻石踏步')):
        return 'pavingStone'
    if name in ('工训 · 青灰墙裙','工训 · 象牙抹灰','工训 · 浅砂面柱'):
        return 'facadePaint'
    if name in ('若水园路 · 立嵌深色河卵石',
                '馆外 | 方砖步道','馆 | 广场拼方','馆 | 灰色踏面','铺地 | 刷面','若水路 · 风化混凝土'):
        return 'pavingStone'
    if 'W' not in spec['textures'] or any(k in name for k in
            ('内装','室内','馆内','窗内','屋面','门牌','水池','泳池','地砖','玻璃','字','油画','贴图')):
        return None
    if any(k in name for k in ('外墙','面砖','护墙砖','墙砖','白粉刷','驼粉刷','黄粉刷','瓷砖 |','白釉条砖')):
        return 'facadeTile' if spec.get('tile') else 'facadePaint'
    return None


def bond_shift(spec):
    # The generator bakes a whole number of tiles. Offset by whole tiles,
    # keeping alternating basket-weave pairs and mortar exactly registered.
    if spec['name']=='若水园路 · 红灰双砖编织':
        return (.4,.2,0.)
    if not spec.get('tile'):
        return (.379,.614,0.) if '卵石' not in spec['name'] else (0.,0.,0.)
    counts=[max(2,round(1./(a*b))) for a,b in zip(spec['repeat'],spec['tile'][:2])]
    return (*[max(1,round(n*f))/n for n,f in zip(counts,(.39,.31))],0.)
