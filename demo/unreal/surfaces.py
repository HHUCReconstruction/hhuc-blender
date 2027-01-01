"""Translate HHUC materials to portable surface maps and physical parameters."""
from hashlib import sha1
from pathlib import Path
import os
import re
import shutil
import struct
import zlib

import bpy
import numpy as np

def png(path, pixels):
    """Write numerical texture channels verbatim, without display tonemapping."""
    def chunk(tag,data):
        return struct.pack('>I',len(data))+tag+data+struct.pack('>I',zlib.crc32(tag+data))
    image=np.rint(np.clip(pixels,0,1)*255).astype('uint8')
    h,w=image.shape[:2]
    raw=b''.join(b'\0'+row.tobytes() for row in image)
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,2,0,0,0))+
                     chunk(b'IDAT',zlib.compress(raw,4))+chunk(b'IEND',b''))


def noise(rng,size,freq_x,freq_y):
    def weights(n):
        xx=np.arange(size,dtype='f')*n/size
        i=xx.astype('i')
        u=xx-i
        return i,(i+1)%n,u*u*(3-2*u)
    x,x1,u=weights(freq_x)
    y,y1,v=weights(freq_y)
    g=rng.random((freq_y,freq_x),dtype='f')-0.5
    h=g[:,x]*(1-u)+g[:,x1]*u
    return h[y]*(1-v[:,None])+h[y1]*v[:,None]


def encode_color(a):
    return np.where(a<.0031308,12.92*a,1.055*np.maximum(0,a)**(1/2.4)-.055)


WEIXUE_TIMBER={'为学 · 浅榉木桌椅','为学 · 曲木椅背','为学 · 榉木压边','英才内装 · 涂装木门','英才内装 · 胡桃木',
               '英才内装 · EC深色木门','英才内装 · EC榉木方凳','英才内装 · 咖啡屋清漆浅木桌面'}
YC_FINISH={'英才内装 · EC黑网布','英才内装 · EC浅灰隔板','英才内装 · EC灰白台面','英才内装 · EC米灰铁皮柜',
           '英才内装 · 大厅雅白石','英才内装 · 绞刀紫红石','英才内装 · 大厅深绿拼石',
           '英才内装 · 科协钴蓝布屏','英才内装 · 驼色绒面'}
YC_ENTRY={f'英才内装 · {key}' for key in ('科协铁门蓝漆','门板磨边蓝漆','拉丝铝框','铭牌银底','科协墙粉','黑色软包','等候椅弯管')}
MINERAL=YC_FINISH | YC_ENTRY | {'英才内装 · 题名石紫褐花岗岩','英才内装 · 门槛深麻石','英才内装 · 前厅灰水磨石','英才内装 · 门厅灰麻水磨石','商院米白花岗岩','商院浅灰花岗岩','若水路 · 风化混凝土','西园 · 润湿的桥侧石','西园 · 花岗岩桥柱','水园 · 斧凿灰麻',
         '西园 · 踏步磨边','师生 · 凿毛灰麻','师生 · 米白细粒石','花廊 · 院内方板','花廊 · 湿墙脚','花廊 · 旧白灰',
         '乐水园 · 断面浅灰条石','西园小屋 · 灰白墙',*('西园 · 桥身条石 '+str(i) for i in range(1,5)),
         '厚德东梯 · 水磨石','工训 · 水磨石','走道 · 水磨石','后厅 · 旧红水磨石','后厅 · 绿灰水磨石','校门 · 紫红花岗岩','礼堂 · 吸音板',
         '校道 · 梧桐 · 青灰剥落皮','校道 · 深色纵裂皮',
         '英才 · 灰麻踏步','英才 · 旧花岗岩边石','英才 · 红石门套','英才 · 雨篷混凝土',
         '英才内装 · 米灰水磨石','英才内装 · 灰黑磨边','英才内装 · 黄褐水磨石',
         '英才内装 · 北梯红褐水磨石','英才内装 · 北梯浅灰砂浆','英才内装 · 北梯粉刷',
         '英才 · 赭红十字砖', *('英才 · 广场方砖'+str(i) for i in range(4))}


# The gym canopy and the two flanks of the north gate share the same
# metre-scale mineral and powder-coat workflows as the other facades.
NORTH_GYM_MASONRY = {
    '文体馆复核 · 暖白石面', '文体馆复核 · 斑灰角砾', '文体馆复核 · 浅色角砾',
    '文体馆复核 · 粉灰踏步', '文体馆复核 · 踏步立面', '文体馆复核 · 石槽花岗岩',
    '北门双楼 · 米白薄批面', '北门双楼 · 浅灰勒脚',
}
MINERAL |= NORTH_GYM_MASONRY
MINERAL |= {'宿舍区 · 檐下旧砂浆', '宿舍区 · 泛水卷材', '文体馆南 · 银灰色水刷石'}

AUDITORIUM_FINISH={
    '多功能厅 · 象牙白抛光砖':'glaze', '多功能厅 · 地面深咖花岗石':'inlay',
    '多功能厅 · 暖砂吸声面':'acoustic', '多功能厅 · 香槟金护柱':'bronze',
    '多功能厅 · 拉丝舞台围边':'brushed', '多功能厅 · 蜜色竖木条':'slat',
    '多功能厅 · 黑褐木椅':'slat', '多功能厅 · 绛红椅面':'weave',
    '多功能厅 · 石榴红高桌':'enamel', '多功能厅 · 靛蓝高桌':'enamel',
    '宿舍区 · 浅灰落水管':'panel',
    '北门双楼 · 浅银灰干挂板':'panel', '北门双楼 · 铝合金本色':'satin',
    '文体馆复核 · 氟碳灰管':'satin', '文体馆复核 · 浅银肋板':'panel',
    '文体馆复核 · 弧面钛金':'satin',
    '礼堂 · 靛蓝织物':'weave', '礼堂 · 石墨背壳':'shell',
    '礼堂 · 淡桦吸声饰面':'birch', '礼堂 · 蜜色吸声饰带':'birch',
    '礼堂 · 朱棕防火门':'satin', '活动中心 · 冷灰分缝板':'panel',
    '活动中心 · 铝灰细砂烤漆':'satin', '长廊 · 亚光浅灰桁架':'satin',
}


