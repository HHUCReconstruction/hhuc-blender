// The real-time path and the Blender path share a position, lens and local solar time.
function hallLighting(renderer, scene, camera, dirty) {
  const T=THREE, textures={}, materials={}, mobile=matchMedia('(pointer:coarse)').matches
  const loader=new T.TextureLoader()
  function texture(name) {
    if (!textures[name]) {
      const t=loader.load(HHUC_IMAGES[name],()=>{dirty(true)})
      t.wrapS=t.wrapT=T.RepeatWrapping
      t.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),8)
      if(name!=='leaves') t.colorSpace=T.SRGBColorSpace
      textures[name]=t
    }
    return textures[name]
  }
  // Radiance RGBE scan lines. Keep the original HDR sky for indirect light and glass.
  function radiance(encoded){
    const bytes=atob(encoded), header=bytes.slice(0,1024).match(/-Y (\d+) \+X (\d+)\r?\n/)
    if(!header) throw Error('天空纹理读取失败')
    const w=+header[2],h=+header[1], data=new Uint16Array(w*h*4), line=new Uint8Array(w*4)
    let ptr=header.index+header[0].length
    const next=()=>bytes.charCodeAt(ptr++)
    const lut=new Uint16Array(65536)
    for(let e=1;e<256;e++)for(let c=0;c<256;c++)
      lut[256*e+c]=T.DataUtils.toHalfFloat(Math.min(6,c*2**(e-136)))
    for(let y=0;y<h;y++){
      if(next()!=2||next()!=2||next()*256+next()!=w)throw Error('天空扫描行损坏')
      for(let ch=0;ch<4;ch++){
        let j=w*ch, end=j+w
        while(j<end){
          let count=next()
          if(!count||count>128+end-j)throw Error('天空文件不完整')
          if(count>128){let v=next();count-=128;line.fill(v,j,j+count);j+=count}
          else while(count-->0)line[j++]=next()
        }
      }
      for(let x=0;x<w;x++){
        let p=((h-1-y)*w+x)*4, ex=line[x+3*w]*256
        data[p]=lut[ex+line[x]];data[p+1]=lut[ex+line[x+w]];data[p+2]=lut[ex+line[x+2*w]];data[p+3]=15360
      }
    }
    const t=new T.DataTexture(data,w,h,T.RGBAFormat,T.HalfFloatType)
    t.mapping=T.EquirectangularReflectionMapping;t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true
    return t
  }
  const sky=radiance(HHUC_SKY);window.HHUC_SKY=''
  scene.environment=sky;scene.background=sky
  scene.fog=new T.FogExp2(0xb4c5cf,.00235)
  const bytes=atob(HHUC_ACCESS), volume=new Uint8Array(bytes.length)
  for(let i=0;i<bytes.length;i++)volume[i]=bytes.charCodeAt(i)
  const access=new T.Data3DTexture(volume,212,124,63)
  access.format=T.RedFormat;access.minFilter=access.magFilter=T.LinearFilter
  access.unpackAlignment=1;access.needsUpdate=true
  window.HHUC_ACCESS=''
  const sun=new T.DirectionalLight(0xfff5e5,3),fill=new T.HemisphereLight(0xe1edff,0xe7dcca,.68)
  scene.add(sun,sun.target,fill)
  sun.castShadow=true
  renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
  sun.shadow.radius=1.4
  renderer.shadowMap.autoUpdate=false
  const size=mobile?2048:Math.min(4096,renderer.capabilities.maxTextureSize)
  sun.shadow.mapSize.set(size,size)
  const c=sun.shadow.camera
  Object.assign(c,{left:-83,right:83,bottom:-73,top:73,near:8,far:320});c.updateProjectionMatrix()
  sun.shadow.bias=-.000025;sun.shadow.normalBias=.016
  sun.target.position.set(10,3,-97)
  // A tighter light frustum in the glass-roofed atrium resolves the steel sections.
  let inside=false, cloudiness=.15
  function frustum(){
    const v=camera.position
    const next=v.x>18&&v.x<49&&v.z<-85&&v.z>-113&&v.y<7.3
    if(next===inside)return
    inside=next
    sun.shadow.radius=(inside?3.5:1.15)+cloudiness*1.6
    const s=next?25:83
    c.left=c.bottom=-s;c.right=c.top=s;c.updateProjectionMatrix()
    sun.shadow.normalBias=inside?.006:.016
    const to=next?new T.Vector3(34,4,-99):new T.Vector3(10,3,-97)
    sun.position.add(to.clone().sub(sun.target.position));sun.target.position.copy(to)
    renderer.shadowMap.needsUpdate=true
  }
  function material(k){
    if(materials[k])return materials[k]
    const alpha={glass:.125,tint:.43,skylight:.18}[k], leaves=k==='leaves'
    const finish={metal:[.48,.39],bronze:[.78,.245],stone:[.07,.36],tile:[.02,.57],oak:[.03,.42],
      darkglass:[.35,.23],tint:[.31,.14],glass:[.38,.11],skylight:[.46,.17]}[k]||[0,.81]
    let opts={side:T.DoubleSide,vertexColors:true,flatShading:!leaves,metalness:finish[0],roughness:finish[1],
      envMapIntensity:alpha||k==='bronze'||k==='metal'?1.05:.32}
    if(alpha) Object.assign(opts,{transparent:true,opacity:alpha,depthWrite:false,forceSinglePass:true})
    if(leaves)Object.assign(opts,{alphaMap:texture('leaves'),alphaTest:.33,flatShading:false})
    if(k.startsWith('print'))opts.map=texture(k.slice(5))
    if(k==='lamp'){opts.emissive=0xfff0d5;opts.emissiveIntensity=.54}
    const m=new T.MeshStandardMaterial(opts)
    const image={road:'asphalt',bark:'bark',grass:'grass',stone:'concrete'}[k]
    const fine={tile:[.075,.151,.003],paving:[.146,.146,.0035],stone:[.812,.812,.002]}[k]
    m.customProgramCacheKey=()=>k.startsWith('print')?'print':k
    m.onBeforeCompile=shader=>{
      shader.uniforms.skyVolume={value:access}
      if(image) shader.uniforms.surfaceMap={value:texture(image)}
      shader.vertexShader='varying vec3 vPlace;\n'+shader.vertexShader.replace('#include <project_vertex>',`
        vec4 ep=vec4(transformed,1.);
        #ifdef USE_INSTANCING
          ep=instanceMatrix*ep;
        #endif
        vPlace=(modelMatrix*ep).xyz;
        #include <project_vertex>`)
      const detail=[
        'vec3 wp = vPlace;',
        'vec3 dn=abs(normalize(cross(dFdx(wp),dFdy(wp))));',
        'vec2 st=dn.y>.72?wp.xz:vec2(dn.x>dn.z?wp.z:wp.x,wp.y);'
      ]
      if(k==='road'||k==='grass'){
        detail.push('vec2 roadUV=wp.xz/'+(k==='road'?'3.7':'4.8')+';',
          'roadUV=mat2(.854,.519,-.519,.854)*roadUV+.045*sin(wp.xz*2.)+.024*cos(wp.zx*1.23);',
          'vec3 a1=texture2D(surfaceMap,roadUV).rgb;',
          'vec2 aUV=mat2(.74,.95,-.95,.74)*roadUV+.37;',
          'vec3 a2=texture2D(surfaceMap,vec2(aUV.x,.19+.60*abs(fract(aUV.y*.83)*2.-1.))).rgb;',
          'diffuseColor.rgb*=mix(a1,a2,.72+.26*sin(wp.x*.57)*cos(wp.z*.69))*'+(k==='road'?'vec3(.85,.94,1.02);':'3.8;'))
      }
      if(k==='bark')detail.push('diffuseColor.rgb*=texture2D(surfaceMap,st*.47).rgb*6.;',
        'diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.52,.50,.455),.82*(1.-smoothstep(1.12,1.16,wp.y)));')
      if(k==='stone')detail.push('diffuseColor.rgb*=vec3(.75)+.65*texture2D(surfaceMap,st/3.).rgb;')
      if(k==='oak')detail.push('diffuseColor.rgb*=.94+.055*sin(st.y*310.+2.*sin(st.x*4.+st.y*6.));')
      if(fine){
        detail.push('vec2 gap=vec2('+fine.slice(0,2).join(',')+');',
          'vec2 mm=abs(fract(st/gap+.5)-.5)*gap; vec2 blur=max(fwidth(st),vec2(.0004));',
          'float seam=min(smoothstep(-blur.x,blur.x,mm.x-'+fine[2]+'),smoothstep(-blur.y,blur.y,mm.y-'+fine[2]+'));',
          'diffuseColor.rgb*=1.-.31*(1.-seam)*(1.-smoothstep(.02,.09,max(blur.x,blur.y)));',
          'diffuseColor.rgb*=.958+.046*hash2(floor(st/gap))+.028*sin(st.x*3.1+sin(st.y*2.9))*sin(st.y*2.1);')
      }
      if(k==='tile'||k==='solid')detail.push('diffuseColor.rgb*=.9+.10*smoothstep(0.,1.24,wp.y)+.022*sin(st.x*1.7+cos(.44*st.y))*cos(1.8*st.y);')
      if(leaves)detail.push('diffuseColor.rgb*=.85+.21*sin(wp.x*7.+wp.z*1.5)+.06*cos(wp.y*41.);')
      shader.fragmentShader='varying vec3 vPlace;\nuniform highp sampler3D skyVolume;\n'+(image?'uniform sampler2D surfaceMap;\n':'')+
        'float hash2(vec2 p) {vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}\n'+
        shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n'+detail.join('\n'))
        .replace('#include <aomap_fragment>',`
          #include <aomap_fragment>
          vec3 q = vPlace + .32 * inverseTransformDirection(normal, viewMatrix);
          vec3 unitPos = (vec3(q.x,-q.z,q.y)-vec3(-41.,68.,0.))/vec3(106.,62.,31.5);
          float access = texture(skyVolume,clamp(unitPos,0.,1.)).r;
          vec3 nearLimit = min(unitPos,1.-unitPos);
          float influence = smoothstep(0.,.045,min(nearLimit.x,nearLimit.y))*smoothstep(-.015,0.,nearLimit.z);
          float bounce = mix(1.,.24+.83*access,influence);
          reflectedLight.indirectDiffuse*=bounce;
          reflectedLight.indirectSpecular*=mix(bounce,1.,.19);
        `)
    }
    return materials[k]=m
  }
  // Screen-space contact shadows from the actual depth buffer. The kernel is
  // expressed in metres to keep the AO radius consistent while walking.
  const target=new T.WebGLRenderTarget(2,2,{type:renderer.extensions.has('EXT_color_buffer_float')?T.HalfFloatType:T.UnsignedByteType,
    depthTexture:new T.DepthTexture(2,2,T.UnsignedIntType),samples:mobile?0:4})
  const after=new T.Scene(),flat=new T.OrthographicCamera(-1,1,1,-1,0,1)
  const u={frame:{value:target.texture},dep:{value:target.depthTexture},pixel:{value:new T.Vector2()},proj:{value:new T.Vector2()},
    nearFar:{value:new T.Vector2(camera.near,camera.far)},gain:{value:1.0},useAO:{value:1}}
  const effect=new T.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,vertexShader:`varying vec2 tex;
  void main(){tex=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`
  uniform sampler2D frame,dep;uniform vec2 pixel,proj,nearFar;uniform float gain,useAO; varying vec2 tex;
  vec3 viewAt(vec2 at){
    float z=textureLod(dep,at,0.).x;
    float d=nearFar.x*nearFar.y/(nearFar.y-z*(nearFar.y-nearFar.x));
    return vec3((at*2.-1.)*proj,-1.)*d;
  }
  float contact(){
    vec3 p=viewAt(tex);
    if(p.z < -110.||useAO<.5)return 1.;
    vec3 a=viewAt(tex+vec2(pixel.x,0.))-p,b=p-viewAt(tex-vec2(pixel.x,0.));
    vec3 c=viewAt(tex+vec2(0.,pixel.y))-p,d=p-viewAt(tex-vec2(0.,pixel.y));
    vec3 n=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(d.z)?c:d));
    float phase=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))*6.283;
    float occ=0.;
    vec2 dir=vec2(cos(phase),sin(phase));
    float range=clamp(.19/(-p.z*proj.y*pixel.y),3.,74.);
    for(int i=0;i<16;i++){
      float r=(float(i)+.7)/16.;
      dir=mat2(-.73737,.67549,-.67549,-.73737)*dir;
      vec3 v=viewAt(tex+dir*pixel*(1.7+range*r*r))-p;
      float dist=length(v);
      occ+=max(dot(n,v)/max(.00005,dist)-.105,0.)*(1.-smoothstep(.06,.65,dist));
    }
    return clamp(1.-occ*.16,.38,1.);
  }
  void main(){
    vec3 col=texture2D(frame,tex).rgb;
    vec3 avg=(texture2D(frame,tex+pixel*.43).rgb+texture2D(frame,tex-pixel*.43).rgb)*.5;
    col=mix(col,avg,.29)*contact()*gain;
    if(texture2D(dep,tex).r>.999996)col=mix(col*vec3(1.55,1.32,1.04),vec3(.20,.32,.46),.29);
    col=clamp((col*(2.15*col+.05))/(col*(2.21*col+.69)+.18),0.,1.);
    gl_FragColor=vec4(col,1.);
    #include <colorspace_fragment>
  }`})
  after.add(new T.Mesh(new T.PlaneGeometry(2,2),effect))
  function update(hour,clouds,exposure){
    cloudiness=clouds;sun.shadow.radius=(inside?3.5:1.15)+clouds*1.6
    const ha=(hour-12)*Math.PI/12
    const alt=Math.asin(.5272*Math.sin(.4091)+.8497*Math.cos(.4091)*Math.cos(ha))
    const az=Math.atan2(-Math.sin(ha),.5272*Math.cos(ha)-.8497*Math.tan(.4091))
    sun.position.set(Math.sin(az)*Math.cos(alt),Math.sin(alt),Math.cos(az)*Math.cos(alt)).multiplyScalar(148).add(sun.target.position)
    sun.intensity=3.85*Math.pow(Math.max(.02,Math.sin(alt)),.38)*(1-.95*clouds**1.42)
    fill.intensity=.79+1.14*clouds
    scene.backgroundIntensity=.63+.16*clouds
    scene.backgroundBlurriness=clouds*clouds*.22
    u.gain.value=.85*2**exposure
    renderer.shadowMap.needsUpdate=true
  }
  function draw(w,h,moving){
    frustum()
    if(target.width!==w||target.height!==h){target.setSize(w,h);u.pixel.value.set(1/w,1/h)}
    u.proj.value.set(1/camera.projectionMatrix.elements[0],1/camera.projectionMatrix.elements[5])
    u.useAO.value=moving&&mobile?0:1
    renderer.setRenderTarget(target);renderer.render(scene,camera)
    renderer.setRenderTarget(null);renderer.render(after,flat)
  }
  return {material,update,draw}
}
