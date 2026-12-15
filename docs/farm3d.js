
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.169.0/build/three.module.js';
const $=id=>document.getElementById(id);
const stage=$('gl-stage'), host=$('farm-webgl');
let renderer;
try {renderer=new THREE.WebGLRenderer({antialias:true,alpha:false});}
catch(e){$('gl-error').hidden=false;$('farm-fallback').hidden=false;$('farm-fallback').open=true;throw e;}
renderer.setPixelRatio(Math.min(devicePixelRatio,2));renderer.shadowMap.enabled=true;renderer.shadowMap.type=THREE.PCFSoftShadowMap;renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.15;stage.appendChild(renderer.domElement);
const scene=new THREE.Scene();scene.background=new THREE.Color(0xc8e8f5);scene.fog=new THREE.Fog(0xc8e8f5,110,180);
const camera=new THREE.PerspectiveCamera(43,1,.1,220);
scene.add(new THREE.HemisphereLight(0xe7f7ff,0x6d8050,2.2));
const sun=new THREE.DirectionalLight(0xffefd4,3);sun.position.set(-30,52,26);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-40,right:40,top:35,bottom:-35,near:1,far:110});sun.shadow.normalBias=.035;scene.add(sun);
const mat=(c,r=.8)=>new THREE.MeshStandardMaterial({color:c,roughness:r});
const grass=mat(0x8fbc55),soil=mat(0x875535),soilWet=mat(0x65452f),pipe=mat(0x293d44),blue=mat(0x167fa9,.38),metal=mat(0x788e93,.42),gold=mat(0xdca442),leaf=mat(0x278c42),leaf2=mat(0x85c842),stem=mat(0x527c34),water=new THREE.MeshStandardMaterial({color:0x26b9ec,emissive:0x08658e,emissiveIntensity:.4,roughness:.2}),signal=new THREE.MeshStandardMaterial({color:0xffdd75,emissive:0xffad27,emissiveIntensity:1.3});
function mesh(g,m,x,y,z,parent=scene){const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=true;o.receiveShadow=true;parent.add(o);return o}
const box=(x,y,z,w,h,d,m,p=scene)=>mesh(new THREE.BoxGeometry(w,h,d),m,x,y,z,p);
const cyl=(x,y,z,r,h,m,p=scene)=>mesh(new THREE.CylinderGeometry(r,r,h,24),m,x,y,z,p);
function tube(a,b,r,m,p=scene){const v=new THREE.Vector3(...a),w=new THREE.Vector3(...b),d=w.clone().sub(v);let o=mesh(new THREE.CylinderGeometry(r,r,d.length(),12),m,...v.clone().add(w).multiplyScalar(.5).toArray(),p);o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());return o}
function label(str,x,y,z,parent=scene){const c=document.createElement('canvas');c.width=512;c.height=112;const ctx=c.getContext('2d');ctx.fillStyle='#14372e';ctx.beginPath();ctx.roundRect(0,0,512,112,18);ctx.fill();ctx.fillStyle='#ffffff';ctx.font='bold 39px system-ui';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(str,256,56,490);const tex=new THREE.CanvasTexture(c);tex.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:tex,depthTest:false}));s.position.set(x,y,z);s.scale.set(4.6,1,1);parent.add(s);return s}
const farm=new THREE.Group();scene.add(farm);box(0,-.65,0,43,1.2,31,grass,farm);
const zoneMeshes=[],valves=[],flows=[],signals=[];
function flow(points,count,m,group,zone=-1){const path=new THREE.CatmullRomCurve3(points.map(p=>new THREE.Vector3(...p)),false,'centripetal');let dots=[];for(let i=0;i<count;i++)dots.push(mesh(new THREE.SphereGeometry(.09,8,6),m,0,0,0,group));let item={path,dots,zone};return item}
const leafShape=new THREE.Shape();
leafShape.moveTo(0,0);leafShape.quadraticCurveTo(-.24,.15,-.14,.43);leafShape.quadraticCurveTo(0,.64,.035,.73);leafShape.quadraticCurveTo(.28,.35,.20,.14);leafShape.quadraticCurveTo(.09,.04,0,0);
const leafGeo=new THREE.ExtrudeGeometry(leafShape,{depth:.027,bevelEnabled:true,bevelThickness:.018,bevelSize:.015,bevelSegments:2,steps:1,curveSegments:8});
const veinMat=mat(0xbedb76);
function plant(x,z,y=0,p=farm,scale=1){
 const g=new THREE.Group();g.position.set(x,y,z);g.scale.setScalar(scale);p.add(g);
 cyl(0,.46,0,.032,.92,stem,g);
 for(let n=0;n<5;n++){let a=n*2.399,yy=.22+n*.13;let holder=new THREE.Group();holder.position.set(0,yy,0);holder.rotation.y=a;holder.rotation.z=-.85+(n%2)*.19;g.add(holder);
 mesh(leafGeo,n%2?leaf:leaf2,0,0,0,holder);tube([0,.04,.047],[.035,.59,.047],.012,veinMat,holder);}
 return g;
}
for(let i=0;i<3;i++){const x=-13+i*13;box(x,-.05,0,11.5,.15,20,mat(0xb8a27a),farm);label('FIELD '+(i+1),x,2.6,-11,farm);
 for(let j=0;j<2;j++){const z=-5+j*10,k=i*2+j;const ground=box(x,.09,z,10.7,.32,9.2,soil.clone(),farm);zoneMeshes[k]=ground;
 const border=mat(0xd6b477);for(const dx of [-5.35,5.35])box(x+dx,.21,z,.10,.18,9.2,border,farm);for(const dz of [-4.6,4.6])box(x,.21,z+dz,10.7,.18,.10,border,farm);
 label('ZONE '+(j?'B':'A'),x+2.7,1.5,z+3.8,farm).scale.set(2.7,.59,1);

 for(let r=0;r<5;r++){const zz=z-3.5+r*1.7;box(x,.3,zz,10.2,.25,.7,soil,farm);tube([x-4.9,.48,zz],[x+4.9,.48,zz],.045,pipe,farm);for(let c=0;c<9;c++)plant(x-4.65+c*1.12,zz,.42,farm,.75+(c%3)*.08);flows.push(flow([[x-4.9,.48,zz],[x+4.9,.48,zz]],9,water,farm,k));}
 tube([x-5.1,.48,z-3.8],[x-5.1,.48,z+3.8],.095,pipe,farm);
 const valve=box(x-5.1,.72,z+4.1,.55,.55,.7,metal.clone(),farm);valves[k]=valve;
 const probeX=x+3.8,probeZ=z+2.7;cyl(probeX,.68,probeZ,.07,.9,gold,farm);cyl(probeX+.45,.54,probeZ,.07,.65,gold,farm);box(probeX+.22,1.12,probeZ,.65,.22,.45,metal,farm);
 }
 tube([x-5.1,.5,11.8],[x-5.1,.5,-8.8],.13,pipe,farm);
 box(x, .55,-12,1.25,.9,.8,metal,farm);cyl(x+1.7,1.8,-12,.08,3.6,metal,farm);box(x+1.7,3.6,-12,.85,.3,.65,blue,farm);label('AP-'+(i+1)+' / ESP32',x,4.3,-12,farm);
 signals.push(flow([[x+1.7,3.7,-12],[x+1.7,5,-14],[0,5,-14],[0,2,-13]],8,signal,farm,i));
}
cyl(-19,1.65,11.5,1.7,3.3,blue,farm);cyl(-19,3.35,11.5,1.75,.12,metal,farm);label('WATER TANK',-19,4.5,11.5,farm);
const pump=box(-15, .8,12,1.5,1.1,1.3,metal.clone(),farm);
 const pumpMotor=cyl(-15,1.25,12,.43,1.1,blue,farm);pumpMotor.rotation.z=Math.PI/2;
 for(let i=0;i<5;i++)box(-15.42+i*.2,1.28,12,.07,.75,.72,metal,farm);