# The stadium panorama shows larger patches of faded pile and buffed court
# edges as well as the fine particles. Source UVs are already in metres.
SPORT_SURFACES={
    '操场 · 青绿塑胶':'apron', '操场 · 赭红胶粒':'track',
    '操场 · 褪色长绒草':'turf', '操场 · 禁区草皮':'turf', '操场 · 干草区':'turf',
    '网球底场':'court', '网球蓝面':'blue', '篮球蓝面':'court', '球场边区':'court',
    '球场 · 白色划线':'chalk',
}


def sports_finish(spec,rng,grit,broad,fine):
    """Periodic pigment, roughness and height fields. No lighting in albedo."""
    family=SPORT_SURFACES[spec['name']]
    n=grit.shape[0]
    tint=np.asarray(spec['base'],dtype='f')
    def layer(x,y):
        return noise(rng,n,x,y)
    ground=.81*broad+.46*layer(16,13)+.29*layer(53,65)
    particles=layer(471,463)+.24*grit
    if family=='turf':
        # Long streaks of brushed pile, with shorter fibres breaking up the nap.
        span=(10.47,8.32)
        nap=layer(119,32)+.57*layer(391,164)+.52*particles
        dry=np.clip((ground+.055)*.68,0,.36)[:,:,None]
        color=tint*(.88+.46*ground+.32*nap+.15*particles)[:,:,None]
        color+=(np.array([.254,.192,.083],dtype='f')-color)*dry
        rough=np.clip(.91+.11*nap+.08*ground,.71,.99)
        height=.00178*nap+.00082*particles
    elif family=='chalk':
        span=(1.34,1.73)
        pits=np.clip((particles-.34)*.79,0,.64)
        color=tint*(.95+.13*ground-pits)[:,:,None]
        rough=np.clip(.84+.09*ground+.07*particles,.62,.98)
        height=.00011*(particles-pits)
    else:
        # Abrasion on coloured rubber reveals a dull, lighter aggregate.
        # Keep the red running lanes less worn than the green run-off.
        span=(7.81,6.43)
        wear={'apron':.49,'track':.145,'court':.31,'blue':.23}[family]
        if family=='blue':
            tint=tint*np.array([1.02,.90,1.27],dtype='f')
        scuff=layer(69,28)+.58*fine+.24*particles
        worn=np.clip((ground+.13*scuff-.054)*2.6,0,1)*wear
        color=tint*(.97+.22*ground+.125*scuff+.29*particles)[:,:,None]
        color+=(np.array([.246,.234,.202],dtype='f')-color)*worn[:,:,None]
        rough=np.clip(spec['roughness']+.08*particles+.07*ground-.14*worn,.62,.98)
        height=(.00114 if family in ('track','apron') else .00056)*(particles+.22*fine)*(1.-worn)
    return *span,color,rough,height


SURVEY_SURFACES = (
    {f'广场砖{i}' for i in range(8)}
    | {f'天井花砖{i}' for i in range(6)}
    | {f'修剪叶丛 · {i}' for i in range(5)}
    | {'园路 | 深色卵石', '现场 · 厚德 大厅 · 米黄石灰岩', '海苑 · 栗色木作'}
)


def survey_finish(spec,rng,grit,broad,fine):
    """Keep joints in the existing meshes. Only shade the faces between them."""
    name=spec['name']
    n=len(grit)
    tint=np.asarray(spec['base'])
    if name.startswith('修剪叶丛'):
        sx=sy=.73
        # Dark recesses between overlapping leaf tips and a paler new flush.
        tips=noise(rng,n,31,19)+.51*noise(rng,n,58,47)
        flush=np.clip(.46+1.52*tips+.33*broad,0,1)
        color=tint*(.48+1.11*flush+.35*fine+.044*grit)[:,:,None]
        color*=1+np.array([.19,.06,-.07])*(flush-.44)[:,:,None]
        relief=.0028*tips+.00045*fine+.000036*grit
        rough=.76-.133*flush+.06*fine+.016*grit
    elif name=='海苑 · 栗色木作':
        sx,sy=1.84,.79
        grain=noise(rng,n,8,122)+.45*noise(rng,n,24,362)
        color=tint*(.97+.42*grain+.17*broad+.019*grit)[:,:,None]
        relief=.000095*grain+.000006*grit
        rough=.46+.094*grain+.091*broad+.009*grit
    elif name.endswith('米黄石灰岩'):
        sx=sy=1.69
        vein=noise(rng,n,19,7)+.46*noise(rng,n,53,21)
        calcite=np.clip(1-abs(vein+.32*fine)*19,0,1)
        color=tint*(.87+.132*vein+.061*calcite+.017*grit)[:,:,None]
        relief=.000045*vein+.000012*calcite+.000005*grit
        rough=.31+.085*broad+.039*fine+.012*grit
    else:
        sx=sy=1.13
        chips=noise(rng,n,392,401)+.21*grit
        pores=np.clip((-chips-.39)*3,0,1)
        oxide=name.startswith('广场砖')
        base=.82 if oxide else .75
        color=tint*(base+.18*broad+.14*fine+.12*chips-.19*pores)[:,:,None]
        color+=(.029 if oxide else .04)*np.maximum(chips,0)[:,:,None]
        relief=.00039*fine+.00029*chips-.00038*pores
        rough=.754+.095*broad+.081*chips+.16*pores
    return sx,sy,color,np.clip(rough,.17,.97),relief


