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
         '西园 · 踏步磨边','厚德东梯 · 水磨石','工训 · 水磨石','走道 · 水磨石','后厅 · 旧红水磨石','后厅 · 绿灰水磨石','校门 · 紫红花岗岩','礼堂 · 吸音板',
         '校道 · 梧桐 · 青灰剥落皮','校道 · 深色纵裂皮',
         '英才 · 灰麻踏步','英才 · 旧花岗岩边石','英才 · 红石门套','英才 · 雨篷混凝土',
         '英才内装 · 米灰水磨石','英才内装 · 灰黑磨边','英才内装 · 黄褐水磨石',
         '英才内装 · 北梯红褐水磨石','英才内装 · 北梯浅灰砂浆','英才内装 · 北梯粉刷',
         '英才 · 赭红十字砖', *('英才 · 广场方砖'+str(i) for i in range(4))}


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
    elif spec['name']=='为学中庭 · 嵌卵石':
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


def campus_detail(out,spec,m,p):
    """The colour of a linked socket is often just a dark preview swatch."""
    nodes=m.node_tree.nodes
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
                if self.campus and (png_print or (
                        path.suffix.lower() in ('.jpg','.jpeg') and '_1k' not in path.name)):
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
                    (self.campus and (item['name'] in MINERAL or item['name'].startswith('为学景石 · ')
                                      or item['name']=='为学中庭 · 嵌卵石')) or item.get('tile')
                    or item['name'] in WEIXUE_TIMBER or '蜂蜜色木皮' in item['name'] or '实木封板' in item['name']):
                generated(item,self.out)
        assert len({s['textures']['D'] for s in self.specs.values() if '校园影像' in s['name']})==24
