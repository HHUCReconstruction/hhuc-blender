"""Translate HHUC materials to portable surface maps and physical parameters."""
from hashlib import sha1
from pathlib import Path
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


MINERAL={'若水路 · 风化混凝土','西园 · 润湿的桥侧石','西园 · 花岗岩桥柱','水园 · 斧凿灰麻',
         '西园 · 踏步磨边','厚德东梯 · 水磨石','工训 · 水磨石','走道 · 水磨石','校门 · 紫红花岗岩','礼堂 · 吸音板',
         '校道 · 梧桐 · 青灰剥落皮','校道 · 深色纵裂皮'}


def generated(spec,out):
    """Generate seamless metre-scale relief without baking sun or ambient light."""
    uid=spec['key']
    n=1024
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
        if '面砖' in spec['name'] or '瓷砖' in spec['name']:
            weather-=np.maximum(noise(rng,n,65,3)-.07,0)*.30
        color*=weather[:,:,None]
        relief=.00132*fac+.000075*fine+.000035*grit
        rough+=.19*(1-fac)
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
    elif spec['name'] in MINERAL:
        # Match aggregate without baking a second tile grid across road joints.
        road='风化混凝土' in spec['name']
        terrazzo='水磨石' in spec['name']
        sx=sy=3.6 if road else .85 if terrazzo else 1.32
        chips=noise(rng,n,251,251)
        mottling=.26*broad+.19*fine+.15*grit+.46*chips
        if terrazzo:
            mottling+=np.where(chips<-.22,-.28,np.where(chips>.21,.31,0))
        color=tint*(np.clip(1+mottling,.22,1.91)[:,:,None])*(.72 if road else .89)
        relief=(.00006 if terrazzo else .00035 if road else .00016)*(.67*grit+chips+.9*fine)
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
    if spec['kind']=='solid' and any(n.type=='BSDF_TRANSLUCENT' for n in nodes):
        spec['kind']='foliage'
    if p and p.inputs['Base Color'].is_linked and not spec['textures'] and not spec.get('tile'):
        root=p.inputs['Base Color'].links[0].from_node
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
        self.campus=out.name=='Campus'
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
                if self.campus and path.suffix.lower() in ('.jpg','.jpeg') and '_1k' not in path.name:
                    packed=node.image.packed_file
                    if not packed:
                        raise RuntimeError('Unpacked print '+name)
                    data=packed.data
                    target='T_Panel_'+sha1(data).hexdigest()[:16]+'_D.jpg'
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
        if name=='若水广场 · 夏草':
            paving[name]=paving['草地 | 冷季草']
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
        for item in self.specs.values():
            if (self.campus and item['name'] in MINERAL) or item.get('tile') or '蜂蜜色木皮' in item['name'] or '实木封板' in item['name']:
                generated(item,self.out)
        assert len({s['textures']['D'] for s in self.specs.values() if '校园影像' in s['name']})==24