def generated(spec,out):
    """Generate seamless metre-scale relief without baking sun or ambient light."""
    uid=spec['key']
    memorial=spec['name']=='英才内装 · 题名石紫褐花岗岩'
    n=2048 if memorial else 1024
    rng=np.random.default_rng(int(uid[2:10],16))
    y,x=np.mgrid[:n,:n].astype('f')/n
    grit=rng.normal(0,1,(n,n)).astype('f')
    broad=noise(rng,n,5,5)+.42*noise(rng,n,13,11)
    fine=noise(rng,n,103,103)
    tint=np.asarray(spec['base'])
    rough=spec['roughness']+.085*broad+.032*grit
    tile=spec.get('tile')
    if tile:
        w,h,gap,a,b,c=tile
        nx,ny=[int(np.clip(round(1.75/k),2,32)) for k in (w,h)]
        sx,sy=w*nx,h*ny
        u,v=x*nx,y*ny
        joints=np.minimum(np.abs((u+.5)%1-.5)*w,np.abs((v+.5)%1-.5)*h)
        fac=np.clip((joints-.72*gap)/max(.0001,.55*gap),0,1)
        fac=fac*fac*(3-2*fac)
        var=.5+.56*(rng.random((ny,nx))[v.astype(int),u.astype(int)]-.5)
        tile_rgb=np.array(a)+(np.array(b)-a)*var[:,:,None]
        # Tile edges soften with wear, so mortar does not read as a black grid.
        edge=np.array(c)*.78+tile_rgb*.22
        color=edge+(tile_rgb-edge)*fac[:,:,None]
        weather=.92+.12*broad+.06*fine+.026*grit
        if 'runoff' in spec or spec['name']=='为学 | 浅米护墙砖':
            # The local facade shader already resolves deposits below a sill.
            # Do not bake a second, unrelated set of streaks into the glaze.
            weather=.985+.034*broad+.028*fine+.014*grit
        elif '面砖' in spec['name'] or '瓷砖' in spec['name']:
            weather-=np.maximum(noise(rng,n,65,3)-.07,0)*.30
        color*=weather[:,:,None]
        relief=.00132*fac+.000075*fine+.000035*grit
        rough+=.19*(1-fac)
    elif spec['name'].startswith('为学景石 · '):
        sx,sy=1.36,1.85
        veins=noise(rng,n,54,5)+.41*noise(rng,n,157,13)+.19*noise(rng,n,266,27)
        fissure=np.clip((-veins-.215)*4.1,0,1)
        shade=np.clip(.77+.46*broad+.52*veins+.27*fine+.053*grit-.38*fissure,.17,1.46)
        color=tint*shade[:,:,None]
        relief=.0061*veins-.0018*fissure+.0012*fine+.00017*grit
    elif spec['name'] in ('为学中庭 · 嵌卵石','园路 | 深色卵石'):
        # A staggered bed of smooth river pebbles with recessed mortar.
        sx=sy=1.42
        nx,ny=46,68
        u,v=x*nx,y*ny
        ix,iy=u.astype(int),v.astype(int)
        offsets=rng.uniform(-.21,.21,(ny,nx,2))
        colors=rng.choice([.35,.52,.69,1.,1.27,1.55,1.86],(ny,nx))
        dist=np.full_like(u,4.)
        value=np.zeros_like(u)
        for j in (-1,0,1):
            for i in (-1,0,1):
                gx,gy=(ix+i)%nx,(iy+j)%ny
                delta=offsets[gy,gx]
                r=(u-ix-i-.5-delta[:,:,0]-.38*(gy%2))**2+(v-iy-j-.5-delta[:,:,1])**2
                value=np.where(r<dist,colors[gy,gx],value)
                dist=np.minimum(dist,r)
        stone=np.clip((.29-dist)*13,0,1)
        color=np.array([.186,.166,.148])*(.56+(value-.56)*stone)[:,:,None]
        color*=np.clip(.92+.24*broad+.19*fine+.064*grit,.44,1.38)[:,:,None]
        relief=.0051*np.sqrt(np.clip(1-dist*3.84,0,1))+.00016*grit
        if spec['name']=='园路 | 深色卵石':
            color*=np.array([.57,.64,.68])
            relief*=.74
            rough=.62+.064*broad+.027*grit
        rough+=.16*(1-stone)
    elif spec.get('finish',{}).get('kind')=='walkway':
        # 76–78. Worn resin with exposed mineral flecks, in diffuse space.
        sx=sy=4.78
        field=noise(rng,n,14,14)+.54*noise(rng,n,29,29)+.33*noise(rng,n,52,52)+.21*fine+.068*grit
        wear=spec['finish']['variation']/.265
        color=tint*np.clip(1.-wear*(.31-.67*field-.094*grit),.20,1.08)[:,:,None]
        chips=wear*np.clip((field-.435)*2.4,0,.51)[:,:,None]
        color=color*(1-chips)+np.array([.318,.275,.222])*chips
        rough+=wear*np.clip(.16*field,-.12,.15)
        relief=.00013*grit+.00024*fine-.00032*chips[:,:,0]
    elif spec.get('finish',{}).get('kind')=='bitumen':
        sx=sy=2.62
        color=tint*np.clip(.41+.28*broad+.12*grit,.1,.84)[:,:,None]
        relief=.00017*grit+.00018*fine
    elif spec['kind']=='bark':
        sx=sy=1.78
        west='纵裂' in spec['name']
        knots=noise(rng,n,13,10)+.46*noise(rng,n,36,28)+.22*fine
        ridge=noise(rng,n,133,17)+.45*noise(rng,n,265,40)
        if west:
            shade=np.maximum(.16,.69+.7*ridge+.28*knots)
        else:
            shade=np.interp(knots,[-.45,-.22,-.20,-.10,-.08,.035,.05,.16,.18,.42],
                             [.42,.60,.88,.89,1.44,1.53,.89,.85,1.76,1.82])
        color=tint*(shade+.22*ridge+.07*grit)[:,:,None]
        relief=.0022*ridge+.0014*knots+.00015*grit
    elif memorial:
        # The incised face is mapped in local X/Z metres. Use a complete
        # chart for the pale left flank, with finer seams in the granite.
        sx=sy=3.84
        feldspar=noise(rng,n,17,15)+.32*noise(rng,n,36,39)
        chips=noise(rng,n,721,716)+.093*grit
        mica=np.clip((-.191-chips)*6.,0,1)
        quartz=np.clip((chips-.215)*6.,0,1)
        runoff=noise(rng,n,53,8)+.34*noise(rng,n,129,21)
        u,v=(x*sx+.79+sx/2)%sx-sx/2,(y*sy-.61+sy/2)%sy-sy/2
        pale=np.clip((1.4-np.hypot(u,v))*.85,0,1)**2
        value=.48+.39*broad+.34*feldspar+.26*runoff+.15*fine+.07*grit
        color=tint*np.clip(value,.13,1.15)[:,:,None]*(1-.78*mica[:,:,None])
        color+=np.array([.123,.108,.092])*quartz[:,:,None]
        color+=np.array([.096,.067,.041])*(pale*(1+.92*runoff))[:,:,None]
        relief=.00198*feldspar+.00097*fine+.00068*chips+.00019*grit-.00036*mica
        rough=np.clip(.79+.09*feldspar+.034*grit+.057*mica-.104*quartz,.48,.965)
    elif spec['name'] in AUDITORIUM_FINISH:
        # UVs run in metres. Limit the weave to the cloth so the back shell
        # and timber retain distinct highlights at a grazing view.
        finish=AUDITORIUM_FINISH[spec['name']]
        if finish in ('glaze','inlay','enamel'):
            # Seams are mesh gaps. Keep the polished inlay and floor on
            # one wear scale, with a much finer coat on the trumpet tables.
            enamel=finish=='enamel'
            sx=sy=.63 if enamel else 2.97
            wipe=noise(rng,n,17,83)+.33*noise(rng,n,47,169)
            pigment=(.036 if enamel else .099 if finish=='glaze' else .28)*broad+.018*fine
            rough=np.clip(spec['roughness']+.116*broad+.084*wipe+.009*grit,.092,.43)
            relief=.000011*fine+.000007*wipe+.000003*grit
        elif finish in ('bronze','brushed','slat'):
            sx,sy=1.28,1.04
            grain=(noise(rng,n,144,5)+.37*noise(rng,n,317,11) if finish=='slat'
                   else noise(rng,n,7,213)+.51*noise(rng,n,21,457))
            pigment=(.45 if finish=='slat' else .19)*grain+.112*broad+.017*grit
            rough=np.clip(spec['roughness']+.11*grain+.145*broad+.013*grit,.131,.63)
            relief=(.000091 if finish=='slat' else .00003)*grain+.000006*grit
        elif finish=='acoustic':
            sx=sy=2.42
            felt=noise(rng,n,376,376)
            pigment=.063*broad+.033*fine+.037*felt+.016*grit
            rough=np.clip(spec['roughness']+.063*broad+.032*felt,.68,.97)
            relief=.000144*felt+.000029*grit
        elif finish=='weave':
            sx=sy=.46
            warp=np.sin(2*np.pi*276*x)
            weft=np.sin(2*np.pi*224*y)
            w=.5*(warp+weft)+.27*warp*weft
            pigment=.055*broad+.053*fine+.034*grit+.073*w
            rough=spec['roughness']+.022*fine+.018*grit-.024*w
            relief=.000041*w+.000014*grit
        elif finish=='birch':
            sx,sy=2.18,.91
            grain=noise(rng,n,6,132)+.45*noise(rng,n,18,358)
            pigment=.11*grain+.071*broad+.014*grit
            rough=spec['roughness']+.041*grain+.036*broad+.01*grit
            relief=.000039*grain+.000009*grit
        else:
            sx=sy={'panel':2.1,'satin':.64,'shell':.37}[finish]
            peel=noise(rng,n,303,303)
            pigment=(.123 if finish=='panel' else .043)*broad+.032*peel+.015*grit
            rough=spec['roughness']+.064*broad+.066*peel+.01*grit
            relief={'panel':.000093,'satin':.000013,'shell':.000024}[finish]*(peel+.2*grit)
        color=tint*(1+pigment)[:,:,None]
    elif spec['name'] in MINERAL:
        # Match aggregate without baking a second tile grid across road joints.
        road='风化混凝土' in spec['name']
        terrazzo='水磨石' in spec['name'] or spec['name'].startswith('商院')
        sx=sy=3.6 if road else .85 if terrazzo else 1.32
        chips=noise(rng,n,251,251)
        mottling=.26*broad+.19*fine+.15*grit+.46*chips
        if terrazzo:
            mottling+=np.where(chips<-.22,-.28,np.where(chips>.21,.31,0))
        if spec['name'] in YC_FINISH:
            textile=spec['name'].endswith(('布屏','绒面','网布'))
            mottling=.093*broad+.057*fine+(.096 if textile else .031)*grit
            if '石' in spec['name']:
                mottling-=.185*np.exp(-abs(broad+fine*.12)*13)
            rough=spec['roughness']+.062*broad+.023*fine+.009*grit
        if spec['name']=='英才内装 · 北梯粉刷':
            mottling=.06*broad+.048*fine+.072*grit
        color=tint*(np.clip(1+mottling,.22,1.91)[:,:,None])*(.72 if road else .89)
        relief=(.00006 if terrazzo else .00035 if road else .00016)*(.67*grit+chips+.9*fine)
        if spec['name'] in YC_FINISH:
            relief*=.23 if textile else .047
        if spec['name'] in NORTH_GYM_MASONRY:
            painted = spec['name'].startswith('北门双楼')
            fine_stone = spec['name'].endswith(('暖白石面', '石槽花岗岩'))
            rock = spec['name'].endswith('角砾')
            sx = sy = 2.6 if painted else 1.58 if fine_stone else .71 if rock else 1.91
            value = .125*broad+.068*fine+.064*chips+.022*grit
            factor = .54 if painted else .77 if fine_stone else 1.85 if rock else 1.15
            color = tint*np.clip(.97+factor*value,.54,1.28)[:,:,None]
            rough = spec['roughness'] + .078*broad + factor*(.029*fine+.013*grit)
            relief = (.000042 if painted else .000072 if fine_stone else .00031 if rock else .00014)*(.46*grit+chips+fine)
        if spec['name'] in YC_ENTRY:
            # Distinguish rolled wall paint, vinyl grain and brushed metal.
            wall=spec['name'].endswith('墙粉')
            fabric=spec['name'].endswith('软包')
            brushed=spec['name'].endswith(('铝框','银底'))
            sx=sy=1.64 if wall else .39 if fabric else .61
            texture=noise(rng,n,8,376) if brushed else noise(rng,n,290,290)
            color=tint*(1+.115*broad+.038*fine+.061*texture+.016*grit)[:,:,None]
            rough=spec['roughness']+.124*broad+.063*fine+.068*texture+.018*grit
            relief=(.00017 if wall else .00009 if fabric else .000022)*(.5*fine+texture+.08*grit)
    elif spec['name'] in SURVEY_SURFACES:
        sx,sy,color,rough,relief=survey_finish(spec,rng,grit,broad,fine)
    elif spec['name'] in SPORT_SURFACES:
        sx,sy,color,rough,relief=sports_finish(spec,rng,grit,broad,fine)
    elif spec['name'] in WEIXUE_TIMBER:
        sx,sy=2.21,.81
        streak=noise(rng,n,7,81)+.42*noise(rng,n,21,294)
        color=tint[None,None,:]*(.96+.34*streak+.095*broad+.022*grit)[:,:,None]
        rough+=.056*streak
        relief=.000083*streak+.000009*grit
    else:
        sx,sy=2.4,1.2
        streak=noise(rng,n,5,143)+.38*noise(rng,n,11,401)
        color=tint[None,None,:]*(1+.60*streak+.27*broad+.048*grit)[:,:,None]
        relief=.00017*streak+.00002*grit
    dx=(np.roll(relief,1,1)-np.roll(relief,-1,1))*n/(2*sx)
    dy=(np.roll(relief,1,0)-np.roll(relief,-1,0))*n/(2*sy)
    normal=np.stack([dx,-dy,np.ones_like(dx)],axis=-1)
    normal=normal/np.linalg.norm(normal,axis=2,keepdims=True)
    spec['repeat']=[1/sx,1/sy]
    for channel,values in [('D',encode_color(color)),('N',normal*.5+.5),('R',np.repeat(rough[:,:,None],3,axis=2))]:
        name='T_'+uid[2:]+'_'+channel+'.png'
        png(out/name,values[::-1])
        spec['textures'][channel]=name


