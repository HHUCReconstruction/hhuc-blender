"""UV measured in metres. Terrazzo grains, grout and gloss use the same scale in both engines."""
def dn_surface(name,tag,span,tint,gloss,seed):
    rng=np.random.default_rng(seed)
    n=1024
    y,x=np.mgrid[:n,:n].astype('f')/n
    def field(size):
        a=rng.uniform(-1,1,(size,size)).astype('f')
        i,j=(x*size).astype(int),(y*size).astype(int)
        u,v=x*size-i,y*size-j
        u,v=u*u*(3-2*u),v*v*(3-2*v)
        return sum(a[(j+b)%size,(i+c)%size]*(v if b else 1-v)*(u if c else 1-u)
                   for b in [0,1] for c in [0,1])
    fine=rng.normal(0,1,(n,n)).astype('f')
    cloud=field(7)*.65+field(21)*.28+field(41)*.12
    rough=gloss+.028*cloud+.009*fine
    high=.00001*fine
    if tag=="rivergrey":
        grains=field(238)+.29*field(421)
        light=np.clip((grains-.45)*7,0,1)
        pit=np.clip((-grains-.41)*7,0,1)
        values=cloud*6+fine*3+grains*12+light*38-pit*49
        high+=grains*.000092+.000046*cloud
        rough+=.036*pit-.022*light
    else:
        values=cloud*5+fine*1.1
        high+=.000021*cloud
    if tag!="laminate":
        scale=2 if tag=="ivory" else 1
        dist=np.minimum(abs(x*scale-np.rint(x*scale)),abs(y*scale-np.rint(y*scale)))*span/scale
        seam9=1-np.clip((dist-.00085)/.0022,0,1)
        values-=seam9*(62 if scale==2 else 78)
        rough+=seam9*.26
        high-=seam9*.00094
    def slope(i):return (np.roll(high,1,i)-np.roll(high,-1,i))*n/(2*span)
    vec=np.stack((slope(1),slope(0),np.ones_like(high)),-1)
    normal=.5+.5*vec/np.linalg.norm(vec,axis=2,keepdims=True)
    bs=mat(name,bytes(tint).hex(),gloss)
    M[name]["HHUC_metric_span"]=span
    mul=node("VectorMath",-820,210)
    mul.operation="SCALE"
    mul.inputs["Scale"].default_value=1/span
    link(node("TexCoord",-1030,220).outputs["UV"],mul.inputs[0])
    for key,data,level in [("D",(np.array(tint)+values[...,None])/255,560),("N",normal,-150),("R",rough,195)]:
        tex=node("TexImage",-600,level)
        tex.label="HHUC_"+key
        tex.image=metric_image("DN",tag,key,data)
        link(mul.outputs[0],tex.inputs[0])
        if key=="N":
            nm=node("NormalMap",-330,-140)
            link(tex.outputs[0],nm.inputs["Color"])
            link(nm.outputs[0],bs.inputs["Normal"])
        else:
            link(tex.outputs[0],bs.inputs["Roughness" if key=="R" else "Base Color"])


dn_surface(dn_grit,"rivergrey",1.2,(137,136,129),.315,2201)
dn_surface(dn_tile,"ivory",1.6,(210,202,179),.242,2202)
dn_surface(dn_top,"laminate",.91,(231,226,212),.301,2203)
for name9,c9,r9,m9 in [("河苑 · 棕色门帘","473332",.502,0),("河苑 · 超市蓝墙","316392",.57,0),
                       ("河苑 · 轮架黄漆","d4ad38",.39,.18),("海苑 · 门头包边","de8d39",.36,.27),
                       (dn_gold,"e7b637",.38,0),(dn_blue,"638fc3",.385,0),
                       (dn_green,"278657",.345,.14),(dn_red,"972447",.345,.01),
                       (dn_strip,"a5a399",.64,0),(dn_join,"687577",.416,.42),
                       ("食堂 · 桌贴蓝","3176a6",.54,0),("食堂 · 收餐筐","2255a1",.39,0),
                       ("食堂 · 回收桶","238157",.51,0),("食堂 · 排队贴","ac3940",.47,0)]:
    mat(name9,c9,r9,m9)


def dn_label(text,xf,width,height,material,depth=.004):
    global T
    old=T
    cu=bpy.data.curves.new("食堂字形","FONT")
    cu.font=next(f for f in bpy.data.fonts if f.name.startswith("SimHei"))
    cu.body=text
    cu.resolution_u=5
    cu.extrude=.01
    obj=bpy.data.objects.new(cu.name,cu)
    collection.objects.link(obj)
    bpy.context.view_layer.update()
    ob=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh=ob.to_mesh()
    pts=np.array([v.co[:] for v in mesh.vertices])
    pts-=np.mean([pts.min(0),pts.max(0)],axis=0)
    pts*=np.array([width,height,depth])/np.ptp(pts,axis=0)
    T=xf@Matrix.Rotation(pi/2,4,"X")
    build(pts,[tuple(f.vertices) for f in mesh.polygons],material)
    ob.to_mesh_clear()
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(cu)
    T=old