label('PUMP',-15,2.1,12,farm);tube([-17.2,.55,11.5],[-15,.55,12],.19,pipe,farm);tube([-19,.55,12],[17,.55,12],.19,blue,farm);
for(let i=0;i<3;i++){let x=-13+i*13; tube([x-5.1,.5,11.8],[x-5.1,.55,12],.13,blue,farm);}
const mainFlow=flow([[-17.2,.55,11.5],[-15,.55,12],[17,.55,12]],26,water,farm);
for(let i=0;i<3;i++){const x=-13+i*13;for(let j=0;j<2;j++){let z=-5+j*10;flows.push(flow([[x-5.1,.56,12],[x-5.1,.56,z+4.1],[x-5.1,.56,z-3.8]],12,water,farm,i*2+j));}}

box(0,1.1,-14,4,2.2,2,metal,farm);box(0,2.3,-14,4.3,.25,2.2,blue,farm);label('EDGE-01 / R1 / SW1',0,3.5,-14,farm);
const cut=new THREE.Group();scene.add(cut);cut.visible=false;
const backSoil=box(0,-2.8,-1.8,12,5.5,3.4,soil,cut);
box(0,-.1,0,12,.2,7,mat(0x9c7049),cut);
for(let i=0;i<3;i++)box(0,-.9-i*1.6,-.06,12,1.52,.12,mat([0xa77c49,0x91633b,0x69492f][i]),cut);
for(let i=0;i<90;i++){let x=((i*73)%117)/10-5.85,y=-.3-((i*47)%49)/10;mesh(new THREE.SphereGeometry(.035+(i%3)*.017,5,4),mat(0xc59a69),x,y,.05,cut);}