def relief(out,spec,height,span):
    """Metre-space surface gradients. Positive green follows UE tangent Y."""
    n=height.shape[0]
    a,b=[(np.roll(height,1,axis)-np.roll(height,-1,axis))*n/(2*span) for axis in (1,0)]
    field=np.stack([a,-b,np.ones_like(a)],axis=-1)
    field/=np.linalg.norm(field,axis=2,keepdims=True)
    name='T_'+spec['key'][2:]+'_N.png'
    png(out/name,.5+.5*field[::-1])
    spec['textures']['N']=name
    spec['repeat']=[1/span]*2


def garden_maps(spec,out):
    """Bake only local-scale material signals. Lighting and reflections remain dynamic."""
    style=spec['garden']
    uid=spec['key'][2:]
    rng=np.random.default_rng(int(uid[:8],16))
    n=512 if style in ('leaf','pad','petal','gilt') else 1024
    y,x=np.mgrid[:n,:n].astype('f')/n
    tint=np.asarray(spec['base'],dtype='f')
    if style=='water':
        h=.0028*noise(rng,n,12,37)+.00067*noise(rng,n,29,82)+.00013*noise(rng,n,90,163)
        relief(out,spec,h,5.8)
        return
    soft=noise(rng,n,6,5)+.34*noise(rng,n,18,17)
    grit=noise(rng,n,n//3,n//3)
    rough=spec['roughness']+.091*soft+.08*grit
    if style=='enamel':
        span=.62
        wear=np.clip((.19-soft-grit*.38)*3.5,0.,1.)
        if '象牙漆' in spec['name']:wear*=.41
        rgb=tint+(np.asarray(spec['primer'])-tint)*wear[:,:,None]
        rough+=.106*wear
        height=.000086*grit-.00017*wear
    elif style in ('petal','pad','leaf'):
        span=1.
        u=abs(x-.5)
        if style=='pad':
            veins=np.exp(-((x*16+.5)%1-.5)**2*840)*(1-.67*y)
            flecks=np.clip((soft+.38*grit-.39)*4.1,0,1)
            pigment=.84+.24*soft+.18*veins+.053*grit
            rgb=tint*pigment[:,:,None]+np.array([.074,.019,.003])*flecks[:,:,None]
            margin=np.clip((y-.926)*16,0,1)
            rgb*=1-margin[:,:,None]*np.array([.091,.26,.48])
            rough-=.062*veins+.055*soft
        elif style=='leaf':
            veins=.48*np.exp(-u*u*3100)+.14*np.exp(-np.square((y*7-u*3.15+.5)%1-.5)*390)
            rgb=tint*(.79+.21*soft+.061*grit+veins+.136*y)[:,:,None]
        else:
            ribs=noise(rng,n,56,3)
            rgb=tint*(.95+.145*soft+.091*ribs+.045*grit)[:,:,None]
            rgb*=np.array([1.,.55,.52])+(np.array([1.,1.,1.])-np.array([1.,.55,.52]))*y[:,:,None]**.71
        height=None
    elif style in ('gilt','wood'):
        span=1.22
        line=noise(rng,n,9,118)+.48*noise(rng,n,17,330)
        rgb=tint*(1+.155*soft+.043*grit+(.36 if style=='wood' else .043)*line)[:,:,None]
        height=line*(.00018 if style=='wood' else .000013)+.000009*grit
    else:
        span=.91 if style=='marble' else 1.43
        stone=noise(rng,n,48,53)+.47*noise(rng,n,99,117)
        grain=rng.normal(0,.38,(n,n)).astype('f')
        contrast=.37 if style=='marble' else 1.
        pores=np.clip((-stone-.47)*6,0,1)
        variation=.36*soft+.27*stone+.27*grit+.081*grain-.29*pores
        rgb=tint*np.clip(.91+contrast*variation,.25,1.84)[:,:,None]
        rough+=.083*pores
        height=contrast*(.00116*stone+.00044*grit+.00011*grain-.00059*pores)
    spec['repeat']=[1/span]*2
    if height is not None:
        relief(out,spec,height,span)
    for ch,signal in [('D',encode_color(rgb)),('R',np.repeat(rough[:,:,None],3,axis=2))]:
        name='T_Garden_'+uid+'_'+ch+'.png'
        png(out/name,signal[::-1])
        spec['textures'][ch]=name



def garden_finish(spec):
    name=spec['name']
    if name.startswith(('蔷薇 · ','西园 · 浮叶 ')) and name not in ('蔷薇 · 老枝','蔷薇 · 新梢'):
        spec['kind']='foliage'
    if name in ('花廊 · 雾面玻璃','西园小屋 · 窗玻璃'):
        spec.update(kind='glass',opacity=.39 if '雾面' in name else .17,metal=0)


def campus_detail(out,spec,m,p):
    """The colour of a linked socket is often just a dark preview swatch."""
    nodes=m.node_tree.nodes
    if '园林表面' in m:
        spec.update(garden=m['园林表面'],base=list(m['中间色']))
        if '底漆' in m:spec['primer']=list(m['底漆'])
        garden_maps(spec,out)
        return
    if m.get('园池水'):
        spec.update(garden='water',kind='water',metal=0.,roughness=.05,base=[.0106,.0187,.0144])
        rng=np.random.default_rng(1534)
        height=.00245*noise(rng,1024,31,11)+.00049*noise(rng,1024,87,36)+.00009*noise(rng,1024,162,93)
        relief(out,spec,height,5.8)
        return
    if '薄片' in m:
        tone=next(n for n in nodes if n.type=='VALTORGB' and n.location.x==-470)
        spec.update(garden=m['薄片'],kind='foliage',base=list(tone.color_ramp.evaluate(.51))[:3])
        garden_maps(spec,out)
        return
    if spec['name'] in ('乐水园 · 柳岸镜水','西园 · 林荫镜水'):
        spec.update(garden='water',kind='water',metal=0.,base=[.0069,.0117,.0085])
        garden_maps(spec,out)
        return
    if spec['name'] in ('西园 · 近岸细波与倒影','滨水 · 天光倒影与双向细波','镜水 · 树荫与微波','泳池 · 低风速绿水'):
        # Blend the two length scales from the campus water shader.
        rng=np.random.default_rng(int(spec['key'][2:10],16))
        h=.005*noise(rng,1024,14,42)+.0016*noise(rng,1024,37,74)+.00035*noise(rng,1024,130,196)
        relief(out,spec,h,6.0)
        spec['kind']='water'
    if spec['name']=='西门 · 四瓣压花小方砖':
        image=next(n.image for n in nodes if n.type=='TEX_IMAGE' and n.image)
        w,h=image.size
        a=np.empty(w*h*4,'f')
        image.pixels.foreach_get(a)
        relief(out,spec,a.reshape(h,w,4)[:,:,0]*.0028,.316)
    if 'HHUC_finish' in m:
        spec['finish']=dict(kind=m['HHUC_finish'],variation=m['HHUC_variation'],
                            scatter=m['HHUC_scatter'],specular=p.inputs['Specular IOR Level'].default_value)
    if 'HHUC_runoff' in m:
        # The driven value includes the independent Weixue age control.
        layer=nodes['为学外墙风化']
        spec['runoff']=float(layer.inputs['岁月痕迹'].default_value)
    if 'HHUC_leaf' in m:
        spec['kind']='foliage'
        spec['leaf']=dict(weight=m['HHUC_leaf'],back=list(m.get('HHUC_back',())))
    if spec['kind']=='solid' and any(n.type=='BSDF_TRANSLUCENT' for n in nodes):
        spec['kind']='foliage'
    if p and p.inputs['Base Color'].is_linked and not spec['textures'] and not spec.get('tile'):
        root=p.inputs['Base Color'].links[0].from_node
        if spec.get('plane'):
            # Read the original summer ramp through the bud and autumn mixes.
            for label in ('plane_autumn','plane_spring'):
                assert root.label == label
                root=root.inputs[1].links[0].from_node
        if spec.get('finish',{}).get('kind') in ('walkway','bitumen'):
            # The export writes its own pigment wear into the diffuse map.
            root=next(n for n in nodes if n.label=='日晒与局部积灰')
        if root.label=='连续使用痕迹' and root.inputs[1].is_linked:
            root=root.inputs[1].links[0].from_node
        if root.label=='日晒与局部积灰' and root.inputs[1].is_linked:
            root=root.inputs[1].links[0].from_node
        if root.type=='MIX_RGB' and root.blend_type=='MULTIPLY' and root.inputs[1].is_linked:
            root=root.inputs[1].links[0].from_node
        if root.type=='VALTORGB':
            spec['base']=list(root.color_ramp.evaluate(.49))[:3]
    for node in nodes:
        if node.type=='VECT_MATH' and node.operation=='SCALE' and node.inputs[0].is_linked:
            link=node.inputs[0].links[0]
            if link.from_socket.name=='UV' and 'D' in spec['textures'] and spec['kind']=='solid':
                spec['repeat']=[node.inputs[3].default_value]*2


def principled(mat):
    if not mat or not mat.node_tree:
        return None
    return next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)


