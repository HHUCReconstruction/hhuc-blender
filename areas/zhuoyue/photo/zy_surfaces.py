"""Microfinish independent of the camera and the time of day."""
def zy_finish(name,tag,tint,roughness,metallic,span,seed):
    n=768
    rng=np.random.default_rng(seed)
    t=np.arange(n,dtype="f")/n
    def banded(a,k):
        q=t*k
        i=q.astype("i")
        w=q-i
        w=w*w*(3-2*w)
        return (1-w)*a[:,i]+w*a[:,(i+1)%k]
    def field(w,h):
        return banded(banded(rng.random((h,w),dtype="f")-.5,w).T,h).T
    grain=rng.normal(0,1,(n,n)).astype("f")
    cloud9=field(5,6)+.4*field(23,33)
    if tag in ("stone","grit","black"):
        chips=field(214,205)+field(356,371)*.44
        light=np.clip((chips-.185)*8,0,1)
        pit=np.clip((-chips-.22)*8,0,1)
        tone=cloud9*9+chips*17+light*24-pit*38+2.3*grain
        if tag=="black":
            tone*=.31
        high=.000048*grain+.00014*chips+.0001*cloud9
        rough=roughness+.045*pit-.04*light+.055*cloud9+.012*grain
    elif tag=="ceramic":
        # Eight 195 mm tiles by twenty-six 60 mm courses, narrow pale joints.
        u,v=np.meshgrid(t*8,t*26)
        distance=np.minimum(abs(u-np.rint(u))*.195,abs(v-np.rint(v))*.06)
        grout=1-np.clip((distance-.0005)/.0019,0,1)
        chips=rng.uniform(-3.,3.,(26,8))[v.astype(int),u.astype(int)]
        tone=chips+6*cloud9+.95*grain-14*grout
        high=-.00053*grout+.000021*grain
        rough=roughness+.07*grout+.035*cloud9+.009*grain
    elif tag=="brushed":
        # Vertical satin grain on the folded stainless panel. The long
        # reflection comes from the environment, never a painted gradient.
        hair=field(365,5)+.54*field(233,12)+.24*field(92,3)
        tone=4.6*hair+2.8*cloud9+.68*grain
        high=.000027*hair+.000003*grain+.000041*field(8,3)
        rough=roughness+.052*hair+.024*cloud9+.006*grain
    elif tag=="upholstery":
        # Fine two-directional grain with small drift in thread spacing.
        # The sample is 26 cm wide. Soft folds are carried by the profile.
        x,y=np.meshgrid(t,t)
        warp=np.sin(tau*(x*173+.26*field(14,16)+.08*field(55,45)))
        weft=np.sin(tau*(y*187+.20*field(16,23)+.06*field(62,58)))
        textile=(warp+weft)*.35+warp*weft*.55
        nap=field(99,107)+.47*field(47,69)
        tone=3.9*cloud9+5.2*textile+6.8*nap+2.5*grain
        high=.000055*textile+.000039*nap+.000009*grain
        rough=roughness+.048*nap+.027*textile+.012*grain+.03*cloud9
    else:
        strokes=field(13,340)
        tone=cloud9*4+strokes*3+.54*grain
        high=.000058*cloud9+.000015*strokes+.0000032*grain
        rough=roughness+.033*cloud9+.031*strokes+.006*grain
    def gradient(i):
        return (np.roll(high,1,i)-np.roll(high,-1,i))*n/(2*span)
    normal=np.stack([gradient(1),gradient(0),np.ones_like(tone)],-1)
    normal=.5+.5*normal/np.linalg.norm(normal,axis=2,keepdims=True)
    colour=np.array(tint)[None,None,:]+tone[:,:,None]
    bs=mat(name,bytes(tint).hex(),roughness,metallic)
    if tag=="brushed":
        bs.inputs["Anisotropic"].default_value=.32
    if tag=="upholstery":
        bs.inputs["Sheen Weight"].default_value=.105
        bs.inputs["Sheen Roughness"].default_value=.71
        bs.inputs["Specular IOR Level"].default_value=.31
    M[name]["HHUC_metric_span"]=span
    scale=node("VectorMath",-860,200)
    scale.operation="SCALE"
    scale.inputs["Scale"].default_value=1/span
    link(node("TexCoord",-1060,240).outputs["UV"],scale.inputs[0])
    for ch,data,y in [("D",colour/255,500),("N",normal,-102),("R",rough,190)]:
        tex=node("TexImage",-650,y)
        tex.label="HHUC_"+ch
        tex.image=metric_image("ZY",tag,ch,data)
        link(scale.outputs[0],tex.inputs[0])
        if ch=="N":
            nm=node("NormalMap",-330,-85)
            link(tex.outputs[0],nm.inputs["Color"])
            link(nm.outputs[0],bs.inputs["Normal"])
        else:
            link(tex.outputs[0],bs.inputs["Roughness" if ch=="R" else "Base Color"])


zy_finish(zy_ash,"silver",(180,190,191),.365,.32,1.94,95)
zy_finish(zy_floor,"stone",(184,172,146),.32,0,1.69,96)
zy_finish(zy_chip,"grit",(167,170,168),.273,0,1.24,97)
zy_finish(zy_black,"black",(54,53,53),.231,.02,1.27,98)
zy_finish(zy_cobalt,"upholstery",(12,102,171),.628,0,.26,99)
mat(zy_cap,"e1e4e4",.307,.15)
mat(zy_green,"62b69c",.301,.04)
mat("卓越实材 · 展板底蓝","1551a0",.523)
mat("卓越实材 · 印刷暖红","dd674e",.58)
mat("卓越实材 · 暗红铜","81513a",.405,.56)
mat("卓越实材 · 暖白墙裙","e3ddc9",.355)
mat("卓越实材 · 砂灰骨架","949497",.48,.22)