plant(0,0,.05,cut,4);
const rootmat=mat(0xe6cda0);
tube([0,0,.65],[0,-4.7,.65],.075,rootmat,cut);
for(let n=0;n<16;n++){let y=-.35-n*.24,a=n*2.399,r=1.1+n*.13;let end=[Math.cos(a)*r,y-.8,.5+Math.abs(Math.sin(a))*r];tube([0,y,.65],end,.033,rootmat,cut);for(let k=0;k<3;k++){let q=(k+1)/4,st=[end[0]*q,y-.8*q,end[2]*q];tube(st,[st[0]+Math.cos(a+.8)*.5,st[1]-.45,st[2]+Math.sin(a+.8)*.5],.016,rootmat,cut)}}
// Expose the front half of the soil block as a translucent scientific cutaway.
// Front soil is removed to expose the root system against the layered soil wall.
for(let i=0;i<2;i++){let x=3+i*1.4,depth=1.9+i*1.9;tube([x,.5,1.7],[x,-depth,1.7],.085,gold,cut);box(x,-depth,1.7,.25,.45,.25,gold,cut);label(i?'40 cm':'20 cm',x,-depth+.2,2.25,cut);}
tube([-5,.3,1],[-.35,.3,1],.16,pipe,cut);box(-.35,.25,1,.5,.35,.5,blue,cut);label('DRIP EMITTER',-3,1.25,1,cut);
const infiltration=flow([[-5,.3,1],[-.35,.3,1],[-.35,-.2,1],[0,-2.2,.6],[.8,-3.8,.1]],28,water,cut);
const wetBall=mesh(new THREE.SphereGeometry(1,32,16),new THREE.MeshBasicMaterial({color:0x39b8f3,transparent:true,opacity:.14,depthWrite:false}),0,-2,0,cut);
const shots=[
 {name:'01 / Aerial overview',note:'Three fields, six zones and a shared water supply.',pos:[4,56,36],target:[0,0,0]},
 {name:'02 / Sensor station',note:'Two probes measure moisture at 20 cm and 40 cm.',pos:[1,3,14],target:[0,-1,0],cut:true},
 {name:'03 / Local intelligence',note:'ESP32 telemetry reaches EDGE-01 through the field network.',pos:[-22,13,-24],target:[-7,1,-9]},
 {name:'04 / Water delivery',note:'Pump, supply pipeline, solenoid valve and drip laterals.',pos:[-25,13,25],target:[-12,0,4]},
 {name:'05 / Root-zone infiltration',note:'Water spreads toward the root system; moisture recovery is illustrative.',pos:[0,2,14],target:[0,-1.4,0],cut:true},
 {name:'06 / Irrigation stops',note:'The valve closes; monitoring continues.',pos:[4,56,36],target:[0,0,0]}
];
let manual=null,currentCut=false,target=new THREE.Vector3();camera.position.set(34,44,43);target.set(0,0,0);
$('gl-aerial').onclick=()=>manual=0;$('gl-field').onclick=()=>manual=3;$('gl-root').onclick=()=>manual=4;$('gl-auto').onclick=()=>manual=null;$('gl-full').onclick=()=>{if(document.fullscreenElement)document.exitFullscreen();else host.requestFullscreen?.()};
function resize(){const w=stage.clientWidth,h=stage.clientHeight;if(w&&h&&(w!==lastW||h!==lastH)){lastW=w;lastH=h;renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix()}}