class SurfaceLibrary:
    def __init__(self,root,out):
        # A partial export can use a temporary path unrelated to the map name.
        self.campus=os.environ.get("HHUC_CAMPUS", "1" if out.name=="Campus" else "0")=='1'
        self.source=root/'assets/materials'
        self.prints=root/'areas/library/rooms/inputs/prints'
        self.out=out/'Textures'
        self.out.mkdir(parents=True,exist_ok=True)
        self.specs={}
        self.glow={}
        self.copied={}

    def emissions(self,title):
        for m in bpy.data.materials:
            p=principled(m)
            if p and p.inputs['Emission Strength'].default_value>.0001:
                levels=self.glow.setdefault(m.name,{'night':0,'day':0})
                levels[title]=p.inputs['Emission Strength'].default_value
                levels['rgb']=list(p.inputs['Emission Color'].default_value)[:3]

    def add(self,m):
        name=m.name if m else 'Default'
        key='M_'+sha1(name.encode('utf8')).hexdigest()[:14]
        if key in self.specs:
            return key
        p=principled(m)
        color=list(m.diffuse_color)[:3] if m else [.42]*3
        if p and not p.inputs['Base Color'].is_linked:
            color=list(p.inputs['Base Color'].default_value)[:3]
        spec=dict(name=name,key=key,base=color,roughness=p.inputs['Roughness'].default_value if p else .66,
                  metal=p.inputs['Metallic'].default_value if p else 0,opacity=1,repeat=[1,1],
                  textures={},kind='solid',emission=self.glow.get(name))
        self.specs[key]=spec
        if not m:
            return key
        if m.get('rs_meadow'):
            spec['meadow']=m['rs_meadow']
            return key
        if 'plane_phase' in m:
            spec['plane']=dict(phase=m['plane_phase'],spring=list(m['plane_spring']),
                               autumn=list(m['plane_autumn']))
        if m.get('rs_phenology'):
            spec['phenology']=m['rs_phenology']
            if spec['phenology'][1] in '01':
                mix,=[n for n in m.node_tree.nodes if n.type=='MIX_RGB' and n.blend_type=='MIX']
                spec['summer']=list(mix.inputs[1].default_value)[:3]
                spec['autumn']=list(mix.inputs[2].default_value)[:3]
        if m.get('HHUC_carved'):
            # A single non-repeating atlas. Keep the tangent frame in sync with
            # Blender, including the inverted DirectX green channel on export.
            for node in m.node_tree.nodes:
                if node.type!='TEX_IMAGE' or not node.label.startswith('Carving_'):
                    continue
                ch=node.label[-1]
                img=node.image
                w,h=img.size
                data=np.empty((h,w,4),'f')
                img.pixels.foreach_get(data.ravel())
                a=data[::-1,:,:3]
                if ch=='N':
                    a[:,:,1]=1-a[:,:,1]
                if ch=='D':
                    a=encode_color(a)
                target='T_WestCarving_'+sha1(img.packed_file.data).hexdigest()[:12]+'_'+ch+'.png'
                png(self.out/target,a)
                spec['textures'][ch]=target
            assert set(spec['textures'])==set('DNR')
            spec.update(base=[1,1,1],emission=None,metal=0,repeat=[1,1])
            return key
        metric_span = m.get('HHUC_metric_span') or m.get('HHUC_ruoshui_span')
        if metric_span:
            spec['repeat']=[1/float(metric_span)]*2
            for node in m.node_tree.nodes:
                if node.type!='TEX_IMAGE' or not node.label.startswith(('RS_', 'HHUC_')):
                    continue
                ch=node.label[-1]
                img=node.image
                target='T_'+img.name
                if ch=='N':
                    w,h=img.size
                    buf=np.empty(w*h*4,'f')
                    img.pixels.foreach_get(buf)
                    a=buf.reshape(h,w,4)[::-1,:,:3]
                    a[:,:,1]=1-a[:,:,1]
                    png(self.out/target,a)
                else:
                    (self.out/target).write_bytes(img.packed_file.data)
                spec['textures'][ch]=target
            spec['kind']='flagCloth' if name.startswith('若水国旗') else 'paving'
            if name=='若水广场 · 夏草':
                spec['kind']='summerTurf'
            if m.get('材质工艺')=='canvas':
                spec.update(kind='foliage',garden='canvas')
            expected={'summerTurf':'DNRG','flagCloth':'D'}.get(spec['kind'],'DNR')
            assert set(spec['textures'])==set(expected)
            return key
        if m.get('HHUC_spray_opacity'):
            spec.update(kind='spray',opacity=float(m['HHUC_spray_opacity']))
            return key
        if self.campus and m.get('HHUC_wall_transfer'):
            image,=[n.image for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]
            if not image.packed_file or image.channels!=4:
                raise RuntimeError('Expected a packed RGBA wall transfer: '+name)
            data=image.packed_file.data
            target='T_Transfer_'+sha1(data).hexdigest()[:16]+'_D.png'
            (self.out/target).write_bytes(data)
            spec.update(kind='wallTransfer',base=[1,1,1],textures={'D':target},emission=None)
            return key
        if m.get('HHUC_window') == 'roller':
            # The fabric shares the two-sided transmission shader, but has no
            # facade wash. Keep its own opacity and diffuse roughness.
            spec.update(kind='glass',shade='roller',metal=0,emission=None,
                        base=list(m['HHUC_tint']),opacity=float(m['HHUC_opacity']),
                        roughness=float(m['HHUC_roughness']))
            return key
        if m.get('HHUC_window'):
            # Thin facade sheets are authored separately from the two-sided
            # solid doors. Never import their old viewport colours as paint.
            spec.update(kind='glass',pane=m['HHUC_window'],metal=0,emission=None,
                        base=list(m['HHUC_tint']),opacity=float(m['HHUC_opacity']),
                        roughness=float(m['HHUC_roughness']))
            if m.get('HHUC_frost_cone'):
                spec['frost_cone'] = float(m['HHUC_frost_cone'])
            return key
        if name in ('馆内 | 清玻','馆内 | 烟灰窗玻璃','馆内 | 蓝灰夹胶采光玻璃','馆外 | 橱窗浮法玻璃'):
            spec.update(kind='glass',metal=0,base=list(m.diffuse_color)[:3],
                        opacity=.19 if '采光' in name else .16 if '烟灰' in name else .064)
        if '校园影像' in name:
            i=int(name.split()[-1])
            spec.update(kind='print',base=[1,1,1])
            spec['textures']['D']=self.copy(self.prints/f'{i:02}.jpg','D')
            return key
        if m.node_tree:
            for node in m.node_tree.nodes:
                if node.type=='TEX_BRICK' and (self.campus or name.startswith(('馆','图书馆 · 瓷砖','瓷砖','台阶','石材'))):
                    spec['tile']=[node.inputs[k].default_value for k in ('Brick Width','Row Height','Mortar Size')]+[
                        list(node.inputs[k].default_value)[:3] for k in ('Color1','Color2','Mortar')]
                if node.type!='TEX_IMAGE' or not node.image:
                    continue
                path=self.source/Path(node.image.filepath).name
                png_print=m.get('HHUC_print_png') or m.get('HHUC_lobby_art')
                # The short library tour also includes the two junctions at its south edge.
                photo_print = path.suffix.lower() in ('.jpg', '.jpeg') and '_1k' not in path.name
                if name == '校道路名 · 双面丝印' or (self.campus and (png_print or photo_print)):
                    packed=node.image.packed_file
                    if not packed:
                        raise RuntimeError('Unpacked print '+name)
                    data=packed.data
                    target='T_Panel_'+sha1(data).hexdigest()[:16]+'_D'+('.png' if png_print else '.jpg')
                    (self.out/target).write_bytes(data)
                    spec['textures']['D']=target
                    spec.update(kind='print',base=[1,1,1],emission=None)
                    continue
                match=re.search(r'_(diff|rough|nor_gl|alpha)_1k\.',path.name)
                if match and path.is_file():
                    ch=dict(diff='D',rough='R',nor_gl='N',alpha='A')[match[1]]
                    spec['textures'][ch]=self.copy(path,ch)
        paving={'路面 | 沥青':('asphalt_02',3.18),'广场西路 · 补面沥青':('asphalt_02',3.18),
                '西门 · 旧沥青':('asphalt_06',4.63),'铺地 | 刷面':('concrete_pavement_02',3.2),
                '草地 | 冷季草':('leafy_grass',3.7)}
        if self.campus and name in ('校道 · 梧桐 · 青灰剥落皮','校道 · 深色纵裂皮'):
            spec['kind']='bark'
        if name in paving:
            family,scale=paving[name]
            for ch,tag in [('D','diff'),('N','nor_gl'),('R','rough')]:
                source=(Path(__file__).resolve().parent/'assets' if family=='asphalt_02' and ch=='N'
                        else self.source)
                spec['textures'][ch]=self.copy(next(source.glob(f'{family}_{tag}_1k.*')),ch)
            spec['repeat']=[1/scale]*2
            spec['kind']='paving'
        if 'A' in spec['textures'] or re.search('绿篱叶|盆栽叶|竹叶|树叶|灌木叶|灌丛叶|枝叶|麦冬叶|草尖',name):
            spec['kind']='foliage'
        if self.campus and m.node_tree:
            campus_detail(self.out,spec,m,p)
            garden_finish(spec)
            if spec['kind']=='solid' and (any(n.type=='BSDF_TRANSPARENT' for n in m.node_tree.nodes)
                    or p and p.inputs['Transmission Weight'].default_value>.8):
                spec.update(kind='glass',metal=0,opacity=.105 if '厚德东梯' in name else .12 if '门厅' in name or '大厅' in name else .31)
            if spec['kind']=='solid' and re.search('枝梢|早樱|花瓣|花蕊|花丝|海棠|麦冬|叶脉|掌状叶|阔叶|梧桐叶|枫叶|蕨叶|菖蒲|草叶|新叶|嫩叶|垂柳|睡莲',name):
                spec['kind']='foliage'
        return key

    def copy(self,path,ch):
        if (path,ch) in self.copied:
            return self.copied[path,ch]
        name='T_'+path.stem+'_'+ch
        if path.suffix.lower()=='.exr' or ch=='N':
            name+='.png'
            img=bpy.data.images.load(str(path),check_existing=False)
            img.colorspace_settings.name='Non-Color'
            w,h=img.size
            values=np.empty(w*h*4,'f')
            img.pixels.foreach_get(values)
            data=values.reshape(h,w,4)[::-1,:,:3]
            if ch=='N':
                data[:,:,1]=1-data[:,:,1]
            png(self.out/name,data)
            bpy.data.images.remove(img)
        else:
            name+=path.suffix
            shutil.copyfile(path,self.out/name)
        self.copied[path,ch]=name
        return name

    def write(self):
        if self.campus:
            # One linear RGB mask shared by all architecture. Project in world
            # metres, so variation continues across mesh and tile boundaries.
            rng=np.random.default_rng(13777)
            n=1024
            field=noise(rng,n,9,9)+.46*noise(rng,n,25,25)+.19*noise(rng,n,66,66)
            runoff=noise(rng,n,137,12)+.5*noise(rng,n,51,4)
            fine=noise(rng,n,317,317)+.35*rng.normal(0,.45,(n,n))
            mask='T_Campus_Weather_W.png'
            png(self.out/mask,np.stack((.5+field*.85,.5+runoff*.73,.5+fine*.78),axis=-1))
            for item in self.specs.values():
                if item.get('finish') or item.get('leaf'):
                    item['textures']['W']=mask
        for item in self.specs.values():
            if (item.get('finish',{}).get('kind') in ('walkway','bitumen') or
                    (self.campus and (item['name'] in MINERAL or item['name'] in AUDITORIUM_FINISH
                                      or item['name'] in SPORT_SURFACES
                                      or item['name'] in SURVEY_SURFACES
                                      or item['name'].startswith('为学景石 · ')
                                      or item['name']=='为学中庭 · 嵌卵石')) or item.get('tile')
                    or item['name'] in WEIXUE_TIMBER or '蜂蜜色木皮' in item['name'] or '实木封板' in item['name']):
                generated(item,self.out)
        assert len({s['textures']['D'] for s in self.specs.values() if '校园影像' in s['name']})==24
