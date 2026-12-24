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


def principled(mat):
    if not mat or not mat.node_tree:
        return None
    return next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None)


class SurfaceLibrary:
    def __init__(self,root,out):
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
                if node.type=='TEX_BRICK' and name.startswith(('馆','图书馆 · 瓷砖','瓷砖','台阶','石材')):
                    spec['tile']=[node.inputs[k].default_value for k in ('Brick Width','Row Height','Mortar Size')]+[
                        list(node.inputs[k].default_value)[:3] for k in ('Color1','Color2','Mortar')]
                if node.type!='TEX_IMAGE' or not node.image:
                    continue
                path=self.source/Path(node.image.filepath).name
                match=re.search(r'_(diff|rough|nor_gl|alpha)_1k\.',path.name)
                if match and path.is_file():
                    ch=dict(diff='D',rough='R',nor_gl='N',alpha='A')[match[1]]
                    spec['textures'][ch]=self.copy(path,ch)
        paving={'路面 | 沥青':('asphalt_02',3.18),'广场西路 · 补面沥青':('asphalt_02',3.18),
                '西门 · 旧沥青':('asphalt_06',4.63),'铺地 | 刷面':('concrete_pavement_02',3.2),
                '草地 | 冷季草':('leafy_grass',3.7)}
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
            if item.get('tile') or '蜂蜜色木皮' in item['name'] or '实木封板' in item['name']:
                generated(item,self.out)
        assert len({s['textures']['D'] for s in self.specs.values() if s['kind']=='print'})==24
