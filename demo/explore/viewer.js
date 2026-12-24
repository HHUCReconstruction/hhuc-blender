'use strict'
const $=id=>document.getElementById(id), T=THREE, V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z)
const toWorld=([x,y,z])=>V(x,z,-y), fromWorld=v=>[v.x,-v.z,v.y]
const icons={
  pin:'M19 10c0 5-7 12-7 12S5 15 5 10a7 7 0 1 1 14 0ZM14.5 10a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0',
  walk:'M14 5a1.6 1.6 0 1 1 0-3.2A1.6 1.6 0 0 1 14 5ZM6 13l1-4 5-2 4 5 4 1M12 7l-2 8 5 2 2 5M10 15l-2 4-4 3',
  fly:'M3 11 21 3l-8 18-2.5-7.5L3 11Zm8 2 10-10',camera:'M3 7h4l2-3h6l2 3h4v13H3z M16 13a4 4 0 1 1-8 0 4 4 0 0 1 8 0',
  sun:'M16.5 12a4.5 4.5 0 1 1-9 0 4.5 4.5 0 0 1 9 0 M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5',
  tree:'M12 2 5 11h3l-5 7h18l-5-7h3L12 2Zm0 16v4',
  ruler:'M2 15 15 2l7 7L9 22 2 15ZM6 11l3 3m1-7 3 3m1-7 3 3',
  home:'M2 11 12 3l10 8m-17-2v12h5v-7h4v7h5V9',
  expand:'M9 3H3v6m12-6h6v6M3 15v6h6m6 0h6v-6',
  help:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0 M9 9a3 3 0 1 1 4 2.8c-1 .5-1 1-1 2.2m0 3h.1',
  download:'M12 2v14m-5-5 5 5 5-5M4 16v5h16v-5'
}
function svg(name){return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+icons[name]+'"/></svg>'}
document.querySelectorAll('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',svg(el.dataset.icon)))
const places=[
 ['正门全景',[58,61,5.4],[38,91,8.9],57,.05],['门前台阶',[49.5,76,1.72],[41,91,4],61,.15],
 ['中庭一层',[30.27,103.36,2.36],[38.22,94.54,3.42],65,1.1],['二层回廊',[40.94,101.73,5.22],[29.40,98.26,3.79],65,.82],
 ['楼梯入口',[32.43,101.09,2.36],[26.22,98.66,2.69],63,.96],['西阅览室',[5.78,92.39,2.30],[-14.92,92.64,2.32],53,.8],
 ['东阅览室',[45.98,103.43,2.32],[51.53,108.93,1.87],62,.86],['东侧展廊',[62.45,99.36,1.78],[55.4,105.35,1.92],55,.33],
 ['信箱与窄窗',[60.5,93.25,2.4],[55.56,98.43,2.6],57,.24],['西门树岛',[-44.91,77.25,2.4],[-31.32,96.55,5.0],62,.41],
 ['后院连廊',[-53,137,30],[4,106,15.4],48,.14],['北面退廊',[13.6,146.7,27.5],[24.65,116.5,12.8],49,.3],
 ['采光顶',[49,85,32],[33,98,6.54],51,.05],['基站塔',[41,78,34.6],[17.98,110.19,37.14],43,.05],
 ['全馆俯视',[19,78,82],[12,98,5],66,.03],['东侧校道',[61,93.5,1.74],[64,155,3.88],54,.18]
]
let renderer,cam,scene,light,world,stage,token,loaded=false,visibleTrees=true,free=true
let updated=true, yaw=0,pitch=0,lastTick=0,flyPad=0,joy=[0,0],timer,drag=null,clock=0
const keys=new Set(),meshes=[],walkables=[],ray=new T.Raycaster(),measures=new T.Group(),points=[]
let measuring=false, pending=false, lastResult, compare=false, tick=0
function tell(t,ms=4000){clearTimeout(timer);$('status').textContent=t;$('status').hidden=!t;if(ms)timer=setTimeout(()=>$('status').hidden=true,ms)}
function dirty(shadow=false){updated=true;if(shadow&&renderer)renderer.shadowMap.needsUpdate=true}
function busy(t){$('progress').textContent=t}
function loadScript(path){return new Promise((ok,fail)=>{const s=document.createElement('script');s.src=path;s.onload=ok;s.onerror=()=>fail(Error('缺少资源 '+path));document.body.append(s)})}
function closePops(except){
  document.querySelectorAll('.pop').forEach(n=>{if(n.id!==except)n.hidden=true})
  for(const id of ['sun','places','help'])$(id).classList.remove('active')
}
function pop(id,button){const el=$(id);closePops(id);el.hidden=!el.hidden;$(button).classList.toggle('active',!el.hidden)}
function modes(fly){
  free=fly
  for(const id of ['walk','fly']){$(id).classList.toggle('active',(id==='fly')===free);$(id).setAttribute('aria-pressed',(id==='fly')===free)}
  if(!free)ground(true)
  dirty()
}
function turn(vec){
  pitch=Math.asin(T.MathUtils.clamp(vec.y,-1,1))
  yaw=Math.atan2(-vec.x,-vec.z)
  look()
}
function look(){
  pitch=T.MathUtils.clamp(pitch,-1.55,1.55)
  cam.rotation.set(pitch,yaw,0,'YXZ')
  cam.updateMatrixWorld()
  dirty()
}
function settings(){
  const time=+$('time').value,cloud=+$('clouds').value,ex=+$('exp').value
  $('timeO').textContent=Math.floor(time)+':'+String(Math.round(time%1*60)).padStart(2,'0')
  $('cloudsO').textContent=Math.round(cloud*100)+' %'
  $('expO').textContent=(ex>0?'+':'')+ex.toFixed(2)+' EV'
  cam.fov=+$('fov').value;$('fovO').textContent=cam.fov+'°'
  cam.updateProjectionMatrix();light.update(time,cloud,ex);dirty()
}
function warp(i){
  leaveCompare();stopMeasure();closePops()
  const [title,src,dst,fov,ev]=places[i]
  cam.position.copy(toWorld(src));turn(toWorld(dst).sub(cam.position).normalize())
  $('fov').value=fov;$('exp').value=ev;settings()
  modes(src[2]>2.7);$('mapname').textContent=title
  if(loaded)tell(title+' · 可自由移动',1700)
}
function controls(){
  places.forEach(([label],i)=>{
    const btn=document.createElement('button');btn.innerHTML='<span>'+String(i+1).padStart(2,'0')+'</span>'+label
    btn.onclick=()=>warp(i);$('where').appendChild(btn)
  })
  $('places').onclick=()=>pop('locations','places');$('sun').onclick=()=>pop('lighting','sun')
  $('help').onclick=()=>pop('manual','help');$('walk').onclick=()=>{leaveCompare();modes(false)}
  $('fly').onclick=()=>{leaveCompare();modes(true)}
  $('reset').onclick=()=>{if(!visibleTrees)toggleTrees();$('time').value=10.7;$('clouds').value=.15;warp(0)}
  $('mapname').onclick=()=>$('map').classList.toggle('closed')
  $('less').onclick=()=>$('tips').hidden=true
  $('trees').onclick=toggleTrees;$('measure').onclick=toggleMeasure
  $('full').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()
  $('defaults').onclick=()=>{leaveCompare();for(const id of ['time','clouds','exp','fov'])$(id).value=$(id).defaultValue;settings()}
  for(const id of ['time','exp','fov','clouds'])$(id).oninput=()=>{leaveCompare();settings()}
  $('render').onclick=renderStill;$('result').onclick=showResult
  $('save').onclick=()=>{if(!lastResult)return;const a=document.createElement('a');a.href=lastResult.src;a.download='图书馆-'+lastResult.key.slice(0,6)+'.jpg';a.click()}
  $('split').oninput=()=>$('compare').style.setProperty('--p',$('split').value+'%')
  $('plan').onpointerdown=e=>{
    const box=$('plan').getBoundingClientRect()
    leaveCompare();stopMeasure()
    cam.position.x=-62+(e.clientX-box.left)/box.width*145
    cam.position.z=-144+(e.clientY-box.top)/box.height*89.5
    if(!free)ground(true)
    dirty()
  }
  const pt=matchMedia('(pointer:coarse)').matches||navigator.maxTouchPoints>0
  if(pt){
    $('pad').hidden=$('vertical').hidden=false
    const pad=$('pad')
    const set=e=>{const a=pad.getBoundingClientRect();let x=(e.clientX-a.left-a.width/2)/40,y=(e.clientY-a.top-a.height/2)/40
      const f=Math.max(1,Math.hypot(x,y));joy=[x/f,-y/f];pad.firstChild.style.transform='translate('+joy[0]*34+'px,'+(-joy[1]*34)+'px)'}
    pad.onpointerdown=e=>{pad.setPointerCapture(e.pointerId);set(e)}
    pad.onpointermove=e=>{if(pad.hasPointerCapture(e.pointerId))set(e)}
    pad.onlostpointercapture=()=>{joy=[0,0];pad.firstChild.style.transform=''}
    for(const id of ['up','dn']){$(id).onpointerdown=e=>{$(id).setPointerCapture(e.pointerId);flyPad=id==='up'?1:-1};$(id).onlostpointercapture=()=>flyPad=0}
  }
}
function toggleTrees(){
  leaveCompare();visibleTrees=!visibleTrees
  for(const obj of meshes)if(obj.userData.kind==='plant')obj.visible=visibleTrees
  $('trees').classList.toggle('active',!visibleTrees)
  $('trees').setAttribute('aria-pressed',visibleTrees)
  tell(visibleTrees?'已显示植被':'已隐藏树木和灌木',1700);dirty(true)
}
function ground(snap){
  const p=cam.position
  ray.set(V(p.x,snap?p.y+.1:p.y-1.19,p.z),V(0,-1,0))
  ray.far=120
  const hits=ray.intersectObjects(walkables,false)
  const hit=hits.find(h=>Math.abs(h.face.normal.z)>.30&&h.point.y>=-.35)
  p.y=(hit?.point.y??.063)+1.62
}
function limit(){
  const p=cam.position
  p.x=T.MathUtils.clamp(p.x,-64,85);p.z=T.MathUtils.clamp(p.z,-149,-45);p.y=T.MathUtils.clamp(p.y,.24,95)
  if(!free)ground(false)
  dirty()
}
function pick(e){
  ray.far=240;ray.setFromCamera({x:e.clientX/innerWidth*2-1,y:1-e.clientY/innerHeight*2},cam)
  return ray.intersectObjects(meshes.filter(m=>m.visible&&m.userData.key!=='leaves'&&m.userData.key!=='glass'),false)[0]
}
function stopMeasure(){
  measuring=false;points.length=0;$('measure').classList.remove('active');document.body.classList.remove('ruler')
  for(const obj of [...measures.children]){obj.geometry.dispose();obj.material.dispose();measures.remove(obj)}
  if(stage)dirty()
}
function toggleMeasure(){
  leaveCompare();if(measuring){stopMeasure();tell('测距已结束',1200);return}
  measuring=true;document.body.classList.add('ruler');$('measure').classList.add('active');tell('依次单击模型上的两点测距 · Esc 退出',0)
}
function inspect(e){
  const hit=pick(e)
  if(!hit){tell('未选中构件，请点击模型表面');return}
  if(!measuring){
    const name=hit.object.userData.names[hit.instanceId??0]
    tell(name+'　·　标高 '+hit.point.y.toFixed(2)+' m');return
  }
  if(points.length===2){stopMeasure();toggleMeasure()}
  const p=hit.point,ball=new T.Mesh(new T.SphereGeometry(Math.max(.018,hit.distance*.0045),12,8),
     new T.MeshBasicMaterial({color:0xffbe62,depthTest:false}))
  ball.renderOrder=999;ball.position.copy(p);measures.add(ball);points.push(p)
  if(points.length===1)tell('已选起点 · 请单击终点',0)
  else{
    let line=new T.Line(new T.BufferGeometry().setFromPoints(points),new T.LineBasicMaterial({color:0xffd184,depthTest:false}))
    line.renderOrder=999;measures.add(line)
    tell('直线距离 '+p.distanceTo(points[0]).toFixed(3)+' m　·　高差 '+Math.abs(p.y-points[0].y).toFixed(3)+' m　·　Esc 退出',0)
  }
  dirty()
}
function input(){
  stage.oncontextmenu=e=>e.preventDefault()
  stage.onpointerdown=e=>{closePops();stage.setPointerCapture(e.pointerId);drag={id:e.pointerId,x:e.clientX,y:e.clientY,b:e.button,d:0}}
  stage.onpointermove=e=>{
    if(!drag||drag.id!==e.pointerId)return
    const dx=e.clientX-drag.x,dy=e.clientY-drag.y
    drag.x=e.clientX;drag.y=e.clientY;drag.d+=Math.abs(dx)+Math.abs(dy)
    if(drag.d<3)return
    leaveCompare()
    if(drag.b===0){yaw-=dx*.0033;pitch-=dy*.0033;look()}
    else{cam.translateX(-dx*.014);if(free)cam.translateY(dy*.014);else cam.position.add(V(Math.sin(yaw),0,Math.cos(yaw)).multiplyScalar(-dy*.014));limit()}
  }
  stage.onpointerup=e=>{if(drag?.d<4&&drag.b===0&&!compare)inspect(e);drag=null;dirty()}
  stage.onpointercancel=()=>drag=null
  stage.ondblclick=e=>{
    if(measuring)return
    const hit=pick(e);if(!hit)return
    leaveCompare()
    const back=cam.position.clone().sub(hit.point).normalize()
    cam.position.copy(hit.point).addScaledVector(back,Math.min(hit.distance*.72,2.8))
    turn(back.negate());limit();tell('已靠近所选位置',1100)
  }
  stage.addEventListener('wheel',e=>{
    e.preventDefault();leaveCompare()
    let dir=cam.getWorldDirection(V());if(!free){dir.y=0;dir.normalize()}
    cam.position.addScaledVector(dir,-Math.sign(e.deltaY)*Math.min(3,Math.abs(e.deltaY)*.014)*(e.shiftKey?3:1));limit()
  },{passive:false})
  window.addEventListener('keydown',e=>{
    if(e.altKey||e.metaKey)return
    if(e.target.tagName==='INPUT'&&['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.code))return
    if(['Space','Tab','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.code))e.preventDefault()
    keys.add(e.code)
    if(e.repeat)return
    if(e.code==='Escape'){document.body.classList.remove('clean');closePops();stopMeasure();leaveCompare();tell('')}
    if(e.code==='Tab')document.body.classList.toggle('clean')
    if(e.code==='Space'){leaveCompare();modes(!free)}
    const id={KeyR:'reset',KeyT:'trees',KeyH:'help',KeyM:'measure',KeyF:'full'}[e.code]
    if(id)$(id).click()
  })
  window.addEventListener('keyup',e=>keys.delete(e.code))
  window.addEventListener('blur',()=>{keys.clear();drag=null;flyPad=0;joy=[0,0]})
}
function motion(dt){
  const key=(...names)=>names.some(n=>keys.has(n))?1:0
  const a=key('KeyW','ArrowUp')-key('KeyS','ArrowDown')+joy[1],b=key('KeyD','ArrowRight')-key('KeyA','ArrowLeft')+joy[0]
  const h=key('KeyE')-key('KeyQ')+flyPad
  if(!a&&!b&&!h)return false
  leaveCompare();if(h&&!free)modes(true)
  let dir=cam.getWorldDirection(V())
  if(!free){dir.y=0;dir.normalize()}
  const move=dir.multiplyScalar(a).addScaledVector(V(Math.cos(yaw),0,-Math.sin(yaw)),b)
  move.y+=h
  const speed=(free?5:2.65)*(key('ShiftLeft','ShiftRight')?3.8:key('ControlLeft','ControlRight')?.29:1)
  cam.position.addScaledVector(move.clampLength(0,1),dt*speed)
  limit();return true
}
// Project the actual upper faces into a cached overhead plan. Only the camera marker moves.
let planBase
function groundPlan(){
  const layer=document.createElement('canvas')
  layer.width=480;layer.height=296
  const ctx=layer.getContext('2d'), points=[],a=V(),b=V(),c=V()
  ctx.scale(480/145,296/89.5);ctx.translate(62,144)
  for(const mesh of meshes){
    const k=mesh.userData.key,kind=mesh.userData.kind
    if(mesh.isInstancedMesh||kind==='furniture'||kind==='letters'||kind==='plant')continue
    if(!['road','paving','stone','tile','solid','grass','skylight'].includes(k))continue
    const ix=mesh.geometry.index.array,pos=mesh.geometry.attributes.position
    for(let i=0;i<ix.length;i+=3){
      a.fromBufferAttribute(pos,ix[i]).applyMatrix4(mesh.matrixWorld)
      b.fromBufferAttribute(pos,ix[i+1]).applyMatrix4(mesh.matrixWorld)
      c.fromBufferAttribute(pos,ix[i+2]).applyMatrix4(mesh.matrixWorld)
      const area=Math.abs((b.x-a.x)*(c.z-a.z)-(c.x-a.x)*(b.z-a.z))
      if(area<.4||Math.max(a.y,b.y,c.y)-Math.min(a.y,b.y,c.y)>1.2)continue
      let h=(a.y+b.y+c.y)/3
      let col=k==='grass'?'#415a4b':k==='road'?'#566569':k==='skylight'?'#6b969d':
        h>1.2&&kind==='building'?(h>20?'#e1e1ce':h>11?'#bed0c7':'#a6bcb4'):
        kind==='building'?'#859292':h>.8?'#778784':'#36484a'
      points.push([h,col,a.x,a.z,b.x,b.z,c.x,c.z])
    }
  }
  for(const [,color,x,z,u,w,s,t] of points.sort((a,b)=>a[0]-b[0])){
    ctx.fillStyle=ctx.strokeStyle=color;ctx.lineWidth=.22;ctx.beginPath();ctx.moveTo(x,z);ctx.lineTo(u,w);ctx.lineTo(s,t);ctx.closePath();ctx.fill();ctx.stroke()
  }
  return layer
}
function mapDraw(){
  const layer=$('plan'),ctx=layer.getContext('2d'),p=cam.position
  ctx.setTransform(1,0,0,1,0,0);ctx.clearRect(0,0,480,296)
  ctx.scale(480/145,296/89.5);ctx.translate(62,144)
  function path(color,points,fill=false,width=1){
    ctx.beginPath();points.forEach(([x,y],i)=>ctx[i?'lineTo':'moveTo'](x,-y))
    if(fill){ctx.closePath();ctx.fillStyle=color;ctx.fill()}else{ctx.strokeStyle=color;ctx.lineWidth=width;ctx.stroke()}
  }
  if(!planBase)planBase=groundPlan()
  ctx.drawImage(planBase,-62,-144,145,89.5)
  path('#ceaf80',[[55.7,98],[55.7,123]],false,1.5)
  ctx.font='bold 5px sans-serif';ctx.shadowColor='#111';ctx.shadowBlur=4;ctx.fillStyle='#edf0e7'
  ctx.fillText('球场',-58,-101);ctx.fillText('若水广场',26,-58);ctx.fillText('N',73,-136)
  ctx.shadowBlur=0;ctx.save();ctx.translate(p.x,p.z);ctx.rotate(-yaw)
  ctx.fillStyle='#ffc77633';ctx.beginPath();ctx.moveTo(0,0);ctx.arc(0,0,13,-2.12,-1.02);ctx.fill()
  ctx.beginPath();ctx.moveTo(0,-5);ctx.lineTo(3,3);ctx.lineTo(0,2);ctx.lineTo(-3,3);ctx.closePath()
  ctx.strokeStyle='#533c20';ctx.lineWidth=.65;ctx.stroke();ctx.fillStyle='#ffd194';ctx.fill();ctx.restore()
  $('height').textContent=p.y.toFixed(1)+' m'
  $('mapname').textContent=p.y>18?'图书馆上空':p.x>54&&p.z<-92?'东侧校道':p.x< -19?'球场侧门':p.z< -114?'北侧后院':p.z> -85?'若水广场':p.x<21?'西翼阅览楼':p.x>43?'东翼阅览室':'门厅与中庭'
}
function snapshot(){
  return {eye:fromWorld(cam.position),direction:fromWorld(cam.getWorldDirection(V())),aspect:cam.aspect,
    fov:cam.fov,time:+$('time').value,clouds:+$('clouds').value,exposure:+$('exp').value,trees:visibleTrees,warm:0}
}
function leaveCompare(){
  if(!compare)return
  compare=false;$('compare').hidden=true;$('result').hidden=false;$('result').textContent='查看出图'
  $('save').hidden=true;$('render').hidden=false;dirty()
}
function showResult(){
  if(compare){leaveCompare();return}
  if(!lastResult)return
  closePops();stopMeasure()
  const v=lastResult.pose
  if(v.trees!==visibleTrees)toggleTrees()
  cam.position.copy(toWorld(v.eye));turn(toWorld(v.direction))
  $('time').value=v.time;$('clouds').value=v.clouds;$('exp').value=v.exposure;$('fov').value=v.fov
  settings();modes(true);compare=true
  $('result').hidden=false;$('result').textContent='返回漫游';$('save').hidden=false;$('render').hidden=true
  $('photo').src=lastResult.src;$('compare').hidden=false;$('split').value=50;$('split').oninput()
  resize()
  tell('左侧为 Blender 精细渲染，拖动中间的圆点对比',4300)
}
async function renderStill(){
  if(pending)return
  if(!token){
    if(location.protocol==='file:'){
      const v=snapshot()
      window.open('http://127.0.0.1:18763/#pose='+encodeURIComponent(JSON.stringify(v)),'_blank','noopener')
      tell('精细出图需要本机服务。若没打开，请双击工程里的「启动图书馆漫游.cmd」。',8000)
    }else tell('本机渲染服务未连接，请重新启动图书馆漫游。')
    return
  }
  leaveCompare();closePops();stopMeasure()
  const v=snapshot(),btn=$('render'),start=performance.now()
  pending=true;btn.disabled=true;btn.textContent='提交中…';$('result').hidden=true
  try{
    const headers={'X-Viewer':token,'Content-Type':'application/json'}
    const ask=await fetch('/render',{method:'POST',headers,body:JSON.stringify(v)})
    if(!ask.ok)throw Error(ask.status===409?'另一张图正在渲染，请稍后再试':'无法提交当前视角，请检查本机服务')
    const {key}=await ask.json()
    tell('已经记下这个视角，渲染期间可以继续漫游。',4800)
    for(;;){
      await new Promise(r=>setTimeout(r,1500))
      const status=await fetch('/job/'+key,{headers})
      if(!status.ok)throw Error('本机服务已重启，请重新出图。')
      const {state}=await status.json()
      if(state==='error')throw Error('精细渲染未完成，可在 build/library-stills 中查看本次记录。')
      if(state==='ready')break
      btn.textContent=(state==='loading'?'载入模型 ':'渲染中 ')+Math.round((performance.now()-start)/1000)+' 秒'
    }
    const img=new Image();img.src='/still/'+key;await img.decode()
    lastResult={pose:v,src:img.src,key}
    $('result').hidden=false;$('result').textContent='查看出图'
    if(JSON.stringify(v)===JSON.stringify(snapshot())&&!drag&&!measuring)showResult()
    else tell('精细图已就绪 · 点击右上角“查看出图”回到原位对比。',8500)
  }catch(err){tell(err.message,8000);if(lastResult)$('result').hidden=false}
  finally{pending=false;btn.disabled=false;btn.innerHTML=svg('camera')+'精细渲染'}
}
function resize(){
  let w=innerWidth,h=innerHeight
  if(compare){
    const a=lastResult.pose.aspect
    if(w/h>a)w=Math.round(h*a);else h=Math.round(w/a)
  }
  for(const el of [$('stage'),$('compare')])Object.assign(el.style,{width:w+'px',height:h+'px',left:((innerWidth-w)/2)+'px',top:((innerHeight-h)/2)+'px'})
  cam.aspect=w/h;cam.updateProjectionMatrix()
  const ratio=Math.min(devicePixelRatio,1.55,2300/w,1450/h)
  renderer.setPixelRatio(ratio);renderer.setSize(w,h,false)
  dirty()
}
async function unpack(){
  const packed=atob(HHUC_DATA);window.HHUC_DATA=''
  const raw=new Uint8Array(packed.length)
  for(let j=0;j<packed.length;j++)raw[j]=packed.charCodeAt(j)
  const buf=await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
  const linear=Array.from({length:256},(_,i)=>Math.round(255*(i<11?i/3294.6:((i/255+.055)/1.055)**2.4)))
  for(const group of HHUC_MODEL.objects){
    if(/雪松|高柏|造型树|shrub\./.test(group.items[0][0]))group.kind='plant'
    const instances=group.items.map(([name,m])=>[name,new T.Matrix4().set(...m)])
    for(const [key,vo,n,io,k,co,uv] of group.parts){
      const geometry=new T.BufferGeometry(),colors=new Uint8Array(buf,co,n*3)
      for(let i=0;i<colors.length;i++)colors[i]=linear[colors[i]]
      geometry.setAttribute('position',new T.BufferAttribute(new Float32Array(buf,vo,n*3),3))
      geometry.setAttribute('color',new T.BufferAttribute(colors,3,true))
      geometry.setIndex(new T.BufferAttribute(new Uint32Array(buf,io,k),1))
      if(uv>=0)geometry.setAttribute('uv',new T.BufferAttribute(new Float32Array(buf,uv,n*2),2))
      geometry.computeVertexNormals();geometry.computeBoundingSphere()
      // Spatial batches cull off-screen furniture and trees without changing their transforms.
      const cells=new Map()
      for(const item of instances){
        const p=item[1].elements,z=group.kind==='furniture'?3.4:90
        const cell=instances.length<5?'all':[Math.floor(p[12]/19),Math.floor(p[13]/20),Math.floor(p[14]/z)].join(',')
        if(!cells.has(cell))cells.set(cell,[])
        cells.get(cell).push(item)
      }
      const m=light.material(key)
      for(const list of cells.values()){
        const obj=list.length===1?new T.Mesh(geometry,m):new T.InstancedMesh(geometry,m,list.length)
        if(obj.isInstancedMesh){
          list.forEach(([,matrix],idx)=>obj.setMatrixAt(idx,matrix));obj.instanceMatrix.needsUpdate=true
          obj.computeBoundingSphere()
        }else{obj.matrixAutoUpdate=false;obj.matrix.copy(list[0][1])}
        obj.name=list[0][0];obj.userData={key,kind:group.kind,names:list.map(v=>v[0])}
        obj.castShadow=!m.transparent&&key!=='lamp'&&key!=='grass'&&key!=='road'
        obj.receiveShadow=true
        if(m.transparent)obj.renderOrder=key==='glass'?5:3
        meshes.push(obj);world.add(obj)
        if(group.kind!=='plant'&&!m.transparent&&!obj.isInstancedMesh&&
          (['stone','road','grass','paving'].includes(key)||/台阶|楼板|回廊、石材|双跑楼梯|门槛|防水|路面|屋面/.test(obj.name)&&key==='solid')){
          walkables.push(obj)
        }
      }
    }
  }
  world.updateMatrixWorld(true);scene.add(measures)
}
function loop(now){
  requestAnimationFrame(loop)
  const dt=Math.min(.066,(now-lastTick)*.001); lastTick=now
  const moving=motion(dt)
  if(moving)clock=now+110
  if(!updated&&(!tick||now<tick))return
  updated=false
  const fast=!!drag||moving||now<clock
  tick=fast?now+135:0
  const pos=cam.position
  for(const m of meshes){
    if(m.userData.kind!=='furniture')continue
    const center=(m.isInstancedMesh?m.boundingSphere:m.geometry.boundingSphere).center
    const v=center.clone().applyMatrix4(m.matrixWorld)
    m.visible=pos.distanceTo(v)<48
  }
  light.draw(renderer.domElement.width,renderer.domElement.height,fast);mapDraw()
}
async function init(){
  try{
    const connected=location.protocol==='http:'?fetch('/session').then(r=>r.json()).then(d=>token=d.token).catch(()=>{}):null
    const data=Promise.all([loadScript('geometry.js'),loadScript('images.js')])
    renderer=new T.WebGLRenderer({powerPreference:'high-performance',alpha:false,antialias:false})
    stage=renderer.domElement;$('stage').appendChild(stage)
    cam=new T.PerspectiveCamera(57,innerWidth/innerHeight,.035,680);scene=new T.Scene()
    world=new T.Group();world.rotation.x=-Math.PI/2;scene.add(world)
    await data;await connected
    busy('正在准备天空、树影和室内光照')
    await new Promise(r=>setTimeout(r,30))
    light=hallLighting(renderer,scene,cam,dirty)
    await unpack()
    controls();resize();window.addEventListener('resize',resize);input();warp(0)
    if(location.hash.startsWith('#pose=')){
      try{
        const v=JSON.parse(decodeURIComponent(location.hash.slice(6)))
        if([...(v.eye||[]),...(v.direction||[]),v.fov,v.time,v.clouds,v.exposure].every(Number.isFinite)&&v.eye.length===3&&v.direction.length===3){
          cam.position.copy(toWorld(v.eye));turn(toWorld(v.direction).normalize());limit()
          for(const [id,key] of [['time','time'],['fov','fov'],['clouds','clouds'],['exp','exposure']])$(id).value=v[key]
          if(v.trees!==visibleTrees)toggleTrees()
          settings()
        }
      }catch{}
    }
    if(!token)$('render').title='在本机服务打开这个视角，启动 Blender 精细渲染'
    busy('正在生成第一帧')
    await new Promise(r=>setTimeout(r,30))
    loop(performance.now());loaded=true
    $('loading').hidden=true
    console.info('HHUC ready',HHUC_MODEL.count,HHUC_MODEL.triangles)
  }catch(err){
    console.error(err);busy('加载失败 · '+err.message+'。请使用已启用硬件加速的新版 Chrome 或 Edge。')
  }
}
init()