function updateFlow(f,visible,time){for(let i=0;i<f.dots.length;i++){const dot=f.dots[i];dot.visible=visible;if(visible)dot.position.copy(f.path.getPointAt((time+i/f.dots.length)%1));}}
let last=0,lastW=0,lastH=0;new ResizeObserver(resize).observe(stage);
function loop(ms){requestAnimationFrame(loop);if($('farm-view').hidden)return;resize();const dt=Math.min(.08,(ms-last)/1000||.016);last=ms;
 // Read the existing dashboard DOM, so module and classic scripts share one state without globals.
 const states=Array.from({length:6},(_,k)=>{let a=Number($('p'+k+'0')?.value||0),b=Number($('p'+k+'1')?.value||0);return {open:($('s'+k)?.textContent||'').startsWith('OPEN'),avg:(a+b)/2}});
 const step=Number(($('story-step').textContent.match(/\d+/)||['1'])[0])-1;
 const ix=manual??Math.max(0,Math.min(5,step)),shot=shots[ix],isCut=!!shot.cut;
 if(isCut!==currentCut){currentCut=isCut;camera.position.set(...shot.pos);target.set(...shot.target);}
 farm.visible=!isCut;cut.visible=isCut;
 const cam=new THREE.Vector3(...shot.pos),tar=new THREE.Vector3(...shot.target);
 cam.x+=Math.sin(ms*.00023)*1.2;camera.position.lerp(cam,Math.min(1,dt*2.6));target.lerp(tar,Math.min(1,dt*2.6));camera.lookAt(target);
 for(let i=0;i<6;i++){zoneMeshes[i].material.color.set(states[i].avg>=45?0x62432e:states[i].avg<=30?0xa97742:0x875535);valves[i].material.color.set(states[i].open?0x1b9ebf:0x788e93)}
 const any=states.some(s=>s.open);pump.material.color.set(any?0x1b9ebf:0x788e93);const paused=$('run').textContent==='Resume'||($('farm-tour').textContent==='Play guided loop'&&manual===null);let time=paused?0:ms*.00045;
 for(const f of flows)updateFlow(f,states[f.zone].open,time);updateFlow(mainFlow,any,time);
 for(const f of signals)updateFlow(f,ix===2&&!($('b'+f.zone)?.textContent==='Reconnect'),time*.8);
 const focus=Number($('focus-field')?.value||0)*2+Number($('focus-zone')?.value||0),st=states[focus];updateFlow(infiltration,ix===4&&st.open,time);wetBall.scale.set(1+st.avg/35,1+st.avg/28,1+st.avg/40);wetBall.visible=ix===4;
 $('gl-shot').textContent=shot.name;$('gl-note').textContent=shot.note;$('gl-status').textContent='Zone '+(focus%2?'B':'A')+' · '+st.avg.toFixed(1)+'% moisture · Valve '+(st.open?'OPEN':'CLOSED')+' · Pump '+(any?'ON':'OFF');$('gl-progress').style.width=$('story-bar').style.width;
 renderer.render(scene,camera);
}
requestAnimationFrame(loop);
